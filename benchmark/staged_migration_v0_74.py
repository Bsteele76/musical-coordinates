"""Exact four-state finite-horizon migration model; stipulated cost units."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path
import csv,json
STATES=range(4)
LABELS=('legacy','ordinal','frames','both')
POLICIES=('stay','immediate','deferred','monotone','single_step','reversible')
COSTS={'balanced':(4,4,0),'ordinal_expensive':(8,2,0),'bundle':(5,5,4)}
@dataclass(frozen=True)
class Scenario:
    cost: str='balanced'
    pattern: str='stable'
    hybrid: int=3
    synergy: int=0
    rate: F=F(0)
    budget: int|None=None
    horizon: int=4
    def __post_init__(self):
        if self.cost not in COSTS or self.pattern not in ('stable','improving','worsening') or min(self.hybrid,self.synergy,self.rate)<0 or self.horizon<1 or (self.budget is not None and self.budget<0):raise ValueError('invalid scenario')
def switch_cost(s,a,b):
    if a not in STATES or b not in STATES:raise ValueError('invalid state')
    x,y,bundle=COSTS[s.cost]; add=b&~a; remove=a&~b
    return x*bool(add&1)+y*bool(add&2)-bundle*(add==3)+remove.bit_count()
def flow(s,t,state):
    if not 0<=t<s.horizon or state not in STATES:raise ValueError('invalid time/state')
    crossing={'stable':1,'improving':5 if t<s.horizon//2 else 0,'worsening':0 if t<s.horizon//2 else 8}[s.pattern]
    return dict(intrinsic=4*bool(state&1)+3*bool(state&2), synergy=s.synergy*(state==3), compatibility=crossing*state.bit_count(), hybrid=s.hybrid*(state in (1,2)))
def allowed(s,policy,t,a,b):
    if policy not in POLICIES:raise ValueError('invalid policy')
    if s.budget is not None and switch_cost(s,a,b)>s.budget:return False
    if policy=='stay':return b==0
    if policy=='immediate':return b==3
    if policy=='deferred':return b in (0,3) and (a==0 or b==3)
    if policy=='monotone':return a&b==a
    if policy=='single_step':return a&b==a and (a^b).bit_count()<=1
    return True
def matrix(s):
    weights=[]
    for t in range(s.horizon):
        d=(1+F(s.rate))**(-t); end=d/(1+s.rate)
        flows=[flow(s,t,b) for b in STATES]
        gains=[f['intrinsic']+f['synergy']-f['compatibility']-f['hybrid'] for f in flows]
        weights.append([[end*gains[b]-d*switch_cost(s,a,b) for b in STATES] for a in STATES])
    scale=lcm(*(x.denominator for w in weights for row in w for x in row))
    return [[[int(x*scale) for x in row] for row in w] for w in weights],scale
def best(candidates):
    return min(candidates,key=lambda x:(-x[0],x[1]),default=None)
def optimal(s,policy):
    w,scale=matrix(s); dp={0:(0,())}
    for t in range(s.horizon):
        nxt={}
        for b in STATES:
            ans=best((value+w[t][a][b],path+(b,)) for a,(value,path) in dp.items() if allowed(s,policy,t,a,b))
            if ans is not None:nxt[b]=ans
        dp=nxt
    ans=best(dp.values())
    return None if ans is None else (F(ans[0],scale),ans[1])
def exhaustive(s):
    """Independent path enumeration, explicit policy checks, shared payoff matrix."""
    w,scale=matrix(s); winners={p:None for p in POLICIES}
    for path in product(STATES,repeat=s.horizon):
        pairs=list(zip((0,)+path,path))
        if s.budget is not None and any(switch_cost(s,a,b)>s.budget for a,b in pairs):continue
        score=sum(w[t][a][b] for t,(a,b) in enumerate(pairs)); candidate=(score,path)
        mono=all(a&b==a for a,b in pairs)
        flags=(all(b==0 for b in path),all(b==3 for b in path),mono and all(b in (0,3) for b in path),mono,mono and all((a^b).bit_count()<=1 for a,b in pairs),True)
        for p,ok in zip(POLICIES,flags):
            if ok and (winners[p] is None or (-score,path)<(-winners[p][0],winners[p][1])):winners[p]=candidate
    return {p:None if a is None else (F(a[0],scale),a[1]) for p,a in winners.items()}
def ledger(s,path):
    if len(path)!=s.horizon:raise ValueError('wrong horizon')
    out={k:F(0) for k in ('baseline','adopt','setup','intrinsic','synergy','compatibility','hybrid')}
    a=0
    for t,b in enumerate(path):
        d=(1+F(s.rate))**(-t); end=d/(1+s.rate); f=flow(s,t,b); setup=switch_cost(s,a,b)
        out['baseline']+=30*end; out['setup']+=d*setup
        for k,x in f.items():out[k]+=x*end
        out['adopt']+=d*setup+end*(30-f['intrinsic']-f['synergy']+f['compatibility']+f['hybrid']);a=b
    out['net']=out['baseline']-out['adopt']
    assert out['net']==out['intrinsic']+out['synergy']-out['compatibility']-out['hybrid']-out['setup']
    return out
def scenarios():
    for c,p,h,y,r,b,n in product(COSTS,('stable','improving','worsening'),(0,3,7),(0,4),(F(0),F(1,10)),(None,5),(4,6)):
        yield Scenario(c,p,h,y,r,b,n)
def path_name(path):return ' > '.join(LABELS[b] for b in path)
def census():
    for i,s in enumerate(scenarios(),1):
        exact=exhaustive(s)
        for p in POLICIES:
            opt=optimal(s,p);assert opt==exact[p],(s,p,opt,exact[p])
            row=dict(id=i,cost=s.cost,pattern=s.pattern,hybrid=s.hybrid,synergy=s.synergy,rate=str(s.rate),budget='unlimited' if s.budget is None else s.budget,horizon=s.horizon,policy=p,feasible=opt is not None)
            if opt is None:yield dict(row,path='',end_state='',switches='',net='',baseline='',adopt='',setup='',intrinsic='',synergy_pv='',compatibility='',hybrid_pv='');continue
            val,path=opt; l=ledger(s,path);assert l['net']==val
            yield dict(row,path=path_name(path),end_state=LABELS[path[-1]],switches=sum(a!=b for a,b in zip((0,)+path,path)),net=str(val),baseline=str(l['baseline']),adopt=str(l['adopt']),setup=str(l['setup']),intrinsic=str(l['intrinsic']),synergy_pv=str(l['synergy']),compatibility=str(l['compatibility']),hybrid_pv=str(l['hybrid']))
def summarize(rows):
    grouped={}
    for r in rows:grouped.setdefault(r['id'],{})[r['policy']]=r
    counts={p:{'positive':0,'zero':0,'negative':0,'infeasible':0} for p in POLICIES}
    for r in rows:
        x=F(r['net']) if r['feasible'] else None
        counts[r['policy']]['infeasible' if x is None else 'positive' if x>0 else 'negative' if x<0 else 'zero']+=1
    comparisons={}
    for a,b in [('monotone','deferred'),('reversible','monotone'),('single_step','deferred'),('deferred','immediate')]:
        c=dict(higher=0,equal=0,lower=0,unmatched=0)
        for g in grouped.values():
            x,y=g[a],g[b]
            if not x['feasible'] or not y['feasible']:c['unmatched']+=1;continue
            delta=F(x['net'])-F(y['net']);c['higher' if delta>0 else 'lower' if delta<0 else 'equal']+=1
        comparisons[a+'_vs_'+b]=c
    return dict(scenarios=len(grouped),policy_results=len(rows),counts=counts,comparisons=comparisons,immediate_infeasible_positive_monotone=sum(not g['immediate']['feasible'] and F(g['monotone']['net'])>0 for g in grouped.values()),optimal_reversible_end_states={k:sum(g['reversible']['end_state']==k for g in grouped.values()) for k in LABELS},enumerated_paths=sum(4**g['stay']['horizon'] for g in grouped.values()))
def main(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True);rows=list(census());summary=summarize(rows)
    with (out/'staged_migration_paths_v0_74.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    (out/'staged_migration_summary_v0_74.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
if __name__=='__main__':main(Path(__file__).resolve().parents[1]/'results')
