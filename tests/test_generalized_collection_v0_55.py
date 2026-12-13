import sys, unittest
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import generalized_collection_v0_55 as m

class GeneralizedCollection(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.data=list(m.rows()); cls.s=m.summarize(cls.data)
    def test_census(self): self.assertEqual((self.s['tasks'],self.s['records']),(10080,53256))
    def test_landscape_validation(self):
        for p,ls in ((0,(0,)),(12,()),(12,(2,1)),(12,(0,0)),(12,(0,12))):
            with self.assertRaises(ValueError): m.Landscape(p,ls)
    def test_periodic_lift(self):
        for l,i in product(m.LANDSCAPES.values(),range(-100,101)):
            self.assertEqual(l.lift(i+len(l.points)),l.lift(i)+l.period)
    def test_same_stack_different_collection(self):
        self.assertEqual([m.LANDSCAPES[n].stack(0,2) for n in ('pentatonic','diatonic','chromatic')],[(0,4,9),(0,4,7),(0,2,4)])
    def test_reverse_and_zero_stride(self):
        self.assertEqual(m.DIA.stack(0,2,-2),(0,-3,-7)); self.assertEqual(m.DIA.stack(0,2,0),(0,0,0))
    def test_orbits(self):
        self.assertEqual(self.s['orbit_cases'],4921)
        self.assertEqual([m.LANDSCAPES[n].orbit(2) for n in ('pentatonic','diatonic','chromatic','whole','31edo')],[5,7,6,3,31])
    def test_parallel_native(self):
        for j,k in m.PARALLEL:
            self.assertEqual(m.parallel(m.P[j],j,k),m.DIA.stack(j,k))
    def test_blues(self):
        vs=[m.parallel(r,4,3) for r in (0,5,7)]
        self.assertEqual(vs,[(0,4,7,10),(5,9,12,15),(7,11,14,17)])
        self.assertEqual([m.oceans(x) for x in vs],[(10,),(15,),()])
    def test_la_major(self):
        self.assertEqual(m.parallel(9,0,2),(9,13,16)); self.assertEqual(m.natural_delta(9,(9,13,16)),((1,1),)); self.assertEqual(m.patch(9,((1,1),),3),(9,13,16))
    def test_slash_not_ocean(self):
        self.assertEqual(m.parallel(9,1,2),m.parallel(9,5,2)); self.assertEqual(m.oceans(m.parallel(9,1,2)),())
    def test_registered(self):
        for r in range(-24,25):
            vs=m.direct(r,m.TEMPLATES['registered']); self.assertEqual(m.relative(r,vs),m.TEMPLATES['registered']); self.assertEqual(vs[-1],vs[-2])
    def test_no_tonal_context(self):
        self.assertIsNone(m.oceans((0,1,6,8),None)); self.assertEqual(self.s['context_free_template_cases'],120)
    def test_complete_subsets(self): self.assertEqual(self.s['nonempty_pitch_class_subsets'],4095)
    def test_tag_validation(self):
        vs=(-1,0,1,13,13); self.assertEqual(m.tagged_decode(tuple(map(m.tag,vs))),vs)
        with self.assertRaises(ValueError): m.tagged_decode((('land',1),))
    def test_matched_parallel(self):
        p=self.s['matched_subsets']['parallel']; self.assertEqual(p['parallel'],p['quality'])
    def test_natural_delta_access(self):
        p=self.s['matched_subsets']['natural_edit']; self.assertEqual(p['natural_edit']['delta_comparisons'],0); self.assertEqual(p['quality']['delta_comparisons'],22344); self.assertEqual(p['natural_edit']['delta_edit_reads'],10500)
    def test_cached_control(self):
        p=self.s['profiles']; self.assertEqual(p['quality']['slots'],p['cached_quality']['slots']); self.assertEqual(p['cached_quality']['decoder_membership_checks'],0); self.assertEqual(self.s['cache_entries'],120)
    def test_root_and_distance_independent(self):
        self.assertEqual(self.s['root_roundtrip_arithmetic'],{'absolute':20160,'home':20160,'permanent':0}); self.assertEqual(self.s['inclusive_control_roundtrip_conversions'],76608)

if __name__=='__main__': unittest.main()
