import sys, unittest
from pathlib import Path
from fractions import Fraction as F
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import translation_interoperability_v0_72 as v

class TranslationTests(unittest.TestCase):
    def test_records(self):self.assertEqual(len(list(v.records())),96)
    def test_each_view_roundtrip(self):
        for rec,view in product(v.records(),v.VIEWS):
            msg,_=v.encode(rec,view);self.assertEqual(v.decode(msg)[0],rec)
    def test_all_view_pairs(self):
        rows=list(v.conversion_rows());self.assertEqual(len(rows),1536);self.assertTrue(all(r['exact'] for r in rows))
    def test_direct_conversion(self):
        for rec,s,t in product(v.records(),v.VIEWS,v.VIEWS):
            msg,_=v.encode(rec,s);out,c=v.direct_convert(msg,t);self.assertEqual(out,v.encode(rec,t)[0]);self.assertEqual(v.decode(out)[0],rec)
            if s==t:self.assertFalse(c)
    def test_direct_non_delta(self):
        rec=next(v.records());msg,_=v.encode(rec,'collection');out,c=v.direct_convert(msg,'tonic');self.assertEqual(c['pitch_arithmetic'],sum(len(ps) for _,ps in rec['events']));self.assertEqual(c['origin_adds'],1)
    def test_signed_delta_preserves_order_and_doubling(self):
        rec=next(v.records());rec['events']=[[2,[60,60,55,70]],[1,[40]]];msg,_=v.encode(rec,'delta');self.assertEqual(v.json.loads(msg)['events'],[[2,[60,0,-5,15]],[1,[-30]]]);self.assertEqual(v.decode(msg)[0],rec)
    def test_unknown_view(self):
        with self.assertRaises(ValueError):v.encode(next(v.records()),'unknown')
    def test_metadata(self):
        rec=next(v.records());msg,_=v.encode(rec,'tonic');out,_=v.decode(msg);self.assertEqual({k:w for k,w in rec.items() if k!='events'},{k:w for k,w in out.items() if k!='events'})
    def test_projection_cardinality(self):
        for rec in v.records():
            for k,n in [('anchor_hidden',12),('home_hidden',7),('both_hidden',84)]:
                msg=v.project(rec,k);self.assertEqual(len(v.candidates(msg)),n);self.assertIn((rec['anchor'],rec['home']),v.candidates(msg));self.assertNotIn('id',msg);self.assertNotIn('annotation',msg)
    def test_projection_collision(self):
        r=next(v.records());alt=dict(r,home=2);self.assertNotEqual(r['home'],alt['home']);self.assertEqual(v.project(r,'home_hidden'),v.project(alt,'home_hidden'))
    def test_oracle_vs_consistency(self):
        rows=list(v.ambiguity_rows());self.assertEqual(len(rows),288);self.assertEqual(sum(r['candidate_count'] for r in rows),9888);self.assertEqual(sum(r['wrong_consistent'] for r in rows),9600);self.assertEqual(sum(r['oracle_accepts'] for r in rows),288)
    def test_heuristic_is_not_oracle(self):
        rows=list(v.ambiguity_rows());self.assertTrue(any(not r['heuristic_correct'] for r in rows));self.assertTrue(all(r['best_score_ties']>=1 for r in rows))
    def test_expected_cost(self):self.assertEqual(v.assist_cost(F(1),F(1),F(1,5),F(1,2),F(10),F(20)),(F(5),F(1,10),F(1,10)))
    def test_perfect_detection(self):self.assertEqual(v.assist_cost(F(1),F(4),F(1,2),F(1),F(10),F(100)),(F(10),F(0),F(1,2)))
    def test_invalid_probability(self):
        with self.assertRaises(ValueError):v.assist_cost(F(1),F(1),F(2),F(1),F(1),F(1))
    def test_scenarios(self):
        rows=list(v.scenario_rows());self.assertEqual(len(rows),1728);self.assertEqual(sum(r['same_zero_error'] for r in rows),864)
        for r in rows:self.assertEqual(r['missed_rate']+r['corrected_rate'],r['error'])
    def test_cached_loss_not_discarded(self):
        for r in v.scenario_rows():
            if r['repeats']>1 and r['missed_rate']>0 and r['loss']>0:
                c,_,_=v.assist_cost(F(1),r['verification'],r['error'],r['detection'],r['repair'],r['loss']);n=r['unique_versions'];k=r['repeats'];self.assertEqual(r['cached_assisted'],r['setup']+n*c+n*k*F(1,4)+n*(k-1)*r['missed_rate']*r['loss']);break
        else:self.fail('missing witness')
    def test_equal_technology_gains(self):self.assertEqual(v.incremental_bridge_benefit(10,5,20,15),0)
    def test_both_direction_gains(self):self.assertEqual(v.incremental_bridge_benefit(10,2,20,5),7)
    def test_risk_free_wins_and_losses(self):
        outcomes={r['direct_outcome'] for r in v.scenario_rows() if r['same_zero_error']};self.assertEqual(outcomes,{'assist','human','tie'})

if __name__=='__main__':unittest.main()
