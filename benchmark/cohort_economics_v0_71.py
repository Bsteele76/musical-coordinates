"""v0.71: declared prerequisites and illustrative economic costs, not learner data.
Run: python benchmark/cohort_economics_v0_71.py
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import csv, json, sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import curriculum_efficiency_v0_66 as curriculum
import migration_economics_v0_69 as migration

TASKS=curriculum.TASKS
# All comparisons use the same future competency set and output contract.
PROFILES={'matched_preselected':('preselected','native_preselected'),
          'shared_routing':('shared','native'),
          'equivalent_foundation':('native_preselected','native_preselected')}
COHORTS={'beginner':(), 'melody':('melody',),
         'three_subjects':('melody','construction','harmony'),
         'six_subjects':('melody','construction','harmony','guitar','staff','modal'),
         'experienced':TASKS}
TRANSFERS=('semantic','domain_only')
WEIGHTS={'equal':{'math':1,'domain':1,'codec':1,'practice':1,'route':1},
         'domain_expensive':{'math':1,'domain':5,'codec':1,'practice':1,'route':1}}

@lru_cache(None)
def required(profile,contract,grain,tasks):
    s=curriculum.required(profile,contract,tasks)
    if grain=='coarse': s=frozenset(map(curriculum.coarse,s))
    # Same route name can mean a different routing association in v0.66.
    # No automatic cross-architecture reuse of these associations.
    return frozenset(r+'@'+profile if r.startswith('route:') else r for r in s)

def weighted(entries,weights):
    return sum(weights[r.split(':',1)[0]] for r in entries)

def acquisition(comparison,contract,grain,prior_tasks,transfer='semantic',weight='equal'):
    sp,ap=PROFILES[comparison]; w=WEIGHTS[weight]
    prior=required(sp,contract,grain,tuple(prior_tasks))
    stay=required(sp,contract,grain,TASKS)
    adopt=required(ap,contract,grain,TASKS)
    # Domain-only is a deliberately pessimistic migration stress test, not
    # an estimate. A person staying retains all prior learned requirements.
    credited=prior if transfer=='semantic' else frozenset(r for r in prior if r.startswith('domain:'))
    if sp==ap: credited=prior  # equivalent foundation: no artificial forgetting
    sx=stay-prior; ax=adopt-credited
    return dict(prior=prior,stay=stay,adopt=adopt,credited=credited,
                stay_new=sx,adopt_new=ax,stay_reused=stay&prior,adopt_reused=adopt&credited,
                stay_cost=weighted(sx,w),adopt_cost=weighted(ax,w),
                original_stay_cost=weighted(stay,w),original_adopt_cost=weighted(adopt,w))

@lru_cache(None)
def annuity(rate,n): return migration.annuity(rate,n)

def evaluate(a,setup,months,gain,compat,rate=F(0)):
    if min(setup,months,gain,compat,rate)<0 or months==0: raise ValueError('invalid inputs')
    # Net recurring differential: gain excludes initial learning savings.
    # Compatibility is extra monetary-equivalent burden; no network share forecast.
    m=F(a['adopt_cost']+setup-a['stay_cost']); q=annuity(rate,months)
    stay_pv=F(a['stay_cost'])+q*gain
    adopt_pv=F(a['adopt_cost']+setup)+q*compat
    net=stay_pv-adopt_pv
    assert net==q*(gain-compat)-m
    threshold=m/q
    return dict(initial_delta=m,stay_pv=stay_pv,adopt_pv=adopt_pv,net=net,
                required_net_flow=threshold,outcome='adopt' if net>0 else 'stay' if net<0 else 'tie')

def acquisition_row(comparison,contract,grain,cohort,transfer,weight,tasks):
    a=acquisition(comparison,contract,grain,tasks,transfer,weight)
    return dict(comparison=comparison,contract=contract,grain=grain,cohort=cohort,
                transfer=transfer,weight=weight,prior_tasks=';'.join(tasks),
                **{k:len(a[k]) for k in ('prior','stay','adopt','credited','stay_new','adopt_new','stay_reused','adopt_reused')},
                **{k:a[k] for k in ('stay_cost','adopt_cost','original_stay_cost','original_adopt_cost')},
                initial_learning_delta=a['adopt_cost']-a['stay_cost'])

def census():
    acq=[]; rows=[]; subsets=[]
    for comparison,contract,grain,(cohort,tasks),transfer,weight in product(PROFILES,curriculum.CONTRACTS,('fine','coarse'),COHORTS.items(),TRANSFERS,WEIGHTS):
        a=acquisition(comparison,contract,grain,tasks,transfer,weight)
        base=acquisition_row(comparison,contract,grain,cohort,transfer,weight,tasks); acq.append(base)
        for setup,n,gain,compat,rate in product((0,4),(12,60),(0,1,3),(0,2),(F(0),F(1,100))):
            v=evaluate(a,setup,n,gain,compat,rate)
            rows.append({**base,'setup':setup,'months':n,'gain':gain,'compatibility':compat,'monthly_discount':str(rate),
                         **{k:str(v[k]) for k in ('initial_delta','stay_pv','adopt_pv','net','required_net_flow')},
                         'net_decimal':round(float(v['net']),6),'outcome':v['outcome']})
    # Independent of selected cohort definitions: all possible prior task subsets.
    for comparison,contract,grain,transfer,mask in product(PROFILES,curriculum.CONTRACTS,('fine','coarse'),TRANSFERS,range(256)):
        tasks=tuple(t for i,t in enumerate(TASKS) if mask>>i&1)
        subsets.append({'mask':mask,**acquisition_row(comparison,contract,grain,'subset',transfer,'equal',tasks)})
    return acq,rows,subsets

def summarize(rows):
    groups=defaultdict(Counter)
    for r in rows: groups[(r['comparison'],r['contract'],r['grain'],r['cohort'],r['transfer'])][r['outcome']]+=1
    return [dict(comparison=k[0],contract=k[1],grain=k[2],cohort=k[3],transfer=k[4],
                 **{o:c[o] for o in ('adopt','stay','tie')}) for k,c in sorted(groups.items())]

def write_csv(path,rows):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def main():
    out=Path(__file__).resolve().parents[1]/'results';out.mkdir(exist_ok=True)
    a,r,s=census(); z=summarize(r)
    for name,data in [('acquisition',a),('scenarios',r),('prior_subsets',s),('summary',z)]:
        write_csv(out/f'cohort_{name}_v0_71.csv',data)
    examples=[x for x in a if x['comparison']=='matched_preselected' and x['grain']=='fine' and x['weight']=='equal']
    report={'acquisition_cases':len(a),'economic_scenarios':len(r),'prior_subset_cases':len(s),
            'outcomes':dict(Counter(x['outcome'] for x in r)), 'examples':examples,
            'notes':'All costs are hypothetical weighted entries or commensurate cost units. No probabilities or observed learning costs.'}
    (out/'cohort_economics_v0_71.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='examples'},indent=2))
if __name__=='__main__': main()
