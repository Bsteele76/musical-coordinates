"""Finite semantic-key audit. No runtime or human-effort units are inferred.
Run from repo root: python -m benchmark.representational_invariance_v0_85
"""
from collections import Counter, defaultdict
from itertools import product, combinations
from pathlib import Path
from math import log2
import json

BASE = Path(__file__).resolve().parents[1]
LAND = (0,2,4,5,7,9,11)
OCEANS = (1,3,6,8,10)
POINTS = tuple(range(12))
CONTEXTS = tuple(product(range(7), range(12)))  # modal index, C-zero anchor

def encode(p, descriptor):
    kind, origin = descriptor
    if kind == 'point': return p
    if kind == 'degree7': return (LAND.index(p)-origin)%7
    if kind == 'tonic12': return (p-LAND[origin])%12
    if kind == 'star': return (p+origin)%12
    raise ValueError(descriptor)

def decode(t, descriptor):
    kind, origin = descriptor
    if kind == 'point': return t
    if kind == 'degree7': return LAND[(t+origin)%7]
    if kind == 'tonic12': return (t+LAND[origin])%12
    if kind == 'star': return (t-origin)%12
    raise ValueError(descriptor)

def displacement():
    out = {}
    for name, domain, codec in (
        ('ordinal7',LAND,lambda p,h,a: encode(p,('degree7',h))),
        ('absolute12',POINTS,lambda p,h,a: encode(p,('star',a))),
        ('tonic12',POINTS,lambda p,h,a: encode(p,('tonic12',h))),
        ('ordinal_and_star',LAND,lambda p,h,a:(encode(p,('degree7',h)),encode(p,('star',a)))),
        ('tonic_and_star',POINTS,lambda p,h,a:(encode(p,('tonic12',h)),encode(p,('star',a)))),
        ('permanent12',POINTS,lambda p,h,a:p),
    ):
        fibers=defaultdict(Counter)
        for p,(h,a) in product(domain,CONTEXTS): fibers[codec(p,h,a)][p]+=1
        n=sum(sum(c.values()) for c in fibers.values())
        conditional=sum(-v/n*log2(v/sum(c.values())) for c in fibers.values() for v in c.values())
        sizes=Counter(map(len,fibers.values()))
        assert sum(sizes.values())==len(fibers)
        out[name]=dict(states=n,raw_labels=len(fibers),fiber_size_histogram={str(k):v for k,v in sorted(sizes.items())},
                       max_candidate_points=max(sizes),uniform_conditional_bits=round(conditional,9))
    return out

def churn():
    out={}
    for label,condition in [('home_only',lambda h,a,k,b:h!=k and a==b),
                            ('anchor_only',lambda h,a,k,b:h==k and a!=b),
                            ('both',lambda h,a,k,b:h!=k and a!=b)]:
        counts=Counter(); transitions=0
        for (h,a),(k,b) in product(CONTEXTS,repeat=2):
            if not condition(h,a,k,b): continue
            transitions+=1
            for kind,domain,d1,d2 in [('degree7',LAND,('degree7',h),('degree7',k)),
                                     ('tonic12',POINTS,('tonic12',h),('tonic12',k)),
                                     ('star',POINTS,('star',a),('star',b)),
                                     ('point',POINTS,('point',0),('point',0))]:
                counts[kind]+=sum(encode(p,d1)!=encode(p,d2) for p in domain)
        out[label]=dict(transitions=transitions,changed_labels=dict(counts))
    return out

def triad(r): return frozenset(LAND[(r+i)%7] for i in (0,2,4))

# Task scopes contain relative identities, not note-event IDs, registered
# voicings, chord quality or rhythm. These are scoped pitch-key continuity
# probes, not full task costs. Common local task output work is assumed equal.
TASKS=('chord_A','chord_B','harmony','melody','chart','voice','ear','instrument')
ORDERS=(TASKS,tuple(reversed(TASKS)),TASKS[::2]+TASKS[1::2])
POLICIES=('patchwork','cached_patchwork','warm_patchwork','tonic_common','star_common','convergent','coordinates')

# A fully populated, globally shared bridge table is a strong cache control.
# Source and destination descriptors include origin; same descriptor needs no bridge.
NATIVE_DESCRIPTORS=tuple([('degree7',h) for h in range(7)]+[('tonic12',h) for h in range(7)]+[('star',a) for a in range(12)])
WARM_CACHE={(s,d,encode(p,s)):encode(p,d) for s,d in product(NATIVE_DESCRIPTORS,repeat=2) if s!=d
            for p in POINTS if p in LAND or (s[0]!='degree7' and d[0]!='degree7')}

def view(task,r,h,a):
    s=(r+3)%7; A=triad(r); B=triad(s); union=A|B
    if task=='chord_A': return A,('degree7',r)
    if task=='chord_B': return B,('degree7',s)
    if task=='harmony': return union,('degree7',h)
    if task=='melody': return union|{OCEANS[r%5]},('tonic12',h)
    if task=='chart': return union,('star',a)
    if task=='voice': return union,('star',a)
    if task=='ear': return union|{OCEANS[r%5]},('tonic12',h)
    if task=='instrument': return union,('star',a)
    raise ValueError(task)

def context(h,a,i,regime):
    if regime=='static': return h,a
    if regime=='home': return (h+i)%7,a
    if regime=='anchor': return h,(a+5*i)%12
    if regime=='mixed': return (h+i)%7,(a+5*i)%12
    raise ValueError(regime)

def descriptor(policy, native, h, a):
    if policy in ('convergent','coordinates'): return ('point',0)
    if policy=='tonic_common': return ('tonic12',h)
    if policy=='star_common': return ('star',a)
    return native

def session(r,h,a,order,regime,policy):
    # Oracle identifies common semantic points for all policies, optimistically
    # excluding search/matching cost. Cost only re-keying already shared items.
    # Cache has unlimited capacity, starts empty per session, and inserts reverse
    # mappings for free. A hit still needs a lookup; count separately.
    counts=Counter(); cache={}; previous=None
    for i,task in enumerate(order+order):
        k,b=context(h,a,i,regime)
        scope,native=view(task,r,k,b)
        d=descriptor(policy,native,k,b)
        tokens={p:encode(p,d) for p in scope}
        assert all(decode(t,d)==p for p,t in tokens.items())
        counts['local_tasks']+=1
        counts['visible_point_occurrences']+=len(scope)
        if policy=='convergent':
            # Native displayed tokens plus stable keys are available by assumption.
            counts['sidecar_key_occurrences']+=len(scope)
        if previous:
            old,od,ot=previous
            common=old&scope
            counts['transitions']+=1
            counts['shared_points']+=len(common)
            counts['new_to_view']+=len(scope-old)
            counts['outside_view']+=len(old-scope)
            counts['shared_pairs']+=len(tuple(combinations(common,2)))
            # All interval values can be retained if their endpoints are bound.
            # A typed key is directly reusable only under the same codec and origin.
            same=(od==d)
            if same:
                counts['direct_points']+=len(common)
                counts['direct_pair_bindings']+=len(tuple(combinations(common,2)))
            else:
                counts['changed_descriptor_transitions']+=1
                counts['recovery_points']+=len(common)
                for p in sorted(common):
                    key=(od,d,ot[p])
                    if policy=='warm_patchwork':
                        counts['cache_hits']+=1
                        t=WARM_CACHE[key]
                    elif policy=='cached_patchwork' and key in cache:
                        counts['cache_hits']+=1
                        t=cache[key]
                    else:
                        counts['codec_evaluations']+=1
                        t=encode(decode(ot[p],od),d)
                        if policy=='cached_patchwork':
                            cache[key]=t; cache[(d,od,t)]=ot[p]
                    assert t==tokens[p]
            # A destination may be newly visible without requiring new knowledge.
        previous=scope,d,tokens
    counts['cache_entries_at_end']=len(cache)
    assert counts['shared_points']==counts['direct_points']+counts['recovery_points']
    assert counts['recovery_points']==counts['cache_hits']+counts['codec_evaluations']
    return counts

def audit():
    workflows={}
    for regime in ('static','home','anchor','mixed'):
        totals={p:Counter() for p in POLICIES}
        for r,(h,a),order in product(range(7),CONTEXTS,ORDERS):
            for policy in POLICIES: totals[policy].update(session(r,h,a,order,regime,policy))
        workflows[regime]={p:dict(sorted(c.items())) for p,c in totals.items()}
    return dict(displacement=displacement(),churn=churn(),workflows=workflows,
                sessions_per_regime=7*len(CONTEXTS)*len(ORDERS),tasks_per_session=16,
                warm_bridge_table_entries=len(WARM_CACHE),native_descriptor_count=len(NATIVE_DESCRIPTORS),
                assumptions=['same local task costs','same semantic scopes','oracle shared-point matching',
                'pitch classes only, not registered note events','all native output costs excluded equally',
                'typed descriptor equality defines direct reuse','unbounded reversible cold cache per session or globally precomputed bridge table',
                'shared keys assumed available for convergent control; sidecar exposure counted, acquisition not priced'])

if __name__=='__main__':
    print(json.dumps(audit(),indent=2,sort_keys=True))
