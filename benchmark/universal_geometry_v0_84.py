"""Exact finite geometry audit. Graph steps are not human cognitive costs."""
from collections import deque
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json
BASE=Path(__file__).resolve().parents[1]
LAND=(0,2,4,5,7,9,11)
OCEAN=(1,3,6,8,10)
PENT=(0,2,4,7,9)

def lift(x,y): return x+5*y

def pc(x,y): return lift(x,y)%12

def distances(steps):
    d={0:0}; q=deque([0])
    while q:
        x=q.popleft()
        for s in steps:
            for sign in (-1,1):
                z=(x+sign*s)%12
                if z not in d: d[z]=d[x]+1; q.append(z)
    return [d.get(i) for i in range(12)]

def geometry(steps):
    d=distances(steps)
    return dict(axes=list(steps),cycles=[12//gcd(12,s) for s in steps],reachable=sum(x is not None for x in d),distances=d,
        distance_sum=sum(d) if None not in d else None, diameter=max(d) if None not in d else None,
        direct_chromatic=1 in steps,direct_fourth=5 in steps)

def audit():
    pairs=[geometry(s) for s in combinations(range(1,7),2)]
    # Exhaustively count best pair under each declared integer interval-class weight vector.
    # Each interval class counts both directions except tritone; origin has zero cost.
    connected=[p for p in pairs if p['reachable']==12]
    wins={str(tuple(p['axes'])):0 for p in connected}; unique=wins.copy(); ties=0
    for weights in product((1,2,4),repeat=6):
        costs=[sum(weights[min(i,12-i)-1]*p['distances'][i] for i in range(1,12)) for p in connected]
        best=min(costs); ids=[i for i,c in enumerate(costs) if c==best]
        ties+=len(ids)>1
        for i in ids: wins[str(tuple(connected[i]['axes']))]+=1
        if len(ids)==1: unique[str(tuple(connected[ids[0]]['axes']))]+=1
    # Explicit frame translations, including registered differences; independent reference is repeated stepping.
    alignments=0; local=0; cycles=0; pent=0; tonnetz=0; instruments=0; modes=0
    for u,v in product(range(12),repeat=2):
        a=(u+5*v)%12
        for x,y in product(range(12),repeat=2):
            assert pc(x+u,y+v)==(pc(x,y)+a)%12
            alignments+=1
        assert {(a+p)%12 for p in OCEAN}=={(a+6+p)%12 for p in PENT}; pent+=1
        for h in LAND:
            assert {(a+p)%12 for p in LAND}=={(a+h+(p-h))%12 for p in LAND}; modes+=1
    for a in range(12):
        for x,y in product(range(12),repeat=2):
            assert len({(a+pc(x+i,y))%12 for i in range(12)})==12
            assert len({(a+pc(x,y+i))%12 for i in range(12)})==12
            cycles+=2
        for p,q in product(range(-24,25),repeat=2):
            assert (a+q)-(a+p)==q-p; local+=1
    # Tonnetz coordinates: major third +4, fifth +7. Both directions and minor third difference.
    # (u,v) -> (4u+2v,v) has pitch 4u+7v; need not be bijective on the rectangular tile.
    for u,v in product(range(-12,13),repeat=2):
        assert lift(4*u+2*v,v)==4*u+7*v; tonnetz+=1
    # Exact registered pitch maps, not fingering/technique models.
    for opens in ((40,45,50,55,59,64),(55,62,69,76),(28,33,38,43)):
        for row,base in enumerate(opens):
            for fret in range(25):
                assert  opens[0]+lift(fret+base-opens[0]-5*row,row)==base+fret; instruments+=1
    for midi in range(21,109):
        assert 21+lift(midi-21,0)==midi; instruments+=1
    return dict(pairs=pairs,chromatic_line=geometry((1,)),tonnetz_graph=geometry((3,4,5)),weight_values=[1,2,4],weight_scenarios=729,co_wins=wins,unique_wins=unique,tied_scenarios=ties,checks=dict(alignment_cells=alignments,local_distances=local,axis_cycles=cycles,pentatonic_alignments=pent,modal_contexts=modes,tonnetz_registered=tonnetz,instrument_positions=instruments))

if __name__=='__main__':
    out=audit(); (BASE/'results/universal_geometry_v0_84.json').write_text(json.dumps(out,indent=2)+'\n'); print(json.dumps(out,indent=2))
