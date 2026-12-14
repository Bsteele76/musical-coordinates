import json
import unittest
from itertools import product
from benchmark import knowledge_acquisition_v0_86 as g

class KnowledgeAcquisition(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.result=g.audit()

    def test_reproduce(self):
        self.assertEqual(self.result,json.loads((g.BASE/'results/knowledge_acquisition_v0_86.json').read_text()))

    def test_full_domain_reference(self):
        n=0
        for r,h,a in product(range(7),range(7),range(12)):
            for task in g.TASKS:
                fs,d=g.queries(task,r,h,a)
                for f in fs:
                    self.assertEqual(g.generate(f),g.reference(f))
                    self.assertEqual(g.native_generate(g.native_key(f,d)),g.reference(f))
                    n+=1
        self.assertEqual(n,self.result['query_occurrences_checked'])

    def test_materialization_controls(self):
        self.assertEqual(self.result['full_materialized_records'],{'task_private':4312,'native_pooled':1953,'canonical_pooled':325})
        self.assertEqual(sum(self.result['semantic_family_counts'].values()),325)

    def test_marginal_partition(self):
        for p,rows in self.result['task_sequence'].items():
            prev=0
            for row in rows:
                self.assertEqual(row['requested_records'],row['already_available']+row['new_records'])
                self.assertEqual(row['cumulative'],prev+row['new_records'])
                prev=row['cumulative']
            self.assertEqual(prev,self.result['full_materialized_records'][p])

    def test_all_curriculum_subsets(self):
        from math import comb
        for p,rows in self.result['subset_cost_profiles'].items():
            self.assertEqual(sum(row['subsets'] for row in rows),255)
            for row in rows:
                self.assertEqual(row['subsets'],comb(8,row['tasks']))
                self.assertLessEqual(row['minimum'],row['mean'])
                self.assertLessEqual(row['mean'],row['maximum'])
            self.assertEqual(rows[-1]['minimum'],self.result['full_materialized_records'][p])

    def test_holdout_partition(self):
        self.assertEqual(self.result['training_states']+self.result['holdout_states'],588)
        for p,row in self.result['holdout'].items():
            self.assertEqual(row['holdout_records'],row['direct_hits']+row['misses'])
            self.assertLessEqual(row['direct_hits'],row['train_records'])
        self.assertEqual(self.result['holdout_novel_semantic_facts'],110)

    def test_generators_no_precomputed_answers(self):
        info=self.result['rule_backend']
        self.assertEqual(info['precomputed_answer_records'],0)
        self.assertEqual(info['holdout_answers_generatable'],325)
        self.assertEqual(info['native_holdout_keys_checked'],1953)

    def test_relative_vs_contextual_facts(self):
        self.assertEqual(g.generate(('interval',4,9)),5)
        self.assertNotEqual(g.generate(('absolute_pitch',0,4)),g.generate(('absolute_pitch',5,4)))
        self.assertNotEqual(g.generate(('tonic_distance',0,4)),g.generate(('tonic_distance',2,4)))
        self.assertTrue(g.generate(('triad_member',2,4)))
        self.assertTrue(g.generate(('triad_member',5,4)))
        self.assertFalse(g.generate(('triad_member',0,2)))

    def test_pooled_native_recovery(self):
        # Exact inverse for representative native descriptors including oceans.
        for d in g.prior.NATIVE_DESCRIPTORS:
            for p in (g.LAND if d[0]=='degree7' else g.prior.POINTS):
                f=('point',p)
                self.assertEqual(g.native_decode(g.native_key(f,d)),f)

if __name__=='__main__': unittest.main()
