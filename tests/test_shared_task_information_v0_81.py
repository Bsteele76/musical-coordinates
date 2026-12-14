import unittest
from itertools import product
from benchmark import shared_task_information_v0_81 as m

class SharedTaskInformationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=m.audit()
    def test_contracts(self): self.assertEqual(len(m.MASKS),12)
    def test_all_fields(self): self.assertEqual(set(m.FIELDS),set(m.initial(0,0)))
    def test_matrix(self): self.assertEqual(len(self.r['overlap']),144)
    def test_partition(self):
        for r in self.r['overlap']:
            self.assertEqual(set(r['shared'])|set(r['additional']),m.MASKS[r['target']])
            self.assertFalse(set(r['shared'])&set(r['additional']))
    def test_shared_symmetric(self):
        for a,b in product(m.NAMES,repeat=2):
            self.assertEqual(m.overlap(m.MASKS[a],m.MASKS[b])['shared'],m.overlap(m.MASKS[b],m.MASKS[a])['shared'])
    def test_same_task(self):
        for r in self.r['overlap']:
            if r['source']==r['target']: self.assertFalse(r['additional'])
    def test_answer_partitions(self): self.assertEqual(self.r['answer_overlap']['states'],4116)
    def test_joint_bits(self):
        x=self.r['answer_overlap']; self.assertEqual(x['joint_all_bits'],13); self.assertEqual(x['sum_individual_bits'],14)
    def test_answer_cache_witnesses(self):
        rows=self.r['answer_overlap']['pairs']; self.assertEqual(sum(r['witness'] is not None for r in rows),12)
        for r in rows:
            if r['witness']:
                w=r['witness']; a,b=m.TASKS[r['source']],m.TASKS[r['target']]
                self.assertEqual(a(w['state_1']),a(w['state_2'])); self.assertNotEqual(b(w['state_1']),b(w['state_2']))
    def test_matched_orders(self): self.assertTrue(all(len(x['rows'])==24 for x in self.r['matched_layouts'].values()))
    def test_retained_matched_tie(self): self.assertEqual({x['totals']['retained_union_min'] for x in self.r['matched_layouts'].values()},{96})
    def test_session_population(self): self.assertEqual(self.r['workflow']['sessions'],1008)
    def test_answer_checks(self): self.assertEqual(self.r['workflow']['answer_checks'],48384)
    def test_oracle_checks(self): self.assertEqual(self.r['workflow']['acquisition_oracle_checks'],4032)
    def test_static_reuse(self):
        t=self.r['workflow']['totals']['static']; self.assertEqual(t['retained']['acquired_total'],4032); self.assertEqual(t['retained']['refresh'],0)
    def test_dynamic_refresh(self):
        t=self.r['workflow']['totals']['mixed']; self.assertGreater(t['retained']['refresh'],0); self.assertLess(t['retained']['acquired_total'],t['previous']['acquired_total'])
    def test_eager_cost(self):
        t=self.r['workflow']['totals']['mixed']; self.assertGreater(t['preloaded']['acquired_total'],t['isolated']['acquired_total'])
    def test_no_stale_values(self):
        for regime in m.REGIMES:
            runs=[m.session(m.initial(11,6),m.ORDERS[2],regime,p) for p in m.POLICIES]
            self.assertTrue(all(x['answers']==runs[0]['answers'] for x in runs))
    def test_local_delta_not_enough(self): self.assertFalse(self.r['delta']['local_alone_sufficient'])
    def test_delta_reuse(self): self.assertEqual(self.r['delta']['forward_checks'],3969); self.assertEqual(self.r['delta']['reverse_checks'],3969)
    def test_retained_accounting(self):
        for t in self.r['workflow']['totals'].values():
            for v in t.values():
                self.assertEqual(v['required'],sum(v.get(k,0) for k in ('visible_reuse','hidden_reuse','first_acquisition','refresh','reacquisition')))
    def test_deterministic(self): self.assertEqual(self.r,m.audit())

if __name__=='__main__': unittest.main()
