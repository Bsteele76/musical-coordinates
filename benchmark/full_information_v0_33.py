"""v0.33 -- omitted/duplicated/registered chord voices and semantic equivalence.

A frozen experimental grammar compares three FULL-information serializations:
- permanent point-letter construction,
- fixed-degree Roman-root control (not home-relative Roman analysis),
- numerical-relative construction,
plus an annotated absolute-note-list control. The absolute control carries an
explicit construction sidecar; unannotated note lists are intentionally lossy.

No historical `034` / `v` slash spellings are inferred here. No tempo, onset,
velocity, instrument, spelling or auditory function is asserted by this model.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from pathlib import Path
from collections import Counter
import csv
import json
import re

from benchmark.extended_construction_v0_32 import Chord, parse_source, source_label
from benchmark.point_and_range_v0_31 import LETTERS, STAR, ROOT_ID, origin, ending, jumps_from_endpoints

ROMAN_ROOT = ('I', 'ii', 'iii', 'IV', 'V', 'vi', 'vii°')
ROMAN_ORDER = sorted(ROMAN_ROOT, key=len, reverse=True)
SYSTEMS = ('point', 'numeric', 'fixed_roman', 'conventional_augmented', 'annotated_absolute')
FULL_VOICE_RE = re.compile(r'([0-6])@([+-]?\d+)')
MAX_EMITTED = 24

# These cover familiar unambiguous triad/seventh qualities; we do not
# pretend that complex altered extensions have one universal chord spelling.
CLASSIC_QUALITIES = {
    (0,4,7): '', (0,3,7): 'm', (0,3,6): 'dim', (0,4,8): 'aug',
    (0,4,7,11): 'maj7', (0,4,7,10): '7', (0,3,7,10): 'm7',
    (0,3,7,11): 'mMaj7', (0,3,6,10): 'm7b5', (0,3,6,9): 'dim7',
}
CLASSIC_SUFFIX_TO_INTERVALS = {v:k for k,v in CLASSIC_QUALITIES.items()}


def conventional_base_label(chord:Chord)->str:
    root=chord.classes[0]
    pattern=tuple((p-root)%12 for p in chord.classes)
    quality=CLASSIC_QUALITIES.get(pattern)
    if quality is not None:
        return STAR[root]+quality
    return 'N['+','.join(str(pc) for pc in chord.classes)+']'


def decode_conventional_base_label(text:str)->tuple[int,...]:
    m=re.fullmatch(r'N\[((?:\d+,)*\d+)\]',text)
    if m:
        pcs=tuple(int(n) for n in m.group(1).split(','))
        if any(not 0<=pc<12 for pc in pcs):raise ValueError('bad absolute note list')
        return pcs
    for root_name in sorted(STAR,key=len,reverse=True):
        if text.startswith(root_name):
            suffix=text[len(root_name):]
            if suffix in CLASSIC_SUFFIX_TO_INTERVALS:
                root=ROOT_ID[root_name]
                return tuple((root+step)%12 for step in CLASSIC_SUFFIX_TO_INTERVALS[suffix])
    raise ValueError('unrecognized conventional chord quality')


@dataclass(frozen=True)
class Emission:
    """One authored sounding voice, with source tone index and octave offset."""
    tone_index: int
    octave_offset: int = 0


@dataclass(frozen=True)
class AuthoredChord:
    """An intentionally complete chord-construction/voicing contract.

    `base` MUST be an unpermuted regular stack: inversion is derived from the
    registered emitted voices, not from a chord-name suffix. The registered
    sequence is authored; note order, doubling and omissions are all retained.
    """
    base: Chord
    omitted: tuple[int, ...]
    voices: tuple[Emission, ...]

    def __post_init__(self):
        n = self.base.jumps + 1
        if self.base.voicing != 'stack' or self.base.bass_index != 0 or any(self.base.shifts):
            raise ValueError('v0.33 voices require an unmodified v0.32 stacked reference')
        if not isinstance(self.omitted, tuple) or tuple(sorted(set(self.omitted))) != self.omitted:
            raise ValueError('omissions must be sorted and unique')
        if any(type(i) is not int or not 0 <= i < n for i in self.omitted):
            raise ValueError('invalid omitted tone')
        if not self.voices or len(self.voices) > MAX_EMITTED:
            raise ValueError('1..24 emitted voices required')
        surviving = set(range(n)) - set(self.omitted)
        indexes = []
        for v in self.voices:
            if not isinstance(v, Emission):
                raise ValueError('voice must be a typed Emission')
            if type(v.tone_index) is not int or v.tone_index not in surviving:
                raise ValueError('voice references omitted or absent tone')
            if type(v.octave_offset) is not int or not -4 <= v.octave_offset <= 4:
                raise ValueError('octave offset must be -4..+4')
            indexes.append(v.tone_index)
        if set(indexes) != surviving:
            raise ValueError('each non-omitted source tone must be represented')
        self.registered_midi  # enforce all registered notes within 0..127

    @property
    def registered_midi(self) -> tuple[int, ...]:
        base_notes = self.base.midi()
        notes = tuple(base_notes[v.tone_index] + 12*v.octave_offset for v in self.voices)
        if any(n < 0 or n > 127 for n in notes):
            raise ValueError('emitted MIDI note outside 0..127')
        return notes

    @property
    def sounding_multiset(self) -> tuple[int, ...]:
        return tuple(sorted(n % 12 for n in self.registered_midi))

    @property
    def bass_tone_index(self) -> int:
        return self.voices[min(range(len(self.voices)), key=lambda i:self.registered_midi[i])].tone_index

    @property
    def doubles(self) -> tuple[int, ...]:
        c = Counter(v.tone_index for v in self.voices)
        return tuple(sorted(i for i, x in c.items() for _ in range(x-1)))

    @property
    def complete_signature(self) -> tuple:
        return (self.base.clock, self.base.home, self.base.root, self.base.jumps,
                self.base.method, self.base.alts, self.base.base_octave,
                self.omitted, self.voices)


def _symbol_for_root(root:int, system:str)->str:
    if system == 'point': return LETTERS[root-1]
    if system == 'numeric': return str(root)
    if system == 'fixed_roman': return ROMAN_ROOT[root-1]
    raise ValueError('unknown relative system')


def _root_of_symbol(s:str, system:str)->int:
    symbols = LETTERS if system=='point' else ('1234567' if system=='numeric' else ROMAN_ROOT)
    if s not in symbols: raise ValueError('unknown starting point')
    return (symbols.index(s) + 1) if system != 'numeric' else int(s)


def _source_text(chord:Chord, system:str)->str:
    root = _symbol_for_root(chord.root,system)
    if chord.method=='default': form=root
    elif chord.method=='stack': form=root+'^'+str(chord.jumps)
    else: form=root+'>'+_symbol_for_root(ending(chord.root,chord.jumps),system)
    modifications = ','.join(f'{i}:{a:+d}' for i,a in enumerate(chord.alts) if a)
    if modifications: form+='{'+modifications+'}'
    return form


def _parse_source_text(text:str, system:str)->tuple[int,int,str,tuple[int,...]]:
    letter = '[idpyxan]' if system=='point' else ('[1-7]' if system=='numeric' else '(?:vii°|iii|ii|IV|vi|I|V)')
    match = re.fullmatch(f'({letter})(?:\\^([0-6])|>({letter}))?(?:\\{{([^{{}}]+)\\}})?',text)
    if not match: raise ValueError('invalid source expression')
    root = _root_of_symbol(match.group(1),system)
    if match.group(2) is not None: method='stack'; jumps=int(match.group(2))
    elif match.group(3) is not None:
        method='range'; jumps=jumps_from_endpoints(root,_root_of_symbol(match.group(3),system))
    else: method='default'; jumps=2
    alterations=[0]*(jumps+1)
    if match.group(4) is not None:
        for entry in match.group(4).split(','):
            field=re.fullmatch(r'(0|[1-9]\d*):([+-][12])',entry)
            if not field: raise ValueError('invalid chromatic edit')
            i,a=map(int,field.groups())
            if i>=len(alterations) or alterations[i]!=0 or a==0: raise ValueError('invalid chromatic index')
            alterations[i]=a
        if not any(alterations): raise ValueError('empty chromatic edit')
    return root,jumps,method,tuple(alterations)


def _voice_payload(chord:AuthoredChord)->str:
    o=','.join(map(str,chord.omitted)) if chord.omitted else '-'
    v=','.join(f'{x.tone_index}@{x.octave_offset}' for x in chord.voices)
    return f'!b{chord.base.base_octave}!o{o}!v{v}'


def _parse_voice_payload(s:str)->tuple[int,tuple[int,...],tuple[Emission,...]]:
    m=re.fullmatch(r'!b(-?\d+)!o([0-6](?:,[0-6])*|-)!v(.+)',s)
    if m is None: raise ValueError('missing full-information metadata')
    base_octave=int(m.group(1))
    omitted=() if m.group(2)=='-' else tuple(int(x) for x in m.group(2).split(','))
    voice_tokens=m.group(3).split(',')
    voices=[]
    for t in voice_tokens:
        vm=FULL_VOICE_RE.fullmatch(t)
        if vm is None: raise ValueError('noncanonical registered voice')
        voices.append(Emission(int(vm.group(1)),int(vm.group(2))))
    return base_octave,omitted,tuple(voices)


def encode_full(chord:AuthoredChord,system:str)->str:
    header=f'{chord.base.clock}:{chord.base.home};'
    if system=='conventional_augmented':
        prefix=conventional_base_label(chord.base)+'~'
        source=_source_text(chord.base,'point')
    elif system=='annotated_absolute':
        # Explicit star/MIDI list is a sound-level control; provenance metadata
        # is REQUIRED to make it full-information-equivalent.
        prefix='M['+','.join(map(str,chord.registered_midi))+']~'
        source=_source_text(chord.base,'point')
    else:
        prefix=''
        source=_source_text(chord.base,system)
    return header+prefix+source+_voice_payload(chord)


def decode_full(s:str,system:str)->AuthoredChord:
    if system not in SYSTEMS or s.count(';')!=1:raise ValueError('unknown system or malformed header')
    header,body=s.split(';')
    m=re.fullmatch(r'(1[0-2]|[1-9]):([1-7])',header)
    if m is None:raise ValueError('invalid collection/modal context')
    clock,home=map(int,m.groups())
    external_midi=None
    conventional_notes=None
    if system=='conventional_augmented':
        conventional_text,sep,body=body.partition('~')
        if not sep:raise ValueError('conventional chord requires source sidecar')
        conventional_notes=decode_conventional_base_label(conventional_text)
        syntax='point'
    elif system=='annotated_absolute':
        m=re.match(r'M\[((?:\d+,)*\d+)\]~',body)
        if m is None:raise ValueError('absolute MIDI list required')
        external_midi=tuple(int(x) for x in m.group(1).split(','))
        body=body[m.end():]
        syntax='point'
    else: syntax=system
    source,sep,meta=body.partition('!b')
    if not sep:raise ValueError('construction and voicing metadata required')
    root,jumps,method,alts=_parse_source_text(source,syntax)
    base_octave,omitted,voices=_parse_voice_payload('!b'+meta)
    obj=AuthoredChord(Chord(clock,home,root,jumps,method,alts,base_octave=base_octave),omitted,voices)
    if external_midi is not None and external_midi!=obj.registered_midi:
        raise ValueError('absolute MIDI control does not match source and voices')
    if conventional_notes is not None and conventional_notes!=obj.base.classes:
        raise ValueError('conventional chord label conflicts with source construction')
    if encode_full(obj,system)!=s:
        raise ValueError('noncanonical full-information syntax')
    return obj


def encode_projection(chord:AuthoredChord,tier:str)->str:
    """An honest baseline of what a pitch-only/registered-only representation knows."""
    h=f'{chord.base.clock}:{chord.base.home};'
    if tier=='pitches':return h+'P['+','.join(map(str,chord.sounding_multiset))+']'
    if tier=='registered':return h+'M['+','.join(map(str,chord.registered_midi))+']'
    raise ValueError('projection tier must be pitches or registered')


def decode_projection(s:str,tier:str)->tuple[int,int,tuple[int,...]]:
    m=re.fullmatch(r'(1[0-2]|[1-9]):([1-7]);([PM])\[((?:\d+,)*\d+)\]',s)
    if not m or m.group(3)!=('P' if tier=='pitches' else 'M'):
        raise ValueError('invalid projection')
    nums=tuple(int(n) for n in m.group(4).split(','))
    if tier=='pitches' and (nums != tuple(sorted(nums)) or any(n<0 or n>11 for n in nums)):
        raise ValueError('pitch projection is a sorted class multiset')
    if tier=='registered' and any(n<0 or n>127 for n in nums):
        raise ValueError('invalid MIDI event')
    return int(m.group(1)),int(m.group(2)),nums


def cases()->list[AuthoredChord]:
    """Balanced synthetic corpus, not a sample of real-world chord frequencies."""
    data=[]
    for clock,root,jumps in product(range(1,13),range(1,8),(2,3,4,6)):
        methods = ('default','stack','range') if jumps==2 else ('stack','range')
        for method in methods:
            b=Chord(clock,1,root,jumps,method)
            # All tones retained, in the default stacked order.
            data.append(AuthoredChord(b,(),tuple(Emission(i) for i in range(jumps+1))))
            # A documented deliberate omission, with retained voices explicit.
            drop=1
            data.append(AuthoredChord(b,(drop,),tuple(Emission(i) for i in range(jumps+1) if i!=drop)))
            # Doubling plus an inversion: last source tone lowered an octave.
            index=jumps
            order=(Emission(index,-1),)+tuple(Emission(i) for i in range(jumps+1))+(Emission(0,1),)
            data.append(AuthoredChord(b,(),order))
            # Chromatic alteration and optional doubling of a middle tone.
            a=[0]*(jumps+1);a[1]=1
            ba=Chord(clock,1,root,jumps,method,tuple(a))
            data.append(AuthoredChord(ba,(),tuple(Emission(i) for i in range(jumps+1))+(Emission(1,1),)))
    return data


def example_pairs()->dict[str,tuple[AuthoredChord,AuthoredChord]]:
    """Three grounded collisions: exact sound cannot recover author intent."""
    triad=Chord(4,1,1,2,'stack')
    seventh=Chord(4,1,1,3,'stack')
    a=AuthoredChord(triad,(),(Emission(0),Emission(1),Emission(2)))
    b=AuthoredChord(seventh,(3,),(Emission(0),Emission(1),Emission(2)))
    z=AuthoredChord(Chord(4,1,6,2,'stack'),(),tuple(Emission(i) for i in range(3)))
    r=AuthoredChord(Chord(4,1,6,2,'range'),(),tuple(Emission(i) for i in range(3)))
    up=AuthoredChord(Chord(4,1,6,2,'stack'),(),(Emission(0,1),Emission(1),Emission(2)))
    return {'omitted_seventh_vs_triad':(a,b),'stack_vs_modal_range':(z,r),
            'octave_change':(z,up)}


def passage_cases(clock:int,home:int)->tuple[AuthoredChord,...]:
    base=[]
    specs=((1,2,'default'),(6,3,'range'),(5,4,'stack'),(2,6,'range'),(7,2,'stack'),(3,3,'stack'))
    for idx,(root,jumps,method) in enumerate(specs):
        b=Chord(clock,home,root,jumps,method)
        if idx==1:
            base.append(AuthoredChord(b,(2,),tuple(Emission(i) for i in range(jumps+1) if i!=2)))
        elif idx==2:
            base.append(AuthoredChord(b,(),(Emission(jumps,-2),)+tuple(Emission(i) for i in range(jumps+1))))
        else:
            base.append(AuthoredChord(b,(),tuple(Emission(i) for i in range(jumps+1))))
    return tuple(base)


def encode_passage(chords:tuple[AuthoredChord,...],system:str)->str:
    if not chords:raise ValueError('nonempty passage required')
    header=f'{chords[0].base.clock}:{chords[0].base.home};'
    if any(f'{x.base.clock}:{x.base.home};'!=header for x in chords):
        raise ValueError('passage requires uniform context')
    return header+' '.join(encode_full(c,system).split(';',1)[1] for c in chords)


def decode_passage(s:str,system:str)->tuple[AuthoredChord,...]:
    if s.count(';')!=1: raise ValueError('one passage context required')
    header,body=s.split(';',1)
    if not body or '  ' in body:raise ValueError('invalid passage body')
    result=tuple(decode_full(header+';'+t,system) for t in body.split(' '))
    if encode_passage(result,system)!=s:raise ValueError('noncanonical passage')
    return result


def run_report()->tuple[dict,list[dict]]:
    data=cases()
    rows=[]; totals={sys:0 for sys in SYSTEMS}
    projection_totals={tier:0 for tier in ('pitches','registered')}
    method_counts={m:0 for m in ('default','stack','range')}
    altered=omitted=doubled=0
    for c in data:
        method_counts[c.base.method]+=1
        altered+=any(c.base.alts)
        omitted+=bool(c.omitted)
        doubled+=bool(c.doubles)
        for tier in projection_totals:
            p=encode_projection(c,tier)
            expected=(c.base.clock,c.base.home,c.sounding_multiset if tier=='pitches' else c.registered_midi)
            if decode_projection(p,tier)!=expected: raise AssertionError('projection decoder mismatch')
            projection_totals[tier]+=len(p)
        for sys in SYSTEMS:
            code=encode_full(c,sys)
            dec=decode_full(code,sys)
            if dec!=c or dec.complete_signature != c.complete_signature:
                raise AssertionError('full information lost')
            totals[sys]+=len(code)
            rows.append({'clock':c.base.clock,'home':c.base.home,'root':c.base.root,
                'jumps':c.base.jumps,'method':c.base.method,'omitted':','.join(map(str,c.omitted)),
                'doubled':','.join(map(str,c.doubles)),'voices':len(c.voices),
                'system':sys,'characters':len(code),'sample':code,'verified':'true'})
    pairs={}
    for name,(a,b) in example_pairs().items():
        pairs[name]={'same_pitch_multiset':a.sounding_multiset==b.sounding_multiset,
            'same_exact_midi':a.registered_midi==b.registered_midi,
            'different_full_contract':a!=b,
            'A':encode_full(a,'point'),'B':encode_full(b,'point')}
    passage_totals={sys:0 for sys in SYSTEMS}
    checked=0
    for clock,home,sys in product(range(1,13),range(1,8),SYSTEMS):
        p=passage_cases(clock,home)
        enc=encode_passage(p,sys)
        if enc.count(';')!=1 or decode_passage(enc,sys)!=p:raise AssertionError('passage information lost')
        passage_totals[sys]+=len(enc)
        checked+=1
    report={
        'version':'0.33', 'status':'Python finite checks passed; Lean module pending GitHub compilation',
        'full_information_contract':'Shared clock and modal home; permanent root; stack/default/modal-range provenance; all chromatic edits; deliberate omission positions; explicit voice-to-source-tone mapping; voice ordering/doubling; octave shift; and exact MIDI notes.',
        'case_count':len(data),'full_information_encodings':len(rows),
        'full_character_totals':totals, 'projection_character_totals':projection_totals,
        'methods':method_counts,'altered_cases':altered,'omitted_cases':omitted,
        'cases_with_doubled_source_tones':doubled,'counterexamples':pairs,
        'shared_context_passages':{'count':84,'events_per_passage':6,'verified_full_encodings':checked,'header_per_encoding':1,'character_totals':passage_totals},
        'limits':[
            'These are defined experimental serializations. The Roman control is fixed-collection degree labeling, not conventional home-relative Roman analysis.',
            'Conventional-augmented uses recognized triad/seventh chord symbols and an explicit N[...] fallback for all other qualities. Both require source and voicing annotations at full-information tier.',
            'The annotated absolute control carries the same provenance metadata explicitly; a bare conventional chord name cannot infer author-declared omissions and source instructions.',
            'Full-tier character totals are only for these four encoders; no optimality or universal superiority is claimed.',
            'Unannotated pitch-only and registered-only note lists lack source, omission and voicing-to-source-tone metadata.',
            'No timing, dynamics, instruments, fingering, enharmonic spelling or perceptual tonic are certified.',
            'The original 034 and slash semantics remain unresolved; no invented legacy decoding.',
        ],
    }
    return report,rows


def write_results(root:Path)->dict:
    report,rows=run_report()
    dst=root/'results';dst.mkdir(parents=True,exist_ok=True)
    with (dst/'full_information_v0_33.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)
    (dst/'full_information_v0_33.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    return report


if __name__=='__main__':
    print(json.dumps(write_results(Path(__file__).resolve().parents[1]),indent=2))
