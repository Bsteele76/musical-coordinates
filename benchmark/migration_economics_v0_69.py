"""Exact, illustrative incremental cost model. No empirical cost estimates."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import csv, json

@dataclass(frozen=True)
class Period:
    switching: F = F(0)
    other: F = F(0)
    compatibility: F = F(0)
    maintenance: F = F(0)
    common: F = F(0)
    def __post_init__(self):
        if min(self.switching,self.other,self.compatibility,self.maintenance,self.common)<0:
            raise ValueError('period costs must be nonnegative')
    @property
    def total(self):
        return self.switching+self.other+self.compatibility+self.maintenance+self.common

@dataclass(frozen=True)
class Initial:
    learning: F = F(0)
    materials: F = F(0)
    verification: F = F(0)
    setup: F = F(0)
    def __post_init__(self):
        if min(self.learning,self.materials,self.verification,self.setup)<0:
            raise ValueError('initial costs must be nonnegative')
    @property
    def total(self):
        return self.learning+self.materials+self.verification+self.setup

def discount(rate, t):
    if rate<0 or t<0: raise ValueError('nonnegative rate and period required')
    return (1+F(rate))**(-t)

def annuity(rate,n):
    return sum((discount(rate,t) for t in range(1,n+1)), F(0))

def evaluate(stay_initial, adopt_initial, stay, adopt, rate=F(0)):
    """End-of-month costs; positive delta favors adoption. No terminal value."""
    if len(stay)!=len(adopt): raise ValueError('matched horizon required')
    if rate<0: raise ValueError('nonnegative rate required')
    m=adopt_initial.total-stay_initial.total
    a,b=F(stay_initial.total),F(adopt_initial.total)
    balances=[a-b]
    components={k:F(0) for k in ('switching','other','compatibility','maintenance','common')}
    for t,(x,y) in enumerate(zip(stay,adopt),1):
        q=discount(rate,t)
        a+=q*x.total; b+=q*y.total
        for k in components: components[k]+=q*(getattr(x,k)-getattr(y,k))
        balances.append(a-b)
    assert balances[-1]==sum(components.values())-m
    first=next((i for i,v in enumerate(balances) if v>=0),None)
    # Finite horizon only: last negative period plus one, or zero if none.
    last_negative=max((i for i,v in enumerate(balances) if v<0),default=-1)
    sustained=last_negative+1 if last_negative+1<len(balances) else None
    return dict(initial_delta=m,stay_pv=a,adopt_pv=b,net=balances[-1],balances=balances,
                first_payback=first,sustained_payback=sustained,components=components)

def constant_threshold(m,rate,n):
    """Minimum constant net monthly saving for nonnegative final benefit."""
    if n<=0: raise ValueError('positive horizon required')
    return F(m)/annuity(rate,n)

def scenario(m,s,c,n,r,pattern):
    """Cost-unit grid; same musical output; independent cost categories.
    s is mature total internal saving, split switching first then other.
    c is incremental external compatibility. Common costs cancel.
    """
    stay=[]; adopt=[]
    for t in range(1,n+1):
        realized=F(s)*(F(1,2) if pattern=='ramp' and t<=6 else 1)
        extra=F(c)+(8 if pattern=='late_burden' and t>n//2 else 0)
        upkeep=F(2) if pattern=='ramp' and t<=6 else F(0)
        ss=min(F(8),realized); so=realized-ss
        stay.append(Period(F(8),F(4),F(2),F(1),F(20)))
        adopt.append(Period(8-ss,4-so,2+extra,1+upkeep,F(20)))
    return Initial(),Initial(learning=F(m,2),materials=F(m,4),verification=F(m,4)),stay,adopt

def run_case(m,s,c,n,r,pattern):
    return evaluate(*scenario(m,s,c,n,r,pattern),rate=r)

def fmt(x):
    if x is None:return ''
    return str(x)

def census(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    rows=[]
    for m,s,c,n,r,p in product((0,60,120),(0,3,6,9),(0,2,5,10),(12,36,60),(F(0),F(1,200),F(1,100)),('steady','ramp','late_burden')):
        x=run_case(m,s,c,n,r,p)
        rows.append(dict(migration=m,mature_savings=s,extra_compatibility=c,months=n,monthly_discount=fmt(r),pattern=p,
            initial_delta=fmt(x['initial_delta']),stay_pv=fmt(x['stay_pv']),adopt_pv=fmt(x['adopt_pv']),net_exact=fmt(x['net']),net_decimal=round(float(x['net']),6),
            first_payback=fmt(x['first_payback']),sustained_payback=fmt(x['sustained_payback']),
            outcome='adopt' if x['net']>0 else 'stay' if x['net']<0 else 'tie',
            **{f'pv_{k}':fmt(v) for k,v in x['components'].items()}))
    with (out/'migration_scenarios_v0_69.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    summary=[]
    for p in ('all','steady','ramp','late_burden'):
        group=[x for x in rows if p=='all' or x['pattern']==p]
        summary.append(dict(pattern=p,cases=len(group),**{k:sum(x['outcome']==k for x in group) for k in ('adopt','stay','tie')},
            first_crossing_then_negative=sum(x['first_payback']!='' and x['outcome']=='stay' for x in group),
            positive_initial_crossing_then_negative=sum(x['migration']>0 and x['first_payback']!='' and x['outcome']=='stay' for x in group),
            first_diff_sustained=sum(x['first_payback']!=x['sustained_payback'] for x in group)))
    with (out/'migration_summary_v0_69.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=summary[0]);w.writeheader();w.writerows(summary)
    examples={}
    for label,args in {'steady':(120,9,2,60,F(0),'steady'),'discounted':(120,9,2,60,F(1,100),'steady'),
                       'ramp':(120,9,2,60,F(1,100),'ramp'),'reversal':(60,6,2,36,F(0),'late_burden'),
                       'compatibility_dominates':(120,6,10,60,F(0),'steady'),
                       'no_architecture_advantage':(120,0,0,60,F(0),'steady')}.items():
        x=run_case(*args)
        examples[label]={'inputs':[fmt(v) for v in args],**{k:fmt(x[k]) for k in ('net','stay_pv','adopt_pv','initial_delta','first_payback','sustained_payback')},'net_decimal':float(x['net']), 'balances':[fmt(v) for v in x['balances']]}
    payload={'scope':'illustrative exact cost-unit grid, not probabilities or empirical estimates','summary':summary,'examples':examples,
             'thresholds':[dict(migration=120,months=n,monthly_rate=fmt(r),minimum_net_saving=float(constant_threshold(120,r,n))) for n,r in product((12,36,60),(F(0),F(1,200),F(1,100)))]}
    (out/'migration_economics_v0_69.json').write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')
    return payload

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--out',default=str(Path(__file__).resolve().parents[1]/'results'))
    print(json.dumps(census(p.parse_args().out)['summary'],indent=2))
