"""Explicit finite knowledge contracts; counts are records, not human learning units.
Run: python -m benchmark.knowledge_acquisition_v0_86
"""
from collections import defaultdict, Counter
from itertools import product, permutations
from pathlib import Path
import json
from benchmark import representational_invariance_v0_85 as prior

BASE = Path(__file__).resolve().parents[1]
LAND = prior.LAND
TASKS = prior.TASKS
FAMILIES = ('point', 'interval', 'tonic_distance', 'absolute_pitch', 'triad_member')
POLICIES = ('task_private', 'native_pooled', 'canonical_pooled')

# Each key is a semantic query, including any genuinely relevant context.
# Pairwise interval queries are a deliberate all-pairs scope contract, not a
# claim about the questions a musician actually asks in each discipline.
def queries(task, r, h, a):
    scope, desc = prior.view(task,r,h,a)
    facts = {('point',p) for p in scope}
    facts |= {('interval',p,q) for p,q in permutations(scope,2)}
    if task in ('harmony','melody','ear'):
        facts |= {('tonic_distance',h,p) for p in scope}
    if task in ('chart','voice','instrument'):
        facts |= {('absolute_pitch',a,p) for p in scope}
    if task in ('chord_A','chord_B'):
        root = r if task=='chord_A' else (r+3)%7
        facts |= {('triad_member',root,p) for p in LAND}
    return facts, desc

def generate(f):
    kind,*args=f
    if kind=='point': return args[0]
    if kind=='interval': return (args[1]-args[0])%12
    if kind=='tonic_distance': return (args[1]-LAND[args[0]])%12
    if kind=='absolute_pitch': return (args[0]+args[1])%12
    if kind=='triad_member': return (LAND.index(args[1])-args[0])%7 in (0,2,4)
    raise ValueError(f)

def native_key(f,desc):
    kind,*args=f
    if kind=='interval': return (kind,desc,*(prior.encode(p,desc) for p in args))
    if kind=='point': return (kind,desc,prior.encode(args[0],desc))
    return (kind,desc,args[0],prior.encode(args[1],desc))

def native_decode(key):
    kind,desc,*args=key
    if kind in ('point','interval'): return (kind,*(prior.decode(p,desc) for p in args))
    return (kind,args[0],prior.decode(args[1],desc))

def native_generate(key):
    # Optimized conventional formula control: direct chromatic distance from
    # either chromatic chart, otherwise recover endpoints from the descriptor.
    kind,desc,*args=key
    if kind=='interval' and desc[0] in ('tonic12','star'):
        return (args[1]-args[0])%12
    return generate(native_decode(key))

def key_for(policy,task,f,desc):
    if policy=='canonical_pooled': return f
    k=native_key(f,desc)
    return (task,k) if policy=='task_private' else k

def reference(f):
    # Independently enumerate rotations, rather than modular subtraction.
    kind,*a=f
    if kind=='point': return a[0]
    if kind=='interval': return (tuple(range(a[0],12))+tuple(range(a[0]))).index(a[1])
    if kind=='tonic_distance':
        p=LAND[a[0]]; return (tuple(range(p,12))+tuple(range(p))).index(a[1])
    if kind=='absolute_pitch': return (tuple(range(a[0],12))+tuple(range(a[0])))[a[1]]
    if kind=='triad_member':
        row=LAND[a[0]:]+LAND[:a[0]]; return a[1] in row[::2][:3]
    raise ValueError(f)

def build():
    by_task={t:{p:{} for p in POLICIES} for t in TASKS}
    train={p:{} for p in POLICIES}; holdout={p:{} for p in POLICIES}
    checks=0; train_states=0; test_states=0; train_sem=set(); test_sem=set()
    for r,h,a in product(range(7),range(7),range(12)):
        training=r<4 and h<3 and a<6
        if training: train_states+=1
        else: test_states+=1
        for task in TASKS:
            facts,desc=queries(task,r,h,a)
            for f in facts:
                value=generate(f); assert value==reference(f)
                assert native_decode(native_key(f,desc))==f
                assert native_generate(native_key(f,desc))==value
                checks+=1
                (train_sem if training else test_sem).add(f)
                for p in POLICIES:
                    k=key_for(p,task,f,desc)
                    for target in (by_task[task][p],(train if training else holdout)[p]):
                        assert k not in target or target[k]==value
                        target[k]=value
    return by_task,train,holdout,dict(query_occurrences_checked=checks,training_states=train_states,holdout_states=test_states,
         training_semantic_facts=len(train_sem),holdout_semantic_facts=len(test_sem),holdout_novel_semantic_facts=len(test_sem-train_sem))

def audit():
    by_task,train,test,meta=build()
    union={p:set().union(*(set(by_task[t][p]) for t in TASKS)) for p in POLICIES}
    assert len(union['task_private'])==sum(len(by_task[t]['task_private']) for t in TASKS)
    # Exact curriculum subset sensitivity (covers every prefix of all 8! orders). Marginal
    # acquisitions count previously absent materialized keys only.
    subsets={p:{0:set()} for p in POLICIES}
    for mask in range(1,1<<len(TASKS)):
        bit=mask&-mask; i=bit.bit_length()-1
        for p in POLICIES: subsets[p][mask]=subsets[p][mask^bit]|set(by_task[TASKS[i]][p])
    stages={p:[] for p in POLICIES}
    for p in POLICIES:
        for n in range(1,len(TASKS)+1):
            counts=[len(s) for m,s in subsets[p].items() if m.bit_count()==n]
            stages[p].append(dict(tasks=n,subsets=len(counts),minimum=min(counts),maximum=max(counts),mean=round(sum(counts)/len(counts),6)))
    sequence={p:[] for p in POLICIES}
    for p in POLICIES:
        seen=set()
        for t in TASKS:
            current=set(by_task[t][p]); new=current-seen; seen|=current
            sequence[p].append(dict(task=t,requested_records=len(current),already_available=len(current)-len(new),new_records=len(new),cumulative=len(seen)))
    coverage={p:dict(train_records=len(train[p]),holdout_records=len(test[p]),direct_hits=len(train[p].keys()&test[p].keys()),misses=len(test[p].keys()-train[p].keys())) for p in POLICIES}
    families=Counter(f[0] for f in union['canonical_pooled'])
    # Formula backends both generate the full domain without materializing
    # answer tables. A native formula backend can decode on demand, and can
    # optimize the same algebra; zero table entries does not mean zero setup.
    return dict(**meta,task_count=len(TASKS),all_nonempty_curriculum_subsets=(1<<len(TASKS))-1,
      full_materialized_records={p:len(s) for p,s in union.items()},semantic_family_counts=dict(sorted(families.items())),
      task_sequence=sequence,subset_cost_profiles=stages,holdout=coverage,
      rule_backend=dict(semantic_fact_families=list(FAMILIES),diatonic_landmark_constants=list(LAND),native_codec_families=['degree7','tonic12','star'],
                        precomputed_answer_records=0,holdout_answers_generatable=len(test['canonical_pooled']),
                        native_holdout_keys_checked=len(test['native_pooled']),
                        note='Both canonical and native decode/derive backends can generate all held-out queries. Formula acquisition, native output work, and execution costs not priced.'),
      assumptions=['same isolated task costs','same semantic queries','all ordered distinct interval pairs within each v0.85 task scope','unbounded materialized tables, perfect retention','native pooling across tasks with identical descriptors','canonical pooling includes genuinely relevant home/anchor/root context','table entries are not independent information bits or mental effort','generator and native codecs can be shared by competing architectures','holdout is a deterministic split, not a human learning sample'])

if __name__=='__main__': print(json.dumps(audit(),indent=2,sort_keys=True))
