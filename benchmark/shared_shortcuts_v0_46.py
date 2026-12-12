"""Stage III-B: concrete shared adapters, not historical claims about their origin.
Cost vectors: logical operations, not CPU or cognitive cost. No aggregate across
unlike tasks. All required semantic outputs within each experiment must match exactly.
"""
from collections import defaultdict
from dataclasses import dataclass, asdict
from itertools import product
from pathlib import Path
import csv, json
from permanent_point_identity_v0_40 import address, recover, knowledge
from measurement_selection_v0_41 import (BY_PAIR, spelling_required, decode_spelling_required,
    decoding_cost, distance_only, decode_distance_only)
from architecture_interaction_v0_45 import merge, Counts as MergeCounts, MOVES
from collection_transitions_v0_43 import Machine, reference as frame_reference, PATTERNS, workload

LAND=(0,2,4,5,7,9,11)
ROMAN=('I','II','III','IV','V','VI','VII')
SOLFA=('Do','Re','Mi','Fa','Sol','La','Ti')
QUALITY=('major','minor','minor','major','major','minor','diminished')
TUNING=(40,45,50,55,59,64)
# Representative open major shapes, low E to high E. None means muted.
SHAPES={'C':(None,3,2,0,1,0),'A':(None,0,2,2,2,0),'G':(3,2,0,0,0,3),
        'E':(0,2,2,1,0,0),'D':(None,None,0,2,3,2)}
ROOTS={'C':0,'A':9,'G':7,'E':4,'D':2}

@dataclass
class Count:
    derivations:int=0
    conversions:int=0
    lookups:int=0
    writes:int=0
    home_updates:int=0
    anchor_updates:int=0
    arithmetic:int=0
    tests:int=0
    chars:int=0
    peak_entries:int=0


def functional_label(p, h):
    degree, octave=address(p,h,7)
    quality=QUALITY[p%7]
    roman=ROMAN[degree-1] if quality=='major' else ROMAN[degree-1].lower()+('°' if quality=='diminished' else '')
    nashville=str(degree)+{'major':'','minor':'m','diminished':'dim'}[quality]
    return degree,octave,roman,nashville,SOLFA[degree-1]


def modal_reference(p,h):
    # Independent walk of the home-relative index; use same explicitly specified
    # surface formatting, not a claim about every Nashville convention.
    delta=p-h; q=0
    while delta<0:delta+=7;q-=1
    while delta>=7:delta-=7;q+=1
    quality=QUALITY[p%7]; r=ROMAN[delta]
    if quality!='major':r=r.lower()+('°' if quality=='diminished' else '')
    return (delta+1,q,r,str(delta+1)+{'major':'','minor':'m','diminished':'dim'}[quality],SOLFA[delta]),knowledge(7,p%7)


def modal_run(points, sections, profile):
    """Output both functional labels (including register) and permanent geography.
    Eager: materialize labels, then recover permanent key for geographic queries.
    Lazy traditional / coordinate adapter: share a cache keyed by (p,h).
    Uncached coordinate control: recompute functional view each query.
    Count explicit semantic derivations, not the internal arithmetic of a view.
    """
    c=Count();cache={};out=[];prev=None;table={}
    for h,queries in sections:
        if h!=prev:
            c.home_updates+=1;prev=h
            if profile=='eager':
                table={p:functional_label(p,h) for p in points}
                c.derivations+=len(points);c.writes+=len(points)
                c.peak_entries=max(c.peak_entries,len(table))
        for p in queries:
            if profile=='eager':
                label=table[p];c.lookups+=1
                k=recover(label[:2],h,7);c.derivations+=1
            elif profile in ('traditional_cached','coordinate_cached'):
                key=(p,h);c.tests+=1
                if key not in cache:
                    cache[key]=functional_label(p,h);c.derivations+=1;c.writes+=1
                    c.peak_entries=max(c.peak_entries,len(cache))
                label=cache[key];c.lookups+=1;k=p
            elif profile=='coordinate_uncached':
                label=functional_label(p,h);c.derivations+=1;k=p
            else:raise ValueError(profile)
            c.lookups+=1;out.append((label,knowledge(7,k%7)))
    return tuple(out),c


def modal_cases():
    for size,homes,pattern,reps in product((7,21,35),((0,),(0,4,5,0),(6,5,4,3,2,1,0)),('sparse','dense'),(1,8)):
        ps=tuple(range(-size//2+1,-size//2+1+size))
        qs=ps[::max(1,size//3)] if pattern=='sparse' else ps
        yield ps,tuple((h,qs*reps) for h in homes)


def shape_run(name,shift,anchor,context,profile):
    """Both approaches retain identical physical geometry, not a comparison of
    full CAGED pedagogy. One lookup per shape; no extra context unless requested.
    A physical pitch calculation = one tuning+fret addition after fret shift.
    """
    if profile not in ('physical_template','coordinate_template'):raise ValueError(profile)
    c=Count(lookups=1,peak_entries=5)
    frets=tuple(None if f is None else f+shift for f in SHAPES[name]);c.arithmetic+=sum(f is not None for f in frets)
    pitches=tuple(t+f for t,f in zip(TUNING,frets) if f is not None);c.arithmetic+=len(pitches)
    rel=tuple(p-anchor for p in pitches) if context else ()
    if context:c.conversions+=len(pitches)
    return (frets,pitches,rel),c


def shape_reference(name,shift,anchor,context):
    # Independent registered open voicings; transposition adds shift to each.
    open_pitches={'C':(48,52,55,60,64),'A':(45,52,57,61,64),'G':(43,47,50,55,59,67),'E':(40,47,52,56,59,64),'D':(50,57,62,66)}
    frets=tuple(None if f is None else f+shift for f in SHAPES[name])
    ps=tuple(p+shift for p in open_pitches[name]);return frets,ps,tuple(p-anchor for p in ps) if context else ()


def measure_run(d,span,profile):
    if span is None:
        p={'traditional_cached':'traditional_preferred','coordinate_shared_surface':'traditional_preferred','coordinate_native':'canonical_table'}[profile]
        text,c=distance_only(d,p);got=decode_distance_only(text,p)
    else:
        p={'traditional_cached':'traditional_pair_table','coordinate_shared_surface':'traditional_pair_table','coordinate_native':'canonical_plus_span'}[profile]
        text,c=spelling_required(d,span,p);got=decode_spelling_required(text,p)
    dc=decoding_cost(text,p)
    return got,Count(lookups=c.lookups+dc.lookups,arithmetic=c.arithmetic+dc.arithmetic,tests=c.tests+dc.tests,chars=len(text),peak_entries=13 if span is None else 26)


def census():
    rows=[]
    def row(family,case,profile,c):rows.append(dict(family=family,case=case,profile=profile,**asdict(c)))
    for i,(ps,sections) in enumerate(modal_cases()):
        expected=tuple(modal_reference(p,h) for h,qs in sections for p in qs)
        for profile in ('eager','traditional_cached','coordinate_cached','coordinate_uncached'):
            got,c=modal_run(ps,sections,profile);assert got==expected
            row('functional_views',i,profile,c)
    for i,(name,shift,a,context) in enumerate(product(SHAPES,range(12),(-12,0,60),(False,True))):
        expected=shape_reference(name,shift,a,context)
        assert {p%12 for p in expected[1]}=={(ROOTS[name]+shift+i)%12 for i in (0,4,7)}
        for profile in ('physical_template','coordinate_template'):
            got,c=shape_run(name,shift,a,context,profile);assert got==expected
            row('physical_shapes',i,profile,c)
    for i,(d,span) in enumerate([(d,None) for d in range(13)]+sorted(BY_PAIR)):
        expected=d if span is None else (d,span)
        for p in ('traditional_cached','coordinate_shared_surface','coordinate_native'):
            got,c=measure_run(d,span,p);assert got==expected
            row('distance_only' if span is None else 'spelling_required',i,p,c)
    for i,ds in enumerate(MOVES):
        for p,ordinal,mode in (('direct_ordinal',True,'direct'),('normalized_ordinal',True,'normalize'),('signed_native',False,'direct')):
            c=MergeCounts();assert merge(ds,ordinal,c,mode)==sum(ds)
            row('distance_arithmetic',i,p,Count(derivations=c.ordinal_decodes,arithmetic=c.additions+c.corrections,tests=c.correction_tests))
    for i,(a,s,(name,pat),n,contract) in enumerate(product(range(12),(-25,26),PATTERNS.items(),(6,24),('declared_queries','all_states'))):
        ops=workload(pat,n,contract);expected=frame_reference(a,s,ops)
        for p,engine in (('fixed_star','fixed_star'),('traditional_cache','dual_cache'),('coordinate_cache','dual_cache'),('coordinate_switch','switching')):
            got,c=Machine(a,s,engine).run(ops);assert got==expected
            row('frame_cache',i,p,Count(conversions=c.conversions,anchor_updates=c.anchor_updates,arithmetic=c.coordinate_adjustments,peak_entries=c.peak_views))
    return rows


def summarize(rows):
    sums=defaultdict(lambda:defaultdict(int))
    for r in rows:
        a=sums[r['family'],r['profile']];a['cases']+=1
        for k in asdict(Count()):
            a[k]=max(a[k],r[k]) if k=='peak_entries' else a[k]+r[k]
    return [dict(family=k[0],profile=k[1],**v) for k,v in sorted(sums.items())]


def main():
    rows=census();summary=summarize(rows);root=Path(__file__).resolve().parents[1]/'results';root.mkdir(exist_ok=True)
    for name,data in [('shared_shortcuts_v0_46',rows),('shared_shortcuts_summary_v0_46',summary)]:
        with (root/(name+'.csv')).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
    result=dict(comparisons=len(rows),unique_cases=len({(r['family'],r['case']) for r in rows}),summary=summary)
    (root/'shared_shortcuts_v0_46.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

if __name__=='__main__':main()
