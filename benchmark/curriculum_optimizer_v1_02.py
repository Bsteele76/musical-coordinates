"""Independent evaluator for v1.02 saved schedules; not a replica of the heuristic search."""
from pathlib import Path
import json, math
from graphlib import TopologicalSorter
from master_curriculum_v1_01 import COSTS, report as baseline_report
ROOT=Path(__file__).resolve().parents[1]
GROUPS={'foundation':['map'],'practice':['first_echo','steady_phrase','modal','instruments'],'reuse':['transposition','harmonic','voice','creative','analysis'],'transfer':['transfer'],'compatibility':['literacy']}
def closure(graph):
    out={}
    for n in TopologicalSorter(graph).static_order():out[n]=set(graph[n]).union(*(out[p] for p in graph[n]))
    return out

def evaluate(d,order,settings):
    nodes={n['id']:n for n in d['nodes']}; assert len(order)==len(nodes) and set(order)==set(nodes)
    elapsed=0; completion={}; review=settings['review']; assert review in (0,5)
    for j,i in enumerate(order):
        assert set(nodes[i]['requires'])<=completion.keys()
        if review and j and j%review==0:elapsed+=1
        elapsed+=COSTS[settings['scenario']].get(nodes[i]['track'],1);completion[i]=elapsed
    ready={m['id']:max(completion[p] for p in m['requires']) for m in d['milestones']}
    weights=settings['weights']; norm=sum(weights.values()); assert norm>0
    w={m:weights[g]/norm/len(ms) for g,ms in GROUPS.items() for m in ms};assert set(w)==set(ready)
    score=sum(w[m]*t for m,t in ready.items())
    area=sum(sum(w[m] for m,t in ready.items() if t<=u) for u in range(elapsed))
    assert math.isclose(area,elapsed-score,abs_tol=1e-9)
    return dict(total=elapsed,completion=completion,ready=ready,score=score,area=area)

def verify(d,report):
    graph={n['id']:set(n['requires']) for n in d['nodes']};anc=closure(graph)
    redundant={(n,p) for n,ps in graph.items() for p in ps if any(p in anc[q] for q in ps-{p})}
    assert redundant=={(x['concept'],x['prerequisite']) for x in report['redundant_edges']}
    assert closure({n:ps-{p for q,p in redundant if q==n} for n,ps in graph.items()})==anc
    baseline=baseline_report(d);count=0
    for case in [*report['cases'],report['review']]:
        s=case['settings'];assert 0<case['eligible']<=case['unique']<=case['attempts']; assert case['attempts']==s['samples']+3+case['swaps']
        assert case['deadlines']=={k:case['baseline']['task']['ready'][k]+v for k,v in [('first_echo',3),('steady_phrase',6)]}
        for policy,r in [*case['baseline'].items(),('best',case['best'])]:
            if policy!='best':assert r['order']==baseline['cases'][s['scenario']][policy]['order']
            calc=evaluate(d,r['order'],s)
            for k in ['total','completion','ready']:assert calc[k]==r[k]
            for k in ['score','area']:assert math.isclose(calc[k],r[k],abs_tol=1e-9)
            eligible=not s['guard'] or all(r['ready'][k]<=v for k,v in case['deadlines'].items());assert r['eligible']==eligible
            if policy=='best':assert eligible
            elif eligible:assert case['best']['score']<=r['score']+1e-9
            count+=1
    return count
if __name__=='__main__':
    d=json.loads((ROOT/'docs/research/v101/curriculum.json').read_text());r=json.loads((ROOT/'results/curriculum_optimizer_v1_02.json').read_text());print('Independently verified schedules:',verify(d,r))
