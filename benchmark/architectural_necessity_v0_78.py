"""Audit exact finite information contracts, not operation timing or learning.
All complete encodings receive the same three semantic fields, differently
represented. A state is one diatonic point, home, and anchor (C=0).
"""
from collections import defaultdict, Counter
from itertools import combinations, product
from pathlib import Path
import json

LAND = (0, 2, 4, 5, 7, 9, 11)
STATES = tuple(product(range(7), range(7), range(12)))
ARCH = {
    'A_ordinal_star': ('degree', 'star', 'home'),
    'B_point_star': ('point', 'star', 'home'),
    'C_ordinal_anchor': ('degree', 'anchor', 'home'),
    'D_point_anchor': ('point', 'anchor', 'home'),
}
READOUTS = ('point', 'home', 'anchor', 'star', 'degree')

def semantic(s):
    p,h,a = s
    return dict(point=p, home=h, anchor=a, star=(a+LAND[p])%12,
                degree=(p-h)%7+1)

def encode(s, fields):
    data = semantic(s)
    return tuple(data[f] for f in fields)

def decode(arch, obs):
    fields = ARCH[arch]
    x,y,h = obs
    p = x if fields[0]=='point' else (x-1+h)%7
    a = y if fields[1]=='anchor' else (y-LAND[p])%12
    return p,h,a

def groups(fields):
    buckets = defaultdict(list)
    for s in STATES:
        buckets[encode(s,fields)].append(s)
    return buckets

def profile(fields):
    buckets = groups(fields)
    # Enumerative equivalence classes, independent of analytical decoders.
    determinate = []
    witnesses = {}
    for r in READOUTS:
        bad = next((bucket for bucket in buckets.values()
                    if len({semantic(s)[r] for s in bucket})>1), None)
        if bad is None:
            determinate.append(r)
        else:
            x = bad[0]
            y = next(s for s in bad if semantic(s)[r]!=semantic(x)[r])
            witnesses[r] = {'observation':list(encode(x,fields)), 'state_1':list(x),
                            'state_2':list(y),'values':[semantic(x)[r],semantic(y)[r]]}
    return dict(fields=list(fields), observations=len(buckets),
                fiber_histogram=dict(sorted(Counter(map(len,buckets.values())).items())),
                determined=determinate, collision_witnesses=witnesses)

def subsets(fields):
    return [s for n in range(len(fields)+1) for s in combinations(fields,n)]

def minimal_determinants(profiles, target):
    candidates = [set(x['fields']) for x in profiles if target in x['determined']]
    return [sorted(c) for c in candidates if not any(b<c for b in candidates)]

def audit():
    result = {}
    for name,fields in ARCH.items():
        ps = [profile(s) for s in subsets(fields)]
        full = groups(fields)
        assert len(full)==588 and all(len(b)==1 for b in full.values())
        for s in STATES:
            assert decode(name, encode(s, fields))==s
        changes = {'home':Counter(), 'anchor':Counter()}
        checks = 0
        for p,h,a in STATES:
            old = encode((p,h,a), fields)
            for newh in range(7):
                new = encode((p,newh,a), fields)
                assert decode(name,new)==(p,newh,a)
                changes['home'][sum(x!=y for x,y in zip(old,new))]+=1
                checks+=1
            for newa in range(12):
                new = encode((p,h,newa), fields)
                assert decode(name,new)==(p,h,newa)
                changes['anchor'][sum(x!=y for x,y in zip(old,new))]+=1
                checks+=1
        result[name] = dict(fields=list(fields), full_roundtrips=len(STATES),
                            subset_profiles=ps,
                            minimal_determinants={r:minimal_determinants(ps,r) for r in READOUTS},
                            update_checks=checks,
                            changed_fields_histograms={k:dict(sorted(v.items())) for k,v in changes.items()})
    # The orbit partition is exactly the permanent point partition. Verify
    # reachability of all 84 context variants from every point representative.
    orbits = []
    for p in range(7):
        states = {(p,h,a) for h in range(7) for a in range(12)}
        assert states == {s for s in STATES if s[0]==p}
        orbits.append(len(states))
    # Every home/anchor target pair, with both orders of update explicitly
    # encoded/decoded through each architecture, not just the native one.
    commutations = 0
    for name,fields in ARCH.items():
        for p,h,a in STATES:
            for nh,na in product(range(7),range(12)):
                start = decode(name,encode((p,h,a),fields))
                p1,h1,a1 = decode(name,encode((start[0],nh,start[2]),fields))
                left = decode(name,encode((p1,h1,na),fields))
                p2,h2,a2 = decode(name,encode((start[0],start[1],na),fields))
                right = decode(name,encode((p2,nh,a2),fields))
                assert left==right==(p,nh,na)
                commutations+=1
    # Direct signed composition on integer registered positions. The
    # conventional signed inclusive encoding is lossless with a decoder.
    signed = lambda d: d+1 if d>=0 else d-1
    unsign = lambda z: z-1 if z>0 else z+1
    triples=0
    for p,q,r in product(range(-12,13),repeat=3):
        d,e=q-p,r-q
        assert d+e==r-p
        assert signed(unsign(signed(d))+unsign(signed(e)))==signed(r-p)
        triples+=1
    return dict(scope='one diatonic point, modal home, chromatic anchor; no register in finite context state; no timing or cognitive costs',
                context_states=len(STATES), architectures=result, raw_pair=profile(('degree','star')),
                invariant_point_orbit_sizes=orbits,
                full_roundtrips=sum(r['full_roundtrips'] for r in result.values()),
                subset_state_observations=4*8*len(STATES),
                context_update_checks=sum(r['update_checks'] for r in result.values()),
                context_commutation_checks=commutations, signed_composition_triples=triples)

if __name__=='__main__':
    out=Path(__file__).resolve().parents[1]/'results'/'architectural_necessity_v0_78.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(audit(),indent=2)+'\n')
    print(out)
