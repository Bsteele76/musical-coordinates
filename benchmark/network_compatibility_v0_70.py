"""Exact static network-opportunity model; all inputs hypothetical.
Positive incremental benefit favors adoption. Shares are demand-weighted,
not population estimates. Cross costs apply per attempted opportunity.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import csv, json
from benchmark.migration_economics_v0_69 import annuity

@dataclass(frozen=True)
class Bridge:
    quality: F
    cost: F
    def __post_init__(self):
        if not 0 <= self.quality <= 1 or self.cost < 0:
            raise ValueError('invalid bridge')
    def burden(self,value):
        if value < 0: raise ValueError('negative opportunity value')
        return self.cost + (1-self.quality)*value

@dataclass(frozen=True)
class Policy:
    name: str
    adopt_direct: Bridge
    stay_direct: Bridge
    adopt_resource: Bridge
    stay_resource: Bridge


def bridge(q,c): return Bridge(F(q),F(c))
def symmetric(name,d,r): return Policy(name,d,d,r,r)
POLICIES=(
    symmetric('isolated',bridge(0,0),bridge(0,0)),
    symmetric('partial',bridge('3/4',1),bridge('1/2','1/2')),
    symmetric('perfect_costly',bridge(1,3),bridge(1,2)),
    symmetric('perfect_cheap',bridge(1,'1/2'),bridge(1,'1/4')),
    Policy('asymmetric',bridge('9/10','3/4'),bridge('1/2','1/2'),bridge('3/4','1/2'),bridge('1/4','1/4')),
    symmetric('perfect_free',bridge(1,0),bridge(1,0)),
)


def access(native,q):
    if not 0<=native<=1 or not 0<=q<=1: raise ValueError('invalid share')
    return native+(1-native)*q


def channel(p,v,adopt,stay):
    """Same total opportunity demand; failed access is opportunity loss, not cash expense."""
    a=access(p,adopt.quality); s=access(1-p,stay.quality)
    out=dict(adopt_access=a,stay_access=s,adopt_spend=(1-p)*adopt.cost,stay_spend=p*stay.cost,
             adopt_loss=(1-a)*v,stay_loss=(1-s)*v)
    out['adopt_total']=out['adopt_spend']+out['adopt_loss']
    out['stay_total']=out['stay_spend']+out['stay_loss']
    assert out['adopt_total']==(1-p)*adopt.burden(v)
    assert out['stay_total']==p*stay.burden(v)
    return out


def threshold(a,s,g,u,k):
    """Unclipped tied-share threshold; None means impossible; zero slope handled."""
    if min(a,s)<0: raise ValueError('negative burden')
    if a+s==0: return ('all',F(0)) if g-u>=k else ('none',None)
    t=(k+u+a-g)/(a+s)
    return ('all',t) if t<=0 else ('none',t) if t>1 else ('threshold',t)


def evaluate(p,z,policy,gain,migration,horizon,rate=F(0),upkeep=F(0),direct_value=F(6),resource_value=F(4)):
    p,z,gain,migration,rate,upkeep,direct_value,resource_value=map(F,(p,z,gain,migration,rate,upkeep,direct_value,resource_value))
    if horizon<=0 or min(gain,migration,rate,upkeep,direct_value,resource_value)<0: raise ValueError('invalid economic inputs')
    d=channel(p,direct_value,policy.adopt_direct,policy.stay_direct)
    r=channel(z,resource_value,policy.adopt_resource,policy.stay_resource)
    a=policy.adopt_direct.burden(direct_value)+policy.adopt_resource.burden(resource_value)
    s=policy.stay_direct.burden(direct_value)+policy.stay_resource.burden(resource_value)
    # common base cost arbitrary and cancels; intrinsic differential is a scenario input.
    base=F(20); factor=annuity(rate,horizon)
    stay= factor*(base+gain+d['stay_total']+r['stay_total'])
    adopt=migration+factor*(base+upkeep+d['adopt_total']+r['adopt_total'])
    network=d['adopt_total']+r['adopt_total']-d['stay_total']-r['stay_total']
    flow=gain-upkeep-network
    net=stay-adopt
    assert net==factor*flow-migration
    # independent two-channel linear identity
    assert flow==gain-upkeep-a+p*(policy.adopt_direct.burden(direct_value)+policy.stay_direct.burden(direct_value))+z*(policy.adopt_resource.burden(resource_value)+policy.stay_resource.burden(resource_value))
    kind,t=threshold(a,s,gain,upkeep,migration/factor)
    if p==z:
        assert (net>=0)==(kind=='all' or (kind=='threshold' and p>=t))
    return dict(p=p,z=z,policy=policy.name,gain=gain,migration=migration,horizon=horizon,rate=rate,upkeep=upkeep,
                direct_adopt_access=d['adopt_access'],direct_stay_access=d['stay_access'],resource_adopt_access=r['adopt_access'],resource_stay_access=r['stay_access'],
                adopt_spend=d['adopt_spend']+r['adopt_spend'],stay_spend=d['stay_spend']+r['stay_spend'],
                adopt_loss=d['adopt_loss']+r['adopt_loss'],stay_loss=d['stay_loss']+r['stay_loss'],
                adopt_full_cross_burden=a,stay_full_cross_burden=s,network_penalty=network,net_flow=flow,annuity=factor,
                stay_pv=stay,adopt_pv=adopt,net=net,tied_threshold_status=kind,tied_threshold=t,
                outcome='adopt' if net>0 else 'stay' if net<0 else 'tie')


def census():
    return [evaluate(p,z,b,g,m,n,r,upkeep=1) for p,z,b,g,m,n,r in product(
        map(F,['0','1/4','1/2','3/4','1']),map(F,['0','1/2','1']),POLICIES,(0,4,8),(0,60),(12,60),map(F,['0','1/100']))]


def summary(rows):
    groups=[]
    for b in POLICIES:
        sub=[x for x in rows if x['policy']==b.name]
        zero=[x for x in sub if x['p']==x['z']==0]
        groups.append(dict(policy=b.name,scenarios=len(sub),**{k:sum(x['outcome']==k for x in sub) for k in ('adopt','stay','tie')},
            zero_share_scenarios=len(zero),zero_share_adopt=sum(x['outcome']=='adopt' for x in zero),zero_share_tie=sum(x['outcome']=='tie' for x in zero)))
    return groups


def examples():
    return [evaluate(F(p),F(z),b,4,60,60,upkeep=1) for b in POLICIES for p,z in [('0','0'),('1/2','1/2'),('1','1'),('0','1'),('1','0')]]


def write(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    rows=census(); groups=summary(rows); ex=examples()
    def csvfile(name,items):
        with (out/name).open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=list(items[0]));w.writeheader();w.writerows(items)
    csvfile('network_scenarios_v0_70.csv',rows);csvfile('network_summary_v0_70.csv',groups);csvfile('network_examples_v0_70.csv',ex)
    payload=dict(scenarios=len(rows),groups=groups,examples=ex,assumptions=dict(direct_value=6,resource_value=4,upkeep=1,common_cost=20,
        units='hypothetical equivalent cost units per period',share='demand-weighted native availability, excluding focal decision maker',
        policy_parameters=[dict(name=b.name,**{k:dict(quality=getattr(b,k).quality,cost=getattr(b,k).cost) for k in ('adopt_direct','stay_direct','adopt_resource','stay_resource')}) for b in POLICIES]))
    (out/'network_compatibility_v0_70.json').write_text(json.dumps(payload,default=str,indent=2)+'\n')
    return payload

if __name__=='__main__':
    p=write(Path(__file__).resolve().parents[1]/'results');print(json.dumps(p['groups'],indent=2))
