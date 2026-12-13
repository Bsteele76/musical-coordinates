"""Equivalent-information classifier transport; synthetic task-domain probes.
No human emotion inference. Reuses verified v0.57 codecs and v0.63 classroom rules.
Counters represent distinct logical resources, not elapsed time or cognitive load.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import csv,json
import remedy_knowledge_v0_57 as codec
import harmonic_function_v0_63 as hf
LAND=hf.LAND
TASKS=(('melody','collection','signed'),('harmony','tonic','inclusive'),('construction','absolute','inclusive'),('instrument','absolute','signed'))
PROFILES=('siloed','factored','native','conventional_local','factored_cached','native_cached','conventional_cached')
CONTRACTS=('local','required_view')
RESOURCES=('adapter_arithmetic','adapter_predicates','classifier_calls','cache_reads','cache_writes','peak_session_entries','adapter_rules','route_associations')
# Each task requests the same descriptors, so the experiment isolates reuse.
# An annotation is supplied by a human/author, never inferred from geometry.
def classify(p,h,d,inv,nxt):
    root=LAND.index(p); home=LAND.index(h)
    notes=hf.triad(0,root)
    return (d,tuple(n-notes[0] for n in notes),hf.CLASS[4][hf.degree(root,home)],hf.context_role(hf.degree(root,home),inv,hf.degree(nxt,home)))

def encode(p,a,h,d,view,kind,c):
    return codec.encode_point(p,a,h,view,c),codec.encode_distance(d,kind,c)
def decode(msg,a,h,view,kind,c):
    return codec.decode_point(msg[0],a,h,view,c),codec.decode_distance(msg[1],kind,c)

def session(state,profile,contract):
    a,root,home,d,inv,nxt,annotation=state;p,h=LAND[root],LAND[home]
    forced=profile in ('siloed','factored','factored_cached')
    cached=profile.endswith('_cached')
    cache={}; c=Counter(); obs=[]
    for task,view,kind in TASKS:
        msg=None; pp,dd=p,d
        if forced or contract=='required_view': msg=encode(p,a,h,d,view,kind,c)
        if forced: pp,dd=decode(msg,a,h,view,kind,c)
        key=(pp,h,dd,inv,nxt)
        if cached:
            c['cache_reads']+=1
            if key not in cache:
                cache[key]=classify(*key);c['classifier_calls']+=1;c['cache_writes']+=1
            desc=cache[key]
        else:
            desc=classify(*key);c['classifier_calls']+=1
        obs.append((root,home,pp,dd,desc,annotation,msg if contract=='required_view' else None))
    c['peak_session_entries']=len(cache)
    c['adapter_arithmetic']=sum(c[k] for k in ('frame_additions','home_additions','ordinal_additions'))
    c['adapter_predicates']=c['ordinal_predicates']
    return tuple(obs),c

def rules(profile,contract):
    forced=profile in ('siloed','factored','factored_cached')
    if not forced and contract=='local':return 0,0
    names=[];routes=0
    for task,view,kind in TASKS:
        tags=[]
        if view!='collection':tags.append(view)
        if kind!='signed':tags.append(kind)
        if tags:routes+=1
        for tag in tags:
            for direction in (('encode','decode') if forced else ('encode',)):
                names.append((task if profile=='siloed' else '',tag,direction))
    return len(set(names)),routes

def states():
    # 7,056 geometry/context states. Both annotations tested on each geometry.
    for a,p,h,d,inv,step in product(range(12),range(7),range(7),(-4,0,7),(0,2),(0,4)):
        for annotation in ('author:A','author:B'):
            yield a,p,h,d,inv,(h+step)%7,annotation

def census():
    totals={(p,c):Counter() for p,c in product(PROFILES,CONTRACTS)}
    n=0
    for st in states():
        n+=1
        for contract in CONTRACTS:
            expected,_=session(st,'native',contract)
            for profile in PROFILES:
                obs,c=session(st,profile,contract)
                assert obs==expected,(st,profile,contract)
                t=totals[profile,contract]
                for k,v in c.items():
                    if k=='peak_session_entries':t[k]=max(t[k],v)
                    else:t[k]+=v
    rows=[]
    for (p,c),t in totals.items():
        ar,route=rules(p,c)
        rows.append(dict(profile=p,contract=c,sessions=n,task_events=n*len(TASKS),**{k:t[k] for k in RESOURCES[:-2]},adapter_rules=ar,route_associations=route))
    return rows

# A permanent tag describes collection geography, NOT tonal function.
def tag(p):return (p,(LAND[(p+1)%7]-LAND[p])%12,tuple(n-hf.triad(0,p)[0] for n in hf.triad(0,p)))
def key(p,a,h,view):
    if view=='absolute':return (a+LAND[p])%12
    if view=='tonic':return (p-h)%7
    return p

def attachment_transition(a,h,b,j,view):
    old={key(p,a,h,view):tag(p) for p in range(7)}
    new={key(p,b,j,view):tag(p) for p in range(7)}
    rewrites=sum(key(p,a,h,view)!=key(p,b,j,view) for p in range(7))
    # Actual reassociation of keys; includes no charge for legitimate changes
    # in contextual roles. Rebuild only changed associations.
    kept={k:v for k,v in old.items() if k in new and new[k]==v}
    kept.update({k:v for k,v in new.items() if k not in kept})
    assert kept==new
    return rewrites

def attachment_census():
    rows=[]
    for change in ('home','anchor','both'):
        totals=Counter(); n=0
        for a,h in product(range(12),range(7)):
            for b,j in product(range(12) if change!='home' else (a,),range(7) if change!='anchor' else (h,)):
                if (change!='home' and a==b) or (change!='anchor' and h==j):continue
                n+=1
                for view in ('absolute','tonic','collection'):
                    totals[view]+=attachment_transition(a,h,b,j,view)
                totals['role_changes']+=sum(hf.CLASS[4][hf.degree(p,h)]!=hf.CLASS[4][hf.degree(p,j)] for p in range(7))
        for view in ('absolute','tonic','collection','lazy_conventional'):
            rows.append(dict(change=change,view=view,transitions=n,associations=n*7,attachment_rewrites=totals[view],legitimate_role_changes=totals['role_changes'],resident_entries=7))
    return rows

# Independent explicit weights: sensitivity, NOT empirical estimates.
# Cache entries and rule inventory charged once per census profile; scope is fixed.
WEIGHTS={'arithmetic_only':(1,1,0,0,0,0,0,0),'equal_runtime':(1,1,1,1,1,0,0,0),
         'classification_expensive':(1,1,8,1,1,0,0,0),'cache_expensive':(1,1,1,6,6,100,0,0),
         'knowledge_weighted':(1,1,1,1,1,10,1000,1000),'storage_only':(0,0,0,0,0,1,0,0)}
def weighted(row,weights):return sum(row[k]*w for k,w in zip(RESOURCES,weights))
def sensitivity(rows):
    out=[]
    for contract,name in product(CONTRACTS,WEIGHTS):
        rr=[r for r in rows if r['contract']==contract]; w=WEIGHTS[name]
        costs=[weighted(r,w) for r in rr]; best=min(costs)
        for r,cost in zip(rr,costs):out.append(dict(contract=contract,weight_model=name,profile=r['profile'],weighted_cost=cost,best=cost==best,**dict(zip(('weight_'+k for k in RESOURCES),w))))
    return out

def dominates(a,b):return all(a[k]<=b[k] for k in RESOURCES) and any(a[k]<b[k] for k in RESOURCES)
def pareto(rows):
    return [dict(contract=r['contract'],profile=r['profile'],dominated_by=';'.join(s['profile'] for s in rows if s['contract']==r['contract'] and dominates(s,r))) for r in rows]

def main():
    dest=Path(__file__).resolve().parents[1]/'results';dest.mkdir(exist_ok=True)
    rows=census();attach=attachment_census();sens=sensitivity(rows);par=pareto(rows)
    for name,data in [('descriptive_workflows',rows),('descriptive_attachments',attach),('descriptive_sensitivity',sens),('descriptive_pareto',par)]:
        with (dest/f'{name}_v0_64.csv').open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=data[0].keys());w.writeheader();w.writerows(data)
    summary=dict(resources=RESOURCES,weights=WEIGHTS,workflows=rows,attachments=attach,pareto=par,session_executions=sum(r['sessions'] for r in rows),task_executions=sum(r['task_events'] for r in rows),notes='Numeric proxy views; common descriptor algorithms not expanded into primitive operations. Counts are logical resources. No cognitive estimates.')
    (dest/'descriptive_knowledge_v0_64.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
