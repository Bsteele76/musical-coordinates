import sys,unittest
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import descriptive_knowledge_v0_64 as m

class DescriptiveKnowledge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows=m.census();cls.attach=m.attachment_census()
    def row(self,p,c='local'):return next(r for r in self.rows if r['profile']==p and r['contract']==c)
    def test_count(self):self.assertEqual(sum(r['task_events'] for r in self.rows),790272)
    def test_codec(self):
        for a,p,h,d,(_,v,k) in product(range(12),m.LAND,m.LAND,(-4,0,7),m.TASKS):
            c=m.Counter();msg=m.encode(p,a,h,d,v,k,c);self.assertEqual(m.decode(msg,a,h,v,k,c),(p,d))
    def test_annotation(self):
        st=next(m.states());a,_=m.session(st,'native','local');b,_=m.session(st[:-1]+('author:B',),'native','local')
        self.assertNotEqual(a,b);self.assertEqual([x[:5] for x in a],[x[:5] for x in b])
    def test_context(self):self.assertNotEqual(m.classify(0,0,7,0,4)[3],m.classify(0,0,7,2,4)[3])
    def test_chord(self):self.assertEqual(m.classify(0,0,7,0,4)[1],(0,4,7));self.assertEqual(m.classify(9,0,7,0,4)[1],(0,3,7))
    def test_distance(self):self.assertEqual(m.classify(0,0,-4,0,4)[0],-4)
    def test_local_forced(self):self.assertEqual(self.row('factored')['adapter_arithmetic'],141120);self.assertEqual(self.row('factored')['adapter_predicates'],56448)
    def test_local_native(self):self.assertEqual(self.row('native')['adapter_arithmetic'],0);self.assertEqual(self.row('native')['adapter_predicates'],0)
    def test_required(self):self.assertEqual(self.row('native','required_view')['adapter_arithmetic'],70560);self.assertEqual(self.row('native','required_view')['adapter_predicates'],28224)
    def test_equal_control(self):
        for c in m.CONTRACTS:
            for a,b in [('native','conventional_local'),('native_cached','conventional_cached')]:
                self.assertEqual([self.row(a,c)[k] for k in m.RESOURCES],[self.row(b,c)[k] for k in m.RESOURCES])
    def test_cache(self):
        r=self.row('native_cached');self.assertEqual((r['classifier_calls'],r['cache_reads'],r['cache_writes'],r['peak_session_entries']),(14112,56448,14112,1))
    def test_factoring(self):self.assertEqual(m.rules('siloed','local'),(10,3));self.assertEqual(m.rules('factored','local'),(6,3))
    def test_attachment(self):
        self.assertEqual(m.attachment_transition(0,0,0,5,'tonic'),7);self.assertEqual(m.attachment_transition(0,0,0,5,'collection'),0)
        self.assertEqual(m.attachment_transition(0,0,1,0,'absolute'),7);self.assertEqual(m.attachment_transition(0,0,1,0,'tonic'),0)
    def test_attachment_aggregate(self):
        r=next(r for r in self.attach if r['change']=='both' and r['view']=='collection');self.assertEqual((r['transitions'],r['attachment_rewrites'],r['legitimate_role_changes']),(5544,0,33264))
    def test_pareto(self):
        for c in m.CONTRACTS:
            self.assertTrue(m.dominates(self.row('native',c),self.row('factored',c)))
            self.assertFalse(m.dominates(self.row('native_cached',c),self.row('native',c)))
    def test_weight_flip(self):
        r,s=self.row('native'),self.row('native_cached');self.assertLess(m.weighted(r,m.WEIGHTS['equal_runtime']),m.weighted(s,m.WEIGHTS['equal_runtime']));self.assertGreater(m.weighted(r,m.WEIGHTS['classification_expensive']),m.weighted(s,m.WEIGHTS['classification_expensive']))
    def test_required_parity(self):
        st=(4,5,1,-4,2,3,'author:A');obs,_=m.session(st,'native','required_view')
        for p in m.PROFILES:self.assertEqual(m.session(st,p,'required_view')[0],obs)
    def test_all_annotations(self):self.assertEqual(sum(1 for s in m.states()),14112)

if __name__=='__main__':unittest.main()
