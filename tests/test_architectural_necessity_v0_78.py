import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import architectural_necessity_v0_78 as n

class NecessityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=n.audit()
    def test_state_count(self): self.assertEqual(len(n.STATES),588)
    def test_roundtrips(self): self.assertEqual(self.r['full_roundtrips'],2352)
    def test_all_complete(self):
        for f in n.ARCH.values():
            self.assertEqual(n.profile(f)['determined'],list(n.READOUTS))
    def test_raw_collision(self):
        self.assertEqual(n.encode((0,0,0),('degree','star')),n.encode((1,1,10),('degree','star')))
    def test_raw_fibers(self):
        self.assertEqual(self.r['raw_pair']['fiber_histogram'],{7:84})
    def test_raw_insufficiency(self):
        self.assertEqual(self.r['raw_pair']['determined'],['star','degree'])
    def test_point_only(self): self.assertEqual(n.profile(('point',))['determined'],['point'])
    def test_degree_only(self): self.assertEqual(n.profile(('degree',))['determined'],['degree'])
    def test_star_only(self): self.assertEqual(n.profile(('star',))['determined'],['star'])
    def test_point_star_anchor_recovery(self):
        self.assertEqual(n.profile(('point','star'))['determined'],['point','anchor','star'])
    def test_ordinal_home_recovery(self):
        self.assertEqual(n.profile(('degree','home'))['determined'],['point','home','degree'])
    def test_point_minimal_sets(self):
        for k,expected in [('A_ordinal_star',[['degree','home']]),('B_point_star',[['point']]),('C_ordinal_anchor',[['degree','home']]),('D_point_anchor',[['point']])]:
            self.assertEqual(self.r['architectures'][k]['minimal_determinants']['point'],expected)
    def test_point_orbits(self): self.assertEqual(self.r['invariant_point_orbit_sizes'],[84]*7)
    def test_subset_population(self): self.assertEqual(self.r['subset_state_observations'],18816)
    def test_update_population(self): self.assertEqual(self.r['context_update_checks'],44688)
    def test_commutations(self): self.assertEqual(self.r['context_commutation_checks'],197568)
    def test_signed(self): self.assertEqual(self.r['signed_composition_triples'],15625)
    def test_home_updates(self):
        for k,r in self.r['architectures'].items():
            self.assertEqual(r['changed_fields_histograms']['home'],{0:588,(2 if 'ordinal' in k else 1):3528})
    def test_anchor_updates(self):
        for r in self.r['architectures'].values():
            self.assertEqual(r['changed_fields_histograms']['anchor'],{0:588,1:6468})
    def test_witnesses(self):
        for r in self.r['architectures'].values():
            for profile in r['subset_profiles']:
                for k,w in profile['collision_witnesses'].items():
                    self.assertEqual(n.encode(w['state_1'],profile['fields']),n.encode(w['state_2'],profile['fields']))
                    self.assertNotEqual(n.semantic(w['state_1'])[k],n.semantic(w['state_2'])[k])
if __name__=='__main__': unittest.main()
