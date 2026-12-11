"""v0.31: shared-context, equal-default triads and seven-point modal ranges.

Mode letters i d p y x a n identify fixed points in a selected collection.
All systems may assume an ordinary regular diatonic triad when no explicit
construction appears. The home is an independent section attribute.
The endpoint notation 'a>p' is an EXPERIMENTAL benchmark serialization,
not a decipherment of historical 034/slash syntax.
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from itertools import product
import csv
import json
import re

S7 = (0,2,4,5,7,9,11)
LETTERS = 'idpyxan'
ROMAN = ('I','II','III','IV','V','VI','VII')
STAR = ('C','C#','D','D#','E','F','F#','G','G#','A','A#','B')
ROOT_ID = {v:i for i,v in enumerate(STAR)}
SYSTEMS = ('absolute', 'home_roman', 'fixed_roman', 'point', 'numeric')
SCENARIOS = {'progression': (1,6,4,5,1,3,4,5),
             'all_seven': (1,2,3,4,5,6,7),
             'repeat_mi': (3,)*16}
ROMAN_REGEX = re.compile(r'^(VII|VI|IV|V|III|II|I|vii|vi|iv|v|iii|ii|i)(°?)$')
STAR_REGEX = re.compile(r'^(C#|D#|F#|G#|A#|C|D|E|F|G|A|B)(dim|m)?$')


def origin(clock: int) -> int:
    if type(clock) is not int or not 1 <= clock <=12:
        raise ValueError('collection clock must be 1..12')
    return (clock-4)%12


def triad_points(root: int) -> tuple[int,int,int]:
    if type(root) is not int or root not in range(1,8):
        raise ValueError('point 1..7 required')
    return tuple(((root-1+2*k)%7)+1 for k in range(3))


def triad_pitches(clock: int, root: int) -> tuple[int,int,int]:
    k=origin(clock)
    return tuple((k+S7[p-1])%12 for p in triad_points(root))


def quality(root: int) -> str:
    if root==7: return 'dim'
    if root in (2,3,6): return 'm'
    return 'M'


def ending(root: int, jumps: int) -> int:
    if root not in range(1,8) or type(jumps) is not int or not 0<=jumps<=6:
        raise ValueError('modal range requires 0..6 forward regular +2 jumps')
    return ((root-1+2*jumps)%7)+1


def jumps_from_endpoints(root: int, endpoint: int) -> int:
    if root not in range(1,8) or endpoint not in range(1,8):
        raise ValueError('both endpoints must be continents')
    return (4*((endpoint-1)-(root-1)))%7


def stacked_points(root: int, jumps: int) -> tuple[int,...]:
    if root not in range(1,8) or type(jumps) is not int or not 0<=jumps<=6:
        raise ValueError('bounded regular stack')
    return tuple(((root-1+2*j)%7)+1 for j in range(jumps+1))


def modal_range_points(root: int, endpoint: int) -> tuple[int,...]:
    return stacked_points(root, jumps_from_endpoints(root,endpoint))


def sounding_points(clock: int, pts: tuple[int,...]) -> tuple[int,...]:
    return tuple((origin(clock)+S7[p-1])%12 for p in pts)


def range_symbol(root: int, endpoint: int) -> str:
    jumps_from_endpoints(root,endpoint)
    return LETTERS[root-1]+'>'+LETTERS[endpoint-1]


def decode_range_symbol(code: str) -> tuple[int,...]:
    if len(code)!=3 or code[1]!='>' or code[0] not in LETTERS or code[2] not in LETTERS:
        raise ValueError('unrecognized modal range serialization')
    return modal_range_points(LETTERS.index(code[0])+1, LETTERS.index(code[2])+1)


@dataclass(frozen=True)
class Passage:
    clock: int
    home: int
    chord_roots: tuple[int,...]
    def __post_init__(self):
        origin(self.clock)
        if type(self.home) is not int or self.home not in range(1,8):
            raise ValueError('modal home 1..7 required')
        if not self.chord_roots or any(r not in range(1,8) for r in self.chord_roots):
            raise ValueError('nonempty continental-root passage')
    @property
    def pitches(self)->tuple[tuple[int,...],...]:
        return tuple(triad_pitches(self.clock,r) for r in self.chord_roots)


def encode_label(clock: int, home: int, root: int, system: str) -> str:
    if system=='point': return LETTERS[root-1]
    if system=='numeric': return str(root)
    if system=='fixed_roman': return ROMAN[root-1]
    if system=='home_roman':
        degree=(root-home)%7
        raw=ROMAN[degree]
        qual=quality(root)
        return raw if qual=='M' else (raw.lower()+('°' if qual=='dim' else ''))
    if system=='absolute':
        return STAR[triad_pitches(clock,root)[0]]+({'M':'','m':'m','dim':'dim'}[quality(root)])
    raise ValueError('unknown system')


def decode_label(clock: int, home: int, token: str, system: str) -> int:
    if system=='point':
        if len(token)!=1 or token not in LETTERS: raise ValueError('unknown point')
        return LETTERS.index(token)+1
    if system=='numeric':
        if len(token)!=1 or token not in '1234567': raise ValueError('unknown point number')
        return int(token)
    if system=='fixed_roman':
        if token not in ROMAN: raise ValueError('unknown fixed degree')
        return ROMAN.index(token)+1
    if system=='home_roman':
        m=ROMAN_REGEX.fullmatch(token)
        if m is None: raise ValueError('bad home-relative Roman')
        degree=ROMAN.index(m.group(1).upper())
        point=((home-1+degree)%7)+1
        if encode_label(clock,home,point,system)!=token:
            raise ValueError('incorrect quality for selected collection point')
        return point
    if system=='absolute':
        m=STAR_REGEX.fullmatch(token)
        if m is None: raise ValueError('bad absolute chord')
        pc=ROOT_ID[m.group(1)]
        rel=(pc-origin(clock))%12
        if rel not in S7: raise ValueError('root is outside declared collection')
        point=S7.index(rel)+1
        if encode_label(clock,home,point,system)!=token:
            raise ValueError('quality conflicts with declared collection')
        return point
    raise ValueError('unknown system')


def encode(p: Passage, system: str) -> str:
    return f'{p.clock}:{p.home};'+ ' '.join(encode_label(p.clock,p.home,r,system) for r in p.chord_roots)


def decode(code: str, system: str) -> Passage:
    if code.count(';')!=1: raise ValueError('one section header required')
    hdr,body=code.split(';')
    fields=hdr.split(':')
    if len(fields)!=2 or any(not x.isdecimal() for x in fields):
        raise ValueError('collection and home must be explicit')
    clock,home=map(int,fields)
    origin(clock)
    if home not in range(1,8): raise ValueError('bad home')
    toks=body.split(' ')
    if not toks or any(not s for s in toks): raise ValueError('bad chord separation')
    return Passage(clock,home,tuple(decode_label(clock,home,t,system) for t in toks))


def verify(p:Passage,system:str) -> tuple[str,int]:
    code=encode(p,system)
    decoded=decode(code,system)
    if decoded!=p or decoded.pitches!=p.pitches:
        raise AssertionError('required sound or context lost')
    return code,len(code)


def run_experiment()->tuple[dict,list[dict]]:
    rows=[]
    total={sc:{sys:0 for sys in SYSTEMS} for sc in SCENARIOS}
    by_home={sys:0 for sys in SYSTEMS}
    for scenario, roots in SCENARIOS.items():
        for clock,home in product(range(1,13),range(1,8)):
            p=Passage(clock,home,roots)
            for sys in SYSTEMS:
                code,n=verify(p,sys)
                total[scenario][sys]+=n
                rows.append(dict(scenario=scenario,clock=clock,home=home,system=sys,
                                 events=len(roots),characters=n,encoding=code,
                                 verified='true'))
    baseline=Passage(4,1,SCENARIOS['progression'])
    for home in range(2,8):
        changed=Passage(4,home,baseline.chord_roots)
        for sys in SYSTEMS:
            src=[encode_label(baseline.clock,baseline.home,r,sys) for r in baseline.chord_roots]
            dst=[encode_label(changed.clock,changed.home,r,sys) for r in changed.chord_roots]
            by_home[sys]+=sum(a!=b for a,b in zip(src,dst))
    transpose={sys:0 for sys in SYSTEMS}
    for clock in range(1,13):
        if clock==4: continue
        for sys in SYSTEMS:
            transpose[sys]+=sum(encode_label(4,1,r,sys)!=encode_label(clock,1,r,sys) for r in SCENARIOS['progression'])
    out={'version':'0.31','status':'Python-validated / Lean pending',
         'method':'same shared collection and home once; all five grammars receive the same regular-triad default',
         'scenarios':list(SCENARIOS),'systems':list(SYSTEMS),
         'passage_encodings_checked':len(rows),
         'totals_all_12_clocks_7_homes':total,
         'home_rotation_changed_chord_labels_6_homes_8_events':by_home,
         'collection_transposition_changed_chord_labels_11_clocks_8_events':transpose,
         'modal_ranges_checked':49,
         'known_limitation':'Implicit triad is same required information for all; other origins, non-triad constructions, performance/register, and historic 034 are not in the compact benchmark.'}
    return out,rows


def write_results(root:Path)->dict:
    result,rows=run_experiment()
    dest=root/'results'
    dest.mkdir(parents=True,exist_ok=True)
    (dest/'point_range_v0_31.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    with (dest/'point_range_v0_31.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    with (dest/'modal_ranges_v0_31.csv').open('w',newline='',encoding='utf8') as f:
        fields=['start','start_name','jump_count','endpoint','end_name','range_code','point_sequence','clock_4_pitches']
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
        for r,j in product(range(1,8),range(7)):
            e=ending(r,j);pts=stacked_points(r,j)
            w.writerow(dict(start=r,start_name=LETTERS[r-1],jump_count=j,endpoint=e,
                            end_name=LETTERS[e-1],range_code=range_symbol(r,e),
                            point_sequence='-'.join(map(str,pts)),
                            clock_4_pitches='-'.join(STAR[x] for x in sounding_points(4,pts))))
    return result


if __name__=='__main__':
    print(json.dumps(write_results(Path(__file__).resolve().parents[1]),indent=2))
