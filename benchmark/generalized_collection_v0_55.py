"""Generalized registered construction and contextual query audit.
Exact integer voices in a common reference frame; optional context, no spelling
or inferred authorial history. Counts are primitive counters, not human times.
"""
from dataclasses import dataclass
from itertools import product
from math import gcd
from functools import lru_cache
from pathlib import Path
from collections import Counter, defaultdict
import csv, json

@dataclass(frozen=True)
class Landscape:
    period: int
    points: tuple
    def __post_init__(self):
        if self.period <= 0 or not self.points or tuple(sorted(set(self.points))) != self.points or not all(0 <= p < self.period for p in self.points):
            raise ValueError('ordered distinct positions inside period required')
    def lift(self,i):
        q,r=divmod(i,len(self.points)); return q*self.period+self.points[r]
    def stack(self,r,k,s=2):
        if k<0: raise ValueError('negative jump count')
        return tuple(self.lift(r+j*s) for j in range(k+1))
    def offsets(self,r,k,s=2):
        return tuple(v-self.lift(r) for v in self.stack(r,k,s))
    def orbit(self,s):
        return len(self.points)//gcd(len(self.points),s)

DIA=Landscape(12,(0,2,4,5,7,9,11))
LANDSCAPES={'pentatonic':Landscape(12,(0,2,4,7,9)), 'diatonic':DIA,'whole':Landscape(12,(0,2,4,6,8,10)), 'chromatic':Landscape(12,tuple(range(12))), '31edo':Landscape(31,tuple(range(31)))}
P=DIA.points
TEMPLATES={'major':(0,4,7),'minor':(0,3,7),'dim':(0,3,6),'aug':(0,4,8),'dom7':(0,4,7,10),'maj7':(0,4,7,11),'m7':(0,3,7,10),'m7b5':(0,3,6,10),'custom':(0,1,6,8),'registered':(-5,0,4,7,16,16)}
PARALLEL={ (j,k):DIA.offsets(j,k) for j,k in product(range(7),(2,3)) }
# Two distinct source patterns can yield the same triad. Preserve intended source only when declared.
def parallel(root,source,k): return tuple(root+d for d in PARALLEL[source,k])
def direct(root,ds): return tuple(root+d if d else root for d in ds)
def relative(root,vs): return tuple(v-root for v in vs)
def oceans(vs,land=DIA): return tuple(v for v in vs if v%land.period not in land.points) if land is not None else None

@lru_cache(None)
def natural_base(root,n):
    i=P.index(root%12)+7*(root//12)
    return DIA.stack(i,n-1)

def natural_delta(root,vs):
    if root%12 not in P: return None
    base=natural_base(root,len(vs))
    return tuple((j,v-b) for j,(v,b) in enumerate(zip(vs,base)) if v!=b)

# Registered geographic token: a permanent chromatic position and register, plus an explicit tag.
# One token per voice (not a byte claim); tag is redundant mathematically, but directly queryable.
def tag(v): return ('land' if v%12 in P else 'ocean',v)
def tagged_decode(tokens):
    if any(tag(v)!=(t,v) for t,v in tokens): raise ValueError('inconsistent geographic tag')
    return tuple(v for _,v in tokens)

def patch(root,edits,n):
    if root%12 not in P: raise ValueError('no natural stack for ocean root')
    vs=list(natural_base(root,n))
    for j,d in edits: vs[j]+=d
    return tuple(vs)

def ordinal(d): return d+1 if d>=0 else d-1
def unordinal(o):
    if o in (0,-1): raise ValueError('invalid')
    return o-1 if o>0 else o+1

# Root labels: local coordinate, absolute coordinate, or tonic-relative chromatic
# displacement. Last is a control, not a complete Roman/Nashville grammar.
def encode_root(r,a,h,kind):
    return r+a if kind=='absolute' else r-P[h] if kind=='home' else r

def decode_root(r,a,h,kind):
    return r-a if kind=='absolute' else r+P[h] if kind=='home' else r

# Quality/parallel are mathematically identical when their offset vectors match.
# Contextual query after construction: uncached residue+membership per voice;
# marked list reads explicit tags; cached template lookup accesses complete ocean list.
# Encoding from exact local voices: quality/template selection is GIVEN, not searched.
# Common context headers, registered root and template dictionary excluded equally.
def rows():
    for a,h,r,(name,ds) in product(range(12),range(7),range(12),TEMPLATES.items()):
        vs=direct(r,ds); oc=oceans(vs); delta=natural_delta(r,vs); n=len(vs)
        # Shared root address and profile discriminator each counted once.
        for profile in ('quality','marked','cached_quality','natural_edit','parallel','direct_offsets'):
            if profile=='natural_edit' and delta is None: continue
            match=next((key for key,value in PARALLEL.items() if value==ds),None)
            if profile=='parallel' and match is None: continue
            if profile in ('quality','cached_quality'):
                decoded=direct(r,TEMPLATES[name]); slots=3; additions=sum(d!=0 for d in ds) # zero offset bypass
                enc_tags=0; reads=0; checks=n; mods=n; lookups=1 # template
                if profile=='cached_quality': checks=mods=0; lookups+=1
            elif profile=='parallel':
                decoded=parallel(r,*match); slots=3; additions=sum(d!=0 for d in ds); enc_tags=0; reads=0; checks=n; mods=n; lookups=1
            elif profile=='direct_offsets':
                decoded=direct(r,relative(r,vs)); slots=2+n; additions=sum(d!=0 for d in ds); enc_tags=0; reads=0; checks=n; mods=n; lookups=0
            elif profile=='marked':
                tokens=tuple(map(tag,vs)); decoded=tuple(v for _,v in tokens); slots=2+n; additions=0; enc_tags=n; reads=n; checks=mods=0; lookups=0
            else:
                decoded=patch(r,delta,n); slots=3+2*len(delta); additions=len(delta); enc_tags=0; reads=0; checks=n; mods=n; lookups=1
            # Cached entry is actual precomputed local ocean vector, independent of anchor/home.
            found=CACHE[r,name] if profile=='cached_quality' else tuple(v for t,v in tokens if t=='ocean') if profile=='marked' else oceans(decoded)
            assert decoded==vs and found==oc
            # Additional query: compare to ordered natural stack of same arity.
            # This is not harmonic function or authored history.
            recovered=delta if profile=='natural_edit' else natural_delta(r,decoded)
            assert recovered==delta
            yield dict(anchor=a,home=h,root=r,template=name,profile=profile,voices=n,ocean_count=len(oc),slots=slots,construction_additions=additions,encoder_tag_checks=enc_tags,decoder_membership_checks=checks,decoder_residues=mods,decoder_tag_reads=reads,decoder_lookups=lookups,delta_count=len(delta) if delta is not None else -1,delta_comparisons=n if delta is not None and profile!='natural_edit' else 0,delta_subtractions=len(delta) if delta is not None and profile!='natural_edit' else 0,delta_base_lookups=int(delta is not None and profile!='natural_edit'),delta_edit_reads=len(delta) if profile=='natural_edit' else 0)
CACHE={(r,name):oceans(direct(r,ds)) for r,(name,ds) in product(range(12),TEMPLATES.items())}

def summarize(data):
    metrics=('slots','construction_additions','encoder_tag_checks','decoder_membership_checks','decoder_residues','decoder_tag_reads','decoder_lookups','delta_comparisons','delta_subtractions','delta_base_lookups','delta_edit_reads')
    agg=defaultdict(Counter)
    for row in data:
        agg[row['profile']]['records']+=1
        for m in metrics: agg[row['profile']][m]+=row[m]
    # compare root translation for equivalent local->local communication. Unit count per +/-.
    rootcost={kind:0 for kind in ('absolute','home','permanent')}
    for a,h,r in product(range(12),range(7),range(12)):
        for kind in rootcost:
            assert decode_root(encode_root(r,a,h,kind),a,h,kind)==r
            rootcost[kind]+=2*len(TEMPLATES)*int(kind!='permanent')
    # All nonempty pitch-class subsets: choose min as root, exact distance construction.
    for mask in range(1,1<<12):
        vs=tuple(i for i in range(12) if mask>>i&1)
        assert direct(vs[0],relative(vs[0],vs))==vs
    orbit_cases=0
    for l in LANDSCAPES.values():
        for r,s in product(range(len(l.points)),range(-2*len(l.points),2*len(l.points)+1)):
            period=l.orbit(s); orbit_cases+=1
            assert len({(r+j*s)%len(l.points) for j in range(period)})==period
            assert (r+period*s)%len(l.points)==r
    # Matched subset comparisons; never compare totals over different domains.
    matched={}
    for prof in ('parallel','natural_edit'):
        keys={(x['anchor'],x['home'],x['root'],x['template']) for x in data if x['profile']==prof}
        matched[prof]={}
        for x in data:
            if x['profile'] in ('quality',prof) and (x['anchor'],x['home'],x['root'],x['template']) in keys:
                d=matched[prof].setdefault(x['profile'],Counter()); d['records']+=1
                for m in metrics: d[m]+=x[m]
    # Inclusive-label control for signed displacements only, not historical spelling grammar.
    distance_fields=0
    for a,h,r,ds in product(range(12),range(7),range(12),TEMPLATES.values()):
        assert tuple(unordinal(ordinal(d)) for d in ds)==ds
        distance_fields+=len(ds)
    # Same offsets can be decoded without a declared tonal collection.
    for r,ds in product(range(12),TEMPLATES.values()):
        assert oceans(direct(r,ds),None) is None
    return {'matched_subsets':matched,'signed_distance_fields':distance_fields,'inclusive_control_roundtrip_conversions':2*distance_fields,'context_free_template_cases':12*len(TEMPLATES),'tasks':12*7*12*len(TEMPLATES),'records':len(data),'profiles':dict(agg),'root_roundtrip_arithmetic':rootcost,'natural_base_entries':len(P)*len(set(map(len,TEMPLATES.values()))),'natural_base_voice_slots':len(P)*sum(set(map(len,TEMPLATES.values()))),'cache_entries':len(CACHE),'cache_ocean_voice_slots':sum(map(len,CACHE.values())),'cache_build_membership_checks':sum(len(TEMPLATES[n]) for r,n in CACHE),'nonempty_pitch_class_subsets':4095,'orbit_cases':orbit_cases,'landscape_examples':{n:l.stack(0,2) for n,l in LANDSCAPES.items()}}

def main():
    out=Path(__file__).resolve().parents[1]/'results';out.mkdir(exist_ok=True)
    data=list(rows()); s=summarize(data)
    with (out/'generalized_collection_v0_55.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=data[0]);w.writeheader();w.writerows(data)
    (out/'generalized_collection_v0_55.json').write_text(json.dumps(s,indent=2)+'\n')
    print(json.dumps(s,indent=2))
if __name__=='__main__':main()
