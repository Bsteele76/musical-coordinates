"""Matched beginner curriculum schedules and scoped compatibility mappings.
All teaching units and weights are declared modeling choices, not human data.
Run: python -m benchmark.curriculum_economics_v0_87
"""
from functools import lru_cache
from itertools import product, permutations
from pathlib import Path
import json
from benchmark import representational_invariance_v0_85 as prior
BASE=Path(__file__).resolve().parents[1]
TASKS=prior.TASKS
# Shared semantic core. Each unit is a pedagogical bundle, not an independent bit.
CORE={
 'points':(), 'distance':('points',), 'fourths':('distance',),
 'home':('points','distance'), 'alignment':('points',),
 'register':('distance',), 'triad':('home','distance'),
 'device':('alignment','register'),
}
# A conventional first-principles course is granted the same shared core.
BRIDGE={
 'root_formula':('triad',), 'roman':('home','triad'),
 'relative_melody':('home','distance'), 'chord_symbol':('alignment','triad'),
 'staff_pitch':('alignment','register'), 'tablature':('device',),
}
MATH={
 'chord_A':('triad',), 'chord_B':('triad',),
 'harmony':('fourths','triad'), 'melody':('home','register'),
 'chart':('alignment','triad'), 'voice':('register','triad'),
 'ear':('home','distance'), 'instrument':('device',),
}
CODEC=dict(zip(TASKS,('root_formula','root_formula','roman','relative_melody','chord_symbol','staff_pitch','relative_melody','tablature')))
DEPS={**CORE,**BRIDGE,**{'practice:'+t:MATH[t] for t in TASKS}}
UNITS=tuple(DEPS)
BITS={k:1<<i for i,k in enumerate(UNITS)}
ALL=(1<<len(UNITS))-1

def closure(items):
    seen=set()
    def visit(k):
        if k not in seen:
            for p in DEPS[k]: visit(p)
            seen.add(k)
    for k in items: visit(k)
    return frozenset(seen)

def mask(items): return sum(BITS[k] for k in set(items))
REQ={t:mask(closure(MATH[t])) for t in TASKS}
COMM={t:mask(closure(('practice:'+t,CODEC[t]))) for t in TASKS}
COREMASK=mask(CORE); BRIDGEMASK=mask(BRIDGE)
POLICIES=('task_first','foundation_first','foundation_then_bridge')
WEIGHTS={
 'balanced':dict(core=1,bridge=1,practice=1,math_priority=1,communication_priority=1),
 'math_priority':dict(core=1,bridge=1,practice=1,math_priority=4,communication_priority=1),
 'early_communication':dict(core=1,bridge=1,practice=1,math_priority=1,communication_priority=4),
 'expensive_foundation':dict(core=3,bridge=1,practice=1,math_priority=1,communication_priority=1),
 'expensive_bridge':dict(core=1,bridge=3,practice=1,math_priority=1,communication_priority=1),
}

def unit_cost(k,w): return w['core' if k in CORE else 'bridge' if k in BRIDGE else 'practice']

def add_units(known, wanted):
    # Stable topological order, never acquire a unit twice.
    todo=closure(wanted); result=[]
    for k in UNITS:
        if k in todo and not known&BITS[k]:
            assert all(known&BITS[p] for p in DEPS[k])
            known|=BITS[k]; result.append(k)
    return known,tuple(result)

def block(known,t,policy):
    wanted=['practice:'+t]
    if policy!='foundation_then_bridge': wanted.append(CODEC[t])
    return add_units(known,wanted)

def prefix(policy): return add_units(0,CORE) if policy!='task_first' else (0,())

def tail(known): return add_units(known,UNITS)

def missing_count(known,req): return sum((known&m)!=m for m in req.values())

def score_units(known,units,w):
    cost=0
    for k in units:
        cost+=unit_cost(k,w)*(w['math_priority']*missing_count(known,REQ)+w['communication_priority']*missing_count(known,COMM))
        known|=BITS[k]
    return cost

def schedule(order,policy,w):
    assert sorted(order)==sorted(TASKS)
    known,seq=prefix(policy); seq=list(seq)
    for t in order:
        known,added=block(known,t,policy); seq.extend(added)
    known,added=tail(known); seq.extend(added)
    assert known==ALL and len(seq)==len(set(seq))==len(UNITS)
    known=0; time=0; math={}; comm={}; trajectory=[]
    for k in seq:
        assert all(known&BITS[p] for p in DEPS[k])
        time+=unit_cost(k,w); known|=BITS[k]
        for t in TASKS:
            if known&REQ[t]==REQ[t]: math.setdefault(t,time)
            if known&COMM[t]==COMM[t]: comm.setdefault(t,time)
        trajectory.append(dict(unit=k,time=time,math_ready=len(math),communication_ready=len(comm)))
    return dict(order=list(order),units=seq,total_cost=time,math_ready=math,communication_ready=comm,
      sum_math_ready=sum(math.values()),sum_communication_ready=sum(comm.values()),
      first_math_ready=min(math.values()),all_math_ready=max(math.values()),
      first_communication_ready=min(comm.values()),all_communication_ready=max(comm.values()),
      objective=w['math_priority']*sum(math.values())+w['communication_priority']*sum(comm.values()),trajectory=trajectory)

def optimize(policy,w):
    start,initial=prefix(policy)
    # The acquired unit set after any subset of tasks is independent of their order.
    @lru_cache(None)
    def best(visited):
        known=start
        for i,t in enumerate(TASKS):
            if visited>>i&1: known,_=block(known,t,policy)
        if visited==(1<<len(TASKS))-1:
            _,rest=tail(known); return score_units(known,rest,w),()
        options=[]
        for i,t in enumerate(TASKS):
            if not visited>>i&1:
                _,added=block(known,t,policy)
                value,order=best(visited|1<<i)
                options.append((score_units(known,added,w)+value,(t,)+order))
        return min(options)
    score,order=best(0)
    result=schedule(order,policy,w)
    assert result['objective']==score+score_units(0,initial,w)
    result['dp_states']=best.cache_info().currsize
    return result

# Scoped pitch-only compatibility codecs. Sharp-only absolute naming is a
# deliberate normalization, not full staff spelling; no rhythm or voicing.
STAR=('C','C#','D','D#','E','F','F#','G','G#','A','A#','B')
CHROM=('1','b2','2','b3','3','4','b5','5','b6','6','b7','7')
ROMAN=('I','II','III','IV','V','VI','VII')
def quality(root):
    p,q,r=(prior.LAND[(root+i)%7] for i in (0,2,4))
    return {(4,7):'major',(3,7):'minor',(3,6):'diminished'}[((q-p)%12,(r-p)%12)]
def roman(root,home):
    s=ROMAN[(root-home)%7]; q=quality(root)
    return s if q=='major' else s.lower()+('°' if q=='diminished' else '')
def bridge_audit():
    count=dict(relative_chromatic=0,absolute_pitch_class=0,roman_triads=0,absolute_triad_symbols=0,registered_midi=0)
    raw={k:{} for k in count if k!='registered_midi'}
    for p,h,a in product(range(12),range(7),range(12)):
        c=CHROM[(p-prior.LAND[h])%12]; s=STAR[(p+a)%12]
        assert (CHROM.index(c)+prior.LAND[h])%12==p
        assert (STAR.index(s)-a)%12==p
        for k,key in [('relative_chromatic',c),('absolute_pitch_class',s)]:
            count[k]+=1; raw[k].setdefault(key,set()).add(p)
    for r,h,a in product(range(7),range(7),range(12)):
        label=roman(r,h); choices=[i for i in range(7) if roman(i,h)==label]
        assert choices==[r]
        s=STAR[(prior.LAND[r]+a)%12]+{'major':'','minor':'m','diminished':'dim'}[quality(r)]
        candidates=[i for i in range(7) if STAR[(prior.LAND[i]+a)%12]+{'major':'','minor':'m','diminished':'dim'}[quality(i)]==s]
        assert candidates==[r]
        for k,key in [('roman_triads',label),('absolute_triad_symbols',s)]:
            count[k]+=1; raw[k].setdefault(key,set()).add(r)
    for midi,a in product(range(128),range(12)):
        relative=midi-a; octave,p=divmod(relative,12)
        assert a+12*octave+p==midi
        count['registered_midi']+=1
    return dict(roundtrip_checks=count,total=sum(count.values()),raw_label_max_candidates={k:max(map(len,v.values())) for k,v in raw.items()},
      assumptions='Known context makes both directions exact; raw labels can omit context. No human asymmetry follows. C-zero alignment internally; project collection clock is A=1, C=4.')

def economics():
    # Difference = (legacy core - geo core) + integration - bridge + lifetime net switching difference.
    # Equal local music task costs cancel. Assistance reduces only modeled compatibility work.
    cases=[]
    for premium,integration,bridge,uses,assistance in product((0,4,8),(0,4,8),(2,6),(0,4,12),(0,0.5,1)):
        delta=integration-premium-bridge*(1-assistance)+uses
        cases.append(dict(geography_setup_premium=premium,legacy_integration=integration,bridge_cost=bridge,lifetime_net_switch_saving=uses,bridge_assistance_fraction=assistance,legacy_minus_geo=delta))
    return dict(scenarios=len(cases),geography_lower=sum(c['legacy_minus_geo']>0 for c in cases),tie=sum(c['legacy_minus_geo']==0 for c in cases),legacy_lower=sum(c['legacy_minus_geo']<0 for c in cases),cases=cases)

def audit():
    return dict(core=CORE,bridges=BRIDGE,math_requirements={t:sorted(closure(MATH[t])) for t in TASKS},communication_requirements={t:sorted(closure(('practice:'+t,CODEC[t]))) for t in TASKS},
        weights=WEIGHTS,unit_count=len(UNITS),task_count=len(TASKS),
        scenarios={name:{p:{'fixed':schedule(TASKS,p,w),'optimized':optimize(p,w)} for p in POLICIES} for name,w in WEIGHTS.items()},
        bridge=bridge_audit(),economics=economics(),
        scope='Matched shared semantic core, identical endpoint, fixed task-block rules, 256 subset states per optimization. Math readiness is prerequisite completion, not musical mastery. All weights hypothetical; no student data.')
if __name__=='__main__': print(json.dumps(audit(),indent=2,sort_keys=True))
