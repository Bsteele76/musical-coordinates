"""v0.36: exact minimum length in a declared finite, pitch-class-only grammar.

Seven directed cyclic locations; root/direction fixed for the primary result.
No register, multiplicity, note order, chromatic alteration or provenance claim.
"""
from __future__ import annotations
from dataclasses import dataclass
from itertools import product
from heapq import heappush, heappop
from functools import lru_cache
import csv
import json
from pathlib import Path

LETTERS = 'idpyxan'
SEMITONES = (0,2,4,5,7,9,11)
ALL = 127
TRIAD = (1<<0)|(1<<2)|(1<<4)

def stack(j: int) -> int:
    assert 0 <= j <= 6
    return sum(1 << ((2*k)%7) for k in range(j+1))

def points(mask: int):
    return tuple(i for i in range(7) if mask & (1<<i))

def directed_mask(absolute: int, root: int, direction: int) -> int:
    return sum(1<<d for d in range(7) if absolute & (1<<((root+direction*d)%7)))

def absolute_mask(relative: int, root: int, direction: int) -> int:
    return sum(1<<((root+direction*d)%7) for d in points(relative))

def pitch_classes(relative: int, root: int, direction: int, clock: int):
    return frozenset((clock-4+SEMITONES[(root+direction*d)%7])%12 for d in points(relative))

def difference_cost(base: int, target: int) -> int:
    return 2*(base & ~target).bit_count() + (target & ~base).bit_count()

def edits(base: int, target: int) -> str:
    # Remove first; then add. Equal-length permutations have same pitch-set meaning.
    return ''.join('-'+str(d) for d in points(base & ~target))+''.join(str(d) for d in points(target & ~base))

@dataclass(frozen=True)
class Seed:
    prefix: str
    mask: int
    jumps: int
    expandable: bool
    family: str

@dataclass(frozen=True)
class Candidate:
    code: str
    jumps: int
    family: str
    root: int
    direction: int
    def key(self):
        # User's tie preference: longer initial stack. Final ordering is arbitrary but stable.
        return (len(self.code), -self.jumps, self.direction != 1, self.root, self.code)

def seeds(root: int, direction: int, implicit_omission: bool = True):
    p = ('-' if direction == -1 else '') + LETTERS[root]
    yield Seed(p, TRIAD, 2, False, 'default')
    for j in range(7):
        yield Seed(p+str(j), stack(j), j, True, 'stack')
        yield Seed(p+'>'+LETTERS[(root+direction*2*j)%7], stack(j), j, True, 'range')
    # Explicitly marked v0.36 grammar option: a leading deletion identifies implicit triad.
    if implicit_omission:
        for d in points(TRIAD):
            yield Seed(p+'-'+str(d), TRIAD ^ (1<<d), 2, True, 'default-omission')

@lru_cache(maxsize=None)
def optimize(target: int, root: int, direction: int, implicit_omission: bool = True) -> Candidate:
    if not 1 <= target <= ALL or root not in range(7) or direction not in (-1,1):
        raise ValueError('invalid target/context')
    candidates=[]
    for seed in seeds(root,direction,implicit_omission):
        if not seed.expandable and seed.mask != target:
            continue
        code=seed.prefix+edits(seed.mask,target)
        assert len(code) == len(seed.prefix)+difference_cost(seed.mask,target)
        candidates.append(Candidate(code,seed.jumps,seed.family,root,direction))
    return min(candidates,key=Candidate.key)

def decode(code: str, implicit_omission: bool = True):
    """Independent sequential decoder, rejects ambiguous and out-of-scope strings."""
    direction = -1 if code.startswith('-') else 1
    s=code[1:] if direction==-1 else code
    if not s or s[0] not in LETTERS: raise ValueError('root')
    root=LETTERS.index(s[0]); tail=s[1:]
    if not tail:
        j=2
    elif tail[0] in '0123456':
        j=int(tail[0]);tail=tail[1:]
    elif tail.startswith('>') and len(tail)>=2 and tail[1] in LETTERS:
        end=LETTERS.index(tail[1]);tail=tail[2:]
        j=next(k for k in range(7) if (root+direction*2*k)%7==end)
    elif implicit_omission and tail.startswith('-'):
        j=2
    else: raise ValueError('base')
    present={2*k%7 for k in range(j+1)}
    while tail:
        removal=tail.startswith('-')
        if removal: tail=tail[1:]
        if not tail or tail[0] not in '0123456': raise ValueError('modifier')
        d=int(tail[0]);tail=tail[1:]
        if removal:
            if d not in present: raise ValueError('absent removal')
            present.remove(d)
        else:
            if d in present: raise ValueError('redundant addition outside normal grammar')
            present.add(d)
    if not present: raise ValueError('empty final chord')
    return root,direction,sum(1<<d for d in present)

@lru_cache(maxsize=None)
def dijkstra(root: int, direction: int, implicit_omission: bool=True):
    """Independent minimum-cost graph search, includes redundant cycles and all edit orders.
    Costs are prefix lengths, then +1 addition / +2 removal, not the formula above.
    Empty intermediate masks are allowed. Default alone is a terminal-only candidate.
    """
    prefix=1+(direction==-1)
    costs=[10**9]*128; heap=[]
    def offer(mask,cost):
        if cost<costs[mask]:
            costs[mask]=cost;heappush(heap,(cost,mask))
    # Explicit stack/range seeds independently computed; range costs one more character.
    for j in range(7):
        m=0
        for k in range(j+1): m |= 1<<((k+k)%7)
        offer(m,prefix+1);offer(m,prefix+2)
    if implicit_omission:
        for d in (0,2,4):offer(TRIAD^(1<<d),prefix+2)
    while heap:
        c,m=heappop(heap)
        if c!=costs[m]:continue
        for d in range(7):
            bit=1<<d
            offer(m^bit,c+(2 if m&bit else 1))
    costs[TRIAD]=min(costs[TRIAD],prefix)
    return tuple(costs)

def best_for_absolute(mask: int, allow_absent_root: bool=False, implicit_omission: bool=True):
    return min((optimize(directed_mask(mask,r,d),r,d,implicit_omission)
                for r,d in product(range(7),(1,-1)) if allow_absent_root or mask&(1<<r)),key=Candidate.key)

def run_report(directory: Path):
    directory.mkdir(parents=True,exist_ok=True)
    rows=[]; free=[]; hist={}; fixed_total=0; retained_total=0; retained_n=0; strict_total=0
    for m in range(1,128):
        for root,direction in product(range(7),(1,-1)):
            t=directed_mask(m,root,direction)
            c=optimize(t,root,direction); strict=optimize(t,root,direction,False)
            assert len(c.code)==dijkstra(root,direction)[t]
            assert len(strict.code)==dijkstra(root,direction,False)[t]
            assert decode(c.code)==(root,direction,t)
            assert decode(strict.code,False)==(root,direction,t)
            fixed_total+=len(c.code);strict_total+=len(strict.code)
            if m&(1<<root):retained_n+=1;retained_total+=len(c.code)
            rows.append(dict(point_mask=m,points=''.join(LETTERS[p] for p in points(m)),root=LETTERS[root],root_sounds=bool(m&(1<<root)),direction=direction,relative_mask=t,code=c.code,characters=len(c.code),base_family=c.family,stack_jumps=c.jumps,strict_code=strict.code,strict_characters=len(strict.code)))
        c=best_for_absolute(m); unrestricted=best_for_absolute(m,True); strict_free=best_for_absolute(m,implicit_omission=False)
        assert absolute_mask(decode(c.code)[2],c.root,c.direction)==m
        hist[len(c.code)]=hist.get(len(c.code),0)+1
        free.append(dict(point_mask=m,points=''.join(LETTERS[p] for p in points(m)),code=c.code,characters=len(c.code),root_may_be_absent_code=unrestricted.code,root_may_be_absent_characters=len(unrestricted.code),strict_code=strict_free.code,strict_characters=len(strict_free.code),direct_point_list_characters=m.bit_count()))
    def write_csv(name,records):
        with (directory/name).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
    write_csv('minimum_chord_fixed_v0_36.csv',rows);write_csv('minimum_chord_free_v0_36.csv',free)
    report=dict(nonempty_sets=127,fixed_root_direction_cases=len(rows),root_retained_cases=retained_n,root_omitted_cases=len(rows)-retained_n,profiles=2,dijkstra_comparisons=2*len(rows),fixed_total_chars=fixed_total,strict_fixed_total_chars=strict_total,root_retained_total_chars=retained_total,strict_root_retained_total_chars=sum(r['strict_characters'] for r in rows if r['root_sounds']),root_retained_zero_stack_baseline_chars=sum(2+(r['direction']==-1)+r['point_mask'].bit_count()-1 for r in rows if r['root_sounds']),free_root_total_chars=sum(r['characters'] for r in free),free_root_histogram=hist,free_root_max_chars=max(hist),strict_free_root_total_chars=sum(r['strict_characters'] for r in free),direct_point_list_total_chars=sum(r['direct_point_list_characters'] for r in free),free_root_vs_point_list={label:sum((r['characters']<r['direct_point_list_characters'] if label=='shorter' else r['characters']==r['direct_point_list_characters'] if label=='equal' else r['characters']>r['direct_point_list_characters']) for r in free) for label in ('shorter','equal','longer')},absent_root_allowed_total_chars=sum(r['root_may_be_absent_characters'] for r in free),implicit_omission_improvements=sum(r['characters']<r['strict_characters'] for r in rows),example_x3_minus_4=optimize(1|4|64,4,1).code,scope='unordered distinct continental pitch classes; not voicing, provenance or unrestricted grammar')
    (directory/'minimum_chord_encoding_v0_36.json').write_text(json.dumps(report,indent=2)+'\n')
    return report

if __name__=='__main__':
    print(json.dumps(run_report(Path(__file__).resolve().parents[1]/'results'),indent=2))
