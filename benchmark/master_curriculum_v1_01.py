"""Independent Python reference for candidate scheduling, not learning efficacy."""
import json
from pathlib import Path
from graphlib import TopologicalSorter
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'docs/research/v101/curriculum.json'
POLICIES={'task':'rhythm ear instrument melody harmony literacy advanced geometry general'.split(), 'integrated':'ear geometry rhythm instrument melody harmony literacy general advanced'.split(), 'foundation':'geometry ear rhythm instrument melody harmony general literacy advanced'.split()}
COSTS={'equal':{},'ear':{'ear':3,'rhythm':2,'instrument':2},'symbolic':{'geometry':2,'literacy':3,'harmony':2}}
def report(data):
    nodes=data['nodes']; ids=[n['id'] for n in nodes]; graph={n['id']:set(n['requires']) for n in nodes}
    assert len(graph)==len(nodes) and all(p in graph for deps in graph.values() for p in deps)
    topo=list(TopologicalSorter(graph).static_order()); assert len(topo)==len(ids)
    ancestors={}
    for i in topo: ancestors[i]=graph[i].union(*(ancestors[p] for p in graph[i]))
    dependents={i:sum(i in a for a in ancestors.values()) for i in ids}
    cases={}
    for s,weights in COSTS.items():
        cases[s]={}
        for p,rank in POLICIES.items():
            known={};order=[];elapsed=0
            while len(order)<len(nodes):
                n=min((n for n in nodes if n['id'] not in known and graph[n['id']]<=known.keys()),key=lambda n:(rank.index(n['track']),ids.index(n['id'])))
                elapsed+=weights.get(n['track'],1);known[n['id']]=elapsed;order.append(n['id'])
            ready={m['id']:max(known[i] for i in m['requires']) for m in data['milestones']}
            cases[s][p]={'order':order,'total':elapsed,'ready':ready,'mean':sum(ready.values())/len(ready)}
    return {'nodes':len(nodes),'edges':sum(map(len,graph.values())),'tracks':len(data['tracks']),'milestones':len(data['milestones']),'descendant_counts':dependents,'cases':cases}
if __name__=='__main__': print(json.dumps(report(json.loads(DATA.read_text())),indent=2))
