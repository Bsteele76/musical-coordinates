"""Bounded harmonic-function compression audit. No empirical tonal classifier.
Only the Ionian home uses a sourced pedagogical default. Other homes rotate
that partition mechanically to stress-test identity, not infer modal syntax.
"""
import csv, json, math
from collections import Counter
from itertools import product
from pathlib import Path

LAND=(0,2,4,5,7,9,11)
BUCKETS={3:((0,2,5),(1,3),(4,6)),4:((0,),(2,5),(1,3),(4,6))}
LABELS={3:('T','P','D'),4:('T','L','P','D')}
CLASS={k:{d:f for f,group in enumerate(v) for d in group} for k,v in BUCKETS.items()}
RANK={k:{d:i for group in v for i,d in enumerate(group)} for k,v in BUCKETS.items()}


def degree(p,h): return (p-h)%7

def recover(d,h): return (d+h)%7

# Built once per partition; cold setup is reported separately per comparison.
INDEX={k:{(h,p):CLASS[k][degree(p,h)] for h,p in product(range(7),repeat=2)} for k in (3,4)}

def encode(d,k): return CLASS[k][d],RANK[k][d]

def decode(code,k):
    f,r=code
    if not 0<=f<k or not 0<=r<len(BUCKETS[k][f]): raise ValueError('invalid code')
    return BUCKETS[k][f][r]

def triad(a,p):
    return tuple(a+LAND[(p+s)%7]+12*((p+s)//7) for s in (0,2,4))

def bits(n): return (n-1).bit_length()

def context_role(d,inv,nxt):
    # Two explicitly sourced classroom examples, not exhaustive analysis.
    if d==0 and inv==2 and nxt==4: return 'D'
    if d==3 and nxt==0: return 'L'
    return LABELS[4][CLASS[4][d]]

def census():
    out=[]; fibres=[]
    for k in (3,4):
        for n in (1,2,4):
            c=Counter(); direct=func=refine=0
            for ds in product(range(7),repeat=n):
                fs=tuple(CLASS[k][d] for d in ds)
                cs=tuple(encode(d,k) for d in ds)
                assert tuple(decode(x,k) for x in cs)==ds
                c[fs]+=1
                direct+=3*n; func+=bits(k)*n
                refine+=sum(bits(len(BUCKETS[k][f])) for f in fs)
            assert all(v==math.prod(len(BUCKETS[k][f]) for f in fs) for fs,v in c.items())
            total=7**n
            cond=sum(v*math.log2(v) for v in c.values())/total
            out.append(dict(buckets=k,length=n,root_sequences=total,function_messages=len(c),ambiguous_messages=sum(v>1 for v in c.values()),unique_root_sequences=sum(v for v in c.values() if v==1),max_fibre=max(c.values()),conditional_entropy_bits=cond,direct_bits_total=direct,function_bits_total=func,residual_bits_total=refine,lossless_bits_total=func+refine))
            for fs,v in sorted(c.items()): fibres.append(dict(buckets=k,length=n,message=''.join(LABELS[k][f] for f in fs),root_sequences=v))
    return out,fibres

def home_census():
    rows=[]
    for k,a,h,j in product((3,4),range(12),range(7),range(7)):
        if h==j: continue
        changed=0
        for p in range(7):
            d,e=degree(p,h),degree(p,j)
            assert d!=e and recover(d,h)==recover(e,j)==p
            assert triad(a,p)==triad(a,recover(e,j))
            changed+=CLASS[k][d]!=CLASS[k][e]
        rows.append(dict(buckets=k,anchor=a,from_home=h,to_home=j,root_events=7,permanent_relabels=0,degree_relabels=7,function_changes=changed))
    return rows

def role_search():
    rows=[]
    for k in (3,4):
        # Compare two algorithms returning all exact root sequences consistent
        # with a requested four-stage function message, not a unique reconstruction.
        for fs in product(range(k),repeat=4):
            want=[]; comparisons=0
            for ds in product(range(7),repeat=4):
                ok=True
                for d,f in zip(ds,fs):
                    comparisons+=1
                    if CLASS[k][d]!=f: ok=False;break
                if ok: want.append(ds)
            got=list(product(*(BUCKETS[k][f] for f in fs)))
            assert want==got
            rows.append(dict(buckets=k,message=''.join(LABELS[k][f] for f in fs),candidates_examined=7**4,classification_comparisons=comparisons,indexed_bucket_reads=4,outputs=len(got)))
    return rows

def workflow(k,a,roots,homes,policy,contract):
    """Sixteen stages: function query then exact-root handoff for each event
    when exact requested. All policies receive p and h; counters are disjoint.
    Function-only contract skips exact output. Exact policy stores either
    (f,rank) or retains p, never guesses from f. The table is an optional
    reusable 49-entry index, setup charged separately at census level.
    """
    c=Counter(); observations=[]
    table=INDEX[k] if policy=='retained_index' else None
    for p,h in zip(roots,homes):
        if policy=='retained_index':
            f=table[h,p]; c['indexed_function_reads']+=1
        else:
            d=degree(p,h);c['subtract']+=1;c['modulo']+=1
            f=CLASS[k][d];c['function_reads']+=1
        q=None
        if contract=='exact':
            if policy=='function_residual':
                r=RANK[k][d];c['rank_reads']+=1
                dd=decode((f,r),k);c['inverse_reads']+=1
                q=recover(dd,h);c['add']+=1;c['modulo']+=1
            elif policy=='degree_relay':
                q=recover(d,h);c['add']+=1;c['modulo']+=1
            else: q=p
            assert q==p
            observations.append((f,q,triad(a,q)))
        else: observations.append((f,))
    return observations,c

def workflow_census():
    # 12 anchors × 7 starting roots × 7 initial homes × 2 schedules × 2 partitions
    policies=('function_residual','degree_relay','retained_root','retained_index','conventional_retained')
    rows=[]
    for k,contract,schedule in product((3,4),('function','exact'),('fixed','rotating')):
        totals={p:Counter() for p in policies}; sessions=0
        for a,r,h in product(range(12),range(7),range(7)):
            roots=tuple((r+s)%7 for s in (0,3,4,0,5,1,4,0))
            homes=tuple(h if schedule=='fixed' else (h+i)%7 for i in range(8))
            expected=[(CLASS[k][degree(p,j)],p,triad(a,p)) if contract=='exact' else (CLASS[k][degree(p,j)],) for p,j in zip(roots,homes)]
            for policy in policies:
                obs,c=workflow(k,a,roots,homes,policy,contract)
                assert obs==expected
                totals[policy].update(c)
            sessions+=1
        for policy,c in totals.items():
            setup=49 if policy=='retained_index' else 0
            rows.append(dict(buckets=k,contract=contract,home_schedule=schedule,policy=policy,sessions=sessions,events=8*sessions,subtract=c['subtract'],add=c['add'],modulo=c['modulo'],runtime_arithmetic=c['subtract']+c['add']+c['modulo'],function_reads=c['function_reads'],rank_reads=c['rank_reads'],inverse_reads=c['inverse_reads'],indexed_function_reads=c['indexed_function_reads'],extra_index_entries=setup,index_setup_arithmetic=2*setup,index_setup_function_reads=setup))
    return rows

def context_examples():
    out=[]
    for name,p,inv,nxt in [('IV-I',3,0,0),('IV-V',3,0,4),('I64-V',0,2,4),('I-V',0,0,4)]:
        out.append(dict(example=name,root=p,inversion=inv,next_root=nxt,default=LABELS[4][CLASS[4][p]],context_label=context_role(p,inv,nxt)))
    return out

def write_csv(path,rows):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader();w.writerows(rows)

def main():
    dest=Path(__file__).resolve().parents[1]/'results';dest.mkdir(exist_ok=True)
    summary,fibres=census();homes=home_census();search=role_search();work=workflow_census();examples=context_examples()
    for name,rows in [('function_fibres',fibres),('function_home_changes',homes),('function_search',search),('function_workflows',work),('function_context_examples',examples)]:write_csv(dest/(name+'_v0_63.csv'),rows)
    result=dict(scope='Pedagogical Ionian defaults; other homes are mechanical rotation controls, not a claim about modal harmonic practice.',compression=summary,home_summary={str(k):{key:sum(r[key] for r in homes if r['buckets']==k) for key in ('root_events','permanent_relabels','degree_relabels','function_changes')} for k in (3,4)},search_messages=len(search),search_candidates=sum(r['candidates_examined'] for r in search),search_outputs=sum(r['outputs'] for r in search),search_comparisons=sum(r['classification_comparisons'] for r in search),indexed_bucket_reads=sum(r['indexed_bucket_reads'] for r in search),workflow_profile_sessions=sum(r['sessions'] for r in work),workflow_profile_events=sum(r['events'] for r in work),context_examples=examples)
    (dest/'harmonic_function_v0_63.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

if __name__=='__main__':main()
