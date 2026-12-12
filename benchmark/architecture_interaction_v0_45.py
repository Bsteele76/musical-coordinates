"""Stage III-A. Matched, fixed-anchor groups of signed moves parameterize
local operations. A/B pin storage, C/D retain the required frame. A/C use
literal inclusive input labels; B/D use signed labels. Inputs pre-encoded;
output required in initial frame. Semantic traces are audit-only, not charged
intermediate output. Explicit logical counts, not runtime or cognitive cost.
"""
from dataclasses import dataclass, asdict
from itertools import product
from pathlib import Path
from collections import defaultdict
import csv, json
from single_plane_distance_v0_39 import encode, decode, direct_merge

LAND=(0,2,4,5,7,9,11)
PROFILES={'A':(True,True),'B':(False,True),'C':(True,False),'D':(False,False)}
FRAMES=('star','planet')

@dataclass(frozen=True)
class Group:
    frame:str
    kind:str
    moves:tuple

@dataclass
class Counts:
    additions:int=0
    corrections:int=0
    correction_tests:int=0
    ordinal_decodes:int=0
    conversions:int=0
    local_ops:int=0
    @property
    def total(self):
        # Unit weights for the five counters; separate selection tests excluded.
        return self.additions+self.corrections+self.ordinal_decodes+self.conversions+self.local_ops

def local(kind,x,d):
    if kind=='chromatic':return x+d
    if kind=='snap':return x-x%12+d%12
    if kind=='walk':
        if d==0:return x
        sign=1 if d>0 else -1
        for _ in range(abs(d)):
            x=next(x+sign*j for j in range(1,4) if (x+sign*j)%12 in LAND)
        return x
    raise ValueError(kind)

def merge(moves,ordinal,c,mode='direct'):
    if not moves:raise ValueError('nonempty group required')
    if not ordinal:
        v,*rest=moves
        for d in rest:v+=d;c.additions+=1
        return v
    labels=tuple(map(encode,moves)) # input representation supplied, not charged
    if mode=='normalize':
        vals=tuple(map(decode,labels));c.ordinal_decodes+=len(vals)
        return merge(vals,False,c)
    v,*rest=labels
    for o in rest:
        raw=v+o
        # Count evaluation of Boolean predicates as tests, incl short circuit.
        c.correction_tests+=1
        if v>0:
            c.correction_tests+=1
            both_positive=o>0
        else:both_positive=False
        if not both_positive:
            c.correction_tests+=1
            if v<0:
                c.correction_tests+=1
                both_negative=o<0
            else:both_negative=False
            if not both_negative:c.correction_tests+=1
        v,adjustment=direct_merge(v,o)
        assert adjustment in (-1,1) and v==raw+adjustment
        c.additions+=1;c.corrections+=1
    c.ordinal_decodes+=1
    return decode(v)

def run(anchor,start_star,home,groups,profile,mode='direct',fuse=False):
    ordinal,coupled=PROFILES[profile];c=Counts()
    frame=home;x=start_star if home=='star' else start_star-anchor
    trace=[]
    def visit(target):
        nonlocal x,frame
        if frame!=target:
            x=x+anchor if target=='star' else x-anchor
            frame=target;c.conversions+=1
    for g in groups:
        d=merge(g.moves,ordinal,c,mode)
        if not (fuse and g.kind=='chromatic'):visit(g.frame)
        x=local(g.kind,x,d);c.local_ops+=1
        if coupled:visit(home)
        # Free audit, NOT intermediate required output.
        s=x if frame=='star' else x+anchor
        trace.append((anchor,s,s-anchor))
    visit(home)
    return (x,tuple(trace)),c

def reference(anchor,start_star,home,groups):
    s=start_star;trace=[]
    for g in groups:
        d=sum(g.moves);x=s if g.frame=='star' else s-anchor
        if g.kind=='chromatic':y=x+d
        elif g.kind=='snap':y=12*(x//12)+d%12
        elif g.kind=='walk':
            span=abs(d)+2;q=x//12
            grid=[12*k+r for k in range(q-span,q+span+1) for r in LAND]
            y=x if d==0 else ([v for v in grid if v>x] if d>0 else [v for v in reversed(grid) if v<x])[abs(d)-1]
        else:raise ValueError(g.kind)
        s=y if g.frame=='star' else anchor+y
        trace.append((anchor,s,s-anchor))
    return (s if home=='star' else s-anchor,tuple(trace))

def schedule_cost(home,groups,coupled):
    fs=[g.frame for g in groups]
    if coupled:return 2*sum(f!=home for f in fs)
    seq=[home,*fs,home]
    return sum(a!=b for a,b in zip(seq,seq[1:]))

PATTERNS={
    'planet_blocks':(('planet','walk'),)*4+(('star','snap'),),
    'star_blocks':(('star','snap'),)*4+(('planet','walk'),),
    'alternating':(('planet','walk'),('star','snap')),
    'chromatic':(('planet','chromatic'),('star','chromatic'),('planet','chromatic')),
    'planet_only':(('planet','walk'),),
    'star_only':(('star','snap'),),
}
MOVES=((2,-1,0),(7,7,-3,-11),(-4,-2),(0,),(12,-12),(1,2,3),(-7,14,-7,0,2))

def workloads():
    for a,home,pattern,n,variant in product(range(12),FRAMES,PATTERNS,(1,4,12,24),(0,1)):
        p=PATTERNS[pattern]
        groups=tuple(Group(*p[i%len(p)],MOVES[(i+variant)%len(MOVES)]) for i in range(n))
        yield a,(-17 if variant==0 else 65),home,pattern,n,variant,groups

def benchmark():
    rows=[]
    for a,s,h,p,n,v,gs in workloads():
        expected=reference(a,s,h,gs)
        scores={}
        for profile in PROFILES:
            got,c=run(a,s,h,gs,profile)
            assert got==expected
            assert c.conversions==schedule_cost(h,gs,PROFILES[profile][1])
            scores[profile]=c.total
            rows.append(dict(anchor=a,start_star=s,home=h,pattern=p,groups=n,variant=v,profile=profile,**asdict(c),total=c.total))
        assert scores['A']+scores['D']==scores['B']+scores['C']
        assert scores['D']==min(scores.values())
    return rows

def controls():
    # Test normalization and cross-frame translation fusion, available to all
    # profiles. Counts remain explicit; no claim of global optimality.
    totals=defaultdict(lambda:defaultdict(int))
    for a,s,h,p,n,v,gs in workloads():
        expected=reference(a,s,h,gs)
        for profile in PROFILES:
            for mode,fuse in (('direct',False),('normalize',False),('direct',True)):
                got,c=run(a,s,h,gs,profile,mode,fuse)
                assert got==expected
                k=(profile,mode,fuse)
                for field,val in asdict(c).items():totals[k][field]+=val
                totals[k]['total']+=c.total
                totals[k]['workloads']+=1
    return [dict(profile=k[0],mode=k[1],fuse=k[2],**v) for k,v in totals.items()]

def summarize(rows):
    sums=defaultdict(lambda:defaultdict(int))
    for r in rows:
        for key in ('additions','corrections','correction_tests','ordinal_decodes','conversions','local_ops','total'):
            sums[r['profile']][key]+=r[key]
        sums[r['profile']]['workloads']+=1
    return [dict(profile=p,**sums[p]) for p in PROFILES]

def write_csv(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def main():
    path=Path(__file__).resolve().parents[1]/'results';path.mkdir(exist_ok=True)
    rows=benchmark();summary=summarize(rows);ctrl=controls()
    write_csv(path/'architecture_interaction_v0_45.csv',rows)
    write_csv(path/'architecture_interaction_summary_v0_45.csv',summary)
    write_csv(path/'architecture_interaction_controls_v0_45.csv',ctrl)
    by_case=defaultdict(dict)
    for r in rows:by_case[(r['anchor'],r['home'],r['pattern'],r['groups'],r['variant'])][r['profile']]=r['total']
    result=dict(workloads=len(by_case),comparisons=len(rows),control_comparisons=12*len(by_case),zero_interactions=sum(x['A']+x['D']==x['B']+x['C'] for x in by_case.values()),strict_A_vs_D=sum(x['A']>x['D'] for x in by_case.values()),ties_A_vs_D=sum(x['A']==x['D'] for x in by_case.values()),summary=summary)
    (path/'architecture_interaction_v0_45.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2));print('Controls:',ctrl)

if __name__=='__main__':main()
