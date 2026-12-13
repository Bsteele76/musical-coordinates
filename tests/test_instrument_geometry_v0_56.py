import sys, unittest
from itertools import product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import instrument_geometry_v0_56 as m

class InstrumentGeometry(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.data=list(m.rows());cls.s=m.summarize(cls.data)
    def test_all_shapes(self):
        for n,t in product(m.SHAPES,range(12)):
            self.assertEqual(m.sound(m.move(n,t)),tuple(p+t for p in m.OPEN[n]))
    def test_shape_pitch_classes(self):
        for n,t in product(m.SHAPES,range(12)):
            self.assertEqual({p%12 for p in m.sound(m.move(n,t))},{(m.ROOTS[n]+t+d)%12 for d in (0,4,7)})
    def test_registered_shape_intervals(self):
        for n,t in product(m.SHAPES,range(12)):
            ps=m.sound(m.move(n,t));base=m.OPEN[n]
            self.assertEqual(tuple(p-ps[0] for p in ps),tuple(p-base[0] for p in base))
    def test_tuning_gap(self): self.assertEqual(tuple(b-a for a,b in zip(m.TUNING,m.TUNING[1:])),(5,5,5,4,5))
    def test_retuning_counterexample(self):
        self.assertNotEqual(m.sound(m.move('E',0),(38,45,50,55,59,64)),m.OPEN['E'])
    def test_orientation_covariance(self):
        for a,n,t in product(range(60,72),m.SHAPES,range(12)):
            self.assertEqual(tuple(m.local(a+t,p) for p in m.sound(m.move(n,t))),tuple(m.local(a,p) for p in m.OPEN[n]))
    def test_map_size(self): self.assertEqual(len(m.fretmap(60)),78)
    def test_home_recovery(self):
        for p,h in product(range(-40,40),range(7)):
            self.assertEqual(m.recover_home(m.home_view(p,h),h),p)
    def test_home_labels_change(self):
        for p,h1,h2 in product(range(-24,24),range(7),range(7)):
            self.assertEqual(m.home_view(p,h1)==m.home_view(p,h2),h1==h2)
    def test_census(self): self.assertEqual((self.s['unique_cases'],self.s['records']),(987,4671))
    def test_shape_cost_parity(self):
        s=self.s['summary']['shapes'];self.assertEqual(s['caged_template'],s['coordinate_template']);self.assertEqual(self.s['shape_dictionary_fields'],52)
    def test_cache_costs(self):
        s=self.s['summary']['map']; self.assertEqual(s['absolute_retained']['conversions'],444);self.assertEqual(s['absolute_retained']['cache_entries'],888);self.assertEqual(s['absolute_retained']['lookups'],78624)
    def test_lazy_tie(self):
        s=self.s['summary']['map'];self.assertEqual(s['permanent'],s['conventional_lazy'])
    def test_signatures(self):
        self.assertEqual(m.signature(1),{3:1});self.assertEqual(m.signature(-2),{6:-1,2:-1});self.assertEqual(len(m.signature(7)),7)
    def test_natural_cancellation_and_reset(self):
        ev=((0,3,4,0),(0,3,4,0),(1,3,4,1));sig=m.signature(1)
        msg=m.encode_score(ev,sig,True);self.assertEqual(tuple(x[-1] for x in msg),(0,None,None));self.assertEqual(m.decode_score(msg,sig,True),ev)
    def test_exact_spelling(self):
        for k,n,p in product(range(-7,8),(14,56,224),('natural','sparse','dense')):
            ev=m.passage(k,n,p)
            for sig,c in product(({},m.signature(k)),(False,True)):
                self.assertEqual(m.decode_score(m.encode_score(ev,sig,c),sig,c),ev)
    def test_uniform_walk(self): self.assertEqual(self.s['uniform_walk_matched'],{'signed':864,'ordinal_direct':1728,'ordinal_uniform':1080})
    def test_signature_not_universal(self):
        s=self.s['signature_carry_vs_keyless'];self.assertGreater(s['wins'],0);self.assertGreater(s['losses'],0)
if __name__=='__main__':unittest.main()
