"""Cross-task reuse with explicit common-object scope and versioned retention.
No timing, cognitive, or codec weights. A field occurrence is not a bit.
The task contracts and independently checked minimal readouts are from v0.79/80.
"""
from collections import Counter, defaultdict
from itertools import product, permutations
from pathlib import Path
import json
from benchmark import task_information_v0_79 as prior
from benchmark import selective_visualization_v0_80 as camera

BASE=Path(__file__).resolve().parents[1]
TASKS={t[0]:t[2] for t in prior.TASKS}
NAMES=tuple(TASKS)
FIELDS=tuple(sorted({f for t in prior.TASKS for f in t[3]}))
MASKS={t['task']:frozenset(t['visible_fields']) for t in json.loads((BASE/'results/selective_visualization_v0_80.json').read_text())['tasks']}
assert set(MASKS)==set(NAMES)


def overlap(a,b):
    return dict(shared=sorted(a&b),additional=sorted(b-a),not_needed=sorted(a-b))


def overlap_matrix():
    return [dict(source=a,target=b,**overlap(MASKS[a],MASKS[b])) for a,b in product(NAMES,repeat=2)]


def answer_overlap():
    """Exact joint-output partitions on the v0.79 matched 4,116 pair states.
    Cache of A alone vs A plus enough side information for B. Worst-case
    fixed-width additional bits with known decoder, NOT lookup work.
    """
    names=[n for n,_ in prior.MATCHED]
    rows=[(s,{n:f(s) for n,f in prior.MATCHED}) for s in prior.PAIR]
    out=[]
    for a,b in product(names,repeat=2):
        fibers=defaultdict(dict); witness=None
        for s,r in rows:
            group=fibers[r[a]]
            if group and r[b] not in group and witness is None:
                old,old_state=next(iter(group.items()))
                witness=dict(state_1=old_state,state_2=s,shared_answer=r[a],target_1=old,target_2=r[b])
            group.setdefault(r[b],s)
        joint=sum(map(len,fibers.values())); maximum=max(map(len,fibers.values()))
        assert joint==len({(r[a],r[b]) for _,r in rows})
        if witness:
            u,v=witness['state_1'],witness['state_2']
            assert TASKS[a](u)==TASKS[a](v) and TASKS[b](u)!=TASKS[b](v)
        out.append(dict(source=a,target=b,source_answers=len(fibers),target_answers=len({r[b] for _,r in rows}),joint_answers=joint,
                        joint_bits=prior.bits(joint),max_target_answers_given_source=maximum,
                        conditional_bits=prior.bits(maximum),answer_only_sufficient=maximum==1,witness=witness))
    vectors={tuple(r[n] for n in names) for _,r in rows}
    return dict(states=len(rows),pairs=out,joint_all_answers=len(vectors),joint_all_bits=prior.bits(len(vectors)),
                sum_individual_bits=sum(prior.bits(len({r[n] for _,r in rows})) for n in names))


def matched_layouts():
    """All 24 orders. Exact minimum over sufficient field subsets for each
    task under one fixed layout. A stable retained union is not a runtime cost.
    """
    saved=json.loads((BASE/'results/task_information_v0_79.json').read_text())
    out={}
    for arch,audits in saved['matched_layouts'].items():
        options={a['name']:[frozenset(s) for s in a['minimal_sufficient_subsets']] for a in audits}
        rows=[]
        layout=tuple(prior.ARCH[arch])
        union_oracle=min(len(fs) for fs in prior.subsets(layout) if all(any(o<=set(fs) for o in opt) for opt in options.values()))
        for order in permutations(options):
            # Union of a path: all fields acquired once and retained in static state.
            best=None; best_prev=None
            for path in product(*(options[n] for n in order)):
                union=set().union(*path)
                prev=len(path[0])+sum(len(b-a) for a,b in zip(path,path[1:]))
                candidate=(len(union),sum(map(len,path)),tuple(tuple(sorted(s)) for s in path))
                if best is None or candidate<best: best=candidate
                candidate_prev=(prev,sum(map(len,path)),tuple(tuple(sorted(s)) for s in path))
                if best_prev is None or candidate_prev<best_prev: best_prev=candidate_prev
            assert best[0]==union_oracle
            rows.append(dict(order=order,retained_union_min=best[0],retained_path=best[2],previous_only_min=best_prev[0],previous_path=best_prev[2],isolated_min=sum(min(map(len,options[n])) for n in order)))
        out[arch]=dict(rows=rows,totals={k:sum(r[k] for r in rows) for k in ('retained_union_min','previous_only_min','isolated_min')})
    return out


def initial(a,h):
    # One shared object schema. p/q identify the same two notes across tasks;
    # heard, x, absolute are separate supplied inputs, not aliases of p or q.
    return dict(a=a,b=(a+2)%12,h=h,p=(a+h)%7,q=(a+h+3)%7,k=0,l=1,
                t=2,heard=(a+4)%12,x=(a+h)%12,pattern=h%2,absolute=48+a)

ORDERS=(NAMES,tuple(reversed(NAMES)),NAMES[::2]+NAMES[1::2],NAMES[4:]+NAMES[:4])
REGIMES=('static','context','mixed')
POLICIES=('isolated','previous','retained','preloaded')


def update(s,i,regime):
    """Known change notifications, values still acquired on demand except
    preloaded policy. Each change is exogenous, not a paid transformation.
    Only fields actually changed receive a new version.
    """
    d=dict(s)
    if i and regime!='static':
        if i%3==0: d['a']=(s['a']+2)%12; d['b']=(s['b']+2)%12
        if i%3==1: d['h']=(s['h']+1)%7
        if regime=='mixed':
            if i%4==0: d['p']=(s['p']+1)%7; d['q']=(s['q']+2)%7
            if i%4==1: d['k']=1-s['k']; d['l']=1-s['l']
            if i%4==2: d['heard']=(s['heard']+1)%12; d['x']=(s['x']+1)%12; d['pattern']=1-s['pattern']
            if i%4==3: d['absolute']=48+(s['absolute']-48+1)%12; d['t']=-s['t']
    return d


def session(start,order,regime,policy):
    state=dict(start); cache={}; seen=set(); previous=set(); version={f:0 for f in FIELDS}
    totals=Counter(); answers=[]; trace=[]
    if policy=='preloaded':
        cache={f:(version[f],state[f]) for f in FIELDS}; seen.update(FIELDS)
        totals['preload']=len(FIELDS)
    for i,name in enumerate(order):
        nxt=update(state,i,regime)
        changed={f for f in FIELDS if nxt[f]!=state[f]}
        for f in changed: version[f]+=1
        state=nxt; required=MASKS[name]
        if policy=='isolated': cache.clear()
        if policy=='previous': cache={f:v for f,v in cache.items() if f in previous}
        if policy=='preloaded':
            for f in changed: cache[f]=(version[f],state[f])
            totals['eager_refresh']+=len(changed)
        counts=Counter()
        for f in sorted(required):
            if f in cache and cache[f][0]==version[f]:
                kind='visible_reuse' if f in previous else 'hidden_reuse'
            else:
                kind='first_acquisition' if f not in seen else 'refresh' if f in cache else 'reacquisition'
                # A previously dropped field might also have changed. Count it
                # as reacquisition; do not claim it is known to be unchanged.
                cache[f]=(version[f],state[f]); seen.add(f)
            counts[kind]+=1
        view={f:cache[f][1] for f in required}
        assert view=={f:state[f] for f in required}
        result=camera.task_readout(name,view)
        assert result==TASKS[name](state)
        assert sum(counts.values())==len(required)
        totals.update(counts); totals['required']+=len(required); totals['steps']+=1
        answers.append(result); previous=set(required)
        trace.append(dict(task=name,changed=sorted(changed),counts=dict(counts)))
    totals['acquired_total']=sum(totals[k] for k in ('preload','eager_refresh','first_acquisition','refresh','reacquisition'))
    assert totals['required']==sum(totals[k] for k in ('visible_reuse','hidden_reuse','first_acquisition','refresh','reacquisition'))
    return dict(totals=dict(totals),answers=answers,trace=trace)


def oracle_acquisitions(start,order,regime):
    # Independent per-field timeline accounting, not the cache simulation.
    timeline=[]; state=dict(start)
    for i,name in enumerate(order):
        state=update(state,i,regime); timeline.append(state)
    result=Counter()
    for f in FIELDS:
        uses=[i for i,name in enumerate(order) if f in MASKS[name]]
        changes={i for i in range(1,len(order)) if timeline[i][f]!=timeline[i-1][f]}
        result['preloaded']+=1+len(changes)
        result['isolated']+=len(uses)
        if uses:
            result['previous']+=1+sum(j!=i+1 or j in changes for i,j in zip(uses,uses[1:]))
            result['retained']+=1+sum(any(i<c<=j for c in changes) for i,j in zip(uses,uses[1:]))
    return dict(result)


def workflow_audit():
    totals={r:{p:Counter() for p in POLICIES} for r in REGIMES}; examples=[]
    count=0
    for a,h,oi,regime in product(range(12),range(7),range(len(ORDERS)),REGIMES):
        count+=1; runs={p:session(initial(a,h),ORDERS[oi],regime,p) for p in POLICIES}
        assert all(r['answers']==runs['isolated']['answers'] for r in runs.values())
        assert {p:r['totals']['acquired_total'] for p,r in runs.items()}==oracle_acquisitions(initial(a,h),ORDERS[oi],regime)
        assert runs['retained']['totals']['acquired_total']<=runs['previous']['totals']['acquired_total']<=runs['isolated']['totals']['acquired_total']
        for p,r in runs.items(): totals[regime][p].update(r['totals'])
        if a==0 and h==0 and oi==0: examples.append(dict(regime=regime,order=ORDERS[oi],runs=runs))
    return dict(sessions=count,acquisition_oracle_checks=count*len(POLICIES),policies=list(POLICIES),totals=totals,examples=examples,
                answer_checks=count*len(NAMES)*len(POLICIES))


def delta_reuse():
    """Previously derived local registered delta + newly supplied anchor
    difference suffices for cross-frame movement. No free acquisition claim.
    """
    rows=prior.TASKS[6][1]; fibers=defaultdict(set)
    for s in rows:
        local=prior.local_voice(s); diff=s['b']-s['a']; cross=prior.cross_voice(s)
        assert local+diff==cross
        assert cross-diff==local
        fibers[local].add(cross)
    return dict(states=len(rows),forward_checks=len(rows),reverse_checks=len(rows),
                max_cross_answers_given_local=max(map(len,fibers.values())),
                local_alone_sufficient=all(len(v)==1 for v in fibers.values()))


def audit():
    matrix=overlap_matrix()
    return dict(version='0.81',task_count=len(NAMES),field_count=len(FIELDS),masks={n:sorted(v) for n,v in MASKS.items()},
                overlap=matrix,overlap_totals={k:sum(len(r[k]) for r in matrix) for k in ('shared','additional','not_needed')},
                answer_overlap=answer_overlap(),matched_layouts=matched_layouts(),workflow=workflow_audit(),delta=delta_reuse(),
                scope='Exact defined task outputs; stable same-object field scope; synthetic changes and sound notifications; unweighted field acquisition counts, not time, bits, human learning or codec costs.')

if __name__=='__main__':
    p=BASE/'results/shared_task_information_v0_81.json'; data=audit(); p.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n'); print(p)
