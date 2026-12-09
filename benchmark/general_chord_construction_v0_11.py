"""v0.11 explicit source-relative construction for arbitrary rooted pitch-class sets.

Definitions: 12 pitch classes (C=0), 12 parent collections, 7 independently
chosen modal centers, and 7 selectable source points. Each additional note
has an authored diatonic step from its source's S7 root and a signed chromatic
alteration in [-6,5]. The signed alteration is a canonical representative of
Z/12, not a registered semitone or voicing interval. Arbitrary authored steps
are preserved; canonical +2 stacks are one reproducible construction choice.

This is a research grammar and an optimized annotated-star comparator, not a
claim that traditional chord symbols have an established universal syntax.
"""
from __future__ import annotations
from dataclasses import dataclass
from collections import Counter
from itertools import combinations
from math import comb
import json
import re

from benchmark.equal_information_cost_v0_10 import (
    STAR_NAMES, STAR_TO_PC, REL_NAMES, REL_TO_PC, clock_from_pc, pc_from_clock
)

S7 = (0, 2, 4, 5, 7, 9, 11)


def pc(n: int) -> int:
    if type(n) is not int or not 0 <= n < 12:
        raise ValueError('pitch class must be 0..11')
    return n


def signed_pc(n: int) -> int:
    """Unique representative of a chromatic pitch-class difference: -6..5."""
    return (n + 6) % 12 - 6


def template_offset(source: int, step: int) -> int:
    if type(source) is not int or not 1 <= source <= 7:
        raise ValueError('source is a one-based permanent point (1..7)')
    if type(step) is not int:
        raise ValueError('diatonic step must be integral')
    origin = source-1
    return (S7[(origin + step) % 7] - S7[origin]) % 12


def realize_tone(root: int, source: int, step: int, alteration: int) -> int:
    pc(root)
    if type(alteration) is not int or not -6 <= alteration <= 5:
        raise ValueError('use canonical signed pitch-class alteration -6..5')
    return (root + template_offset(source,step) + alteration) % 12


def alteration_for(root: int, source: int, step: int, pitch: int) -> int:
    pc(root); pc(pitch)
    return signed_pc(pitch - root - template_offset(source,step))


@dataclass(frozen=True)
class StepPitch:
    """Authored, relative diatonic step, plus *intended sounding pitch*."""
    step: int
    pitch: int

    def __post_init__(self):
        if type(self.step) is not int or not -99 <= self.step <= 99:
            raise ValueError('step must be signed integer within supported range')
        pc(self.pitch)


@dataclass(frozen=True)
class Meaning:
    collection: int
    modal_center: int    # 1..7, separately declared
    onset_tick: int
    duration_ticks: int
    root: int
    source_point: int   # 1..7, authored template source
    extra: tuple[StepPitch, ...]

    def __post_init__(self):
        pc(self.collection); pc(self.root)
        if not 1 <= self.modal_center <= 7 or not 1 <= self.source_point <= 7:
            raise ValueError('modal or source point out of 1..7')
        if type(self.onset_tick) is not int or self.onset_tick < 0:
            raise ValueError('onset must be a nonnegative tick count')
        if type(self.duration_ticks) is not int or self.duration_ticks <= 0:
            raise ValueError('duration must be a positive tick count')
        if not isinstance(self.extra, tuple) or any(not isinstance(v,StepPitch) for v in self.extra):
            raise ValueError('extras must be explicit indexed pitches')
        if len(self.extra) > 11:
            raise ValueError('at most 12 distinct pitch classes in this chord-family model')
        sounding = (self.root,) + tuple(e.pitch for e in self.extra)
        if len(set(sounding)) != len(sounding):
            raise ValueError('v0.11 chord family requires distinct pitch classes')


def ordered_sound(m: Meaning) -> tuple[int,...]:
    return (m.root,) + tuple(e.pitch for e in m.extra)


def set_sound(m: Meaning) -> frozenset[int]:
    return frozenset(ordered_sound(m))


def source_relative_instructions(m: Meaning) -> tuple[tuple[int,int], ...]:
    return tuple((e.step,alteration_for(m.root,m.source_point,e.step,e.pitch)) for e in m.extra)


def encode(m: Meaning, scheme: str = 'coordinate') -> str:
    if scheme not in ('coordinate','star_annotated','relative_annotated'):
        raise ValueError('unknown encoding')
    relative_root = REL_NAMES[(m.root-m.collection)%12]
    root = STAR_NAMES[m.root] if scheme == 'star_annotated' else relative_root
    delimiter = '/' if scheme == 'coordinate' else '~'
    if scheme == 'star_annotated':
        contents = ','.join(f'{e.step}:{STAR_NAMES[e.pitch]}' for e in m.extra)
    else:
        contents = ','.join(f'{step}:{diff:+d}' for step,diff in source_relative_instructions(m))
    return (f'{clock_from_pc(m.collection)}:{m.modal_center}@{m.onset_tick}'
            f'+{m.duration_ticks}|{root}{delimiter}{m.source_point}[{contents}]')


# Pattern deliberately requires every contextual field; multiple constructions
# with identical sound must have distinguishable, decodable text.
_HEADER = re.compile(r'([1-9]|1[0-2]):([1-7])@(0|[1-9]\d*)\+([1-9]\d*)\|(.+)')
_STEP = r'(?:0|-?[1-9]\d*)'
_ALTER = r'[+-](?:0|[1-9]\d*)'
_NOTE_COORD = re.compile(rf'({_STEP}):({_ALTER})')
_NOTE_STAR = re.compile(rf'({_STEP}):([A-G]#?)')


def decode(serial: str, scheme: str = 'coordinate') -> Meaning:
    if scheme not in ('coordinate','star_annotated','relative_annotated'):
        raise ValueError('unknown encoding')
    h = _HEADER.fullmatch(serial)
    if h is None:
        raise ValueError('missing or noncanonical event header')
    clock, modal, onset, duration, chord = h.groups()
    delimiter = '/' if scheme == 'coordinate' else '~'
    m = re.fullmatch(r'(.+?)' + re.escape(delimiter) + r'([1-7])\[(.*)\]',chord)
    if m is None:
        raise ValueError('root, construction source or indexed-tone list missing')
    root_token, source_string, payload = m.groups()
    collection = pc_from_clock(int(clock))
    names = STAR_TO_PC if scheme == 'star_annotated' else REL_TO_PC
    if root_token not in names:
        raise ValueError('invalid root name')
    root = names[root_token] if scheme == 'star_annotated' else (collection+names[root_token]) % 12
    source = int(source_string)
    note_re = _NOTE_STAR if scheme == 'star_annotated' else _NOTE_COORD
    extra = []
    if payload:
        for word in payload.split(','):
            match = note_re.fullmatch(word)
            if match is None:
                raise ValueError('invalid indexed-tone instruction')
            step_str,tone_str = match.groups()
            step = int(step_str)
            if scheme == 'star_annotated':
                if tone_str not in STAR_TO_PC:
                    raise ValueError('invalid pitch-class star name')
                pitch = STAR_TO_PC[tone_str]
            else:
                alteration = int(tone_str)
                pitch = realize_tone(root,source,step,alteration)
            extra.append(StepPitch(step,pitch))
    meaning = Meaning(collection,int(modal),int(onset),int(duration),root,source,tuple(extra))
    if encode(meaning,scheme) != serial:
        raise ValueError('noncanonical encoding, pitch or signed alteration')
    return meaning


def canonical_from_notes(collection:int, modal:int, root:int,
                         pitches:set[int] | frozenset[int] | tuple[int,...],
                         source:int, onset:int = 120,duration:int = 48) -> Meaning:
    notes = frozenset(pitches)
    if not 3 <= len(notes) <= 7 or root not in notes:
        raise ValueError('requires 3..7 distinct pitches and a sounding root')
    if any(type(p) is not int or not 0<=p<12 for p in notes):
        raise ValueError('invalid pitch classes')
    extras = sorted(notes - {root}, key=lambda p:(p-root)%12)
    return Meaning(collection,modal,onset,duration,root,source,
                   tuple(StepPitch(2*(i+1),p) for i,p in enumerate(extras)))


def transpose(m: Meaning, semitones: int) -> Meaning:
    shift = semitones % 12
    return Meaning((m.collection+shift)%12,m.modal_center,m.onset_tick,
                   m.duration_ticks,(m.root+shift)%12,m.source_point,
                   tuple(StepPitch(e.step,(e.pitch+shift)%12) for e in m.extra))


def rooted_sets():
    """The 17,688 root-selected pitch-class sets with sizes 3..7."""
    for n in range(3,8):
        for combo in combinations(range(12),n):
            notes = frozenset(combo)
            for root in combo:
                yield notes,root


def verify_census() -> dict:
    """Exhaust the 123,816 (set,root,source) triples at one context.

    Collection and modal center fields have separately verified independent
    round trips and all 84 context settings are counted combinatorially;
    10,400,544 complete records are NOT individually parsed here.
    """
    runs = 0
    totals = Counter()
    wins = Counter()
    alterations = Counter()
    example = {}
    for notes,root in rooted_sets():
        for source in range(1,8):
            m = canonical_from_notes(0,6,root,notes,source)
            assert set_sound(m) == notes
            wire = {k:encode(m,k) for k in ('coordinate','star_annotated','relative_annotated')}
            for kind,value in wire.items():
                assert decode(value,kind) == m
                totals[kind] += len(value)
            assert len(wire['coordinate']) == len(wire['relative_annotated'])
            rc,ra = len(wire['coordinate']),len(wire['star_annotated'])
            wins['coordinate_shorter' if rc<ra else 'star_shorter' if rc>ra else 'tie'] += 1
            for _step,delta in source_relative_instructions(m):
                alterations[delta] += 1
            if notes == frozenset((9,1,4)) and root == 9 and source in (1,4):
                example[str(source)] = wire
            runs+=1
    assert runs == sum(n*comb(12,n) for n in range(3,8))*7 == 123816
    # Check the independent count of ALL collection/modal configurations.
    contextual = runs*12*7
    assert contextual == 10400544
    # In this source grammar, authors can also assign any other signed
    # diatonic steps; this family count deliberately fixes the +2 skeleton.
    for source in range(1,8):
        m = canonical_from_notes(0,6,9,(9,1,4),source)
        for transposition in range(12):
            shifted = transpose(m,transposition)
            assert source_relative_instructions(shifted)==source_relative_instructions(m)
            assert (shifted.root-shifted.collection)%12 == (m.root-m.collection)%12
    return {
      'version':'v0.11 candidate',
      'domain':'unique 3..7 pitch-class sets, sounding root, 7 construction sources',
      'rooted_pitch_class_sets':sum(n*comb(12,n) for n in range(3,8)),
      'source_selected_cases_exhaustively_parsed_at_one_context':runs,
      'contextual_cases_from_count_only':contextual,
      'contextual_count_factors':'17688 rooted sets * 7 sources * 12 collections * 7 modal centers',
      'information_preserved':[
          'collection','independent modal center','sounding root','source perspective',
          'ordered authored diatonic steps','sounding pitches','onset tick','duration ticks'],
      'source_relative_signed_alterations':{'minimum':-6,'maximum':5,
                                            'observed_counts':dict(sorted(alterations.items()))},
      'character_count_one_C_collection_fixed_mode_tick_duration':{
          'events':runs,'total_unicode_codepoints':dict(totals),'head_to_head':dict(wins)},
      'A_major_from_two_source_perspectives':example,
      'limitations':[
          'general per-tone chromatic alterations are a fallback, not all conceivable compositional algorithms',
          'every source-selected perspective here means one of the seven declared diatonic template origins',
          'pitch classes exclude octave/register, duplicate notes, MIDI note-offs and voices',
          'fixed context census is not representative of music and does not establish optimal code length',
          'full Lean module needs GitHub Actions kernel verification'],
    }


if __name__ == '__main__':
    print(json.dumps(verify_census(),indent=2))
