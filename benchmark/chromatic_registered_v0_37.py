"""Research v0.37: typed registered construction, experimental surface profile.

A distance is an UNWRAPPED number of continental steps in the chosen direction.
No change to v0.34/v0.36 cyclic-pitch-class grammar. Compact normal-form search
preserves a unique-address typed voice set, not arbitrary edit provenance or
ordered voice lists. All lengths count ASCII characters, including delimiters.
"""
from __future__ import annotations
from dataclasses import dataclass, replace
from itertools import product
from pathlib import Path
from collections import Counter
import re, csv, json

LETTERS = 'idpyxan'
LAND = (0,2,4,5,7,9,11)
OCEAN = (1,3,6,8,10)
MAX_DISTANCE = 12


def lift(n: int) -> int:
    q,r = divmod(n,7)
    return 12*q+LAND[r]


def lift_walk(n: int) -> int:
    """Independent reference using the repeating whole/half-step sequence."""
    steps=(2,2,1,2,2,2,1)
    return (sum(steps[k%7] for k in range(n)) if n>=0
            else -sum(steps[k%7] for k in range(n,0)))


@dataclass(frozen=True)
class Frame:
    clock: int = 4
    home: int = 1
    do_midi: int = 48
    def __post_init__(self):
        if not (1<=self.clock<=12 and 1<=self.home<=7):
            raise ValueError('invalid collection/home')
        if self.do_midi%12 != (self.clock-4)%12:
            raise ValueError('Do anchor inconsistent with collection')
    def transpose(self, semitones: int) -> Frame:
        return Frame((self.clock-1+semitones)%12+1,self.home,self.do_midi+semitones)


@dataclass(frozen=True,order=True)
class Voice:
    distance: int
    chromatic: int = 0
    octave: int = 0
    def __post_init__(self):
        if not 0<=self.distance<=MAX_DISTANCE:
            raise ValueError('distance outside registered research profile 0..12')
    def shift(self,c: int=0,q: int=0) -> Voice:
        return replace(self,chromatic=self.chromatic+c,octave=self.octave+q)
    def pitch(self, frame: Frame, root: int, direction: int) -> int:
        return frame.do_midi+lift(root+direction*self.distance)+self.chromatic+12*self.octave
    def is_ocean(self, frame: Frame, root: int, direction: int) -> bool:
        return (self.pitch(frame,root,direction)-frame.do_midi)%12 in OCEAN


@dataclass(frozen=True)
class Edit:
    operator: str  # ordinary, remove or duplicate
    distance: int
    occurrence: int|None = None # 1-based among current voices at this exact address
    chromatic: int = 0
    octave: int = 0


@dataclass(frozen=True)
class Construction:
    root: int
    direction: int
    jumps: int
    base_form: str
    changes: tuple[Edit,...] = ()
    def voices(self) -> tuple[Voice,...]:
        voices=[Voice(2*k) for k in range(self.jumps+1)]
        for edit in self.changes:
            matches=[i for i,v in enumerate(voices) if v.distance==edit.distance]
            if not matches:
                if edit.operator!='ordinary' or edit.occurrence is not None:
                    raise ValueError('cannot select missing address')
                voices.append(Voice(edit.distance,edit.chromatic,edit.octave))
                continue
            if edit.occurrence is None:
                if len(matches)!=1: raise ValueError('ambiguous voice; specify #occurrence')
                i=matches[0]
            else:
                if not 1<=edit.occurrence<=len(matches): raise ValueError('occurrence outside current list')
                i=matches[edit.occurrence-1]
            if edit.operator=='remove': del voices[i]
            elif edit.operator=='duplicate': voices.append(voices[i].shift(edit.chromatic,edit.octave))
            elif edit.chromatic or edit.octave: voices[i]=voices[i].shift(edit.chromatic,edit.octave)
            else: raise ValueError('redundant addition; + is explicit duplication')
        if not voices: raise ValueError('empty final construction')
        return tuple(voices)
    def pitches(self, frame: Frame, *, midi: bool=False) -> tuple[int,...]:
        values=tuple(v.pitch(frame,self.root,self.direction) for v in self.voices())
        if midi and any(not 0<=p<=127 for p in values): raise ValueError('outside MIDI range')
        return values

PREFIX=re.compile(r'(-?)([idpyxan])(?:([0-6])|>([idpyxan]))?')
TOKEN=re.compile(r'([+-]?)([0-9]|\[[1-9][0-9]+\])(?:#([1-9]|\[[1-9][0-9]+\]))?(?:~([+-][12]))?(?:\^([+-]?[1-4]))?')


def parse(code: str) -> Construction:
    m=PREFIX.match(code)
    if not m: raise ValueError('invalid base')
    root=LETTERS.index(m[2]); direction=-1 if m[1] else 1
    if m[3] is not None: jumps=int(m[3]); form='stack'
    elif m[4] is not None:
        jumps=next(j for j in range(7) if (root+direction*2*j)%7==LETTERS.index(m[4]));form='range'
    else: jumps=2;form='default'
    pos=m.end(); edits=[]
    # Explicit prefix required for modification: avoid inventing an implicit parse.
    if form=='default' and pos!=len(code): raise ValueError('use explicit stack before modifications')
    while pos<len(code):
        t=TOKEN.match(code,pos)
        if not t: raise ValueError(f'invalid modifier at {pos}')
        op={'':'ordinary','-':'remove','+':'duplicate'}[t[1]]
        d=int(t[2].strip('[]')); c=int(t[4] or 0); q=int(t[5] or 0)
        if d>MAX_DISTANCE or (op=='remove' and (c or q)):
            raise ValueError('invalid modifier')
        edits.append(Edit(op,d,int(t[3].strip('[]')) if t[3] else None,c,q));pos=t.end()
    result=Construction(root,direction,jumps,form,tuple(edits))
    result.voices() # validate sequential meaning
    return result


def addr(d:int) -> str:
    if not 0<=d<=MAX_DISTANCE: raise ValueError('distance')
    return str(d) if d<10 else f'[{d}]'


def shifts(c:int,q:int) -> str:
    if not -2<=c<=2 or not -4<=q<=4: raise ValueError('one-token shift outside bounds')
    return (f'~{c:+d}' if c else '')+(f'^{q}' if q else '')


def format_source(s:Construction) -> str:
    p=('-' if s.direction==-1 else '')+LETTERS[s.root]
    if s.base_form=='stack': p+=str(s.jumps)
    elif s.base_form=='range': p+='>'+LETTERS[(s.root+s.direction*2*s.jumps)%7]
    elif s.base_form!='default': raise ValueError('unknown base')
    for e in s.changes:
        p+={'ordinary':'','remove':'-','duplicate':'+'}[e.operator]+addr(e.distance)
        if e.occurrence is not None: p+='#'+(str(e.occurrence) if e.occurrence<10 else f'[{e.occurrence}]')
        p+=shifts(e.chromatic,e.octave)
    return p


def target_map(voices):
    t={v.distance:v for v in voices}
    if len(t)!=len(voices) or not t: raise ValueError('optimizer requires unique addresses and nonempty target')
    for v in t.values(): shifts(v.chromatic,v.octave)
    return t


def alternatives(base:set[int], target:dict[int,Voice], d:int) -> tuple[str,...]:
    """Local normal form: keep/delete/add, or replace vs remove and add."""
    a=addr(d)
    if d not in target: return ('-'+a,) if d in base else ('',)
    v=target[d]; suffix=shifts(v.chromatic,v.octave)
    if d not in base: return (a+suffix,)
    if not suffix: return ('',)
    return (a+suffix,'-'+a+a+suffix)


def optimize(voices:tuple[Voice,...], root:int,direction:int, fixed_jumps:int|None=None) -> str:
    """Exact within independent per-address, at-most-one final voice normal form.
    All explicit stack prefixes compete, with a terminal default triad. Range
    prefixes cost one more than same stack and cannot improve this objective.
    Neither authored history nor output order is preserved by this optimizer.
    """
    t=target_map(voices)
    prefix=('-' if direction==-1 else '')+LETTERS[root]
    candidates=[]
    for j in (range(7) if fixed_jumps is None else (fixed_jumps,)):
        base=set(range(0,2*j+1,2))
        code=prefix+str(j)+''.join(min(alternatives(base,t,d),key=lambda v:(len(v),v)) for d in sorted(base|t.keys()))
        candidates.append((len(code),-j,code))
        if j==2 and set(voices)=={Voice(0),Voice(2),Voice(4)}:
            candidates.append((len(prefix),-j,prefix))
    return min(candidates)[2]


def exhaustive_cost(voices:tuple[Voice,...],root:int,direction:int) -> int:
    """Enumerate the Cartesian product of every normal-form choice without
    using the minimization formula. Independent parser validates winning codes.
    """
    t=target_map(voices); prefix=('-' if direction==-1 else '')+LETTERS[root]
    costs=[]
    for j in range(7):
        base=set(range(0,2*j+1,2))
        choices=[]
        for d in sorted(base|t.keys()):
            a=addr(d)
            if d in t:
                v=t[d];s=shifts(v.chromatic,v.octave)
                if d in base:
                    choices.append(['', '-'+a+a] if not s else [a+s,'-'+a+a+s])
                else: choices.append([a+s])
            else: choices.append(['-'+a])
        costs.extend(len(prefix)+1+sum(map(len,edits)) for edits in product(*choices))
    if set(voices)=={Voice(0),Voice(2),Voice(4)}: costs.append(len(prefix))
    return min(costs)


def scenarios():
    """All 127 nonempty subsets of seven lifted stack addresses in four
    controlled profiles, plus 13 single-address targets (odd distances included).
    These are synthetic typed targets, not a sample of music or notation systems.
    """
    for mask in range(1,128):
        addresses=[2*k for k in range(7) if mask&(1<<k)]
        for profile in ('plain','chromatic','octave','combined'):
            out=[]
            for i,d in enumerate(addresses):
                c=(1 if i%3==0 else -1) if profile in ('chromatic','combined') and i%3!=2 else 0
                q=(1 if i%3==0 else -1) if profile in ('octave','combined') and i%3!=2 else 0
                out.append(Voice(d,c,q))
            yield f'{mask}:{profile}',tuple(out)
    for d in range(13): yield f'single:{d}',(Voice(d),)


def run_report(directory:Path):
    directory.mkdir(exist_ok=True,parents=True)
    rows=[]; summary=Counter(); totals=Counter()
    for label,voices in scenarios():
        for root,direction in product(range(7),(1,-1)):
            code=optimize(voices,root,direction); baseline=optimize(voices,root,direction,0)
            decoded=parse(code); base_decoded=parse(baseline)
            assert sorted(decoded.voices())==sorted(voices)==sorted(base_decoded.voices())
            assert decoded.root==root and decoded.direction==direction
            assert len(code)==exhaustive_cost(voices,root,direction)
            assert len(code)<=len(baseline)
            rows.append(dict(target=label,root=LETTERS[root],direction=direction,
                voices=';'.join(f'{v.distance}:{v.chromatic}:{v.octave}' for v in voices),
                baseline=baseline,baseline_chars=len(baseline),optimized=code,optimized_chars=len(code)))
            summary['cases']+=1;summary['shorter' if len(code)<len(baseline) else 'equal']+=1
            totals['baseline']+=len(baseline);totals['optimized']+=len(code)
    with (directory/'registered_encoding_v0_37.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    report=dict(**summary,**totals,profiles=4,target_profiles=sum(1 for _ in scenarios()),
        reduction_percent=100*(1-totals['optimized']/totals['baseline']),
        scope='unique-address typed voice sets; fixed root/direction; order and provenance not required; exhaustive separable normal form; same grammar on both sides')
    (directory/'registered_encoding_v0_37.json').write_text(json.dumps(report,indent=2)+'\n')
    return report

if __name__=='__main__':
    print(json.dumps(run_report(Path(__file__).resolve().parents[1]/'results'),indent=2))
