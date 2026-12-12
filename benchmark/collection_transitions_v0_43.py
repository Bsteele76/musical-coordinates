"""Matched mixed-frame workloads; all positions are registered semitones.
Counts represent explicit logical operations, not CPU time or human cognition.
"""
from dataclasses import dataclass, asdict
from itertools import product
from pathlib import Path
from collections import defaultdict
import csv, json

LAND=(0,2,4,5,7,9,11)
PROFILES=('fixed_star','fixed_planet','switching','dual_cache')

@dataclass
class Counts:
    conversions:int=0
    anchor_updates:int=0
    coordinate_adjustments:int=0
    local_ops:int=0
    queries:int=0
    peak_views:int=1

class Machine:
    def __init__(self,a,s,profile):
        self.a=a;self.views={'star':s};self.profile=profile;self.c=Counts()
        self.pin={'fixed_star':'star','fixed_planet':'planet'}.get(profile)
        if self.pin:self.keep(self.pin)
    def get(self,f):
        if f not in self.views:
            self.c.conversions+=1
            self.views[f]=(self.a+self.views['planet'] if f=='star' else self.views['star']-self.a)
        return self.views[f]
    def keep(self,f):
        x=self.get(f);self.views={f:x}
    def step(self,op):
        kind,n=op;out=None
        if kind in ('planet_walk','star_snap'):
            f='planet' if kind=='planet_walk' else 'star';x=self.get(f)
            if kind=='planet_walk':
                for _ in range(abs(n)):
                    sign=1 if n>0 else -1
                    x=next(x+sign*i for i in range(1,4) if (x+sign*i)%12 in LAND)
            else:x=12*(x//12)+n
            self.views={f:x};self.c.local_ops+=1
        elif kind in ('active','passive','chromatic'):
            if kind!='chromatic':self.a+=n;self.c.anchor_updates+=1
            for f in tuple(self.views):
                delta=n if kind=='chromatic' or (kind=='active' and f=='star') else -n if kind=='passive' and f=='planet' else 0
                if delta:self.views[f]+=delta;self.c.coordinate_adjustments+=1
        elif kind in ('read_star','read_planet','read_both','read_anchor'):
            self.c.queries+=1
            if kind=='read_both':
                out=(self.a,self.get('star'),self.get('planet'))
                if self.profile=='switching':self.keep('planet')
            elif kind=='read_anchor':out=self.a
            else:
                f=kind[5:];out=self.get(f)
                if self.profile=='switching':self.keep(f)
        else:raise ValueError(op)
        if self.pin:self.keep(self.pin)
        self.c.peak_views=max(self.c.peak_views,len(self.views))
        return out
    def run(self,ops):
        outputs=[]
        for op in ops:
            out=self.step(op)
            if out is not None:outputs.append(out)
        return (self.a,self.get('star'),tuple(outputs)),self.c

def reference(a,s,ops):
    """Independent reference retains exact sounding pitch and anchor; rank walk
    over an explicit registered continental lattice, not the engine's search."""
    out=[]
    for kind,n in ops:
        if kind=='active':a+=n;s+=n
        elif kind=='passive':a+=n
        elif kind=='chromatic':s+=n
        elif kind=='star_snap':s=s-s%12+n
        elif kind=='planet_walk':
            p=s-a
            if n:
                q=p//12; span=abs(n)+2
                grid=[12*k+r for k in range(q-span,q+span+1) for r in LAND]
                eligible=([x for x in grid if x>p] if n>0 else [x for x in reversed(grid) if x<p])
                s=a+eligible[abs(n)-1]
        elif kind=='read_star':out.append(s)
        elif kind=='read_planet':out.append(s-a)
        elif kind=='read_both':out.append((a,s,s-a))
        elif kind=='read_anchor':out.append(a)
        else:raise ValueError(kind)
    return a,s,tuple(out)

PATTERNS={
 'planet_blocks':(('planet_walk',2),('planet_walk',-1),('planet_walk',3),('active',2),('planet_walk',-2),('read_planet',0)),
 'star_blocks':(('star_snap',5),('chromatic',-4),('star_snap',8),('passive',-3),('read_star',0)),
 'alternating':(('planet_walk',2),('star_snap',3),('active',-2),('planet_walk',-1),('passive',3),('star_snap',11)),
 'rapid_reframes':(('passive',2),('read_planet',0),('passive',-5),('read_star',0),('passive',12),('read_both',0)),
 'active_transpositions':(('active',2),('read_planet',0),('active',-5),('read_star',0),('active',12),('read_both',0)),
 'read_reuse':(('read_planet',0),('read_star',0),('read_planet',0),('read_star',0),('read_both',0),('chromatic',1)),
 'chromatic_only':(('chromatic',4),('chromatic',-7),('chromatic',12),('chromatic',-1)),
 'mixed':(('planet_walk',2),('active',-13),('read_both',0),('star_snap',7),('passive',5),('read_planet',0),('chromatic',-3),('read_anchor',0)),
}

def workload(pattern,n,contract):
    ops=[]
    for i in range(n):
        op=pattern[i%len(pattern)];ops.append(op)
        if contract=='all_states':ops.append(('read_both',0))
    return tuple(ops)

def census():
    rows=[]
    for a,start,(name,pattern),n,contract in product(range(12),(-25,26),PATTERNS.items(),(1,6,24,96),('declared_queries','all_states')):
        ops=workload(pattern,n,contract);expected=reference(a,start,ops)
        for profile in PROFILES:
            got,c=Machine(a,start,profile).run(ops)
            assert got==expected,(a,start,name,n,contract,profile,got,expected)
            rows.append(dict(anchor=a,start=start,pattern=name,steps=n,contract=contract,profile=profile,**asdict(c)))
    return rows

def summary(rows):
    groups=defaultdict(lambda:defaultdict(int))
    for r in rows:
        for name in (r['pattern'],'ALL'):
            g=groups[(name,r['contract'],r['profile'])];g['workloads']+=1
            for key in ('conversions','anchor_updates','coordinate_adjustments','local_ops','queries'):g[key]+=r[key]
            g['peak_views']=max(g['peak_views'],r['peak_views'])
    return [dict(pattern=k[0],contract=k[1],profile=k[2],**v) for k,v in sorted(groups.items())]

def visits_cost(home,visits):
    return sum(a!=b for a,b in zip((home,)+tuple(visits),tuple(visits)+(home,)))
def pinned_cost(home,visits):return 2*sum(f!=home for f in visits)

def write_results():
    rows=census();agg=summary(rows);root=Path(__file__).resolve().parents[1]/'results';root.mkdir(exist_ok=True)
    for name,data in [('collection_transitions_v0_43',rows),('collection_transition_summary_v0_43',agg)]:
        with (root/(name+'.csv')).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
    result={'workloads':len(rows)//len(PROFILES),'comparisons':len(rows),'totals':[r for r in agg if r['pattern']=='ALL']}
    (root/'collection_transitions_v0_43.json').write_text(json.dumps(result,indent=2)+'\n');return result

if __name__=='__main__':print(json.dumps(write_results(),indent=2))
