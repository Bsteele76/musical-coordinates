import json
import unittest
from pathlib import Path
from benchmark import selective_visualization_v0_80 as m

class SelectiveVisualizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.result=m.audit()
    def test_exact_counts(self):
        self.assertEqual(self.result['counts'],dict(views=10584,rendered_cells=331128,camera_round_trips=10584,crop_cells=98280,pan_overlap_cells=278208,class_projection_cells=165564,frame_switch_cells=110376,rotation_cells=110376,home_change_cells=110376,star_only_invariance_cells=110376))
    def test_task_counts(self):
        self.assertEqual(self.result['task_totals'],dict(task_count=12,state_readouts=29673,removal_witnesses=31,full_field_occurrences=129150,visible_field_occurrences=89922))
    def test_saved_evidence(self):
        p=Path(__file__).resolve().parents[1]/'results'/'selective_visualization_v0_80.json'
        self.assertEqual(json.loads(p.read_text()),json.loads(json.dumps(self.result)))
    def test_equator(self):
        r=m.render(m.Session(m.Scene(0,0),m.Camera()))
        self.assertEqual([r[(i,0)][0] for i in range(12)],list(range(12)))
    def test_fourths(self):
        r=m.render(m.Session(m.Scene(0,0),m.Camera(width=1,height=12)))
        self.assertEqual([r[(0,i)][0] for i in range(12)],[0,5,10,3,8,1,6,11,4,9,2,7])
    def test_octaves(self):
        r=m.render(m.Session(m.Scene(0,0),m.Camera(width=13,height=13,registered=True)))
        self.assertEqual((r[(12,0)][0],r[(0,12)][0],r[(12,12)][0]),(12,60,72))
    def test_negative(self):
        r=m.render(m.Session(m.Scene(0,0),m.Camera(x=-1,y=-1,width=1,height=1)))
        self.assertEqual(r[(-1,-1)][0],6)
    def test_pan_inverse(self):
        s=m.Session(m.Scene(7,5),m.Camera())
        self.assertEqual(s.pan(-7,5).pan(7,-5),s)
    def test_pan_composition(self):
        s=m.Session(m.Scene(7,5),m.Camera())
        self.assertEqual(s.pan(-7,5).pan(2,9),s.pan(-5,14))
    def test_zoom_origin(self):
        s=m.Session(m.Scene(0,0),m.Camera(x=-2,y=5))
        self.assertEqual((s.zoom(1,1).camera.x,s.zoom(1,1).camera.y),(-2,5))
    def test_camera_not_scene(self):
        s=m.Session(m.Scene(4,6),m.Camera())
        self.assertIs(s.pan(1,2).zoom(3,4).view(registered=True,foreground='ocean').scene,s.scene)
    def test_rotation_and_home(self):
        s=m.Session(m.Scene(0,0),m.Camera())
        self.assertEqual(s.rotate(2).rehome(3),s.rehome(3).rotate(2))
        self.assertEqual(m.render(s.rotate(2))[(0,0)],(0,2,True,True))
        self.assertEqual(m.render(s.rehome(3))[(0,0)],(0,0,True,False))
    def test_basis_roundtrip(self):
        s=m.Session(m.Scene(-13,0),m.Camera(x=-2,y=4,registered=True))
        self.assertEqual(s.change_frame('stars').change_frame('both'),s)
        self.assertEqual(m.render(s)[(-2,4)][1],m.render(s.change_frame('stars'))[(-15,4)][1])
    def test_star_only(self):
        s=m.Session(m.Scene(2,0),m.Camera(frame='stars'))
        self.assertEqual(m.render(s),m.render(s.rotate(-4).rehome(4)))
    def test_ocean(self):
        s=m.Session(m.Scene(0,0),m.Camera(foreground='ocean'))
        r=m.render(s)
        self.assertEqual([i for i in range(12) if r[(i,0)][2]],list(m.OCEAN))
        self.assertTrue(all(c[3] is None for c in r.values()))
    def test_hidden_register_collision(self):
        s=m.Session(m.Scene(0,0),m.Camera(width=1,height=1))
        self.assertEqual(list(m.render(s).values()),list(m.render(s.pan(12,0)).values()))
        self.assertNotEqual(list(m.render(s.view(registered=True)).values()),list(m.render(s.pan(12,0).view(registered=True)).values()))
    def test_task_local_no_anchor(self):
        self.assertEqual(m.task_readout('same_frame_voice_delta',dict(p=5,q=1,k=0,l=1)),5)
    def test_task_cross_anchor(self):
        self.assertEqual(m.task_readout('cross_frame_voice_delta',dict(p=5,q=1,k=0,l=1,a=0,b=2)),7)
    def test_invalid_camera(self):
        with self.assertRaises(ValueError): m.Camera(width=0)
        with self.assertRaises(ValueError): m.Camera(frame='unknown')
    def test_invalid_home(self):
        with self.assertRaises(ValueError): m.Scene(0,7)

if __name__=='__main__': unittest.main()
