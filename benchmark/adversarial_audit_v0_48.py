"""Adversarial extensions to V47. No third-party dependencies.
Weighted optimum over an explicitly finite policy family, not all algorithms.
"""
from dataclasses import dataclass, asdict, fields
from itertools import product
from pathlib import Path
from collections import Counter
import csv, json
import architectural_dominance_v0_47 as v

FRAMES=('star','planet')
@dataclass
class Cost:
    merge:int=0
    correction:int=0
    decode:int=0
    local:int=0
    shortcut:int=0
    switches:int=0
    output_conversions:int=0
    observations:int=0
    sign_tests:int=0
    cache_reads:int=0
    cache_writes:int=0
    cache_entries:int=0
    def __add__(self,o): return Cost(**{k:x+getattr(o,k) for k,x in vars(self).items()})
    def score(self,weights=None): return sum(x*(weights or {}).get(k,1) for k,x in vars(self).items())

def baseline(es,a,s,home,ordinal,pinned):
    trace,final,c=v.execute(es,a,s,home,ordinal,pinned)
    return trace,final,Cost(**asdict(c))

def choices(e):
    # Addition is orientation-independent; active/passive can be computed in
    # either frame, but in the noninvariant frame require a coordinate update.
    if e.kind in ('active','passive','chromatic') or e.fn=='add': return FRAMES
    return (v.required(e),)

def local_cost(e,f):
    return Cost(local=int(e.kind!='shortcut')+int(e.kind in ('active','passive') and f!=v.required(e)),
                shortcut=e.fee if e.kind=='shortcut' else 0,output_conversions=1,observations=1)

def schedule(es,home,flex=True,weights=None):
    """Exact shortest path over two single-view storage states. No dual cache."""
    dp={home:(0,())}
    for e in es:
        nxt={}
        for f in choices(e) if flex else (v.required(e),):
            local=local_cost(e,f).score(weights)
            nxt[f]=min((c+Cost(switches=int(p!=f)).score(weights)+local,path+(f,)) for p,(c,path) in dp.items())
        dp=nxt
    return min((c+Cost(switches=int(f!=home)).score(weights),path) for f,(c,path) in dp.items())

def group_value(values,ordinal,method):
    n=len(values); assert n
    if not ordinal:
        return sum(values),Cost(merge=n-1)
    labels=tuple(map(v.encode,values)) # pre-encoded inputs, same V47 contract
    if method=='direct':
        c=v.Counts(); result=v.displacement(values,True,c)
        return result,Cost(merge=c.merge,correction=c.correction,decode=c.decode)
    if method=='normalize':
        return sum(map(v.decode,labels)),Cost(merge=n-1,decode=n)
    if method=='bias':
        # Sum raw labels, sum signs, subtract the sign bias; charge the scan.
        return sum(labels)-sum(1 if x>0 else -1 for x in labels),Cost(merge=2*(n-1),correction=1,sign_tests=n)
    raise ValueError(method)

def choose_arithmetic(es,ordinal,weights=None):
    """Per whole program choose direct/normalized/bias, with/without memoization.
    For memoized groups count one lookup per use, a write and retained entry
    per distinct group. Key comparisons/hashing are abstract unit reads.
    """
    candidates=[]
    for method in ('direct','normalize','bias') if ordinal else ('direct',):
        for memo in (False,True):
            cache={}; c=Cost(); vals=[]
            for e in es:
                if e.kind!='group': vals.append(e.values[0]); continue
                key=tuple(map(v.encode,e.values)) if ordinal else e.values
                if memo:
                    c.cache_reads+=1
                    if key in cache: vals.append(cache[key]); continue
                d,work=group_value(e.values,ordinal,method); c=c+work; vals.append(d)
                if memo: cache[key]=d; c.cache_writes+=1; c.cache_entries+=1
            candidates.append((c.score(weights),method+('-memo' if memo else ''),vals,c))
    return min(candidates,key=lambda x:(x[0],x[1]))

def optimized(es,a,s,home,ordinal,weights=None):
    _,path=schedule(es,home,True,weights)
    _,method,ds,c=choose_arithmetic(es,ordinal,weights)
    frame=home; x=s if home=='star' else s-a; trace=[]
    for e,f,d in zip(es,path,ds):
        if f!=frame:
            x=a+x if f=='star' else x-a; frame=f; c.switches+=1
        c=c+local_cost(e,f)
        if e.kind=='active':
            a+=d
            if f=='star': x+=d
        elif e.kind=='passive':
            a+=d
            if f=='planet': x-=d
        elif e.kind=='chromatic': x+=d
        else: x=v.fn(e.fn,x,d)
        star,planet=(x,x-a) if f=='star' else (a+x,x)
        trace.append((a,star,planet,e.payload))
    if frame!=home:
        x=a+x if home=='star' else x-a; c.switches+=1
    return trace,(a,x if home=='star' else x+a),c,method,path

# Two short pitch reductions of public-domain works; not full scores.
# Register and section metadata are analyst-selected, not composer's intent.
ODE=[64,64,65,67,67,65,64,62,60,60,62,64,64,62,62]
BACH=[(60,64,67,72,76),(60,62,69,74,77),(59,62,67,74,77),(60,64,67,72,76)]

def passages():
    # Anchor and modal home remain explicit. Payload contains section and
    # voice order; Bach uses a five-note harmonic reduction of each bar.
    for name,sections in [('ode_to_joy_C_reduction',[ODE[:4],ODE[4:8],ODE[8:12],ODE[12:]]),('bach_BWV846_bars_1_4_reduction',BACH)]:
        for shift in (0,2,7,-12):
            a=60+shift; s=a; cur=s; es=[]
            for bar,notes in enumerate(sections):
                for i,n in enumerate(notes):
                    target=n+shift
                    es.append(v.Event('group','planet',(target-cur,),payload=(bar,i,1)))
                    cur=target
            yield name,shift,a,s,es
    # Original stress passage, E minor voicing held while collection changes.
    for shift in (0,2,7,-12):
        a=60+shift; s=64+shift; es=[]; cur=s
        for bar,anchor in enumerate((60,67,62,60)):
            d=anchor+shift-a
            if d: es.append(v.Event('passive',values=(d,),payload=(bar,-1,1)))
            a=anchor+shift
            for i,n in enumerate((64,67,71)):
                target=n+shift; es.append(v.Event('group','planet',(target-cur,),payload=(bar,i,1))); cur=target
        yield 'original_Em_reframing',shift,60+shift,s,es

def cases():
    for a,register,home,pattern,n in product(range(12),(-24,0,36),FRAMES,v.PATTERNS,(0,1,2,8,32)):
        yield 'synthetic',f'{pattern}:{n}:{a}:{register}:{home}',a,a+register+5,home,v.workload(pattern,n)
    for name,shift,a,s,es in passages():
        for home in FRAMES: yield 'passage',f'{name}:{shift}:{home}',a,s,home,es
    # Deliberate fusion and repeated-group cases.
    for n in (1,2,8,32,128):
        yield 'adversarial',f'chromatic_planet:{n}',60,64,'star',[v.Event('chromatic','planet',(4,))]*n
        yield 'adversarial',f'repeated_group:{n}',60,64,'star',[v.Event('group','planet',(2,-3,7),'snap')]*n

def census():
    rows=[]
    for kind,name,a,s,home,es in cases():
        ref=v.oracle(es,a,s)
        costs={}
        for label,o,p in [('A_fixed',True,True),('D_fixed',False,False)]:
            tr,final,c=baseline(es,a,s,home,o,p); assert (tr,final)==ref; costs[label]=c
        for label,o in [('A_best',True),('D_best',False)]:
            tr,final,c,method,path=optimized(es,a,s,home,o); assert (tr,final)==ref; costs[label]=c
            # cache policy / flexible schedule include the fixed retained
            # policy as a candidate, so target should never be worse than fixed D.
        assert costs['D_best'].score()<=costs['A_best'].score()
        assert costs['D_best'].score()<=costs['D_fixed'].score()
        for profile,c in costs.items():
            rows.append(dict(kind=kind,name=name,profile=profile,**asdict(c),total=c.score()))
    return rows

PROFILES=('A_fixed','D_fixed','A_best','D_best')

def summarize(rows):
    # The principal census contains only matched native inputs.
    assert all(r['profile'] in PROFILES for r in rows)
    result={}
    for kind in ('all','synthetic','passage','adversarial'):
        rs=[r for r in rows if kind=='all' or r['kind']==kind]
        blocks=[rs[i:i+4] for i in range(0,len(rs),4)]
        sums={p:sum(r['total'] for r in rs if r['profile']==p) for p in PROFILES}
        def compare(i,j):
            a=[b[i]['total']-b[j]['total'] for b in blocks]
            return dict(first_lower=sum(x<0 for x in a),tie=sum(x==0 for x in a),second_lower=sum(x>0 for x in a))
        result[kind]=dict(workloads=len(blocks),totals=sums,optimized_source_vs_fixed_target=compare(2,1),matched_optimized=compare(2,3))
    return result

if __name__=='__main__':
    rows=census(); stats=summarize(rows); out=Path(__file__).resolve().parents[1]/'results'; out.mkdir(exist_ok=True)
    with (out/'adversarial_audit_v0_48.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (out/'adversarial_audit_v0_48.json').write_text(json.dumps(stats,indent=2)+'\n'); print(json.dumps(stats,indent=2))
