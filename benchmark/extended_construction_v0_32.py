"""Research v0.32: extended point/distance chords and exact voicings.

Experimental serialization is *not* a decoding of historical 034 or slash
notations. Three independent kinds of information are kept apart:
(1) collection/home + author-declared construction,
(2) sounding pitch classes, and (3) registered, ordered MIDI voices.

No claim that a printed absolute-note-list baseline is the best possible
conventional chord symbol. The numeric control has the same defaults as the
letter-based coordinate grammar.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
from pathlib import Path
import csv
import json
import re

from benchmark.point_and_range_v0_31 import (
    LETTERS, STAR, ROOT_ID, origin, S7, ending, jumps_from_endpoints,
    stacked_points, sounding_points,
)

OCEAN_MAP = ('Do','De','Re','Ri','Mi','Fa','Fo','Sol','Sa','La','Li','Ti')
NAMES_BY_DELTA = tuple(OCEAN_MAP)
SHAPES = {2:'triad', 3:'seventh', 4:'ninth', 5:'eleventh', 6:'thirteenth'}
METH = ('default','stack','range')
SYMBOL_RE = re.compile(r'^([idpyxan1-7])(?:(?:([0-6]))|(?:>([idpyxan1-7])))?(?:\{([^{}]+)\})?$')
REGISTER_RE = re.compile(r'^(.+)@(-?\d+)([sc])(\d+)\[(-?\d+(?:,-?\d+)*)\]$')


def point_to_symbol(point: int, alphabet: str) -> str:
    if alphabet=='point': return LETTERS[point-1]
    if alphabet=='numeric': return str(point)
    raise ValueError('only point and numeric controls are defined')


def symbol_to_point(s: str, alphabet: str) -> int:
    if alphabet=='point' and len(s)==1 and s in LETTERS: return LETTERS.index(s)+1
    if alphabet=='numeric' and len(s)==1 and s in '1234567': return int(s)
    raise ValueError('unknown point for selected alphabet')


@dataclass(frozen=True)
class Chord:
    clock: int
    home: int
    root: int
    jumps: int
    method: str = 'stack'
    alterations: tuple[int,...] = ()
    register_shifts: tuple[int,...] = ()
    voicing: str = 'stack'
    bass_index: int = 0
    base_octave: int = 4

    def __post_init__(self) -> None:
        origin(self.clock)
        if type(self.home) is not int or self.home not in range(1,8):
            raise ValueError('modal home must be 1..7')
        if type(self.root) is not int or self.root not in range(1,8):
            raise ValueError('permanent root must be 1..7')
        if type(self.jumps) is not int or self.jumps not in range(7):
            raise ValueError('bounded stack requires 0..6 jumps')
        if self.method not in METH or (self.method=='default' and self.jumps!=2):
            raise ValueError('default notation is available for triads only')
        if self.voicing not in ('stack','close'):
            raise ValueError('voicing must be stack or close')
        if type(self.bass_index) is not int or self.bass_index not in range(self.jumps+1):
            raise ValueError('bass choice must select a chord tone')
        if type(self.base_octave) is not int or not -2<=self.base_octave<=9:
            raise ValueError('invalid base octave')
        if self.alterations and (len(self.alterations)!=self.jumps+1 or
                                 any(type(x) is not int or not -2<=x<=2 for x in self.alterations)):
            raise ValueError('one -2..+2 chromatic alteration per chord tone')
        if self.register_shifts and (len(self.register_shifts)!=self.jumps+1 or
                                    any(type(x) is not int or not -3<=x<=3 for x in self.register_shifts)):
            raise ValueError('one integer octave adjustment per tone')
        # Canonicalize omitted all-zero vectors, enabling exact source/registered
        # round trips without conflating omission with author-supplied data.
        if not self.alterations:
            object.__setattr__(self, 'alterations', (0,)*(self.jumps+1))
        if not self.register_shifts:
            object.__setattr__(self, 'register_shifts', (0,)*(self.jumps+1))
        if self.voicing=='close' and any(self.shifts):
            raise ValueError('close-inversion voicing and custom octave shifts are distinct operations')
        if self.voicing=='stack' and self.bass_index!=0:
            raise ValueError('stack voice order has no bass-index transformation')

    @property
    def points(self) -> tuple[int,...]:
        return stacked_points(self.root,self.jumps)

    @property
    def alts(self) -> tuple[int,...]:
        return self.alterations or (0,)*(self.jumps+1)

    @property
    def shifts(self) -> tuple[int,...]:
        return self.register_shifts or (0,)*(self.jumps+1)

    @property
    def classes(self) -> tuple[int,...]:
        return tuple((pc+d)%12 for pc,d in zip(sounding_points(self.clock,self.points),self.alts))

    @property
    def relative_names(self) -> tuple[str,...]:
        return tuple(NAMES_BY_DELTA[(pc-origin(self.clock))%12] for pc in self.classes)

    @property
    def has_ocean_tone(self) -> bool:
        return any((pc-origin(self.clock))%12 not in S7 for pc in self.classes)

    def midi(self) -> tuple[int,...]:
        if self.voicing=='stack':
            vals=tuple(12*(self.base_octave+1)+origin(self.clock)
                       +S7[(self.root-1+2*k)%7]
                       +12*((self.root-1+2*k)//7)
                       +self.alts[k]+12*self.shifts[k]
                       for k in range(self.jumps+1))
        else:
            # Close voicing: rotate chord-tone order so the declared bass
            # degree is first, then lift each subsequent tone to the next
            # strictly higher occurrence. This is *not* the original
            # compound-third register of a stacked ninth/eleventh/etc.
            classes=self.classes[self.bass_index:]+self.classes[:self.bass_index]
            vals_list=[]
            for pc in classes:
                p=12*(self.base_octave+1)+pc
                if vals_list:
                    while p<=vals_list[-1]: p+=12
                vals_list.append(p)
            vals=tuple(vals_list)
        if any(not 0<=n<=127 for n in vals):
            raise ValueError('voicing extends beyond MIDI note range 0..127')
        return vals

    @property
    def midi_classes(self) -> tuple[int,...]:
        # In a close inversion, the resulting ordered voices are rotated.
        pcs = self.classes[self.bass_index:]+self.classes[:self.bass_index] if self.voicing=='close' else self.classes
        return pcs

    def reframe(self,clock:int,home:int|None=None) -> dict:
        """Passive reframing: star pitches stay fixed; the original source
        instruction remains provenance and is NOT reinterpreted as a regular
        chord in the new collection."""
        k=origin(clock)
        h=self.home if home is None else home
        if h not in range(1,8):raise ValueError('modal home must be 1..7')
        return {'clock':clock,'home':h,'addresses':tuple((p-k)%12 for p in self.classes),
                'names':tuple(NAMES_BY_DELTA[(p-k)%12] for p in self.classes),
                'star_classes':self.classes,'provenance':self.method}

    def transpose(self,t:int) -> 'Chord':
        """Active semitone motion, including the necessary octave carry in
        the absolute MIDI origin when the clock wraps past B→C."""
        if type(t) is not int: raise ValueError('integer semitone transpose required')
        new_clock=((self.clock-1+t)%12)+1
        carry=(origin(self.clock)+t-origin(new_clock))//12
        return replace(self,clock=new_clock,base_octave=self.base_octave+carry)

    @property
    def signature(self) -> tuple:
        return (self.clock,self.home,self.root,self.jumps,self.method,self.alts)


def source_label(chord:Chord,alphabet:str='point') -> str:
    root=point_to_symbol(chord.root,alphabet)
    suffix = ('' if chord.method=='default' else
              str(chord.jumps) if chord.method=='stack' else
              '>'+point_to_symbol(ending(chord.root,chord.jumps),alphabet))
    alterations='{' + ','.join(f'{i}:{x:+d}' for i,x in enumerate(chord.alts) if x) + '}' if any(chord.alts) else ''
    return root+suffix+alterations


def parse_source(label:str,alphabet:str='point')->tuple[int,int,str,tuple[int,...]]:
    m=SYMBOL_RE.fullmatch(label)
    if m is None: raise ValueError('invalid extended construction symbol')
    root=symbol_to_point(m.group(1),alphabet)
    if m.group(2) is not None:
        method,jumps='stack',int(m.group(2))
    elif m.group(3) is not None:
        method='range';jumps=jumps_from_endpoints(root,symbol_to_point(m.group(3),alphabet))
    else:
        method,jumps='default',2
    alts=[0]*(jumps+1)
    if m.group(4) is not None:
        for entry in m.group(4).split(','):
            match=re.fullmatch(r'(0|[1-9]\d*):([+-][12])',entry)
            if match is None:raise ValueError('bad explicit chromatic alteration')
            i,delta=int(match.group(1)),int(match.group(2))
            if i>=len(alts) or alts[i]!=0 or delta==0:raise ValueError('noncanonical alteration')
            alts[i]=delta
        if not any(alts):raise ValueError('empty alteration block')
    return root,jumps,method,tuple(alts)


def encode(chord:Chord,alphabet:str='point',registered:bool=False)->str:
    s=f'{chord.clock}:{chord.home};'+source_label(chord,alphabet)
    if registered:
        s+=f'@{chord.base_octave}{"c" if chord.voicing=="close" else "s"}{chord.bass_index}[{",".join(map(str,chord.shifts))}]'
    return s


def decode(code:str,alphabet:str='point',registered:bool=False)->Chord:
    if code.count(';')!=1:raise ValueError('one shared context header required')
    header,body=code.split(';',1)
    match=re.fullmatch(r'(1[0-2]|[1-9]):([1-7])',header)
    if match is None:raise ValueError('invalid clock or modal home')
    clock,home=int(match.group(1)),int(match.group(2))
    reg=None
    if registered:
        reg=REGISTER_RE.fullmatch(body)
        if reg is None:raise ValueError('registered voicing required')
        body=reg.group(1)
    root,jumps,method,alts=parse_source(body,alphabet)
    if registered:
        return Chord(clock,home,root,jumps,method,alts,
                     tuple(map(int,reg.group(5).split(','))),
                     'close' if reg.group(3)=='c' else 'stack',
                     int(reg.group(4)),int(reg.group(2)))
    return Chord(clock,home,root,jumps,method,alts)


def encode_abs_list(chord:Chord,tier:str)->str:
    """Explicit absolute NOTE LIST control, not shorthand chord symbols."""
    header=f'{chord.clock}:{chord.home};'
    pcs=','.join(STAR[x] for x in chord.classes)
    if tier=='sound':return header+pcs
    if tier=='source':return header+pcs+'~'+source_label(chord)
    if tier=='registered':return header+','.join(str(n) for n in chord.midi())+'~'+encode(chord,registered=True).split(';',1)[1]
    raise ValueError('unknown information tier')


def verify_abs_list(chord:Chord,tier:str)->str:
    s=encode_abs_list(chord,tier)
    header,body=s.split(';',1)
    if header != f'{chord.clock}:{chord.home}':raise AssertionError('header mismatch')
    if tier=='sound':
        pitches=tuple(ROOT_ID[x] for x in body.split(','))
        if pitches!=chord.classes:raise AssertionError('pitch mismatch')
    elif tier=='source':
        pitches,source=body.split('~',1)
        if tuple(ROOT_ID[x] for x in pitches.split(','))!=chord.classes:raise AssertionError('pitch mismatch')
        if parse_source(source)!=parse_source(source_label(chord)):raise AssertionError('source mismatch')
    else:
        midi,source=body.split('~',1)
        if tuple(map(int,midi.split(',')))!=chord.midi():raise AssertionError('MIDI mismatch')
        if decode(header+';'+source,registered=True)!=chord:raise AssertionError('provenance mismatch')
    return s


def cases()->list[Chord]:
    """A balanced finite workload, not observed chord frequencies."""
    result=[]
    for clock,root,jumps in product(range(1,13),range(1,8),range(2,7)):
        result.append(Chord(clock,1,root,jumps,'stack'))
        result.append(Chord(clock,1,root,jumps,'range'))
        if jumps==2:result.append(Chord(clock,1,root,2,'default'))
        for index,alt in ((1,1),(jumps,-1)):
            a=[0]*(jumps+1);a[index]=alt
            result.append(Chord(clock,1,root,jumps,'stack',tuple(a)))
        for index in range(jumps+1):
            result.append(Chord(clock,1,root,jumps,'stack',(),(), 'close', index))
        shift=[0]*(jumps+1);shift[0]=-1
        result.append(Chord(clock,1,root,jumps,'stack',(),tuple(shift)))
    return result


def results()->tuple[dict,list[dict]]:
    rows=[]; tier_counts={t:{k:0 for k in ('point','numeric','abs_note_list')} for t in ('sound','source','registered')}
    by_shape={x:0 for x in SHAPES.values()}
    ocean=0
    all_cases=cases()
    for c in all_cases:
        c.midi()
        if c.has_ocean_tone:ocean+=1
        if c.jumps in SHAPES:by_shape[SHAPES[c.jumps]]+=1
        for tier in ('sound','source','registered'):
            ab=verify_abs_list(c,tier)
            for alphabet in ('point','numeric'):
                code=encode(c,alphabet,registered=(tier=='registered'))
                back=decode(code,alphabet,registered=(tier=='registered'))
                if tier=='registered':
                    if back!=c or back.midi()!=c.midi():raise AssertionError('exact voicing lost')
                else:
                    if back.signature!=c.signature or back.classes!=c.classes:
                        raise AssertionError('pitch or declared construction lost')
                tier_counts[tier][alphabet]+=len(code)
                rows.append(dict(clock=c.clock,home=c.home,root=c.root,jumps=c.jumps,
                                 shape=SHAPES[c.jumps],method=c.method,kind=c.voicing,
                                 alteration=','.join(map(str,c.alts)),
                                 octave_shift=','.join(map(str,c.shifts)),
                                 bass_index=c.bass_index,tier=tier,system=alphabet,
                                 char_count=len(code),sample=code,verified='true'))
            tier_counts[tier]['abs_note_list']+=len(ab)
            rows.append(dict(clock=c.clock,home=c.home,root=c.root,jumps=c.jumps,
                             shape=SHAPES[c.jumps],method=c.method,kind=c.voicing,
                             alteration=','.join(map(str,c.alts)),
                             octave_shift=','.join(map(str,c.shifts)),bass_index=c.bass_index,
                             tier=tier,system='abs_note_list',char_count=len(ab),
                             sample=ab,verified='true'))
    report={'version':'0.32','status':'Python validated; new Lean proof module awaits GitHub compilation',
            'case_count':len(all_cases),'encoding_checks':len(rows),
            'shape_cases':by_shape,'cases_with_ocean_sounding_tone':ocean,
            'character_totals':tier_counts,
            'equal_information_note':'The three columns in each tier preserve different *declared* fields: sound tier compares observed pitches; source tier adds authored point/jump/range and alteration; registered tier adds exact ordered MIDI voices. The point/numeric symbols encode construction even in sound tier and thus carry more than required.',
            'comparison_limit':'Absolute-note-list control is NOT an optimized conventional chord symbol; no universal cost superiority inferred. The single-chord cohort charges a header per isolated chord; the separate eight-chord passage cohort charges the collection/home header once per passage.',
            'known_limits':('No conventional chord-quality grammar for all altered 9th/11th/13th forms',
                            'Close voicings may not retain the compound register of the original stack',
                            'Unresolved historic 034, v, and slash semantics remain opaque',
                            'No note onset, duration, velocity, instrument or enharmonic spelling modeled')}
    return report,rows



def passage_cases(clock:int,home:int)->tuple[Chord,...]:
    """An intentionally heterogeneous eight-chord passage with ONE header."""
    return (Chord(clock,home,1,2,'default'),
            Chord(clock,home,6,3,'range'),
            Chord(clock,home,5,4,'stack'),
            Chord(clock,home,2,5,'stack'),
            Chord(clock,home,7,6,'range'),
            Chord(clock,home,6,2,'stack',(0,1,0)),
            Chord(clock,home,3,3,'stack',voicing='close',bass_index=1),
            Chord(clock,home,4,4,'stack',register_shifts=(0,0,0,0,1)))


def encode_passage(chords:tuple[Chord,...], system:str='point',tier:str='source')->str:
    if not chords:raise ValueError('nonempty passage required')
    c,h=chords[0].clock,chords[0].home
    if any((x.clock,x.home)!=(c,h) for x in chords):
        raise ValueError('mixed context needs explicit section boundaries')
    if system=='abs_note_list':
        bodies=[encode_abs_list(x,tier).split(';',1)[1] for x in chords]
    else:
        if system not in ('point','numeric'):raise ValueError('unknown notation')
        bodies=[encode(x,system,registered=(tier=='registered')).split(';',1)[1] for x in chords]
    return f'{c}:{h};'+' '.join(bodies)


def verify_passage(chords:tuple[Chord,...],system:str,tier:str)->str:
    code=encode_passage(chords,system,tier)
    header,body=code.split(';',1)
    assert code.count(';')==1  # the collection appears once for ALL eight chords
    tokens=body.split(' ')
    if len(tokens)!=len(chords):raise AssertionError('missing chord event')
    for expected,token in zip(chords,tokens):
        if system=='abs_note_list':
            independent=verify_abs_list(expected,tier).split(';',1)[1]
            if token!=independent:raise AssertionError('absolute passage token mismatch')
        else:
            decoded=decode(header+';'+token,system,registered=(tier=='registered'))
            if tier=='registered':
                if decoded!=expected or decoded.midi()!=expected.midi():
                    raise AssertionError('registered chord lost in passage')
            elif decoded.signature!=expected.signature or decoded.classes!=expected.classes:
                raise AssertionError('construction lost in passage')
    return code


def passage_results()->dict:
    totals={t:{s:0 for s in ('point','numeric','abs_note_list')}
            for t in ('sound','source','registered')}
    verifications=0
    for clock,home,tier,system in product(range(1,13),range(1,8),
                            ('sound','source','registered'),
                            ('point','numeric','abs_note_list')):
        cs=passage_cases(clock,home)
        code=verify_passage(cs,system,tier)
        totals[tier][system]+=len(code)
        verifications+=1
    return {'passages':12*7,'events_per_passage':8,
            'verified_passage_encodings':verifications,
            'headers_per_encoding':1,'character_totals':totals}


def write_results(folder:Path)->dict:
    rep,rows=results()
    rep['shared_context_passages']=passage_results()
    dest=folder/'results';dest.mkdir(parents=True,exist_ok=True)
    (dest/'extended_construction_v0_32.json').write_text(json.dumps(rep,indent=2)+'\n',encoding='utf-8')
    with (dest/'extended_construction_v0_32.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys());writer.writeheader();writer.writerows(rows)
    return rep

if __name__=='__main__':
    print(json.dumps(write_results(Path(__file__).resolve().parents[1]),indent=2))
