"""Independent executable v0.47 model. Standard library only.
Inputs are matched pre-encoded operands, not a legacy-file migration.
Every instruction emits registered anchor, star, planet and its opaque payload.
A shortcut is a common primitive: its fee is equal in both implementations.
"""
from dataclasses import dataclass, asdict
from itertools import product
from pathlib import Path
import csv, json

LAND = (0, 2, 4, 5, 7, 9, 11)

@dataclass(frozen=True)
class Event:
    kind: str
    frame: str = 'star'
    values: tuple = (0,)
    fn: str = 'add'
    fee: int = 1
    payload: tuple = ()

@dataclass
class Counts:
    merge: int = 0
    correction: int = 0
    decode: int = 0
    local: int = 0
    shortcut: int = 0
    switches: int = 0
    output_conversions: int = 0
    observations: int = 0
    def total(self): return sum(asdict(self).values())

def encode(d): return d-1 if d < 0 else d+1

def decode(o): return o+1 if o < 0 else o-1

def direct(a,b):
    raw=a+b
    if a>0 and b>0: return raw-1
    if a<0 and b<0: return raw+1
    return raw-1 if raw<0 else raw+1

def displacement(values, ordinal, c):
    assert values
    if ordinal:
        labels=tuple(map(encode,values))  # input preparation excluded on BOTH sides
        v=labels[0]
        for x in labels[1:]:
            v=direct(v,x); c.merge+=1; c.correction+=1
        c.decode+=1
        return decode(v)
    v=values[0]
    for x in values[1:]: v+=x; c.merge+=1
    return v

def fn(name,x,d):
    if name=='add': return x+d
    if name=='reflect': return d-x
    if name=='snap': return 12*(x//12)+LAND[d%7]
    raise ValueError(name)

def required(e):
    return 'planet' if e.kind=='active' else 'star' if e.kind=='passive' else e.frame

def execute(es, anchor, star, home, ordinal, pinned):
    c=Counts(); frame=home; coord=star if home=='star' else star-anchor
    out=[]
    def switch(f):
        nonlocal frame,coord
        if f!=frame:
            coord=anchor+coord if f=='star' else coord-anchor
            frame=f; c.switches+=1
    for e in es:
        switch(required(e))
        if e.kind=='group':
            d=displacement(e.values,ordinal,c); coord=fn(e.fn,coord,d); c.local+=1
        elif e.kind=='shortcut':
            coord=fn(e.fn,coord,e.values[0]); c.shortcut+=e.fee
        elif e.kind=='active':
            assert frame=='planet'; anchor+=e.values[0]; c.local+=1
        elif e.kind=='passive':
            assert frame=='star'; anchor+=e.values[0]; c.local+=1
        elif e.kind=='chromatic':
            coord+=e.values[0]; c.local+=1
        else: raise ValueError(e.kind)
        if pinned: switch(home)
        if frame=='star': s,p=coord,coord-anchor
        else: s,p=anchor+coord,coord
        c.output_conversions+=1; c.observations+=1
        out.append((anchor,s,p,e.payload))
    switch(home)
    return out,(anchor,coord if home=='star' else anchor+coord),c

def oracle(es,a,s):
    out=[]
    for e in es:
        if e.kind=='active': a+=e.values[0]; s+=e.values[0]
        elif e.kind=='passive': a+=e.values[0]
        elif e.kind=='chromatic': s+=e.values[0]
        else:
            d=sum(e.values) if e.kind=='group' else e.values[0]
            if e.frame=='star': s=fn(e.fn,s,d)
            else: s=a+fn(e.fn,s-a,d)
        out.append((a,s,s-a,e.payload))
    return out,(a,s)

def formula(es,home,ordinal,pinned):
    fs=[required(e) for e in es]
    sw=2*sum(f!=home for f in fs) if pinned else sum(a!=b for a,b in zip([home]+fs,fs+[home]))
    merges=sum(len(e.values)-1 for e in es if e.kind=='group')
    groups=sum(e.kind=='group' for e in es)
    return Counts(merges,merges if ordinal else 0,groups if ordinal else 0,
                  sum(e.kind!='shortcut' for e in es),sum(e.fee for e in es if e.kind=='shortcut'),sw,len(es),len(es))

def workload(pattern,n):
    es=[]
    for i in range(n):
        payload=(i%7+1,i%3) # opaque declared metadata, not inferred tonal function
        d=(i%9)-4
        if pattern=='planet': e=Event('group','planet',(d,2,-1), 'snap',payload=payload)
        elif pattern=='star': e=Event('group','star',(d,-2,3),payload=payload)
        elif pattern=='alternating': e=Event('group','star' if i%2 else 'planet',(d,7,-7,0),'reflect',payload=payload)
        elif pattern=='transitions':
            e=(Event('active',values=(d,),payload=payload) if i%3==0 else Event('passive',values=(d,),payload=payload) if i%3==1 else Event('group','planet',(d,-3),payload=payload))
        elif pattern=='shortcut': e=Event('shortcut','planet',(d,), 'snap',fee=3,payload=payload)
        elif pattern=='chromatic': e=Event('chromatic','star',(d,),payload=payload)
        elif pattern=='mixed':
            e=[Event('group','planet',(d,2,-1),'reflect',payload=payload),Event('active',values=(d,),payload=payload),Event('shortcut','star',(d,),fee=4,payload=payload),Event('passive',values=(d,),payload=payload),Event('chromatic','planet',(d,),payload=payload)][i%5]
        elif pattern=='zero': e=Event('group','planet',(0,),payload=payload)
        else: raise ValueError(pattern)
        es.append(e)
    return es

PATTERNS=('planet','star','alternating','transitions','shortcut','chromatic','mixed','zero')
PROFILES={'A':(True,True),'B':(False,True),'C':(True,False),'D':(False,False)}

def census():
    rows=[]
    for a,register,home,pattern,n in product(range(12),(-24,0,36),('star','planet'),PATTERNS,(0,1,2,8,32)):
        es=workload(pattern,n); s=a+register+5; ref=oracle(es,a,s)
        for name,(ordinal,pinned) in PROFILES.items():
            trace,final,c=execute(es,a,s,home,ordinal,pinned)
            assert (trace,final)==ref
            assert c==formula(es,home,ordinal,pinned)
            rows.append(dict(anchor=a,register=register,home=home,pattern=pattern,length=n,profile=name,**asdict(c),total=c.total()))
    return rows

def summarize(rows):
    fields=list(asdict(Counts()))+['total']
    totals={k:{f:sum(r[f] for r in rows if r['profile']==k) for f in fields} for k in PROFILES}
    groups=[rows[i:i+4] for i in range(0,len(rows),4)]
    strict=tie=0
    for a,b,c,d in groups:
        assert a['total']+d['total']==b['total']+c['total']
        assert all(d[f]<=x[f] for f in fields for x in (a,b,c))
        strict+=d['total']<a['total']; tie+=d['total']==a['total']
    return dict(workloads=len(groups),comparisons=len(rows),strict=strict,tie=tie,totals=totals)

if __name__=='__main__':
    rows=census(); summary=summarize(rows)
    out=Path(__file__).resolve().parents[1]/'results'; out.mkdir(exist_ok=True)
    with (out/'architectural_dominance_v0_47.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
    (out/'architectural_dominance_v0_47.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))
