"""A transparent coverage model, not a census of musicians' actual actions."""
from itertools import product
from pathlib import Path
import csv, json, math

REMEDIES = ('roman', 'nashville', 'solfa', 'six_based', 'batch', 'normalized', 'retain_frame', 'lazy_modal')
LAND = (0,2,4,5,7,9,11)

def workloads():
    for kind, h, k, n, uniform in product(('chord','melody'), range(7), range(7), (2,4,8), (False,True)):
        if h != k:
            yield kind,h,k,n,uniform

def ledger(w):
    kind,h,k,n,uniform = w
    # All atoms represent overhead in the deliberately materialized / round-trip baseline.
    # Separate identifiers prevent double credit for overlapping remedies.
    atoms = {f'L{i}' for i in range(7)} | {f'O{i}' for i in range(n-1)} | {f'F{i}' for i in range(2*(n-1))}
    rel = {a for a in atoms if a.startswith('F')}
    ords = {a for a in atoms if a.startswith('O')}
    labels = {a for a in atoms if a.startswith('L')}
    masks = {
        'roman': rel if kind == 'chord' else set(),
        'nashville': rel if kind == 'chord' else set(),
        'solfa': rel if kind == 'melody' else set(),
        'six_based': labels if {h,k} == {0,5} else set(),
        'batch': {f'O{i}' for i in range(n-2)} if uniform else set(),
        'normalized': ords,
        'retain_frame': rel,
        'lazy_modal': labels,
    }
    return atoms, masks

def coverage(atoms,masks,selected):
    union=set().union(*(masks[r] for r in selected))
    assert union <= atoms
    return len(union),len(atoms-union),sum(len(masks[r]) for r in selected)-len(union)

def subsets():
    for flags in product((False,True),repeat=len(REMEDIES)):
        yield tuple(r for r,b in zip(REMEDIES,flags) if b)

def checks(flags):
    for i, b in enumerate(flags,1):
        if b: return i
    return len(flags)

def mode_bucket(m):
    return LAND[(m+2)%7] - LAND[m] + (12 if m+2>=7 else 0) == 4

def modal_scale(m):
    return tuple((LAND[(m+i)%7]-LAND[m])%12 for i in range(7))

def rooted_progression(h, roots):
    return tuple((p-h)%7+1 for p in roots)

def unroot(h, degrees):
    return tuple((h+d-1)%7 for d in degrees)

def results():
    ws=list(workloads()); profiles=list(subsets()); rows=[]
    for w in ws:
        atoms,masks=ledger(w)
        for sel in profiles:
            gone,left,overlap=coverage(atoms,masks,sel)
            rows.append(dict(kind=w[0],home=w[1],new_home=w[2],length=w[3],uniform=int(w[4]),
                profile='+'.join(sel) or 'none',original=len(atoms),removed=gone,residual=left,overlap=overlap,
                residual_ordinal=sum(a[0] in 'LO' for a in atoms-set().union(*(masks[r] for r in sel))),
                residual_frame=sum(a[0]=='F' for a in atoms-set().union(*(masks[r] for r in sel)))))
    total=sum(r['original'] for r in rows if r['profile']=='none')
    singles={r:sum(x['removed'] for x in rows if x['profile']==r) for r in REMEDIES}
    cumulative=[]
    for i in range(len(REMEDIES)+1):
        key='+'.join(REMEDIES[:i]) or 'none'
        rr=[r for r in rows if r['profile']==key]
        cumulative.append(dict(profile=key,removed=sum(x['removed'] for x in rr),residual=sum(x['residual'] for x in rr),overlap=sum(x['overlap'] for x in rr)))
    # Separate explicit dispatcher for a relative-display choice. Task kind already known.
    # Roman and Nashville are alternative chord displays; solfa is a melody display.
    # First-match costs depend on preference order; direct task-tag dispatch is an optimized control.
    dispatch={}
    for order in [('roman','nashville','solfa'),('solfa','roman','nashville')]:
        dispatch['>'.join(order)]=sum(checks([w[0]==('melody' if r=='solfa' else 'chord') for r in order]) for w in ws)
    dispatch['direct_tag_one_test']=len(ws)
    # A preselected presentation (both systems may use) has no runtime predicate checks.
    dispatch['preselected']=0
    bucket_counts=[sum(mode_bucket(m)==b for m in range(7)) for b in (True,False)]
    return rows,dict(workloads=len(ws),profiles=len(profiles),ledger_records=len(rows),original_overhead=total,
        original_ordinal=sum(len({a for a in ledger(w)[0] if a[0] in 'LO'}) for w in ws),
        original_frame=sum(len({a for a in ledger(w)[0] if a[0]=='F'}) for w in ws),
        single_removals=singles,cumulative=cumulative,dispatcher_tests=dispatch,bucket_counts=bucket_counts,
        uniform_mode_entropy=math.log2(7),conditional_mode_entropy=sum(c/7*math.log2(c) for c in bucket_counts),
        shared_pattern_example={'explicit_slots':48,'pattern_plus_anchors':16,'both_relative_systems':16},
        status='illustrative coverage accounting; excludes remedy implementation costs, not an intrinsic-efficiency percentage')

def main():
    rows,s=results(); out=Path(__file__).resolve().parents[1]/'results'; out.mkdir(exist_ok=True)
    with (out/'compression_ledger_v0_50.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys()); writer.writeheader();writer.writerows(rows)
    (out/'compression_ledger_v0_50.json').write_text(json.dumps(s,indent=2)+'\n')
    print(json.dumps(s,indent=2))
if __name__=='__main__': main()
