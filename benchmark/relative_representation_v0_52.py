"""Executable, diatonic root/triad and single-note audit; standard library only.
All labels have declared anchor, home, basis, event type and octave convention.
Nashville six-based and La-based examples are conventional for relative minor;
all-seven collection-based generalizations are explicitly modeled extensions.
Not full notation: no inversions, rhythm, spelling beyond diatonic scale, etc.
"""
from itertools import product
from pathlib import Path
import csv, json

SCALE=(0,2,4,5,7,9,11)
QUALITY=('M','m','m','M','M','m','dim')
ROMAN=('I','II','III','IV','V','VI','VII')
SOL=('Do','Re','Mi','Fa','Sol','La','Ti')
COORD=('i','d','p','y','x','a','n')
# Tonic-based solfege uses the actual semitone distance from the home.
SOL_TONIC={(0,0):'Do',(1,1):'Ra',(1,2):'Re',(2,3):'Me',(2,4):'Mi',
           (3,5):'Fa',(3,6):'Fi',(4,6):'Se',(4,7):'Sol',
           (5,8):'Le',(5,9):'La',(6,10):'Te',(6,11):'Ti'}
PATTERNS={'chord':{'axis':(0,4,5,3),'minor_axis':(5,3,0,4),'census':tuple(range(7)),
                   'repeated':(0,0,4,4,5,3,0,4)},
          'melody':{'ascent':tuple(range(7)),'descent':tuple(range(6,-1,-1)),
                    'phrase':(0,2,4,4,3,2,1,0),'registered':(-2,0,2,7,8,6,4,-1)}}
PROFILES={'chord':('absolute','roman_tonic','nashville_collection','nashville_tonic_control','coordinate'),
          'melody':('absolute','solfege_do','solfege_la_collection','coordinate')}

def pitch(p):
    q,r=divmod(p,7)
    return q*12+SCALE[r]

def degree(p,basis): return divmod(p-basis,7)

def mode_distance(d,h): return pitch(h+d)-pitch(h)

def basis(profile,h):
    return h if profile in ('roman_tonic','nashville_tonic_control','solfege_do') else 0

def quality(p): return QUALITY[p%7]

def encode(profile,kind,p,a,h):
    if profile=='absolute': return (a+pitch(p),quality(p) if kind=='chord' else None)
    q,d=degree(p,basis(profile,h))
    qual=quality(p) if kind=='chord' else None
    if profile=='roman_tonic':
        r=ROMAN[d]; token=r if qual=='M' else r.lower()+('°' if qual=='dim' else '')
    elif profile.startswith('nashville'):
        token=str(d+1)+{'M':'','m':'-','dim':'°'}[qual]
    elif profile=='solfege_do': token=SOL_TONIC[d,mode_distance(d,h)]
    elif profile=='solfege_la_collection': token=SOL[d]
    elif profile=='coordinate': token=COORD[d] if kind=='chord' else SOL[d]
    else: raise ValueError(profile)
    # Uniform explicit register and quality metadata for equal-information audit.
    # Redundant quality on Roman/Nashville is not charged a second time.
    return token,q,qual

def decode(profile,kind,event,a,h):
    if profile=='absolute':
        absolute,qual=event; q,r=divmod(absolute-a,12)
        p=q*7+SCALE.index(r)
    else:
        token,q,qual=event; b=basis(profile,h)
        candidates=[b+q*7+d for d in range(7) if encode(profile,kind,b+q*7+d,a,h)==event]
        if len(candidates)!=1: raise ValueError((profile,event,candidates))
        p=candidates[0]
    if kind=='chord' and qual!=quality(p): raise ValueError('quality mismatch')
    return p

def observation(kind,p,a,h):
    root=a+pitch(p)
    return (p,a,h,root,(root,a+pitch(p+2),a+pitch(p+4)) if kind=='chord' else (root,))

def payload(profile,kind,ps,a,h): return tuple(encode(profile,kind,p,a,h) for p in ps)

def observed(profile,kind,encoded,a,h): return tuple(observation(kind,decode(profile,kind,e,a,h),a,h) for e in encoded)

def rows():
    for kind,patterns in PATTERNS.items():
        for name,ps in patterns.items():
            for a,h,k in product(range(12),range(7),range(7)):
                if h==k: continue
                for profile in PROFILES[kind]:
                    old=payload(profile,kind,ps,a,h); new=payload(profile,kind,ps,a,k)
                    assert observed(profile,kind,old,a,h)==tuple(observation(kind,p,a,h) for p in ps)
                    assert observed(profile,kind,new,a,k)==tuple(observation(kind,p,a,k) for p in ps)
                    moved=payload(profile,kind,ps,a+1,h)
                    # One materialized event record write if any event field changes.
                    yield dict(kind=kind,pattern=name,anchor=a,old_home=h,new_home=k,profile=profile,
                         events=len(ps),rehome_writes=sum(x!=y for x,y in zip(old,new)),
                         transpose_writes=sum(x!=y for x,y in zip(old,moved)),
                         major_minor=int({h,k}=={0,5}),verified=1)

def summarize(records):
    out={}
    for r in records:
        name=r['kind']+'/'+r['profile']; d=out.setdefault(name,dict(rows=0,events=0,rehome_writes=0,transpose_writes=0,major_minor_rows=0,major_minor_writes=0))
        d['rows']+=1
        for key in ('events','rehome_writes','transpose_writes'): d[key]+=r[key]
        if r['major_minor']: d['major_minor_rows']+=1; d['major_minor_writes']+=r['rehome_writes']
    storage=[]
    for kind,patterns in PATTERNS.items():
        for name,ps in patterns.items():
            n=len(ps); k=12
            storage.append(dict(kind=kind,pattern=name,events=n,orientations=k,absolute_slots=k*n+2*k,shared_slots=n+2*k))
    # All payloads at a fixed home share the same transposition-invariant relative pattern.
    for kind,patterns in PATTERNS.items():
        for ps in patterns.values():
            for h in range(7):
                for profile in PROFILES[kind][1:]:
                    assert all(payload(profile,kind,ps,a,h)==payload(profile,kind,ps,0,h) for a in range(12))
    return dict(records=len(records),profiles=out,storage=storage,
                absolute_slots=sum(r['absolute_slots'] for r in storage),shared_slots=sum(r['shared_slots'] for r in storage),
                scope='materialized event records, common anchor/home headers; not character counts or runtime lower bounds')

def main():
    out=Path(__file__).resolve().parents[1]/'results'; out.mkdir(exist_ok=True)
    data=list(rows()); summary=summarize(data)
    with (out/'relative_representation_v0_52.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=data[0]); w.writeheader(); w.writerows(data)
    (out/'relative_representation_v0_52.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,indent=2))
if __name__=='__main__': main()
