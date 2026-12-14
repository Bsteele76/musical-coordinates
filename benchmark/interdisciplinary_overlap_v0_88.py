"""v0.88: scoped mathematical kernels and cross-subject acquisition ledger.
All curricula, units, weights and reuse parameters are constructed models.
Run python -m benchmark.interdisciplinary_overlap_v0_88 from repository root.
"""
from itertools import product, permutations, combinations
from fractions import Fraction
from pathlib import Path
import json
BASE=Path(__file__).resolve().parents[1]
# Concept keys are pedagogical bundles, not independent information bits.
KERNELS={
    'identity':'Fixed address distinct from a selected origin',
    'displacement':'Signed difference on a registered integer line',
    'translation':'Common shift preserves signed differences',
    'frame':'Coordinate conversion with explicit offset',
    'cycle':'Residue class and wraparound in a 12-slot cycle',
    'grid':'Integer grid and weighted displacement',
    'register':'Quotient and residue distinguish repeated cycles',
    'composition':'Successive shifts compose by addition',
    'octave_ratio':'Octave count gives powers of two in the ideal pitch model',
}
# Each domain uses a specified exercise family, not its complete school subject.
DOMAINS={
 'music': ('identity','displacement','translation','frame','cycle','grid','register','composition','octave_ratio'),
 'arithmetic': ('identity','displacement','translation','cycle','register','composition'),
 'geometry': ('identity','displacement','translation','frame','grid','composition'),
 'geography': ('identity','displacement','translation','frame','grid'),
 'computing': ('identity','frame','cycle','grid','register','composition'),
 'physics': ('displacement','register','octave_ratio'),
}
LOCAL={
 'music':('pitch_names','modal_home','diatonic_structure','musical_practice','legacy_readouts'),
 'arithmetic':('number_notation','arithmetic_practice'),
 'geometry':('euclidean_length','geometric_practice'),
 'geography':('map_scale','geodetic_limits','map_practice'),
 'computing':('program_syntax','debugging'),
 'physics':('wave_model','measurement','acoustics_practice'),
}
# These are limits, not additional shared keys.
LIMITS={
 'geography':'Abstract flat grid only; no geodesic or latitude/longitude claim.',
 'geometry':'Weighted pitch displacement is not Euclidean distance; kernel has aliases.',
 'physics':'Ideal octave ratio is exact; equal-tempered fourth/fifth only approximate 4:3 and 3:2. Amplitude, timbre and wave propagation are not inferred from pitch class.',
 'music':'Pitch readiness is not rhythm, expression, hearing or instrument proficiency.',
 'computing':'Modular arithmetic does not imply coding competence.',
 'arithmetic':'Same integer operation, not a complete mathematics curriculum.',
}

def walk(start, steps, n=None):
    for d in steps:
        step=1 if d>=0 else -1
        for _ in range(abs(d)):
            start+=step
            if n is not None:
                if start==n: start=0
                elif start==-1: start=n-1
    return start

def exact_checks():
    checks={k:0 for k in KERNELS}
    def check(k,a,b):
        assert a==b,(k,a,b)
        checks[k]+=1
    # Independent iterative or enumeration references for bounded kernels.
    for p,h in product(range(12),repeat=2):
        check('identity',(p-h+h)%12,p)
    for p,q in product(range(-12,13),repeat=2):
        ref=len(range(p,q)) if q>=p else -len(range(q,p))
        check('displacement',q-p,ref)
        for a in range(-6,7):
            check('translation',(q+a)-(p+a),ref)
    for p,a in product(range(12),repeat=2):
        check('frame',(p+a)%12,walk(p,[a],12))
    for p,d in product(range(12),range(-24,25)):
        check('cycle',(p+d)%12,walk(p,[d],12))
    for x,y,u,v in product(range(-3,4),repeat=4):
        check('grid', (u+5*v)-(x+5*y),walk(0,[u-x]+[v-y]*5))
    for p in range(-72,73):
        octave,residue=divmod(p,12)
        check('register',12*octave+residue,p)
        check('register',residue,walk(0,[p],12))
    for p,a,b in product(range(12),range(-12,13),range(-12,13)):
        check('composition',(p+a+b)%12,walk(p,[a,b],12))
    for k,j in product(range(-6,7),repeat=2):
        # Ideal octave multiplier represented as an exact rational.
        check('octave_ratio',Fraction(2)**(k+j),Fraction(2)**k*Fraction(2)**j)
    return checks

def ledger(order):
    assert sorted(order)==sorted(DOMAINS)
    known=set(); private=shared=local=0; rows=[]
    for d in order:
        req=set(DOMAINS[d]); reused=req&known; new=req-known
        private+=len(req); shared+=len(new); local+=len(LOCAL[d]); known|=req
        rows.append(dict(domain=d,shared_reused=len(reused),shared_new=len(new),local_new=len(LOCAL[d]),private_total=private+local,shared_total=shared+local,core_available=len(known)))
    return rows

def acquisition_cost(order,reuse,bridge):
    # reuse fraction is an assumed discount on a repeated unit; each later
    # domain sharing a kernel pays one explicit contextual bridge charge.
    private=shared=Fraction(0); known=set()
    for d in order:
        req=set(DOMAINS[d]); repeated=len(req&known)
        private+=len(req)+len(LOCAL[d]); shared+=len(req)+len(LOCAL[d])-reuse*repeated+(bridge if repeated else 0)
        known|=req
    return private,shared

def audit():
    order=tuple(DOMAINS); base=ledger(order); orders=list(permutations(order)); pairs=[]
    for a,b in combinations(order,2):
        sa,sb=set(DOMAINS[a]),set(DOMAINS[b]); pairs.append(dict(a=a,b=b,overlap=sorted(sa&sb),count=len(sa&sb),union=len(sa|sb)))
    def readiness(o):
        # Cost index for music entry, with all previously acquired semantic keys retained.
        r=ledger(o); before=next(i for i,z in enumerate(r) if z['domain']=='music')
        return r[before]['shared_reused']
    distribution={str(k):0 for k in range(len(KERNELS)+1)}
    for o in orders: distribution[str(readiness(o))]+=1
    scenarios=[]
    for reuse,bridge in product([Fraction(0),Fraction(1,4),Fraction(1,2),Fraction(3,4),Fraction(1)],[Fraction(0),Fraction(1,2),Fraction(1),Fraction(2),Fraction(4),Fraction(6)]):
        a,b=acquisition_cost(order,reuse,bridge)
        scenarios.append(dict(reuse=float(reuse),bridge=float(bridge),private=float(a),shared=float(b),private_minus_shared=float(a-b)))
    checks=exact_checks(); last=base[-1]
    return dict(scope='Constructed finite exercise families; no measured human transfer.',kernels=KERNELS,domains=DOMAINS,local=LOCAL,limits=LIMITS,checks=checks,total_checks=sum(checks.values()),pairs=pairs,ledger=base,totals=dict(private=last['private_total'],shared=last['shared_total'],local=sum(map(len,LOCAL.values())),private_core=sum(map(len,DOMAINS.values())),shared_core=len(KERNELS)),orders=len(orders),music_prior_coverage_distribution=distribution,scenarios=scenarios,scenario_counts=dict(shared_lower=sum(x['private_minus_shared']>0 for x in scenarios),tie=sum(x['private_minus_shared']==0 for x in scenarios),private_lower=sum(x['private_minus_shared']<0 for x in scenarios)),controls={'conventional_shared_core':'Identical model and cost when equivalent keys and bridges are used','zero_transfer':'No acquisition discount; bridge can add cost'})

if __name__=='__main__':
    print(json.dumps(audit(),indent=2,sort_keys=True))
