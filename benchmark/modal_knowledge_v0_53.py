"""Exact finite diatonic model. Counts facts, observations and operations separately."""
from itertools import combinations
from functools import lru_cache
from pathlib import Path
from collections import Counter
import csv, json, math

NAMES = ('Ionian','Dorian','Phrygian','Lydian','Mixolydian','Aeolian','Locrian')
RING = (0,2,4,5,7,9,11)
# Six nonzero ascending within-octave tonic-relative interval slots, degrees 2..7.
FORMULAS = ((2,4,5,7,9,11),(2,3,5,7,9,10),(1,3,5,7,8,10),
            (2,4,6,7,9,11),(2,4,5,7,9,10),(2,3,5,7,8,10),(1,3,5,6,8,10))
# Indices 0..5 denote degrees 2..7. Patch payload is (slot, signed adjustment).
# Explicit base selector for each home; independent context labels not counted as facts.
BASE = (0,5,5,0,0,5,5)
PATCH = ((),((4,1),),((0,-1),),((2,1),),((5,-1),),(),((0,-1),(3,-1)))

def rotate(h):
    return tuple((RING[(h+d)%7]-RING[h])%12 for d in range(1,7))

def bucket_formula(h):
    row=list(FORMULAS[BASE[h]])
    for i,delta in PATCH[h]: row[i]+=delta
    return tuple(row)

def signature(h,ds): return tuple(FORMULAS[h][d] for d in ds)

def groups(ms,d):
    result={}
    for m in ms: result.setdefault(FORMULAS[m][d],[]).append(m)
    return tuple(tuple(v) for _,v in sorted(result.items()))

@lru_cache(None)
def optimal(ms):
    """Minimize sum of cue queries under uniform prior, then worst path, then cue index."""
    if len(ms)<=1: return (0,0,None)
    candidates=[]
    for d in range(6):
        g=groups(ms,d)
        if len(g)==1: continue
        sub=[optimal(v) for v in g]
        candidates.append((len(ms)+sum(t[0] for t in sub),1+max(t[1] for t in sub),d))
    return min(candidates)

def tree(ms, first=None):
    if len(ms)==1: return {'mode':NAMES[ms[0]]}
    d=optimal(ms)[2] if first is None else first
    return {'degree':d+2,'branches':{str(FORMULAS[g[0]][d]):tree(g) for g in groups(ms,d)}}

def recognize(h, first=None):
    ms=tuple(range(7)); depth=0
    while len(ms)>1:
        d=first if depth==0 and first is not None else optimal(ms)[2]
        ms=tuple(m for m in ms if FORMULAS[m][d]==FORMULAS[h][d]); depth+=1
    return ms[0],depth

def probe_rows():
    for n in range(7):
        for ds in combinations(range(6),n):
            counts=Counter(signature(m,ds) for m in range(7))
            for m in range(7):
                k=counts[signature(m,ds)]
                yield dict(degrees=' '.join(str(d+2) for d in ds),cue_count=n,mode=NAMES[m],
                           compatible_modes=k,unique=int(k==1),conditional_bits=math.log2(k))

def encoding_rows():
    for a in range(12):
        for h in range(7):
            # Pitch-class observation AND home pitch; anchor is given to each profile.
            home=(a+RING[h])%12
            for d in range(1,7):
                for model,row in [('explicit',FORMULAS[h]),('bucket',bucket_formula(h)),('rotation',rotate(h)),('conventional_rotation',rotate(h))]:
                    pc=(home+row[d-1])%12
                    assert pc==(a+RING[(h+d)%7])%12
                    yield dict(anchor=a,home=NAMES[h],degree=d+1,profile=model,interval=row[d-1],pitch_class=pc,home_pitch=home)

def summarize():
    probes=list(probe_rows()); enc=list(encoding_rows())
    assert all(rotate(h)==bucket_formula(h)==FORMULAS[h] for h in range(7))
    full=tuple(range(7)); forced={str(d+2):{'total_queries':sum(recognize(h,d)[1] for h in full),'worst':max(recognize(h,d)[1] for h in full),'tree':tree(full,d)} for d in range(6)}
    witnesses={str(d+2):[NAMES[i],NAMES[j]] for d in range(6) for i,j in combinations(full,2) if [k for k in range(6) if FORMULAS[i][k]!=FORMULAS[j][k]]==[d]}
    patches=sum(map(len,PATCH)); bucket_uncertainty=(3*math.log2(3)+4*math.log2(4))/7
    # Unit fact slots: explicit nonzero pitch values; bucket two rows + patch positions and signed values;
    # rotation six nonzero point values; base/home maps and algorithm are separate.
    return dict(encoding_records=len(enc),probe_records=len(probes),
      formulas=dict(zip(NAMES,FORMULAS)),patch_entries=patches,
      storage={'explicit_values':42,'bucket_values_and_deltas':12+patches,'bucket_patch_position_slots':patches,
               'bucket_numeric_payload_with_positions':12+2*patches,'bucket_base_selector_entries_if_tabulated':7,
               'ring_values':6,'conventional_rotation_values':6},
      bucket={'prior_bits':math.log2(7),'remaining_bits':bucket_uncertainty,'information_bits':math.log2(7)-bucket_uncertainty,
              'uncertainty_remaining_percent':100*bucket_uncertainty/math.log2(7)},
      adaptive={'optimal_total':optimal(full)[0],'optimal_worst':optimal(full)[1],'optimal_expected':optimal(full)[0]/7,
                'forced_first':forced,'optimal_tree':tree(full)},
      minimum_fixed_cues=min(r['cue_count'] for r in probes if r['unique'] and all(q['unique'] for q in probes if q['degrees']==r['degrees'])),
      omission_witnesses=witnesses,
      third_sixth_seventh={'compatible':{NAMES[h]:[NAMES[j] for j in full if signature(j,(1,4,5))==signature(h,(1,4,5))] for h in full}},
      identity={'distinct_home_pairs':42,'tonic_labels_changed':294,'collection_labels_changed':0,
                'ionian_aeolian_tonic_labels_changed':14,'ionian_aeolian_collection_labels_changed':0},
      scope='exact diatonic intervals, uniform modal prior, equal cue costs; no measured cognition; table entries are not bits or learning time')

def main():
    out=Path(__file__).resolve().parents[1]/'results'; out.mkdir(exist_ok=True)
    for name,rows in [('modal_knowledge_encodings_v0_53',list(encoding_rows())),('modal_knowledge_probes_v0_53',list(probe_rows()))]:
        with (out/(name+'.csv')).open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    summary=summarize(); (out/'modal_knowledge_v0_53.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8');print(json.dumps(summary,indent=2))
if __name__=='__main__': main()
