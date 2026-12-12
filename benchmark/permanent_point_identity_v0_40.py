"""Stage I-B: local registered addresses; no absolute pitch layer.
Counts actual executed address derivations and materialized writes, separately.
A unit derivation is a semantic operation, not a CPU instruction or mental step.
"""
import csv
import json
from collections import Counter
from itertools import product
from pathlib import Path
from dataclasses import dataclass, asdict

LAND = (0, 2, 4, 5, 7, 9, 11)
GAPS = (2, 2, 1, 2, 2, 2, 1)
PROFILES = ('permanent', 'eager_shared', 'eager_modal_table', 'lazy_ordinal')


def lift(n):
    q, r = divmod(n, 7)
    return q*12 + LAND[r]


def home_location(period, home):
    assert period in (7, 12) and 0 <= home < 7
    return home if period == 7 else LAND[home]


def address(p, h, period):
    q, r = divmod(p-h, period)
    return (r + int(period == 7), q)


def recover(label, h, period):
    r, q = label
    return h + q*period + r-int(period == 7)


def independent_address(p, h, period):
    # Walk from the home with a directional counter, not subtraction/divmod.
    r, q, cur = 0, 0, h
    while cur != p:
        if cur < p:
            cur += 1; r += 1
            if r == period: r = 0; q += 1
        else:
            cur -= 1; r -= 1
            if r == -1: r = period-1; q -= 1
    return (r+int(period == 7), q)


def knowledge(period, residue):
    """One row of permanent geography, with no registered or modal fields."""
    if period == 7:
        return ('land', residue, tuple(lift(residue+i)-lift(residue) for i in (0,2,4,6)), GAPS[residue-1], GAPS[residue])
    if residue in LAND:
        return knowledge(7, LAND.index(residue))
    # Ocean metadata includes flanking permanent chromatic points.
    return ('ocean', residue, (residue-1)%12, (residue+1)%12)


def shared_map(period):
    return tuple(knowledge(period, p) for p in range(period))


def modal_maps(period):
    base = shared_map(period)
    return tuple(tuple(base[(d+home_location(period,h))%period] for d in range(period)) for h in range(7))


def changed_count(points, h, k, period):
    return sum(address(p,h,period) != address(p,k,period) for p in points)


@dataclass
class Cost:
    header_updates: int = 0
    initial_address_derivations: int = 0
    relabel_writes: int = 0
    relabel_derivations: int = 0
    knowledge_address_derivations: int = 0
    functional_address_derivations: int = 0
    knowledge_lookups: int = 0
    functional_outputs: int = 0
    map_entries: int = 0
    map_build_derivations: int = 0
    map_build_lookups: int = 0
    @property
    def online_derivations(self):
        return self.relabel_derivations+self.knowledge_address_derivations+self.functional_address_derivations


def simulate(period, points, initial_home, events, profile):
    """Task: retain the given registered points; process home declarations;
    answer exact permanent-knowledge and/or home-relative registered queries.
    Input is identical local fixed positions for all profiles. Outputs identical.
    A relative label is one (degree, home-relative octave) slot. Rehome is
    charged one semantic derivation, including register recomputation; its
    internal primitive arithmetic is NOT counted here. No per-query conversion
    is charged merely because a label is conventional.
    """
    if profile not in PROFILES: raise ValueError(profile)
    eager = profile.startswith('eager')
    table = profile == 'eager_modal_table'
    c = Cost(map_entries=period*7 if table else period)
    base = None if table else shared_map(period)
    maps = modal_maps(period) if table else None
    if table:
        c.map_build_derivations = period*7
        c.map_build_lookups = period*7
    h = initial_home
    loc = home_location(period,h)
    if eager:
        stored = [address(p,loc,period) for p in points]
        c.initial_address_derivations = len(points)
    else: stored = list(points)
    outputs=[]
    for op,arg in events:
        if op == 'home':
            if arg != h:
                c.header_updates += 1
                newloc = home_location(period,arg)
                if eager:
                    for i,(d,q) in enumerate(stored):
                        # Direct rehome of the relative offset. No recovery of p.
                        shifted = q*period + d-int(period==7) + loc-newloc
                        newq,newd=divmod(shifted,period)
                        newlabel=(newd+int(period==7),newq)
                        assert newlabel != stored[i]
                        stored[i]=newlabel
                        c.relabel_derivations += 1
                        c.relabel_writes += 1
                h,loc=arg,newloc
        elif op == 'knowledge':
            c.knowledge_lookups += 1
            if table:
                outputs.append(maps[h][stored[arg][0]-int(period==7)])
            elif eager:
                c.knowledge_address_derivations += 1
                outputs.append(base[recover(stored[arg],loc,period)%period])
            else: outputs.append(base[stored[arg]%period])
        elif op == 'function':
            c.functional_outputs += 1
            if eager: outputs.append(stored[arg])
            else:
                c.functional_address_derivations += 1
                outputs.append(address(stored[arg],loc,period))
        else: raise ValueError(op)
    # Verify retained registered points, including negative octaves.
    assert (tuple(recover(x,loc,period) for x in stored) if eager else tuple(stored)) == tuple(points)
    return outputs,c


def reference(period, points, h, events):
    out=[]
    for op,arg in events:
        if op=='home': h=arg
        elif op=='knowledge': out.append(knowledge(period,points[arg]%period))
        elif op=='function': out.append(independent_address(points[arg],home_location(period,h),period))
    return out


def workloads():
    # Fixed deterministic matrix: 2 spaces x 3 registered sizes x 4 home traces
    # x 4 workloads. Includes stable context, repeated declarations and dense
    # functional queries, which can favor eager storage. Not a song corpus.
    traces=((0,0,0,0,0,0,0), (0,4,4,5,0,6,6), tuple(range(7)), (6,0,6,0,6,0,6))
    for period,octaves,ti,mix in product((7,12),(1,3,7),range(4),('geography','function','mixed','home_only')):
        points=tuple(range(-(octaves//2)*period, -(octaves//2)*period+octaves*period))
        trace=traces[ti]
        events=[]
        for home in trace:
            events.append(('home',home))
            if mix in ('geography','mixed'):
                events.extend(('knowledge',i) for i in range(len(points)))
            if mix in ('function','mixed'):
                # Repeated relative outputs are deliberately allowed.
                events.extend(('function',i) for _ in range(2) for i in range(len(points)))
        yield f'{period}-{octaves}-{ti}-{mix}',period,points,trace[0],tuple(events),mix,ti


def analyze():
    rows=[]
    for name,period,points,h,events,mix,ti in workloads():
        expect=reference(period,points,h,events)
        for profile in PROFILES:
            out,c=simulate(period,points,h,events,profile)
            assert out==expect, (name,profile)
            rows.append(dict(workload=name,period=period,points=len(points),mix=mix,trace=ti,profile=profile,**asdict(c),online_derivations=c.online_derivations))
    totals={}
    for profile in PROFILES:
        selected=[r for r in rows if r['profile']==profile]
        totals[profile]={key:sum(r[key] for r in selected) for key in (*asdict(Cost()).keys(),'online_derivations')}
    comparison=Counter()
    for i in range(0,len(rows),len(PROFILES)):
        f,e,t,l=rows[i:i+4]
        for candidate in (e,t):
            d=candidate['online_derivations']-f['online_derivations']
            comparison[candidate['profile']+('_more' if d>0 else '_less' if d<0 else '_equal')]+=1
        assert all(f[k]==l[k] for k in (*asdict(Cost()).keys(),'online_derivations'))
    summary=dict(workloads=len(rows)//4,profile_rows=len(rows),totals=totals,online_comparison=dict(comparison),
        one_cycle_continental_changes=42*7,one_cycle_chromatic_changes=42*12,
        permanent_changes=0,notes='Totals sum independent workloads. Map entries are entries per independent workload summed, not unique global storage. Setup separate; online derivations exclude relabel writes, header updates and common output/lookup actions.')
    return rows,summary


if __name__=='__main__':
    rows,summary=analyze()
    path=Path(__file__).resolve().parents[1]/'results'; path.mkdir(exist_ok=True)
    with (path/'permanent_point_identity_v0_40.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
    (path/'permanent_point_identity_v0_40.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))
