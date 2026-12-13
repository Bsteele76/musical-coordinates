import sys, unittest
from itertools import product,combinations
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import remedy_knowledge_v0_57 as m

class RemedyKnowledge(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.s,cls.rows=m.summarize()
    def test_point_roundtrip(self):
        for v,a,h,p in product(('absolute','tonic','collection'),range(-2,13),m.LAND,range(-25,26)):
            c=Counter();self.assertEqual(m.decode_point(m.encode_point(p,a,h,v,c),a,h,v,c),p)
    def test_distance_roundtrip(self):
        for d,k in product(range(-100,101),('inclusive','signed')):
            c=Counter();self.assertEqual(m.decode_distance(m.encode_distance(d,k,c),k,c),d)
    def test_invalid_labels(self):
        for d in (0,-1):
            with self.assertRaises(ValueError):m.decode_distance(d,'inclusive',Counter())
    def test_registered_observations(self):
        for task,profile,contract,p,d in product(m.TASKS,m.PROFILES,m.CONTRACTS,(-25,-1,0,12,34),(-13,0,15)):
            self.assertEqual(m.execute(task,profile,contract,5,9,p,d)[0],m.expected(task,contract,5,9,p,d))
    def test_census(self):self.assertEqual((self.s['cases'],self.s['executions'],len(self.rows)),(24192,193536,64))
    def test_local_tie(self):self.assertEqual(self.s['totals']['native/local'],self.s['totals']['retained_local/local'])
    def test_required_tie(self):
        for p in m.PROFILES:self.assertEqual(self.s['totals'][p+'/requested_view'],self.s['totals']['native/requested_view'])
    def test_common_work(self):
        for v in self.s['totals'].values():self.assertEqual((v['common_additions'],v['common_membership']),(24192,24192))
    def test_extra_costs(self):
        v=self.s['totals']['factored/local'];self.assertEqual(sum(v[k] for k in ('home_additions','frame_additions','ordinal_predicates','ordinal_additions')),60480)
    def test_knowledge_ledger(self):
        k=self.s['knowledge'];self.assertEqual([k[p+'/local']['total_nodes'] for p in m.PROFILES],[28,20,6,6])
    def test_no_duplicate_rules_for_shared_views(self):
        a,b=m.TASKS[0],m.TASKS[2];s=m.knowledge('factored','local',(a,b));self.assertEqual(s['adapter_rules'],4)
    def test_required_knowledge_parity(self):
        for p in m.PROFILES:self.assertEqual(self.s['knowledge'][p+'/requested_view'],self.s['knowledge']['native/requested_view'])
    def test_subsets_and_closure(self):
        self.assertEqual(len(list(m.subsets())),2048)
        for row in m.subsets():self.assertEqual(row['total_nodes'],row['common']+row['adapter_rules']+row['route_associations'])
    def test_monotonic_inventory(self):
        for p,c in product(m.PROFILES,m.CONTRACTS):
            for i in range(8):
                self.assertLessEqual(m.knowledge(p,c,m.TASKS[:i])['total_nodes'],m.knowledge(p,c,m.TASKS[:i+1])['total_nodes'])
    def test_dispatch(self):self.assertEqual(self.s['dispatcher'],{'linear_predicates':108864,'direct_lookups':24192,'preselected_runtime_selection':0})
    def test_transition_counts(self):
        self.assertEqual(self.s['numeric_interface_changes']['factored/local'],50);self.assertEqual(self.s['numeric_interface_changes']['native/local'],0)
    def test_unknown_dispatch(self):
        with self.assertRaises(ValueError):m.dispatch(['unknown'],['roman'])
    def test_membership_crossings(self):
        t=m.TASKS[0]
        self.assertFalse(m.execute(t,'native','local',0,0,0,1)[0][3]);self.assertTrue(m.execute(t,'factored','local',0,0,11,1)[0][3])
if __name__=='__main__':unittest.main()
