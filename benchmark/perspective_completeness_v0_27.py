"""Research v0.27: perspective-complete, typed point/distance mechanics.

This module does not purport to decode the historical suffix '034', slash,
sharp conventions, or the likely transcription artifact 'v034'. The prefix
letters (i,d,p,y,x,a,n) are author-confirmed MODE IDENTIFIERS only; no
extra semantics for combined historical labels are inferred.

The seven-continent system is primary; optional five-ocean counting is a
separate explicitly named operation. Python is separately tested executable
code, not an extraction of Lean proof terms.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product
import json

VERSION = "0.27"
S7 = (0, 2, 4, 5, 7, 9, 11)
O5 = (1, 3, 6, 8, 10)
NAMES = ('Do','De','Re','Ri','Mi','Fa','Fo','Sol','Sa','La','Li','Ti')
MODE_NAMES = ('Ionian','Dorian','Phrygian','Lydian','Mixolydian','Aeolian','Locrian')
MODE_LETTERS = ('i','d','p','y','x','a','n')
LETTER_TO_POINT = dict(zip(MODE_LETTERS, range(1, 8)))
POINT_TO_LETTER = dict(zip(range(1, 8), MODE_LETTERS))
NEXT_FROM_OCEAN = (2, 3, 5, 6, 7)  # next encountered continent, 1-based
PREV_FROM_OCEAN = (1, 2, 4, 5, 6)
CLOCK_NAMES = ('A','A#','B','C','C#','D','D#','E','F','F#','G','G#')
LO_SHO = {1:(1,2), 2:(3,4), 3:(5,6), 4:(6,7), 5:(8,9), 6:(10,11)}


def check_int(x: int, lo: int, hi: int, label: str) -> None:
    if type(x) is not int or not lo <= x <= hi:
        raise ValueError(f'{label}: require integer in {lo}..{hi}')


def origin(clock:int)->int:
    """Star pitch class where the collection's permanent Do is located."""
    check_int(clock,1,12,'collection')
    return (9 + clock - 1) % 12


def address(clock:int, absolute_pitch:int)->int:
    """A chromatic collection-relative address, continent OR ocean (0..11)."""
    check_int(absolute_pitch,0,11,'absolute pitch class')
    return (absolute_pitch-origin(clock))%12


def sound(clock:int, relative_address:int)->int:
    check_int(relative_address,0,11,'relative address')
    return (origin(clock)+relative_address)%12


def reframe(absolute_pitches:tuple[int,...], clock:int)->tuple[int,...]:
    return tuple(address(clock,p) for p in absolute_pitches)


def unreframe(relative_addresses:tuple[int,...], clock:int)->tuple[int,...]:
    return tuple(sound(clock,p) for p in relative_addresses)


def transposed_collection(clock:int, semitones:int)->int:
    check_int(semitones,-10**6,10**6,'transposition')
    return ((origin(clock)+semitones-9)%12)+1


def signed_absolute_distance(start_midi:int,end_midi:int)->int:
    """Exact signed semitones; unlike pitch class, register is retained."""
    if type(start_midi) is not int or type(end_midi) is not int:
        raise ValueError('registered pitches are integers')
    return end_midi-start_midi


def named_address(clock:int, absolute_pitch:int)->str:
    return NAMES[address(clock,absolute_pitch)]


def classify_address(relative_address:int)->str:
    check_int(relative_address,0,11,'relative address')
    return 'continent' if relative_address in S7 else 'ocean'


def mode_letter(point:int)->str:
    check_int(point,1,7,'mode point')
    return POINT_TO_LETTER[point]


def mode_point(letter:str)->int|None:
    if type(letter) is not str:
        raise ValueError('mode letter must be text')
    return LETTER_TO_POINT.get(letter)


@dataclass(frozen=True)
class Step:
    origin_address: int
    destination_address: int
    steps: int
    semitones: int
    origin_kind: str
    scheme: str
    def __post_init__(self):
        check_int(self.origin_address,0,11,'origin address')
        check_int(self.destination_address,0,11,'destination address')
        if type(self.steps) is not int or type(self.semitones) is not int:
            raise ValueError('relative step and semitones must be integers')
        if self.origin_kind not in ('continent','ocean'):
            raise ValueError('unsupported origin kind')
        if self.scheme not in ('seven-continent','five-ocean'):
            raise ValueError('unsupported measurement scheme')


def _extended(continent_index:int)->int:
    """Zero-based unbounded index with floor division, including negatives."""
    return 12*(continent_index//7)+S7[continent_index%7]


def continent_step(start_point:int, steps:int)->Step:
    check_int(start_point,1,7,'starting continent')
    if type(steps) is not int or not -10000 <= steps <= 10000:
        raise ValueError('steps must be signed integer of bounded magnitude')
    start = start_point-1
    interval = _extended(start+steps)-_extended(start)
    destination = S7[(start+steps)%7]
    return Step(S7[start],destination,steps,interval,'continent','seven-continent')


def ocean_step(start_ocean:int, steps:int)->Step:
    """Convention: first +/- continental step is next/previous continent.

    Zero stays on the ocean. The ocean point itself is not treated as
    an eighth continent, and 7 steps does not return to the ocean.
    """
    check_int(start_ocean,1,5,'starting ocean')
    if type(steps) is not int or not -10000 <= steps <= 10000:
        raise ValueError('steps must be signed integer of bounded magnitude')
    ocean_pc=O5[start_ocean-1]
    if steps == 0:
        return Step(ocean_pc,ocean_pc,0,0,'ocean','seven-continent')
    if steps > 0:
        first = NEXT_FROM_OCEAN[start_ocean-1]
        land = continent_step(first,steps-1)
        delta=(S7[first-1]-ocean_pc)+land.semitones
    else:
        first=PREV_FROM_OCEAN[start_ocean-1]
        land=continent_step(first,steps+1)
        delta=(S7[first-1]-ocean_pc)+land.semitones
    return Step(ocean_pc,(ocean_pc+delta)%12,steps,delta,'ocean','seven-continent')


def ocean_to_ocean_step(start_ocean:int, steps:int)->Step:
    """ALTERNATIVE five-ocean system, not the main seven-continent measure."""
    check_int(start_ocean,1,5,'starting ocean')
    if type(steps) is not int or not -10000 <= steps <= 10000:
        raise ValueError('steps must be signed integer of bounded magnitude')
    pos=start_ocean-1
    new=pos+steps
    absolute=12*(new//5)+O5[new%5]
    delta=absolute-O5[pos]
    return Step(O5[pos],O5[new%5],steps,delta,'ocean','five-ocean')


def distance_quality(continental_steps:int, semitones:int)->str|None:
    """Lo/Sho is a descriptor of pitch distance, not proof of a home."""
    if type(continental_steps) is not int or type(semitones) is not int:
        raise ValueError('step count and semitone distance must be integers')
    lengths=LO_SHO.get(continental_steps)
    if not lengths: return None
    if semitones==lengths[0]:return f'Sho{continental_steps}'
    if semitones==lengths[1]:return f'Lo{continental_steps}'
    return None


@dataclass(frozen=True)
class PerspectiveConstruction:
    """Declares an analytic origin. It need NOT be a perceived musical tonic."""
    clock: int
    modal_home: int
    start_continent: int
    step_offsets: tuple[int,...]
    author_tag: str = ''
    def __post_init__(self):
        check_int(self.clock,1,12,'collection')
        check_int(self.modal_home,1,7,'modal home')
        check_int(self.start_continent,1,7,'starting continent')
        if type(self.step_offsets) is not tuple or len(self.step_offsets)>128:
            raise ValueError('expected bounded tuple of step offsets')
        if any(type(i) is not int or abs(i)>10000 for i in self.step_offsets):
            raise ValueError('invalid signed offset')
        if type(self.author_tag) is not str or len(self.author_tag)>100:
            raise ValueError('author tag invalid')

    def sounds(self)->tuple[int,...]:
        return tuple(sound(self.clock,continent_step(self.start_continent,k).destination_address)
                     for k in self.step_offsets)

    def as_record(self)->dict:
        return dict(collection=self.clock,modal_home=self.modal_home,
                    start_continent=self.start_continent,
                    mode_letter=mode_letter(self.start_continent),
                    step_offsets=list(self.step_offsets),author_tag=self.author_tag,
                    sounding_pcs=list(self.sounds()))


def construction_transpose(c:PerspectiveConstruction,semitones:int)->PerspectiveConstruction:
    return PerspectiveConstruction(transposed_collection(c.clock,semitones),c.modal_home,
                                   c.start_continent,c.step_offsets,c.author_tag)


def construction_rehome(c:PerspectiveConstruction,home:int)->PerspectiveConstruction:
    return PerspectiveConstruction(c.clock,home,c.start_continent,c.step_offsets,c.author_tag)


def findings()->dict:
    verification = dict(absolute_pitch_frame_checks=0, frame_pair_reframe_checks=0,
                        source_step_checks=0, ocean_step_checks=0,
                        ocean_five_system_checks=0, losho_checks=0,
                        perspective_construction_checks=0)
    for clock,pc in product(range(1,13),range(12)):
        assert sound(clock,address(clock,pc))==pc
        verification['absolute_pitch_frame_checks']+=1
    for old,new,pc in product(range(1,13),range(1,13),range(12)):
        a=address(old,pc)
        assert sound(new,address(new,sound(old,a)))==pc
        verification['frame_pair_reframe_checks']+=1
    for start,k in product(range(1,8),range(-14,15)):
        v=continent_step(start,k)
        assert v.destination_address==(v.origin_address+v.semitones)%12
        assert continent_step(start,k+7).semitones==v.semitones+12
        verification['source_step_checks']+=1
    for start,k in product(range(1,6),range(-14,15)):
        v=ocean_step(start,k)
        assert v.destination_address==(v.origin_address+v.semitones)%12
        verification['ocean_step_checks']+=1
        w=ocean_to_ocean_step(start,k)
        assert w.destination_address==(w.origin_address+w.semitones)%12
        assert ocean_to_ocean_step(start,k+5).semitones==w.semitones+12
        verification['ocean_five_system_checks']+=1
    for i,k in product(range(1,8),range(1,7)):
        v=continent_step(i,k)
        assert distance_quality(k,v.semitones) is not None
        verification['losho_checks']+=1
    do=PerspectiveConstruction(4,1,1,(0,2,4),'analytic Do example')
    mi=PerspectiveConstruction(4,1,3,(5,0,2),'analytic Mi example')
    assert do!=mi and do.sounds()==mi.sounds()==(0,4,7)
    for clock,home,point in product(range(1,13),range(1,8),range(1,8)):
        c=PerspectiveConstruction(clock,home,point,(0,2,4))
        assert construction_rehome(c,(home%7)+1).sounds()==c.sounds()
        for transpose in (0,1,5,11):
            assert construction_transpose(c,transpose).sounds()==tuple((p+transpose)%12 for p in c.sounds())
            verification['perspective_construction_checks']+=1
    return dict(version=VERSION,
                theorem_focus=['all 12 collection frames encode all 12 pitch classes',
                               'passive reframe preserves sounding notes and chromatic differences',
                               'active transposition moves notes with an unchanged relative construction',
                               'seven-continent step lengths are determined by the map and the start',
                               'ocean-origin step counting is explicit and deterministic',
                               'two distinct continental constructions can yield the same sounding notes'],
                counts=verification,
                mode_letter_mapping=dict(zip(MODE_LETTERS,MODE_NAMES)),
                mode_letter_source='User-confirmed in conversation; v not among the seven',
                examples=dict(do_perspective=do.as_record(),mi_perspective=mi.as_record(),
                    six_semitones={'Lo3':6,'Sho4':6},
                    phrygian_to_lydian={'source':'Mi','destination':'Fa','signed_semitones':continent_step(3,1).semitones},
                    ocean_example={'source':'Li','destination_after_1':'Ti','signed_semitones':ocean_step(5,1).semitones}),
                important_limits=[
                    'A formal proof establishes the definitions of this model, not a cognitive or universal efficiency advantage.',
                    'The historical construction suffix 034 and slash/sharp roles are unresolved; letter names alone do not decode whole codes.',
                    'The v in earlier legacy examples is unsupported; those old strings remain preserved, not promoted to a mode.',
                    'Perspective is a declared measurement origin, not necessarily the perceived tonic.',
                    'Pitch-class equality alone omits register and cannot represent an exact signed interval without additional data.',
                    'Lo/Sho table covers six continental-step counts; six semitones has two labels (Lo3, Sho4).',
                    'The five-ocean step scheme is exploratory and independent of the seven-continent step scheme.',
                    'Python cross-checks are finite experiments. Lean source requires a GitHub build to confirm kernel verification.'
                ])


if __name__=='__main__':
    print(json.dumps(findings(),indent=2,ensure_ascii=False))
