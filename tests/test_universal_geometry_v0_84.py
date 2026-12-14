import json
import unittest
from itertools import product
from benchmark import universal_geometry_v0_84 as g

class UniversalGeometry(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=g.audit()
    def test_saved(self): self.assertEqual(self.r,json.loads((g.BASE/'results/universal_geometry_v0_84.json').read_text()))
    def test_unique_full_axes(self): self.assertEqual([p['axes'] for p in self.r['pairs'] if p['cycles']==[12,12]],[[1,5]])
    def test_all_pairs(self): self.assertEqual(len(self.r['pairs']),15)
    def test_independent_graph(self):
        for p in self.r['pairs']:
            reached={0}; d=[None]*12; d[0]=0
            for k in range(1,12):
                new={ (x+s)%12 for x in reached for a in p['axes'] for s in (a,-a)}-reached
                for x in new: d[x]=k
                reached|=new
            self.assertEqual(d,p['distances'])
    def test_periodic_vs_registered(self):
        for x,y in product(range(-12,13),repeat=2):
            self.assertEqual(g.pc(x+12,y),g.pc(x,y)); self.assertEqual(g.lift(x+12,y)-g.lift(x,y),12)
            self.assertEqual(g.pc(x,y+12),g.pc(x,y)); self.assertEqual(g.lift(x,y+12)-g.lift(x,y),60)
    def test_same_pitch_alias(self):
        for x,y in product(range(-12,13),repeat=2): self.assertEqual(g.lift(x+5,y-1),g.lift(x,y))
    def test_alignment_fibers(self):
        from collections import Counter
        self.assertEqual(Counter(g.pc(x,y) for x,y in product(range(12),repeat=2)),{i:12 for i in range(12)})
    def test_tradeoff(self):
        p=next(p for p in self.r['pairs'] if p['axes']==[1,5]); self.assertGreater(p['distance_sum'],min(q['distance_sum'] for q in self.r['pairs'] if q['distance_sum'] is not None))
    def test_pentatonic(self): self.assertEqual({(p+6)%12 for p in g.OCEAN},set(g.PENT))
    def test_scenarios(self): self.assertEqual(sum(self.r['unique_wins'].values())+self.r['tied_scenarios'],729)
