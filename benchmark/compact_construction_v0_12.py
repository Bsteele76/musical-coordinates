"""v0.12: reversible sparse serialization for v0.11 construction meanings.

Author-selected source, ALL per-tone diatonic steps, every sounding pitch,
collection, modal center, onset and duration remain explicit or are recovered
from a deterministic default. These are prototype research grammars, not
established historical chord-symbol conventions and not cognitive evidence.

Sparse grammar: ``clock:mode@onset+duration|ROOT/SOURCEN{overrides}``.
Default extra note i (1-based) has authored step 2*i and zero alteration.
An override ``i=+/-d`` changes only the signed pitch-class alteration.
An override ``i@step`` changes the authored step, with zero alteration.
An override ``i@step=+/-d`` changes both. Overrides are ordered by i.
The alternative positional form ``(0,-1,@3:+2)`` uses one field per
position and permits trailing default omissions. The *shorter* of indexed
and positional spellings is selected, with a fixed tie-breaker. No explicit
redundant override is permitted. The grammar works for 0..11 additional
tones; the census below concerns sizes 3..7.

The strong sparse-star comparator replaces ROOT with an absolute star name
and / with ~, while using the EXACT same source, steps, alteration syntax.
Thus it is not passed off as an ordinary conventional chord symbol.
"""
from __future__ import annotations
from collections import Counter
from dataclasses import dataclass
from itertools import combinations
from math import comb
import json
import re

from benchmark.general_chord_construction_v0_11 import (
    Meaning, StepPitch, ordered_sound, set_sound, alteration_for, realize_tone,
    rooted_sets, canonical_from_notes, encode as encode_v11, transpose
)
from benchmark.equal_information_cost_v0_10 import (
    STAR_NAMES, STAR_TO_PC, REL_NAMES, REL_TO_PC, clock_from_pc, pc_from_clock
)

SCHEMES = ('coordinate_sparse', 'star_sparse', 'relative_sparse')
ROOT_NAME = re.compile(r'[1-7]\.?' )
HEADER = re.compile(r'([1-9]|1[0-2]):([1-7])@(0|[1-9]\d*)\+([1-9]\d*)\|(.+)')
CHORD = re.compile(r'(.+?)([/~])([1-7])(0|[1-9]\d*)(?:\{([^{}]+)\}|\(([^()]+)\))?')
PATCH = re.compile(r'(0|[1-9]\d*)(?:@(-?(?:0|[1-9]\d*)))?(?:=([+-](?:0|[1-9]\d*)))?')


def _verify_kind(kind: str) -> None:
    if kind not in SCHEMES:
        raise ValueError('unsupported notation')


def header(m: Meaning) -> str:
    return f'{clock_from_pc(m.collection)}:{m.modal_center}@{m.onset_tick}+{m.duration_ticks}|'


def _payloads(m: Meaning) -> tuple[str,str]:
    """Independent canonical sparse and trailing-trimmed positional options."""
    patches=[]; positions=[]
    for i, note in enumerate(m.extra, start=1):
        default_step=2*i
        alteration=alteration_for(m.root,m.source_point,note.step,note.pitch)
        changed_step=(note.step!=default_step)
        if not changed_step and alteration==0:
            positions.append('0')
            continue
        patch=str(i)
        if changed_step:
            patch+=f'@{note.step}'
        if alteration!=0:
            patch+=f'={alteration:+d}'
        patches.append(patch)
        position= f'@{note.step}' if changed_step else ''
        if alteration!=0:
            position+=((':' if changed_step else '') +f'{alteration:+d}')
        positions.append(position)
    while positions and positions[-1]=='0':
        positions.pop()
    return ('{'+','.join(patches)+'}' if patches else '',
            '('+','.join(positions)+')' if positions else '')


def _compact_body(m: Meaning, scheme: str, payload: str) -> str:
    if scheme == 'star_sparse':
        root_token, delimiter = STAR_NAMES[m.root], '~'
    else:
        root_token, delimiter = REL_NAMES[(m.root-m.collection)%12], ('/' if scheme=='coordinate_sparse' else '~')
    return f'{root_token}{delimiter}{m.source_point}{len(m.extra)}{payload}'


def body(m: Meaning, scheme: str = 'coordinate_sparse') -> str:
    _verify_kind(scheme)
    indexed, positional = _payloads(m)
    a, b= _compact_body(m,scheme,indexed), _compact_body(m,scheme,positional)
    # Deterministic minimum. If equal, prefer positional for readability.
    return b if len(b)<=len(a) else a


def encode(m: Meaning, scheme: str = 'coordinate_sparse') -> str:
    return header(m) + body(m,scheme)


def decode(serial: str, scheme: str = 'coordinate_sparse') -> Meaning:
    _verify_kind(scheme)
    h = HEADER.fullmatch(serial)
    if h is None:
        raise ValueError('missing or noncanonical context, tick, or duration')
    clock,mode,onset,duration,chord=h.groups()
    m=CHORD.fullmatch(chord)
    if m is None:
        raise ValueError('invalid sparse chord construction')
    root_token,delimiter,source_string,count_string,patch_string,positional_string=m.groups()
    if delimiter != ('/' if scheme=='coordinate_sparse' else '~'):
        raise ValueError('wrong root/source delimiter')
    collection=pc_from_clock(int(clock))
    names=STAR_TO_PC if scheme=='star_sparse' else REL_TO_PC
    if root_token not in names:
        raise ValueError('invalid pitch-class root token')
    root=names[root_token] if scheme=='star_sparse' else (collection+names[root_token])%12
    source=int(source_string)
    n=int(count_string)
    if n>11:
        raise ValueError('chord too large for 12 distinct pitch classes')
    overrides={}
    if patch_string is not None:
        for token in patch_string.split(','):
            o=PATCH.fullmatch(token)
            if o is None:
                raise ValueError('invalid sparse override')
            i_text,step_text,alt_text=o.groups()
            idx=int(i_text)
            if not 1<=idx<=n or idx in overrides or (step_text is None and alt_text is None):
                raise ValueError('missing or duplicate slot/invalid override')
            step=2*idx if step_text is None else int(step_text)
            alt=0 if alt_text is None else int(alt_text)
            if not -99<=step<=99 or not -6<=alt<=5:
                raise ValueError('out-of-domain step or alteration')
            overrides[idx]=(step,alt)
    if positional_string is not None:
        slots=positional_string.split(',')
        if len(slots)>n:
            raise ValueError('too many positional alterations')
        for i,slot in enumerate(slots,1):
            if slot=='0':
                continue
            if slot.startswith('@'):
                p=re.fullmatch(r'@(-?(?:0|[1-9]\d*))(?::([+-](?:0|[1-9]\d*)))?',slot)
                if p is None:
                    raise ValueError('invalid explicit step assignment')
                step,alt=int(p.group(1)),int(p.group(2)) if p.group(2) is not None else 0
            else:
                if re.fullmatch(r'[+-](?:0|[1-9]\d*)',slot) is None:
                    raise ValueError('invalid signed positional alteration')
                step,alt=2*i,int(slot)
            if not -99<=step<=99 or not -6<=alt<=5:
                raise ValueError('out-of-domain position')
            overrides[i]=(step,alt)
    extra=[]
    for i in range(1,n+1):
        step,alt=overrides.get(i,(2*i,0))
        pitch=realize_tone(root,source,step,alt)
        extra.append(StepPitch(step,pitch))
    message=Meaning(collection,int(mode),int(onset),int(duration),root,source,tuple(extra))
    # Canonicality excludes unsorted, redundant, +0 and overlong numeral spellings.
    if encode(message,scheme)!=serial:
        raise ValueError('noncanonical sparse encoding')
    return message


def sparse_stream(messages: list[Meaning], scheme: str='coordinate_sparse') -> str:
    """One declared parent/modal frame for several full-information events.

    Onset, duration, root, source, authored steps and sounding pitches remain
    supplied for EACH event. No cross-event default omits any authored field.
    """
    _verify_kind(scheme)
    if not messages:
        raise ValueError('stream requires at least one chord')
    col,mode=messages[0].collection,messages[0].modal_center
    if any((m.collection,m.modal_center)!=(col,mode) for m in messages):
        raise ValueError('stream requires a common collection and modal center')
    return f'{clock_from_pc(col)}:{mode}|'+ '\n'.join(
        f'@{m.onset_tick}+{m.duration_ticks}|{body(m,scheme)}' for m in messages)


def decode_stream(serial: str, scheme: str='coordinate_sparse') -> list[Meaning]:
    _verify_kind(scheme)
    hdr,sep,lines=serial.partition('|')
    f=re.fullmatch(r'([1-9]|1[0-2]):([1-7])',hdr)
    if not sep or f is None or not lines:
        raise ValueError('missing shared header or data')
    k,modal=f.groups()
    results=[]
    for line in lines.split('\n'):
        ev=re.fullmatch(r'@(0|[1-9]\d*)\+([1-9]\d*)\|(.+)',line)
        if ev is None:
            raise ValueError('invalid stream event')
        onset,duration,chord=ev.groups()
        results.append(decode(f'{k}:{modal}@{onset}+{duration}|{chord}',scheme))
    if sparse_stream(results,scheme)!=serial:
        raise ValueError('noncanonical stream')
    return results


def totals_for_items(items) -> dict:
    totals=Counter(); wins=Counter(); patches=Counter(); n=0
    examples={}
    for m in items:
        values={kind:encode(m,kind) for kind in SCHEMES}
        values['coordinate_full_v11']=encode_v11(m,'coordinate')
        values['star_full_v11']=encode_v11(m,'star_annotated')
        for kind,value in values.items():
            if kind in SCHEMES:
                assert decode(value,kind)==m
            totals[kind]+=len(value)
        assert len(values['coordinate_sparse'])==len(values['relative_sparse'])
        c,s=len(values['coordinate_sparse']),len(values['star_sparse'])
        wins['coordinate_shorter' if c<s else 'star_shorter' if c>s else 'tie']+=1
        improvements=len(values['coordinate_full_v11'])-c
        patches['compact_shorter_than_v11_coordinate' if improvements>0 else 'v11_coordinate_shorter' if improvements<0 else 'tie']+=1
        for index,extra in enumerate(m.extra,1):
            alt=alteration_for(m.root,m.source_point,extra.step,extra.pitch)
            if extra.step!=2*index: patches['authored_step_override']+=1
            if alt!=0: patches['nonzero_chromatic_alteration']+=1
        n+=1
        if m.collection==0 and m.modal_center==6 and m.root==9 and set_sound(m)==frozenset((9,1,4)) and m.source_point in (1,4):
            examples[f'source_{m.source_point}']=values
    assert n>0
    return dict(events=n,total_codepoints=dict(totals),win_counts=dict(wins),compression_counts=dict(patches),examples=examples)


def canonical_census() -> dict:
    def items():
        for pitches,root in rooted_sets():
            for source in range(1,8):
                yield canonical_from_notes(0,6,root,pitches,source)
    count=sum(n*comb(12,n) for n in range(3,8))*7
    res=totals_for_items(items())
    assert count==res['events']==123816
    # Context count follows by independent parameter multiplication, rather
    # than claiming 10,400,544 separate packet parses.
    return {
        'version':'v0.12 candidate',
        'meaning_fields':['collection','modal_center','onset','duration','sounding root',
                          'selected source','ordered authored per-tone steps','ordered sounding pitches'],
        'canonical_rooted_source_cases_exhaustively_decoded_at_one_context':count,
        'possible_context_variants_by_independent_12x7_factor':count*84,
        'source_selected_sounding_pitches_are_not_unique_composer_intents':True,
        'comparators':'min-length of indexed or positional coordinate; equally optimized source-annotated star; relative; v0.11 explicit forms',
        'definition_of_characters':'Unicode code points including repeated event metadata',
        'canonical_corpus_C_collection_La_mode_onset120_duration48':res,
        'domain_limitation':'single pitch-class roots, 3..7 distinct sounding notes, 7 source points; no registered voicing',
        'proof_status':'Python checked locally; new Lean theorem candidate until CI build succeeds',
        'claims_not_made':'universal minimal notation, actual historical chord vocabulary equivalence, human-learning advantage'
    }


if __name__=='__main__':
    print(json.dumps(canonical_census(),indent=2))
