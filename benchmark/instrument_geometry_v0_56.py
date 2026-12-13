"""Exact standard-tuning fret positions, contextual views, and scoped compression.
Costs are separate logical counters, not time or estimates of human learning.
No ergonomic guarantee: movable open-form geometry may require barre technique.
"""
from itertools import product
from collections import defaultdict
from pathlib import Path
import csv, json
from single_plane_distance_v0_39 import (encode, decode, signed_fold, ordinal_fold, ordinal_uniform_batch)

TUNING=(40,45,50,55,59,64)
LAND=(0,2,4,5,7,9,11)
SHAPES={'C':(None,3,2,0,1,0),'A':(None,0,2,2,2,0),'G':(3,2,0,0,0,3),
        'E':(0,2,2,1,0,0),'D':(None,None,0,2,3,2)}
ROOTS={'C':0,'A':9,'G':7,'E':4,'D':2}
OPEN={'C':(48,52,55,60,64),'A':(45,52,57,61,64),'G':(43,47,50,55,59,67),'E':(40,47,52,56,59,64),'D':(50,57,62,66)}
STRINGS=('B1','B2','B3','Tenor','Alto','Soprano')

def move(name,shift):
    return tuple((s,f+shift) for s,f in enumerate(SHAPES[name]) if f is not None)
def sound(cells,tuning=TUNING): return tuple(tuning[s]+f for s,f in cells)
def local(a,p): return p-a
def star(a,p): return a+p
def home_view(p,h): return p-LAND[h]
def recover_home(q,h): return q+LAND[h]
def geography(p): return (p%12,p%12 in LAND)
def fretmap(a,tuning=TUNING): return {(s,f):local(a,tuning[s]+f) for s,f in product(range(6),range(13))}

# Explicit shape records carry string and fret. The shared dictionary carries
# the same two fields per active string; per-event token = shape ID and shift.
def shape_rows():
    for name,shift in product(SHAPES,range(12)):
        cells=move(name,shift); ps=sound(cells)
        assert ps==tuple(p+shift for p in OPEN[name])
        assert {p%12 for p in ps}=={(ROOTS[name]+shift+d)%12 for d in (0,4,7)}
        for profile in ('explicit','caged_template','coordinate_template'):
            yield dict(family='shapes',case=f'{name}:{shift}',profile=profile,fields=2*len(cells) if profile=='explicit' else 2,lookups=0 if profile=='explicit' else 1,arithmetic=0 if profile=='explicit' else len(cells),voices=len(cells))

# Local -> local contract after orientation. Both direct and lazy conventional
# controls use the same map; star and home codecs are explicit round trips.
def map_rows():
    retained={}
    for a,h1,h2 in product(range(60,72),range(7),range(7)):
        if h1==h2: continue
        board=fretmap(a); vals=tuple(board.values()); expected=tuple(map(geography,vals))
        assert all(star(a,p)==TUNING[s]+f for (s,f),p in board.items())
        absout=tuple(geography(local(a,star(a,p))) for p in vals)
        hout=tuple(geography(recover_home(home_view(p,h2),h2)) for p in vals)
        assert absout==hout==expected
        unique=set(vals)
        cache={p:star(a,p) for p in unique}; reverse={v:p for p,v in cache.items()}
        assert tuple(geography(reverse[cache[p]]) for p in vals)==expected
        assert all(home_view(p,h1)!=home_view(p,h2) for p in vals)
        first=a not in retained
        if first: retained[a]=(cache,reverse)
        forward,back=retained[a]
        assert tuple(geography(back[forward[p]]) for p in vals)==expected
        for profile in ('absolute_roundtrip','absolute_cached','absolute_retained','tonic_materialized','permanent','conventional_lazy'):
            # Cached entries built from native local input once per case; separate
            # two dictionaries, two accesses per event. No inter-case cache credit.
            counts={
              'absolute_roundtrip':dict(conversions=2*len(vals)),
              'absolute_cached':dict(conversions=len(unique),cache_entries=2*len(unique),lookups=2*len(vals)),
              'absolute_retained':dict(conversions=len(unique) if first else 0,cache_entries=2*len(unique) if first else 0,lookups=2*len(vals)),
              'tonic_materialized':dict(conversions=2*len(vals),rewrites=len(vals)),
              'permanent':{},'conventional_lazy':{}}[profile]
            yield dict(family='map',case=f'{a}:{h1}:{h2}',profile=profile,voices=len(vals),**counts)

# Exact spelling key signature state. Letter order C D E F G A B; each event
# (measure, letter, octave, accidental). Each measure resets its state.
# Written accidentals persist per letter/octave in our explicit model.
SHARP=(3,0,4,1,5,2,6); FLAT=(6,2,5,1,4,0,3)
NATURAL=(0,2,4,5,7,9,11)
def signature(k):
    if not -7<=k<=7: raise ValueError('signature count outside conventional range')
    return {l:1 if k>0 else -1 for l in (SHARP[:k] if k>0 else FLAT[:-k] if k<0 else ())}
def passage(k,n,pattern):
    sig=signature(k); out=[]
    for i in range(n):
        l=(i//2)%7; octv=4+(i//14)%2; alt=sig.get(l,0)
        if pattern=='sparse' and i%13==0 or pattern=='dense' and i%2==0:
            alt=0 if alt else 1
        out.append((i//8,l,octv,alt))
    return tuple(out)
def encode_score(events,sig,carry):
    out=[]; state={}; prev=None
    for m,l,o,a in events:
        if m!=prev: state={};prev=m
        base=state.get((l,o),sig.get(l,0)) if carry else sig.get(l,0)
        out.append((m,l,o,None if a==base else a))
        if carry: state[l,o]=a
    return tuple(out)
def decode_score(events,sig,carry):
    out=[]; state={};prev=None
    for m,l,o,mark in events:
        if m!=prev: state={};prev=m
        base=state.get((l,o),sig.get(l,0)) if carry else sig.get(l,0)
        a=base if mark is None else mark
        out.append((m,l,o,a))
        if carry: state[l,o]=a
    return tuple(out)
def score_rows():
    for k,n,pattern in product(range(-7,8),(14,56,224),('natural','sparse','dense')):
        ev=passage(k,n,pattern); sig=signature(k)
        for profile,base,carry in [('explicit_sparse',{},False),('key_signature',sig,False),('keyless_carry',{},True),('signature_carry',sig,True),('shared_context_carry',sig,True)]:
            msg=encode_score(ev,base,carry);assert decode_score(msg,base,carry)==ev
            marks=sum(a is not None for *_,a in msg)
            # Shared context is already given and includes exact signature spelling.
            # Standalone signatures use 2 fields per altered letter (letter, value).
            header=2*len(base) if profile in ('key_signature','signature_carry') else 0
            yield dict(family='signature',case=f'{k}:{n}:{pattern}',profile=profile,fields=marks+header,header=header,marks=marks,voices=n)

# Concrete horizontal walks on a fixed string, signed frets (within 0..24).
# Same-direction batch shortcut from v0.39, with direction known in advance.
def walk_rows():
    pats={'up':(0,2,4,7,9,12),'down':(12,9,7,4,2,0),'mixed':(0,7,4,12,3,3),'zero':(5,5,5,5,5,5)}
    for string,shift,(name,fs) in product(range(6),range(12),pats.items()):
        frets=tuple(f+shift for f in fs); ds=tuple(b-a for a,b in zip(frets,frets[1:])); labels=tuple(map(encode,ds))
        expected=frets[-1]-frets[0]
        profiles=[('signed',signed_fold(ds)),('ordinal_direct',ordinal_fold(labels))]
        uniform=ordinal_uniform_batch(labels)
        if uniform is not None: profiles.append(('ordinal_uniform',uniform))
        for p,(r,c) in profiles:
            assert (r if p=='signed' else decode(r))==expected
            assert TUNING[string]+frets[0]+expected==TUNING[string]+frets[-1]
            yield dict(family='walk',case=f'{string}:{shift}:{name}',profile=p,arithmetic=c.arithmetic_total,voices=len(ds))

FIELDS=('fields','header','marks','lookups','arithmetic','voices','conversions','rewrites','cache_entries')
def rows():
    for gen in (shape_rows,map_rows,score_rows,walk_rows):
        for r in gen(): yield {**{k:0 for k in FIELDS},**r}
def summarize(data):
    agg=defaultdict(lambda:dict(cases=0,**{k:0 for k in FIELDS}))
    for r in data:
        a=agg[r['family'],r['profile']];a['cases']+=1
        for k in FIELDS:a[k]+=r[k]
    result={f:{p:v for (fam,p),v in agg.items() if fam==f} for f in sorted({f for f,p in agg})}
    shape_dict=sum(2*len(move(name,0)) for name in SHAPES)
    eligible={r['case'] for r in data if r['profile']=='ordinal_uniform'}
    signature_cases=defaultdict(dict)
    for r in data:
        if r['family']=='signature':signature_cases[r['case']][r['profile']]=r['fields']
    sig_compare={x:sum((d['signature_carry']<d['keyless_carry'] if x=='wins' else d['signature_carry']==d['keyless_carry'] if x=='ties' else d['signature_carry']>d['keyless_carry']) for d in signature_cases.values()) for x in ('wins','ties','losses')}
    return dict(signature_carry_vs_keyless=sig_compare,version='0.56',records=len(data),unique_cases=len({(r['family'],r['case']) for r in data}),shape_dictionary_fields=shape_dict,uniform_walk_matched={p:sum(r['arithmetic'] for r in data if r['family']=='walk' and r['profile']==p and r['case'] in eligible) for p in ('signed','ordinal_direct','ordinal_uniform')},summary=result)
def main():
    data=list(rows());out=Path(__file__).resolve().parents[1]/'results';out.mkdir(exist_ok=True)
    with (out/'instrument_geometry_v0_56.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
    summary=summarize(data);(out/'instrument_geometry_v0_56.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
