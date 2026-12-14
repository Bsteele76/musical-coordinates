"""Matched workflow cost vectors. Synthetic operations, not cognitive timing.
All methods solve the same v0.79 contracts on v0.81 source trajectories.
Persistent caches use exact value keys, a common scalar-slot budget and LRU.
"""
from collections import Counter, OrderedDict
from itertools import product
from pathlib import Path
import json
from benchmark import shared_task_information_v0_81 as prev
from benchmark import task_information_v0_79 as ref

ROOT=Path(__file__).resolve().parents[1]
STRATEGIES=('isolated_reconstruction','retained_reconstruction','answer_cache','navigation','hybrid')
BUDGETS=(16,64,256)
CYCLES=3
SCHEDULES=('interleaved','grouped')
# Shared fixed geometry/tuning and output production excluded equally from comparative scores.
COST_FIELDS=('acquire','read','arithmetic','geometry_read','comparison','key_slot','probe','touch','insert_slot','evict_slot','storage_slot_step')
WEIGHTS={
 'unit_work':dict(zip(COST_FIELDS,(1,1,1,1,1,1,1,1,1,1,0))),
 'acquisition_heavy':dict(zip(COST_FIELDS,(10,1,1,1,1,1,1,1,1,1,0))),
 'arithmetic_heavy':dict(zip(COST_FIELDS,(1,1,8,2,1,1,1,1,1,1,0))),
 'cheap_retrieval':dict(zip(COST_FIELDS,(4,1,4,2,1,0,1,0,0,0,0))),
 'storage_sensitive':dict(zip(COST_FIELDS,(4,1,4,2,1,1,1,1,1,1,1))),
}

def slots(x):
    # Logical scalar slots, not bytes: empty tuple needs one slot for its length/tag.
    return 1+sum(slots(v) for v in x) if isinstance(x,tuple) else 1

class Store:
    def __init__(self,budget,c):
        self.budget=budget; self.c=c; self.data=OrderedDict(); self.used=0; self.peak=0
    def get(self,key,produce,kind):
        c=self.c; c['key_slot']+=slots(key); c['probe']+=1; c[kind+'_probes']+=1
        if key in self.data:
            value,size=self.data[key]; self.data.move_to_end(key); c['touch']+=1; c[kind+'_hits']+=1
            return value
        c[kind+'_misses']+=1
        value=produce(); size=slots(key)+slots(value)
        if size<=self.budget:
            while self.used+size>self.budget:
                _,(_,old)=self.data.popitem(last=False); self.used-=old; c['evict_slot']+=old
            self.data[key]=(value,size); self.used+=size; c['insert_slot']+=size
            self.peak=max(self.peak,self.used)
        else: c['oversize']+=1
        assert self.used<=self.budget
        assert self.used==sum(size for _,size in self.data.values())
        return value

class Engine:
    def __init__(self,strategy,budget):
        self.strategy=strategy; self.c=Counter(); self.store=Store(budget,self.c)
    def ar(self,op,a,b):
        self.c['arithmetic']+=1
        if op=='+': return a+b
        if op=='-': return a-b
        if op=='*': return a*b
        if op=='%': return a%b
        if op=='//': return a//b
        raise ValueError(op)
    def geom(self,p):
        self.c['geometry_read']+=1; return ref.LAND[p]
    def component(self,key,fn):
        if self.strategy in ('navigation','hybrid'): return self.store.get(key,fn,'component')
        return fn()
    def readout(self,name,v):
        a=self.ar; p=v.get('p'); q=v.get('q')
        def triad(p):
            return self.component(('triad',p),lambda: (self.geom(p),self.geom(a('%',a('+',p,2),7)),self.geom(a('%',a('+',p,4),7))))
        def registered(p,k):
            return self.component(('registered',p,k),lambda:a('+',self.geom(p),a('*',12,k)))
        def absolute(p,anchor):
            return self.component(('absolute_class',p,anchor),lambda:a('%',a('+',self.geom(p),anchor),12))
        def local(p,q,k,l):
            return self.component(('local_delta',p,q,k,l),lambda:a('-',registered(q,l),registered(p,k)))
        if name=='ascending_local_interval':
            return (a('%',a('-',q,p),7),a('%',a('-',self.geom(q),self.geom(p)),12))
        if name=='local_triad': return triad(p)
        if name=='tonic_relative_degree': return a('+',a('%',a('-',p,v['h']),7),1)
        if name=='absolute_pitch_class': return absolute(p,v['a'])
        if name=='transposed_absolute_class': return a('%',a('+',absolute(p,v['a']),v['t']),12)
        if name=='same_frame_voice_delta': return local(p,q,v['k'],v['l'])
        if name=='cross_frame_voice_delta': return a('+',local(p,q,v['k'],v['l']),a('-',v['b'],v['a']))
        if name=='ideal_relative_pitch_input': return a('%',a('-',v['heard'],v['a']),12)
        if name=='foreground_membership':
            self.c['geometry_read']+=1; return int(v['x'] in (ref.LAND if v['pattern']==0 else ref.OCEAN))
        if name=='absolute_chromatic_step': return a('+',v['absolute'],v['t'])
        if name=='guitar_positions':
            n=a('+',a('+',48,v['a']),registered(p,v['k'])); out=[]
            for i,o in enumerate(ref.TUNING,1):
                self.c['geometry_read']+=1; fret=a('-',n,o); self.c['comparison']+=2
                if 0<=fret<=12: out.append((i,fret))
            return tuple(out)
        if name=='registered_relative_triad':
            offsets=triad(p); base=a('*',12,v['k']); out=[]
            for j,o in zip((0,2,4),offsets):
                self.c['comparison']+=1
                out.append(a('+',o,a('+',base,12) if p+j>=7 else base))
                # charge the index addition used in the branch
                self.c['arithmetic']+=1
            return tuple(out)
        raise KeyError(name)
    def answer(self,name,view):
        self.c['read']+=len(view)
        if self.strategy in ('answer_cache','hybrid'):
            key=('answer',name,*[view[f] for f in sorted(view)])
            answer=self.store.get(key,lambda:self.readout(name,view),'answer')
        else: answer=self.readout(name,view)
        self.c['storage_slot_step']+=self.store.used
        self.c['steps']+=1
        return answer

def timeline(start,order,regime):
    s=dict(start)
    for i,name in enumerate(order):
        s=prev.update(s,i,regime); yield name,s

def run(start,order,regime,strategy,budget):
    e=Engine(strategy,budget); last={}; seen={}; answers=[]; previous=None
    # Match v0.81 version semantics: changes invalidate even if a field returns to a prior value.
    for name,s in timeline(start,order,regime):
        for f in prev.FIELDS:
            if previous is not None and s[f]!=previous[f]: seen[f]=seen.get(f,0)+1
        mask=prev.MASKS[name]; view={f:s[f] for f in mask}
        for f in mask:
            version=seen.get(f,0)
            if strategy=='isolated_reconstruction' or last.get(f,-1)!=version:
                e.c['acquire']+=1; last[f]=version
        answer=e.answer(name,view); assert answer==prev.TASKS[name](s),(name,s,answer)
        answers.append(answer); previous=s
    e.c['peak_slots']=e.store.peak
    assert e.store.used==e.c['insert_slot']-e.c['evict_slot']
    assert e.c['probe']==sum(e.c[k+'_hits']+e.c[k+'_misses'] for k in ('answer','component'))
    e.c['task_switches']=sum(a!=b for a,b in zip(order,order[1:]))
    assert e.c['acquire']==prev.oracle_acquisitions(start,order,regime)['isolated' if strategy=='isolated_reconstruction' else 'retained']
    return dict(e.c),answers

def score(c,w): return sum(c.get(f,0)*w[f] for f in COST_FIELDS)

def matched_layouts():
    """Complete supplied layouts, no encoding/setup cost charged. Direct formulas
    exploit ordinal/star shortcuts. No claim of optimality across all programs."""
    out={}
    for layout,fields in ref.ARCH.items():
        ordinal=layout.startswith(('A_','C_')); star=layout.startswith(('A_','B_'))
        totals={name:Counter() for name,_ in ref.MATCHED}
        for state in ref.PAIR:
            data=ref.enrich(state)
            for name,answer in ref.MATCHED:
                e=Engine('retained_reconstruction',0); a=e.ar
                def get(f):
                    assert f in fields
                    e.c['read']+=1; return data[f]
                def point(i):
                    return a('%',a('+',a('-',get('degree_'+i),1),get('h')),7) if ordinal else get(i)
                if name=='ascending_local_interval':
                    if ordinal: step=a('%',a('-',get('degree_q'),get('degree_p')),7)
                    else:
                        p,q=get('p'),get('q'); step=a('%',a('-',q,p),7)
                    if star: chrom=a('%',a('-',get('star_q'),get('star_p')),12)
                    else:
                        if ordinal: p,q=point('p'),point('q')
                        chrom=a('%',a('-',e.geom(q),e.geom(p)),12)
                    ans=(step,chrom)
                elif name=='local_triad': ans=e.readout(name,{'p':point('p')})
                elif name=='tonic_relative_degree':
                    ans=get('degree_p') if ordinal else e.readout(name,{'p':get('p'),'h':get('h')})
                elif name=='absolute_pitch_class':
                    ans=get('star_p') if star else e.readout(name,{'p':point('p'),'a':get('a')})
                assert ans==answer(state)
                totals[name].update(e.c)
        out[layout]={n:dict(v) for n,v in totals.items()}
    return dict(states=len(ref.PAIR),checks=len(ref.PAIR)*len(ref.ARCH)*len(ref.MATCHED),layouts=out)

def audit():
    totals={}; cases=[]; comparisons=0
    for budget,regime,schedule in product(BUDGETS,prev.REGIMES,SCHEDULES):
        group={s:Counter() for s in STRATEGIES}
        for a,h,oi in product(range(12),range(7),range(len(prev.ORDERS))):
            start=prev.initial(a,h); seq=prev.ORDERS[oi]; order=seq*CYCLES if schedule=='interleaved' else tuple(n for n in seq for _ in range(CYCLES))
            baseline=None; vectors={}
            for strategy in STRATEGIES:
                c,answers=run(start,order,regime,strategy,budget)
                if baseline is None: baseline=answers
                assert answers==baseline
                comparisons+=len(answers); group[strategy].update(c); vectors[strategy]=c
            cases.append(dict(budget=budget,regime=regime,schedule=schedule,anchor=a,home=h,order=oi,vectors=vectors))
        totals[f'{budget}:{regime}:{schedule}']={s:dict(c) for s,c in group.items()}
    # Explicit hypothetical differential curriculum/setup cost, paid once per session.
    # A shared conventional implementation of navigation has the same vector and setup if equal.
    sensitivity=[]
    for budget,regime,schedule,wname,setup in product(BUDGETS,prev.REGIMES,SCHEDULES,WEIGHTS,(0,12,48)):
        selected=[r for r in cases if r['budget']==budget and r['regime']==regime and r['schedule']==schedule]
        wins=Counter(); ties=0; costs=Counter()
        for r in selected:
            ss={s:score(c,WEIGHTS[wname])+(setup if s in ('navigation','hybrid') else 0) for s,c in r['vectors'].items()}
            best=min(ss.values()); winners=[s for s,v in ss.items() if v==best]
            if len(winners)>1: ties+=1
            else: wins[winners[0]]+=1
            costs.update(ss)
        assert sum(wins.values())+ties==len(selected)
        sensitivity.append(dict(budget=budget,regime=regime,schedule=schedule,weights=wname,extra_navigation_setup=setup,sessions=len(selected),unique_wins=dict(wins),ties=ties,costs=dict(costs)))
    return dict(version='0.82',cycles=CYCLES,base_sessions=len(cases)//len(BUDGETS),budget_sessions=len(cases),answer_checks=comparisons,weights=WEIGHTS,cost_fields=COST_FIELDS,totals=totals,sensitivity=sensitivity,cases=cases,matched_layouts=matched_layouts(),
                scope='Logical counted operations and scalar slots, not time, bits or cognition. Shared input acquisition charged equally for retained policies; no representation-specific human lookup advantage assumed.')

def main():
    out=audit(); path=ROOT/'results/workflow_strategy_v0_82.json'; path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n'); print(path)
if __name__=='__main__': main()
