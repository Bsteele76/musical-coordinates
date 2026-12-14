import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import generative_geometry_v0_77 as g

class GeometryTests(unittest.TestCase):
    def test_tile(self):
        self.assertEqual({g.pc(x,y) for x in range(12) for y in range(12)},set(range(12)))
    def test_horizontal(self):
        self.assertEqual(g.pitch(12,0),12)
    def test_vertical(self):
        self.assertEqual(g.pitch(0,12),60)
    def test_negative(self):
        self.assertEqual(g.pitch(-2,-3),g.walk(-2,-3))
        self.assertEqual(g.pc(-2,-3),7)
    def test_redundancy(self):
        self.assertEqual(g.pitch(5,-1),0)
    def test_registration_loss(self):
        self.assertEqual(g.pc(0,0),g.pc(12,0))
        self.assertNotEqual(g.pitch(0,0),g.pitch(12,0))
    def test_ordinal_collision(self):
        self.assertEqual(g.degree(0,0),g.degree(1,1))
    def test_star_collision(self):
        self.assertEqual(g.absolute(0,1),g.absolute(1,0))
    def test_active(self):
        self.assertEqual(g.absolute(4,9)-g.absolute(0,9),4)
    def test_passive(self):
        self.assertEqual(g.absolute(4,5),g.absolute(0,9))
    def test_complement(self):
        self.assertEqual(g.ordered_foreground(0,g.OCEAN),g.ordered_foreground(6,g.PENT))
    def test_same_frame(self):
        self.assertEqual(g.voice_moves(4,4,(0,4,7),(-1,2,7)),(-1,-2,0))
    def test_cross_frame(self):
        self.assertEqual(g.voice_moves(4,6,(0,4,7),(-1,2,7)),(1,0,2))
    def test_invalid_voices(self):
        with self.assertRaises(ValueError): g.voice_moves(0,0,(0,),())
    def test_audit(self):
        a=g.audit()
        self.assertEqual(a['tile_translation_checks'],20736)
        self.assertEqual(a['registered_checks'],2401)
        self.assertEqual(a['point_home_anchor_checks'],588)
        self.assertEqual(a['cross_frame_distance_checks'],15625)
        self.assertEqual(a['same_frame_distance_checks'],3125)
        self.assertEqual(a['foreground_orientations'],12)
        self.assertEqual(a['unique_translation_classes'],12)

if __name__ == '__main__': unittest.main()
