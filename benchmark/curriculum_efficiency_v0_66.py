"""Declared curriculum prerequisite model, not measured human learning.
Goals use v0.65 passage queries/edits and v0.64 descriptor transport.
Resource units are named curriculum entries; not minimum cognitive atoms.
"""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import csv,json
import representative_workloads_v0_65 as passage
import descriptive_knowledge_v0_64 as desc

TASKS=('melody','harmony','construction','guitar','staff','modal','editing','description')
PROFILES=('siloed','shared','preselected','native','retained_conventional','native_preselected')
CONTRACTS=('local','external')
# Same common rules and domain outcomes for all profiles. Forward and inverse
# transformations are separate lesson entries in the fine-grain inventory.
BASE={
 'math:registered':(), 'math:signed':(), 'math:anchor':(), 'math:home':(),
 'math:ordered':(), 'math:timing':(), 'math:mod12':('math:registered',),
 'math:collection':('math:mod12','math:anchor'),
 'math:distance':('math:registered','math:signed'),
 'math:apply':('math:registered','math:signed'),
 'math:abs_out':('math:anchor','math:apply'),
 'math:abs_in':('math:anchor','math:distance'),
 'math:home_out':('math:home','math:distance'),
 'math:home_in':('math:home','math:apply'),
 'domain:melodic_heads':('math:ordered',),
 'domain:melodic_intervals':('domain:melodic_heads','math:distance'),
 'domain:root_annotation':('math:ordered',),
 'domain:root_offsets':('domain:root_annotation','math:distance'),
 'domain:classroom_role':('math:home_out','math:collection','domain:root_annotation'),
 'domain:harmonic_query':('domain:classroom_role','math:mod12'),
 'domain:tuning':('math:registered',),
 'domain:fret_range':('domain:tuning','math:distance'),
 'domain:guitar_candidates':('domain:fret_range','math:abs_out'),
 'domain:rhythm_groups':('math:timing','math:ordered'),
 'domain:modal_membership':('math:collection','math:ordered'),
 'domain:active_transposition':('math:anchor','math:apply'),
 'domain:passive_reframe':('math:abs_out','math:abs_in'),
 'domain:change_home':('math:home','math:collection'),
 'domain:octave_edit':('math:apply','math:ordered'),
 'domain:author_annotation':(),
 'domain:descriptors':('domain:root_offsets','domain:classroom_role','domain:author_annotation'),
 'codec:inclusive_out':('math:signed',), 'codec:inclusive_in':('math:signed',),
}
GOALS={
 'melody':('domain:melodic_intervals',), 'harmony':('domain:harmonic_query',),
 'construction':('domain:root_offsets',), 'guitar':('domain:guitar_candidates',),
 'staff':('domain:rhythm_groups',), 'modal':('domain:modal_membership',),
 'editing':('domain:active_transposition','domain:passive_reframe','domain:change_home','domain:octave_edit'),
 'description':('domain:descriptors',),
}
# Forced relay interfaces are explicit policies, derived from the v65 schedule
# for the first six tasks. Editing/description are declared extension probes.
FORCED={
 'melody':('math:home_out','math:home_in','codec:inclusive_out','codec:inclusive_in'),
 'harmony':('math:home_out','math:home_in'),
 'construction':('math:abs_out','math:abs_in','codec:inclusive_out','codec:inclusive_in'),
 'guitar':('math:abs_out','math:abs_in'), 'staff':('math:abs_out','math:abs_in'),
 'modal':(), 'editing':('math:abs_out','math:abs_in','math:home_out','math:home_in'),
 'description':('math:abs_out','math:abs_in','codec:inclusive_out','codec:inclusive_in'),
}
# v65 required numeric outputs: inclusive distance for melody/construction,
# absolute staff pitch, tonic harmony; v64 description probe requires absolute
# point and inclusive distance. Others already return identical necessary views.
EXTERNAL={'melody':('codec:inclusive_out',),'harmony':('math:home_out',),
 'construction':('codec:inclusive_out',),'guitar':(), 'staff':('math:abs_out',),
 'modal':(), 'editing':('math:abs_out',),'description':('math:abs_out','codec:inclusive_out')}
CATEGORIES=('math','domain','codec','practice','route')

def graph(profile,contract):
    assert profile in PROFILES and contract in CONTRACTS
    g=dict(BASE); goals={}
    for t in TASKS:
        req=set(GOALS[t]); external=set(EXTERNAL[t]) if contract=='external' else set()
        req |= external
        if profile in ('siloed','shared','preselected'):
            req |= set(FORCED[t])
            if profile=='siloed':
                # Separately taught procedure associations, NOT new mathematical laws.
                for r in FORCED[t]:
                    key=f'practice:{t}/{r}';g[key]=(r,);req.add(key)
            if FORCED[t] and profile!='preselected':
                key='route:'+t;g[key]=tuple(FORCED[t]);req.add(key)
        elif external and profile!='native_preselected':
            # Required output choice is knowledge on both architectures, where
            # the learner is asked to choose the view, not a migration charge.
            key='route:'+t;g[key]=tuple(sorted(external));req.add(key)
        goals[t]=tuple(sorted(req))
    return g,goals

def closure(g,roots):
    seen=set();visiting=set()
    def visit(r):
        if r in seen:return
        if r in visiting:raise ValueError('cycle '+r)
        visiting.add(r)
        for d in g[r]:visit(d)
        visiting.remove(r);seen.add(r)
    for r in roots:visit(r)
    return frozenset(seen)

def required(profile,contract,active):
    g,goals=graph(profile,contract)
    return closure(g,(r for t in active for r in goals[t]))

def coarse(r):
    # Merge inverse operations into a single lesson when they are taught jointly.
    for a,b in [('math:abs_out','math:abs_frame'),('math:abs_in','math:abs_frame'),('math:home_out','math:home_frame'),('math:home_in','math:home_frame'),('codec:inclusive_out','codec:inclusive'),('codec:inclusive_in','codec:inclusive')]:
        r=r.replace(a,b)
    return r

def counts(s,granularity='fine'):
    if granularity=='coarse':s={coarse(r) for r in s}
    c=Counter(r.split(':')[0] for r in s)
    return {k:c[k] for k in CATEGORIES}|{'total':len(s)}

def masks(profile,contract,granularity='fine'):
    sets=[required(profile,contract,(t,)) for t in TASKS]
    if granularity=='coarse':sets=[frozenset(map(coarse,s)) for s in sets]
    ids={r:i for i,r in enumerate(sorted(set().union(*sets)))}
    return [sum(1<<ids[r] for r in s) for s in sets]

def sequence_stats(ms,order):
    seen=0;new=[];cumulative=[]
    for i in order:
        new.append((ms[i]&~seen).bit_count());seen|=ms[i];cumulative.append(seen.bit_count())
    return new,cumulative

def order_census(ms):
    # Sum cumulative exposures is an illustrative ordering proxy; not time.
    n=0;sum_first=0;sum_peak=0;lo=None;hi=None;best=None;worst=None
    for order in permutations(range(len(ms))):
        new,cum=sequence_stats(ms,order);score=sum(cum);n+=1;sum_first+=cum[3];sum_peak+=max(new)
        if lo is None or score<lo:lo=score;best=order
        if hi is None or score>hi:hi=score;worst=order
    return dict(orders=n,min_cumulative_exposure=lo,max_cumulative_exposure=hi,mean_first_four=sum_first/n,mean_peak_new=sum_peak/n,best_order=';'.join(TASKS[i] for i in best),worst_order=';'.join(TASKS[i] for i in worst))

WEIGHTS={'equal':(1,1,1,1,1),'math_expensive':(4,1,4,1,1),'domain_expensive':(1,5,1,1,1),'routing_expensive':(1,1,1,1,5),'practice_free':(1,1,1,0,1),'all_administration_free':(1,1,0,0,0)}

def census():
    inventory=[];subsets=[];transfer=[];orders=[];sensitivity=[];rules=[]
    for p,c in product(PROFILES,CONTRACTS):
        g,goals=graph(p,c);all_seen=required(p,c,TASKS)
        for r in sorted(all_seen):rules.append(dict(profile=p,contract=c,rule=r,prerequisites=';'.join(g[r]),goals=';'.join(t for t in TASKS if r in required(p,c,(t,)))))
        for grain in ('fine','coarse'):
            cc=counts(all_seen,grain);separate=sum(counts(required(p,c,(t,)),grain)['total'] for t in TASKS)
            inventory.append(dict(profile=p,contract=c,granularity=grain,**cc,separate_goal_total=separate,reused_entries=separate-cc['total']))
            for m in range(1<<len(TASKS)):
                ts=tuple(t for i,t in enumerate(TASKS) if m>>i&1);subsets.append(dict(profile=p,contract=c,granularity=grain,mask=m,tasks=';'.join(ts),**counts(required(p,c,ts),grain)))
            ss=[required(p,c,(t,)) for t in TASKS]
            if grain=='coarse':ss=[set(map(coarse,s)) for s in ss]
            for i,j in permutations(range(len(TASKS)),2):transfer.append(dict(profile=p,contract=c,granularity=grain,from_task=TASKS[i],to_task=TASKS[j],standalone=len(ss[j]),reused=len(ss[i]&ss[j]),new=len(ss[j]-ss[i])))
            orders.append(dict(profile=p,contract=c,granularity=grain,**order_census(masks(p,c,grain))))
            for wname,w in WEIGHTS.items():sensitivity.append(dict(profile=p,contract=c,granularity=grain,weight=wname,cost=sum(cc[k]*v for k,v in zip(CATEGORIES,w))))
    return inventory,subsets,transfer,orders,sensitivity,rules

def output_parity():
    # Test existing task implementations, not a simulation of novice mastery.
    n=0
    for piece,edit,contract in product(passage.corpus(),('relay','transpose','reframe','rehome','octave'),passage.CONTRACTS):
        ref=passage.run(piece,0,'mixed',edit,'local_core',contract)[1]
        for p in ('forced','forced_signed','absolute_core','local_core','retained_conventional'):
            assert passage.run(piece,0,'mixed',edit,p,contract)[1]==ref;n+=12
    m=0
    for a,p,h,d,inv,nxt in product((0,4,11),range(7),range(7),(-4,0,7),(0,2),(0,4)):
        st=(a,p,h,d,inv,nxt,'author:A')
        for contract in desc.CONTRACTS:
            ref=desc.session(st,'native',contract)[0]
            for profile in ('siloed','factored','native','conventional_local'):
                assert desc.session(st,profile,contract)[0]==ref;m+=4
    return dict(passage_task_checks=n,descriptor_task_checks=m,total=n+m)

def main():
    out=Path(__file__).resolve().parents[1]/'results';out.mkdir(exist_ok=True)
    data=census();names=('inventory','subsets','transfer','orders','sensitivity','rules')
    for name,rows in zip(names,data):
        with (out/f'curriculum_{name}_v0_66.csv').open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    parity=output_parity()
    summary=dict(inventory=data[0],orders=data[3],rows=dict(zip(names,map(len,data))),weights=WEIGHTS,parity=parity,notes='Declared lesson entries, not human learning time. All profiles share required domain outcomes; preselected routes are externally supplied for either architecture. No migration costs.')
    (out/'curriculum_efficiency_v0_66.json').write_text(json.dumps(summary,indent=2)+'\n')
    for r in data[0]:print(r)
    print(summary['rows'],parity)
if __name__=='__main__':main()
