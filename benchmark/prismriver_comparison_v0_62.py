"""Source-derived mathematical replicas, NOT execution of Prismriver Lean.
Sources: arXiv:2606.19936v2 §3; Prismriver/Repr/Classical.lean,
Repr/Scale.lean, Theory/Dihedral.lean (main, accessed 2026-12-13).
No runtime, human-learning, or full-library efficiency inference.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import csv,json
import remedy_knowledge_v0_57 as own
from single_plane_distance_v0_39 import signed_fold
LAND=own.LAND
SPACES=(2,2,1,2,2,2,1)

def natural(n):
    q,r=divmod(n,7)
    return 12*q+LAND[r]

def walk_distance(n,m,c):
    # Source's traversal: one gap per letter step. Only gap additions/lookups counted.
    lo,hi=sorted((n,m)); total=0
    for j in range(lo,hi):
        total+=SPACES[j%7]; c['gap_add']+=1; c['gap_lookup']+=1
    return total if n>=m else -total

def closed_distance(n,m,c):
    c['natural_evaluations']+=2; c['scalar_add_sub']+=1
    return natural(n)-natural(m)

def pitch_to_flat(p): return (p[0],natural(p[0])+p[1])
def flat_to_pitch(p): return (p[0],p[1]-natural(p[0]))

def apply_spelled(p,i,c,distance):
    n,a=p; k,s=i
    target=n+k; c['scalar_add_sub']+=1
    delta=distance(target,n,c)
    c['scalar_add_sub']+=2
    return target,a+s-delta

def apply_flat(p,i,c):
    c['scalar_add_sub']+=2
    return p[0]+i[0],p[1]+i[1]

def interval_census():
    c=Counter(); cases=0
    for a,b in product(range(-12,13),repeat=2):
        x,cost=signed_fold([a,b]);c['scalar_add_sub']+=cost.additions
        # Projection of componentwise source addition; other coordinate not required.
        y=a+b;c['projected_pair_add_sub']+=1
        assert x==y;cases+=1
    pair_cases=0
    for k,l,a,b in product(range(-4,5),range(-4,5),range(-12,13),range(-12,13)):
        pair=(k+l,a+b); c['source_pair_add_sub']+=2
        step,kcost=signed_fold([k,l]);semi,scost=signed_fold([a,b])
        c['matched_pair_add_sub']+=kcost.additions+scost.additions
        assert pair==(step,semi);pair_cases+=1
    return {'cases':cases,'spelling_pair_cases':pair_cases,**c}

def spelled_census():
    totals={p:Counter() for p in ('source_gap_walk','closed_distance_control','flat_spelling_core')}; cases=0
    for n,a,k,s in product(range(-14,15),range(-2,3),range(-14,15),range(-24,25,3)):
        p=(n,a);i=(k,s);c=totals['source_gap_walk'];q=apply_spelled(p,i,c,walk_distance)
        r=apply_spelled(p,i,totals['closed_distance_control'],closed_distance)
        flat=apply_flat(pitch_to_flat(p),i,totals['flat_spelling_core'])
        assert q==r==flat_to_pitch(flat)
        assert pitch_to_flat(q)==flat
        assert flat[1]==natural(n)+a+s
        cases+=1
    return {'cases':cases,'costs':{p:dict(c) for p,c in totals.items()}}

def spelled_sequence_census():
    rows=[]
    for length in (1,4,12):
        counts={p:Counter() for p in ('source_gap_walk','closed_distance_control','flat_spelling_core')}
        cases=0
        for n,a,seq in product(range(-14,15),range(-2,3),(((2,4),(1,1),(-3,-5)),((7,12),(-7,-12),(0,1)))):
            p=(n,a); direct=p; closed=p; c=counts['flat_spelling_core']
            flat=pitch_to_flat(p);c['boundary_natural_evaluations']+=1;c['boundary_add_sub']+=1
            for j in range(length):
                i=seq[j%len(seq)]
                direct=apply_spelled(direct,i,counts['source_gap_walk'],walk_distance)
                closed=apply_spelled(closed,i,counts['closed_distance_control'],closed_distance)
                flat=apply_flat(flat,i,c)
            out=flat_to_pitch(flat);c['boundary_natural_evaluations']+=1;c['boundary_add_sub']+=1
            assert direct==closed==out;cases+=1
        for profile,c in counts.items():
            rows.append({'steps':length,'cases':cases,'profile':profile,**{k:c[k] for k in ('scalar_add_sub','gap_add','gap_lookup','natural_evaluations','boundary_add_sub','boundary_natural_evaluations')}})
    return rows

def collections_for(notes):
    return tuple(a for a in range(12) if set(notes)<=set((a+x)%12 for x in LAND))

def context_census():
    rows=[]
    for mask in range(1,4096):
        notes=tuple(i for i in range(12) if mask>>i&1)
        fits=collections_for(notes)
        rows.append({'mask':mask,'size':len(notes),'collection_count':len(fits),'collection_home_count':7*len(fits)})
    counts=Counter(r['collection_count'] for r in rows)
    # Context is an extra semantic field, not uniquely determined by a pitch set.
    return rows,{'nonempty_sets':len(rows),'fits_any':sum(v for k,v in counts.items() if k),'fits_multiple':sum(v for k,v in counts.items() if k>1),'histogram':dict(sorted(counts.items())),'C_major_triad_collections':collections_for((0,4,7))}

def translate_workflow(initial,anchor,steps,profile,contract):
    c=Counter();a=anchor;abs0=tuple(initial);resident=abs0
    if profile=='local': resident=tuple(own.decode_point(s,a,0,'absolute',c) for s in abs0)
    for d in steps:
        a+=d;c['anchor_updates']+=1
        if profile=='eager_absolute':
            resident=tuple(s+d for s in resident);c['resident_note_updates']+=len(resident)
    if profile=='eager_absolute':
        absolute=resident
        local=tuple(own.decode_point(s,a,0,'absolute',c) for s in resident) if contract in ('local','both') else None
    elif profile=='local':
        local=resident
        absolute=tuple(own.encode_point(p,a,0,'absolute',c) for p in resident) if contract in ('absolute','both') else None
    elif profile=='deferred_absolute':
        local=tuple(own.decode_point(s,anchor,0,'absolute',c) for s in abs0) if contract in ('local','both') else None
        if contract in ('absolute','both'):
            shift=a-anchor;c['shift_derivations']+=1
            absolute=tuple(s+shift for s in abs0);c['resident_note_updates']+=len(abs0)
        else:absolute=None
    else:raise ValueError(profile)
    return (a,local if contract!='absolute' else None,absolute if contract!='local' else None),c

def frame_census():
    totals={};rows=[]
    for a,p,n,length,seq in product(range(12),range(12),(1,3,6,12),(1,4,12),((1,-2,3),(5,0,-1))):
        initial=tuple(a+p+3*j for j in range(n));steps=tuple(seq[j%3] for j in range(length))
        final_a=a+sum(steps);loc=tuple(s-a for s in initial);abs_end=tuple(s+sum(steps) for s in initial)
        for contract in ('local','absolute','both'):
            oracle=(final_a,loc if contract!='absolute' else None,abs_end if contract!='local' else None)
            for profile in ('eager_absolute','local','deferred_absolute'):
                result,c=translate_workflow(initial,a,steps,profile,contract);assert result==oracle
                key=(contract,profile,length);totals.setdefault(key,Counter()).update(c);totals[key]['cases']+=1
    for (contract,profile,length),c in sorted(totals.items()):
        rows.append({'contract':contract,'profile':profile,'steps':length,**{k:c[k] for k in ('cases','anchor_updates','resident_note_updates','frame_additions','shift_derivations')},'noncommon_add_sub':sum(c[k] for k in ('resident_note_updates','frame_additions','shift_derivations'))})
    return rows

def write_csv(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def main(out):
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    contexts,cs=context_census();fr=frame_census()
    result={'scope':'source-derived replicas; upstream not executed','interval':interval_census(),'spelling':spelled_census(),'context':cs,'frame':fr,'spelling_sequences':spelled_sequence_census()}
    write_csv(out/'prismriver_spelling_sequences_v0_62.csv',result['spelling_sequences']);write_csv(out/'prismriver_context_v0_62.csv',contexts);write_csv(out/'prismriver_frames_v0_62.csv',fr)
    (out/'prismriver_comparison_v0_62.json').write_text(json.dumps(result,indent=2)+'\n')
    return result
if __name__=='__main__':main(Path(__file__).resolve().parents[1]/'results')
