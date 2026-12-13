"""Scoped native-input/local-output and requested-view adapter audit.
Numeric projections, NOT full Roman/Nashville/solfege notation grammars.
The same observations are returned by every profile. No learning-time claim.
"""
from collections import Counter
from itertools import product, combinations
from pathlib import Path
import csv,json

LAND=(0,2,4,5,7,9,11)
# Hypothetical interface policy, not a claim about mandatory practice.
# family, point view, distance field convention
TASKS=(('roman','tonic','inclusive'),('nashville','collection','signed'),
       ('do_solfege','tonic','signed'),('la_solfege','collection','signed'),
       ('absolute_chord','absolute','inclusive'),('fretboard','absolute','signed'),
       ('figured_intervals','collection','inclusive'),('modal_map','collection','signed'))
PROFILES=('siloed','factored','native','retained_local')
CONTRACTS=('local','requested_view')
COMMON={'registered_point','declared_anchor','declared_home','signed_displacement',
        'apply_displacement','collection_membership'}

def view_for(task,profile,contract):
    if contract=='requested_view' or profile in ('siloed','factored'): return task[1:]
    return ('collection','signed')

def encode_point(p,a,h,view,c):
    if view=='absolute': c['frame_additions']+=1;return p+a
    if view=='tonic': c['home_additions']+=1;return p-h
    return p

def decode_point(p,a,h,view,c):
    if view=='absolute': c['frame_additions']+=1;return p-a
    if view=='tonic': c['home_additions']+=1;return p+h
    return p

def encode_distance(d,kind,c):
    if kind=='inclusive':
        c['ordinal_predicates']+=1;c['ordinal_additions']+=1
        return d+1 if d>=0 else d-1
    return d

def decode_distance(d,kind,c):
    if kind=='inclusive':
        if d in (0,-1): raise ValueError('invalid signed inclusive label')
        c['ordinal_predicates']+=1;c['ordinal_additions']+=1
        return d-1 if d>0 else d+1
    return d

def execute(task,profile,contract,a,h,p,d):
    c=Counter();v,k=view_for(task,profile,contract)
    msg=(encode_point(p,a,h,v,c),encode_distance(d,k,c))
    pp=decode_point(msg[0],a,h,v,c);dd=decode_distance(msg[1],k,c)
    c['common_additions']+=1; q=pp+dd
    c['common_membership']+=1
    # The explicitly requested numeric message is observable too.
    obs=(pp,dd,q,q%12 in LAND,a,h,msg if contract=='requested_view' else None)
    return obs,c

def expected(task,contract,a,h,p,d):
    view,kind=task[1:]
    label={'absolute':p+a,'tonic':p-h,'collection':p}[view]
    length=(d+1 if d>=0 else d-1) if kind=='inclusive' else d
    return (p,d,p+d,(p+d)%12 in LAND,a,h,(label,length) if contract=='requested_view' else None)

# Explicit learning dependency DAG. Each rule is a named abstract operation,
# not a cognitive atom. Siloed copies intentionally model unshared instruction.
def graph(profile,contract,active):
    factored=(contract=='requested_view' or profile=='factored')
    native=(contract=='local' and profile in ('native','retained_local'))
    g={r:set() for r in COMMON}
    g['apply_displacement']={'registered_point','signed_displacement'}
    g['collection_membership']={'registered_point','declared_anchor'}
    roots={'apply_displacement','collection_membership','declared_home'}
    if not active:return g,set()
    for task in active:
        name=task[0];view,kind=view_for(task,profile,contract)
        deps=set()
        for rule,base in ((f'{view}_encode',{'registered_point'}),(f'{view}_decode',{'registered_point'}),
                          (f'{kind}_encode',{'signed_displacement'}),(f'{kind}_decode',{'signed_displacement'})):
            # identity / native operations are already in the common foundation
            if rule.startswith(('collection_','signed_')): continue
            if rule.startswith('absolute_'):base=base|{'declared_anchor'}
            if rule.startswith('tonic_'):base=base|{'declared_home'}
            key=rule if factored else name+':'+rule
            g[key]=base;deps.add(key)
        if not native:
            # One explicit task->interface association, separate from math rules.
            g['route:'+name]=deps;roots.add('route:'+name)
    return g,roots

def closure(g,roots):
    done=set();todo=list(roots)
    while todo:
        r=todo.pop()
        if r not in done:done.add(r);todo.extend(g[r])
    return done

def knowledge(profile,contract,active):
    g,roots=graph(profile,contract,active);seen=closure(g,roots)
    return {'common':len(seen&COMMON),'adapter_rules':sum(r not in COMMON and not r.startswith('route:') for r in seen),
            'route_associations':sum(r.startswith('route:') for r in seen),'dependency_edges':sum(len(g[r]) for r in seen),
            'total_nodes':len(seen)}

def census():
    rows=[]; cases=0
    for task in TASKS:
        sums={(p,c):Counter() for p,c in product(PROFILES,CONTRACTS)}
        for a,h,p,d in product(range(12),LAND,range(12),(-4,0,7)):
            cases+=1
            for profile,contract in sums:
                obs,c=execute(task,profile,contract,a,h,p,d)
                assert obs==expected(task,contract,a,h,p,d)
                sums[profile,contract].update(c);sums[profile,contract]['cases']+=1
        for (profile,contract),counts in sums.items():rows.append(dict(task=task[0],profile=profile,contract=contract,**counts))
    return cases,rows

def subsets():
    for size in range(len(TASKS)+1):
        for tasks in combinations(TASKS,size):
            for profile,contract in product(PROFILES,CONTRACTS):
                yield dict(tasks=';'.join(t[0] for t in tasks),size=size,profile=profile,contract=contract,**knowledge(profile,contract,tasks))

def dispatch(active,order):
    # First-match tests against task tag. Direct table = one lookup (not predicate).
    checks=0
    for t in active:
        for candidate in order:
            checks+=1
            if candidate==t:break
        else:raise ValueError('unknown task')
    return checks

def summarize():
    cases,rows=census(); totals={}
    for row in rows:
        key=row['profile']+'/'+row['contract'];c=totals.setdefault(key,Counter())
        c.update({k:v for k,v in row.items() if isinstance(v,int)})
    names=[t[0] for t in TASKS]; per_family=cases//len(TASKS)
    k={p+'/'+c:knowledge(p,c,TASKS) for p,c in product(PROFILES,CONTRACTS)}
    # All ordered distinct interface transitions; count actual view differences,
    # not execution overhead. Native transitions are not output changes.
    transitions={}
    for p,c in product(PROFILES,CONTRACTS):
        transitions[p+'/'+c]=sum(view_for(x,p,c)!=view_for(y,p,c) for x,y in product(TASKS,repeat=2) if x!=y)
    return {'cases':cases,'executions':cases*len(PROFILES)*len(CONTRACTS),'totals':totals,'knowledge':k,
            'ordered_distinct_task_pairs':56,'numeric_interface_changes':transitions,
            'dispatcher':{'linear_predicates':dispatch(names,names)*per_family,'direct_lookups':cases,'preselected_runtime_selection':0},
            'subset_rows':2**len(TASKS)*len(PROFILES)*len(CONTRACTS)},rows

def write_csv(path,rows):
    rows=list(rows);fields=list(dict.fromkeys(k for r in rows for k in r))
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)

def main():
    out=Path(__file__).resolve().parents[1]/'results';out.mkdir(exist_ok=True)
    s,rows=summarize();write_csv(out/'remedy_execution_v0_57.csv',rows)
    write_csv(out/'remedy_knowledge_subsets_v0_57.csv',subsets())
    g=[]
    for p,c in product(PROFILES,CONTRACTS):
        graph_,r=graph(p,c,TASKS)
        for node in sorted(closure(graph_,r)):
            g.append(dict(profile=p,contract=c,node=node,prerequisites=';'.join(sorted(graph_[node]))))
    write_csv(out/'remedy_rule_dependencies_v0_57.csv',g)
    (out/'remedy_knowledge_v0_57.json').write_text(json.dumps(s,indent=2)+'\n')
    print(json.dumps(s,indent=2))
if __name__=='__main__':main()
