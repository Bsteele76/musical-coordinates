import json
import unittest
from itertools import permutations
from benchmark import curriculum_economics_v0_87 as c

class CurriculumEconomics(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=c.audit()
    def test_exact_results(self):
        self.assertEqual(json.loads(json.dumps(self.r)),json.loads((c.BASE/'results/curriculum_economics_v0_87.json').read_text()))
    def test_topological_graph(self):
        for i,k in enumerate(c.UNITS):
            self.assertTrue(all(c.UNITS.index(p)<i for p in c.DEPS[k]))
    def test_matched_endpoints_and_monotonicity(self):
        for name,profiles in self.r['scenarios'].items():
            totals=set()
            for policy,rows in profiles.items():
                for r in rows.values():
                    self.assertEqual(set(r['units']),set(c.UNITS))
                    self.assertEqual(len(r['units']),len(c.UNITS))
                    totals.add(r['total_cost'])
                    for key in ('math_ready','communication_ready'):
                        trajectory=[z[key] for z in r['trajectory']]
                        self.assertEqual(trajectory,sorted(trajectory))
                        self.assertEqual(trajectory[-1],8)
                    for t in c.TASKS:
                        self.assertLessEqual(r['math_ready'][t],r['communication_ready'][t])
                self.assertLessEqual(rows['optimized']['objective'],rows['fixed']['objective'])
            self.assertEqual(len(totals),1)
    def test_optimizer_exhaustive_order_control(self):
        # Independently enumerate all 8! orders on precomputed edge costs for
        # each block policy, rather than using the optimizer's recurrence.
        w=c.WEIGHTS['balanced']; full=(1<<len(c.TASKS))-1
        for policy in c.POLICIES:
            start,initial=c.prefix(policy); edges={}
            for m in range(full+1):
                k=start
                for i,t in enumerate(c.TASKS):
                    if m>>i&1: k,_=c.block(k,t,policy)
                for i,t in enumerate(c.TASKS):
                    if not m>>i&1:
                        _,seq=c.block(k,t,policy); edges[m,i]=c.score_units(k,seq,w)
                if m==full: _,seq=c.tail(k); ending=c.score_units(k,seq,w)
            fixed=c.score_units(0,initial,w)+ending
            best=float('inf'); count=0
            for order in permutations(range(len(c.TASKS))):
                m=0; score=fixed
                for i in order: score+=edges[m,i]; m|=1<<i
                best=min(best,score); count+=1
            self.assertEqual(count,40320)
            self.assertEqual(best,self.r['scenarios']['balanced'][policy]['optimized']['objective'])
    def test_balanced_tradeoff(self):
        a=self.r['scenarios']['balanced']['task_first']['optimized']; b=self.r['scenarios']['balanced']['foundation_first']['optimized']
        self.assertEqual(a['objective'],b['objective'])
        self.assertEqual((a['all_math_ready'],b['all_math_ready']),(16,8))
        self.assertLess(a['first_communication_ready'],b['first_communication_ready'])
    def test_no_universal_optimum(self):
        winners=[]
        for v in self.r['scenarios'].values():
            a=v['task_first']['optimized']['objective']; b=v['foundation_first']['optimized']['objective']
            winners.append((a>b)-(a<b))
        self.assertEqual(set(winners),{-1,0,1})
    def test_bridge_roundtrips_and_collisions(self):
        b=self.r['bridge']; self.assertEqual(b['total'],4728)
        self.assertEqual(b['raw_label_max_candidates']['absolute_pitch_class'],12)
        self.assertEqual(b['raw_label_max_candidates']['relative_chromatic'],7)
        self.assertEqual(c.roman(2,2),'i')
        self.assertEqual(c.roman(6,0),'vii°')
    def test_economic_sensitivity(self):
        e=self.r['economics']; self.assertEqual(e['scenarios'],162)
        self.assertEqual(e['scenarios'],e['geography_lower']+e['tie']+e['legacy_lower'])
        for r in e['cases']:
            g=r['geography_setup_premium']+r['bridge_cost']*(1-r['bridge_assistance_fraction'])
            l=r['legacy_integration']+r['lifetime_net_switch_saving']
            self.assertEqual(l-g,r['legacy_minus_geo'])
    def test_readiness_is_not_communication(self):
        for t in c.TASKS: self.assertEqual(c.REQ[t]&c.COMM[t],c.REQ[t])

if __name__=='__main__': unittest.main()
