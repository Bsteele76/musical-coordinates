"""Stage II-A: instrumented frame conversions, identical signed arithmetic.
Integer positions are registered semitones; anchor is the registered Do.
A signed anchor shift exchanges the direction of the two frames.
"""
from dataclasses import dataclass
from itertools import product
from pathlib import Path
import csv, json

LAND = (0,2,4,5,7,9,11)

def to_star(a,p): return a+p
def to_planet(a,s): return s-a

def reframe(a,b,p): return to_planet(b,to_star(a,p))

def continental_next(p):
    # Next strictly higher continental point, even when p is an ocean.
    return next(x for x in range(p+1,p+4) if x%12 in LAND)

def continental_prev(p):
    return next(x for x in range(p-1,p-4,-1) if x%12 in LAND)

def move(p,op):
    kind,n=op
    if kind=='add': return p+n
    if kind=='next':
        for _ in range(abs(n)): p=(continental_next if n>0 else continental_prev)(p)
        return p
    if kind=='octave_floor': return 12*(p//12)+n
    if kind=='reflect': return n-p
    raise ValueError(op)

@dataclass
class Counter:
    conversions:int=0
    local_ops:int=0
    def enter(self,a,s):
        self.conversions+=1
        return to_planet(a,s)
    def exit(self,a,p):
        self.conversions+=1
        return to_star(a,p)
    def op(self,p,o):
        self.local_ops+=1
        return move(p,o)

def coupled(a,s,ops,all_outputs=False):
    c=Counter(); out=[]
    for o in ops:
        s=c.exit(a,c.op(c.enter(a,s),o))
        if all_outputs: out.append(s)
    return (tuple(out) if all_outputs else s),c

def retained(a,s,ops,all_outputs=False):
    c=Counter();out=[]
    if not ops:return (() if all_outputs else s),c
    p=c.enter(a,s)
    for o in ops:
        p=c.op(p,o)
        if all_outputs:out.append(c.exit(a,p))
    return (tuple(out) if all_outputs else c.exit(a,p)),c

def direct_chromatic(s,ops,all_outputs=False):
    c=Counter(); out=[]
    for kind,n in ops:
        if kind!='add':raise ValueError('translation-only control')
        s+=n;c.local_ops+=1
        if all_outputs:out.append(s)
    return (tuple(out) if all_outputs else s),c

def reference(a,s,ops,all_outputs=False):
    # Independent arithmetic reference: explicit period lattice and rank walk.
    p=s-a;out=[]
    for kind,n in ops:
        if kind=='add':p+=n
        elif kind=='octave_floor':p=p-p%12+n
        elif kind=='reflect':p=n-p
        elif kind=='next':
            if n:
                q=p//12; span=abs(n)+2
                grid=[12*k+r for k in range(q-span,q+span+1) for r in LAND]
                choices=[x for x in grid if x>p] if n>0 else [x for x in reversed(grid) if x<p]
                p=choices[abs(n)-1]
        else:raise ValueError(kind)
        out.append(a+p)
    return tuple(out) if all_outputs else a+p

PATTERNS={
 'continental':(('next',2),('next',-1),('next',3),('next',-2)),
 'mixed':(('add',1),('next',2),('add',-13),('next',-1),('add',6)),
 'registered':(('octave_floor',7),('add',-15),('reflect',3),('add',24)),
 'chromatic':(('add',4),('add',-7),('add',12),('add',-1)),
}

def make_ops(pattern,n):return tuple(pattern[i%len(pattern)] for i in range(n))

def census():
    rows=[]
    # Both directions, all 12 anchor residues, five block lengths, two output contracts.
    for direction,a0,(name,pattern),n,allout in product(
        ('planet_local','star_local'),range(12),PATTERNS.items(),(0,1,4,16,64),(False,True)):
        a=a0 if direction=='planet_local' else -a0
        # For star-local, local coordinate means physical semitone; same operation
        # functions describe local geometry, including registered octave floors.
        # Continental template is only a fixed 12-period subset on that plane,
        # not a claim that physical pitch requires a diatonic landscape.
        s=-19+a0
        ops=make_ops(pattern,n)
        expect=reference(a,s,ops,allout)
        profiles=[('coupled',coupled(a,s,ops,allout)),('retained',retained(a,s,ops,allout))]
        if name=='chromatic':profiles.append(('direct_chromatic',direct_chromatic(s,ops,allout)))
        for profile,(out,c) in profiles:
            assert out==expect,(direction,a,name,n,allout,profile,out,expect)
            rows.append(dict(direction=direction,anchor=a,pattern=name,operations=n,
                output_contract='all' if allout else 'final',profile=profile,
                conversions=c.conversions,local_ops=c.local_ops))
    return rows

def summarize(rows):
    out={}
    for row in rows:
        k=(row['direction'],row['output_contract'],row['profile'])
        v=out.setdefault(k,dict(cases=0,conversions=0,local_ops=0))
        v['cases']+=1;v['conversions']+=row['conversions'];v['local_ops']+=row['local_ops']
    return [dict(direction=k[0],output_contract=k[1],profile=k[2],**v) for k,v in sorted(out.items())]

def main():
    rows=census();summ=summarize(rows)
    dest=Path(__file__).resolve().parents[1]/'results';dest.mkdir(exist_ok=True)
    for name,data in [('reference_frame_locality_v0_42',rows),('reference_frame_summary_v0_42',summ)]:
        with (dest/(name+'.csv')).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
    (dest/'reference_frame_locality_v0_42.json').write_text(json.dumps({'workloads':960,'comparisons':len(rows),'summary':summ},indent=2)+'\n')
    print(json.dumps(summ,indent=2));print('comparisons',len(rows))
if __name__=='__main__':main()
