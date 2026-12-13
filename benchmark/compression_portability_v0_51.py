"""Executable expression experiment matching V51. Counts logical primitives,
not Python runtime. Required observations are explicit expression outputs."""
from itertools import product
from pathlib import Path
from collections import Counter
import csv, json

POLICIES = tuple(product((False, True), repeat=3)) # ordinal, frame, shared
NONE=(False,False,False)
OPS=('add','encode','decode','enter','exit')

def encode(x): return x-1 if x<0 else x+1

def decode(x): return x+1 if x<0 else x-1

def evaluate(e, c):
    op=e[0]
    if op=='value': return e[1]
    x=evaluate(e[1],c)
    if op=='move': c['add']+=1; return x+e[2]
    if op=='ordinal': c['encode']+=1; c['decode']+=1; return decode(encode(x))
    if op=='frame': c['enter']+=1; c['exit']+=1; return x+e[2]-e[3]
    if op=='output': c['encode']+=1; return encode(x)
    raise ValueError(op)

def rewrite(e,p,visits=None):
    if visits is not None: visits[0]+=1
    op=e[0]
    if op=='value': return e
    child=rewrite(e[1],p,visits)
    if op=='ordinal' and p[0]: return child
    if op=='frame' and p[1] and e[2]==e[3]: return child
    if op=='move' and p[2] and e[2]==0: return child
    return (op,child,*e[2:])

def join(p,q): return tuple(a or b for a,b in zip(p,q))

def run(es,p):
    c=Counter(); out=tuple(evaluate(rewrite(e,p),c) for e in es)
    return out, tuple(c[k] for k in OPS)

def workloads():
    # Start, shift, two signed moves, distinct/equal anchors and output request.
    # Both endpoints observed in order; no hidden dependence or cache reuse.
    for x,a,d,k,unequal,output in product((-12,0,12),range(12),(-7,0,7),(-2,0,2),(False,True),(False,True)):
        e=('value',x)
        first=('frame',('ordinal',('move',e,d)),a,a+int(unequal))
        second=('ordinal',('frame',('move',first,k),a,a))
        es=(first,('output',second) if output else second)
        yield (x,a,d,k,unequal,output), es

def rows():
    for i,(task,es) in enumerate(workloads()):
        ref,base=run(es,NONE)
        for p in POLICIES:
            got,counts=run(es,p)
            assert got==ref
            full=run(es,(True,True,p[2]))[1]
            assert all(a<=b<=c for a,b,c in zip(full,counts,base))
            # Category-specific credits inferred from actual evaluation counters.
            credits=tuple(a-b for a,b in zip(base,counts))
            yield dict(task=i,start=task[0],anchor=task[1],move1=task[2],move2=task[3],unequal=task[4],required_ordinal_output=task[5],policy=''.join(str(int(v)) for v in p),obs1=got[0],obs2=got[1],**dict(zip(OPS,counts)),ordinal_credit=credits[1]+credits[2],frame_credit=credits[3]+credits[4],independent_credit=credits[0],total=sum(counts))

def main():
    dest=Path(__file__).resolve().parents[1]/'results'; dest.mkdir(exist_ok=True)
    totals={''.join(str(int(v)) for v in p):Counter() for p in POLICIES}
    comparisons=Counter(); comparisons_shared=Counter(); asym=Counter(); n=0
    with (dest/'compression_portability_v0_51.csv').open('w',newline='') as f:
        writer=None
        for r in rows():
            if writer is None: writer=csv.DictWriter(f,fieldnames=r.keys()); writer.writeheader()
            writer.writerow(r); n+=1
            t=totals[r['policy']]; t.update({k:r[k] for k in (*OPS,'ordinal_credit','frame_credit','independent_credit','total')})
    def tally(c,a,b): c['win' if a<b else 'tie' if a==b else 'loss']+=1
    for _,es in workloads():
        tally(comparisons,sum(run(es,(True,True,False))[1]),sum(run(es,NONE)[1]))
        tally(comparisons_shared,sum(run(es,(True,True,True))[1]),sum(run(es,(False,False,True))[1]))
        # Asymmetric privileges can reverse a comparison in the explicit witness below.
        tally(asym,sum(run(es,(True,True,False))[1]),sum(run(es,(False,False,True))[1]))
    # Actual traversal counts for three separate passes versus a fused pass.
    scan=Counter()
    for _,es in workloads():
        for e in es:
            separate=[0]; fused=[0]; t=e
            for p in ((True,False,False),(False,True,False),(False,False,True)):
                t=rewrite(t,p,separate)
            assert t==rewrite(e,(True,True,True),fused)
            scan.update(separate_node_visits=separate[0],fused_node_visits=fused[0])
    witness=(('move',('value',4),0),)
    result=dict(tasks=n//len(POLICIES),policies=len(POLICIES),records=n,counts=totals,corrected_vs_raw=comparisons,matched_shared=comparisons_shared,asymmetric_on_workload=asym,compiler_traversal=scan,asymmetric_witness=dict(old_shared=sum(run(witness,(False,False,True))[1]),new_no_shared=sum(run(witness,(True,True,False))[1])))
    (dest/'compression_portability_v0_51.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
