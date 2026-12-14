import json
import unittest
from collections import Counter
from pathlib import Path
from benchmark import workflow_strategy_v0_82 as m
from benchmark import shared_task_information_v0_81 as prev

class WorkflowStrategyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.saved=json.loads((m.ROOT/'results/workflow_strategy_v0_82.json').read_text())
    def test_all_answers(self):
        order=prev.ORDERS[0]*3
        for r in prev.REGIMES:
            for b in m.BUDGETS:
                outputs=[m.run(prev.initial(4,5),order,r,s,b)[1] for s in m.STRATEGIES]
                self.assertTrue(all(x==outputs[0] for x in outputs))
    def test_static_retention(self):
        o=prev.ORDERS[0]*3; s=prev.initial(0,0)
        a=m.run(s,o,'static','isolated_reconstruction',16)[0]; b=m.run(s,o,'static','retained_reconstruction',16)[0]
        self.assertEqual(a['acquire'],sum(len(prev.MASKS[n]) for n in o)); self.assertEqual(b['acquire'],len(prev.FIELDS)); self.assertGreater(a['acquire'],b['acquire'])
    def test_equal_arithmetic_baseline(self):
        for r in self.saved['cases']:
            a,b=(r['vectors'][s] for s in m.STRATEGIES[:2]); self.assertEqual(a['arithmetic'],b['arithmetic'])
    def test_budgets(self):
        for r in self.saved['cases']:
            for c in r['vectors'].values(): self.assertLessEqual(c['peak_slots'],r['budget'])
    def test_hits_misses(self):
        for r in self.saved['cases']:
            for c in r['vectors'].values(): self.assertEqual(c.get('probe',0),sum(c.get(k+'_'+v,0) for k in ('answer','component') for v in ('hits','misses')))
    def test_storage_balance(self):
        for r in self.saved['cases']:
            for c in r['vectors'].values(): self.assertGreaterEqual(c.get('insert_slot',0),c.get('evict_slot',0))
    def test_cache_value_key(self):
        e=m.Engine('answer_cache',256); f='absolute_pitch_class'
        self.assertEqual(e.answer(f,{'p':0,'a':0}),0); self.assertEqual(e.answer(f,{'p':0,'a':2}),2); self.assertEqual(e.answer(f,{'p':0,'a':0}),0); self.assertEqual(e.c['answer_hits'],1)
    def test_oversize(self):
        c=Counter(); st=m.Store(1,c); self.assertEqual(st.get(('x',),lambda:3,'answer'),3); self.assertEqual(st.used,0); self.assertEqual(c['oversize'],1)
    def test_eviction(self):
        c=Counter(); st=m.Store(4,c); st.get(('x',),lambda:3,'answer'); st.get(('y',),lambda:4,'answer'); self.assertNotIn(('x',),st.data); self.assertEqual(c['evict_slot'],3)
    def test_equal_retained_acquisition(self):
        for r in self.saved['cases']:
            self.assertEqual(len({r['vectors'][s]['acquire'] for s in m.STRATEGIES[1:]}),1)
    def test_grouped_small_cache(self):
        a=self.saved['totals']['16:static:interleaved']['answer_cache']; b=self.saved['totals']['16:static:grouped']['answer_cache']; self.assertEqual(a.get('answer_hits',0),0); self.assertEqual(b['answer_hits'],8064)
    def test_arithmetic_reuse(self):
        d=self.saved['totals']['64:static:interleaved']; self.assertLess(d['navigation']['arithmetic'],d['retained_reconstruction']['arithmetic'])
    def test_independent_totals(self):
        groups={}
        for r in self.saved['cases']:
            key=f"{r['budget']}:{r['regime']}:{r['schedule']}"; g=groups.setdefault(key,{s:Counter() for s in m.STRATEGIES})
            for s,c in r['vectors'].items(): g[s].update(c)
        self.assertEqual(groups,self.saved['totals'])
    def test_sensitivity_independent(self):
        groups={}
        for r in self.saved['cases']: groups.setdefault((r['budget'],r['regime'],r['schedule']),[]).append(r['vectors'])
        for x in self.saved['sensitivity']:
            winners=Counter(); totals=Counter(); ties=0; w=m.WEIGHTS[x['weights']]
            for v in groups[(x['budget'],x['regime'],x['schedule'])]:
                scores={s:sum(c.get(k,0)*n for k,n in w.items())+(x['extra_navigation_setup'] if s in ('navigation','hybrid') else 0) for s,c in v.items()}; totals.update(scores)
                best=sorted(scores,key=scores.get)
                if scores[best[0]]==scores[best[1]]: ties+=1
                else: winners[best[0]]+=1
            self.assertEqual(winners,x['unique_wins']); self.assertEqual(ties,x['ties']); self.assertEqual(totals,x['costs'])
    def test_matched_layouts(self): self.assertEqual(m.matched_layouts(),self.saved['matched_layouts'])
    def test_counts(self):
        self.assertEqual(self.saved['answer_checks'],len(self.saved['cases'])*36*5); self.assertEqual(self.saved['matched_layouts']['checks'],4116*16)
    def test_all_nonisolated_can_win(self):
        w=set().union(*(set(r['unique_wins']) for r in self.saved['sensitivity'])); self.assertEqual(w,set(m.STRATEGIES[1:]))
    def test_hybrid_not_oracle(self):
        row=next(r for r in self.saved['sensitivity'] if r['budget']==64 and r['regime']=='static' and r['schedule']=='interleaved' and r['weights']=='unit_work' and r['extra_navigation_setup']==0)
        self.assertGreater(row['costs']['hybrid'],row['costs']['navigation'])
    def test_slots(self): self.assertEqual(m.slots(('a',1,2)),4)
    def test_weights(self): self.assertTrue(all(set(w)==set(m.COST_FIELDS) and min(w.values())>=0 for w in m.WEIGHTS.values()))

if __name__=='__main__': unittest.main()
