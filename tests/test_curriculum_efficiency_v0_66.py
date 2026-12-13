import sys,unittest
from pathlib import Path
from itertools import combinations,permutations,product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import curriculum_efficiency_v0_66 as v

class CurriculumTests(unittest.TestCase):
    def test_empty(self):
        for p,c in product(v.PROFILES,v.CONTRACTS):self.assertEqual(v.required(p,c,()),frozenset())
    def test_dag_and_goal_coverage(self):
        for p,c in product(v.PROFILES,v.CONTRACTS):
            g,goals=v.graph(p,c)
            for t in v.TASKS:
                s=v.required(p,c,(t,));self.assertTrue(set(v.GOALS[t])<=s)
                self.assertTrue(all(set(g[r])<=s for r in s))
    def test_cycle_rejected(self):
        with self.assertRaises(ValueError):v.closure({'x':('y',),'y':('x',)},('x',))
    def test_union(self):
        for p,c in product(v.PROFILES,v.CONTRACTS):
            self.assertEqual(v.required(p,c,v.TASKS),set().union(*(v.required(p,c,(t,)) for t in v.TASKS)))
    def test_native_conventional_tie(self):
        for c,t in product(v.CONTRACTS,v.TASKS):self.assertEqual(v.required('native',c,(t,)),v.required('retained_conventional',c,(t,)))
    def test_common_domain(self):
        for c,t in product(v.CONTRACTS,v.TASKS):
            domain=lambda p:{r for r in v.required(p,c,(t,)) if r.startswith('domain:')}
            self.assertTrue(all(domain(p)==domain('native') for p in v.PROFILES))
    def test_physical_absolute_necessary(self):self.assertIn('math:abs_out',v.required('native','local',('guitar',)))
    def test_harmonic_home_necessary(self):self.assertIn('math:home_out',v.required('native','local',('harmony',)))
    def test_external_inclusive_necessary(self):
        self.assertNotIn('codec:inclusive_out',v.required('native','local',('melody',)))
        self.assertIn('codec:inclusive_out',v.required('native','external',('melody',)))
    def test_preselection_both(self):
        for c in v.CONTRACTS:
            for p in ('preselected','native_preselected'):
                self.assertEqual(v.counts(v.required(p,c,v.TASKS))['route'],0)
    def test_practice_is_not_new_math(self):
        a=v.counts(v.required('siloed','local',v.TASKS));b=v.counts(v.required('shared','local',v.TASKS))
        self.assertEqual(a['math'],b['math']);self.assertEqual(a['total']-b['total'],a['practice'])
    def test_coarsening(self):
        for p,c in product(v.PROFILES,v.CONTRACTS):
            s=v.required(p,c,v.TASKS);self.assertLessEqual(v.counts(s,'coarse')['total'],v.counts(s)['total'])
    def test_fine_full_curriculum(self):
        self.assertEqual([v.counts(v.required(p,'local',v.TASKS))['total'] for p in v.PROFILES],[62,40,33,30,30,30])
    def test_external_coarse_preselected_tie(self):
        self.assertEqual(v.counts(v.required('preselected','external',v.TASKS),'coarse')['total'],v.counts(v.required('native_preselected','external',v.TASKS),'coarse')['total'])
    def test_order_invariance(self):
        for p,c in product(v.PROFILES,v.CONTRACTS):
            ms=v.masks(p,c)
            for order in (range(8),reversed(range(8)),(0,2,4,6,1,3,5,7)):
                new,cum=v.sequence_stats(ms,order);self.assertEqual(sum(new),cum[-1]);self.assertEqual(cum[-1],len(v.required(p,c,v.TASKS)))
    def test_marginal_monotone(self):
        for p in v.PROFILES:
            known=v.required(p,'local',('melody',));more=v.required(p,'local',('melody','harmony'));goal=v.required(p,'local',('construction',))
            self.assertLessEqual(len(goal-more),len(goal-known))
    def test_repeat_no_new_entries(self):
        ms=v.masks('native','local');new,_=v.sequence_stats(ms,[0,0]);self.assertEqual(new[-1],0)
    def test_output_parity(self):self.assertEqual(v.output_parity()['total'],61248)

if __name__=='__main__':unittest.main()
