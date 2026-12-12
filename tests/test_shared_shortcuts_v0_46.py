import sys, unittest
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
from shared_shortcuts_v0_46 import *

class TestSharedShortcuts(unittest.TestCase):
    def test_functional_roundtrip(self):
        for p,h in product(range(-50,51),range(7)):
            view=functional_label(p,h)
            self.assertEqual(recover(view[:2],h,7),p)
            self.assertEqual(view,modal_reference(p,h)[0])
    def test_modal_all_profiles(self):
        for ps,sections in modal_cases():
            expected=tuple(modal_reference(p,h) for h,qs in sections for p in qs)
            for profile in ('eager','traditional_cached','coordinate_cached','coordinate_uncached'):
                self.assertEqual(modal_run(ps,sections,profile)[0],expected)
    def test_cache_reuse_and_cost(self):
        ps=tuple(range(7)); sections=((0,(2,)*100),)
        a,c=modal_run(ps,sections,'coordinate_cached');b,d=modal_run(ps,sections,'coordinate_uncached')
        self.assertEqual(a,b);self.assertEqual((c.derivations,c.writes,c.tests,d.derivations),(1,1,100,100))
        self.assertEqual((c.lookups,d.lookups),(200,100))
    def test_cache_key_changes(self):
        ps=tuple(range(7)); sections=((0,(2,)),(4,(2,)),(0,(2,)))
        a,c=modal_run(ps,sections,'coordinate_cached')
        self.assertNotEqual(a[0][0],a[1][0]);self.assertEqual(a[0],a[2]);self.assertEqual(c.derivations,2)
    def test_shape_voicings(self):
        for name,shift,a,context in product(SHAPES,range(12),(-12,0,60),(False,True)):
            expected=shape_reference(name,shift,a,context)
            for profile in ('physical_template','coordinate_template'):
                got,c=shape_run(name,shift,a,context,profile);self.assertEqual(got,expected)
                self.assertEqual(c.conversions,len(got[1]) if context else 0)
    def test_shape_transposition(self):
        for name,shift in product(SHAPES,range(12)):
            base,_=shape_run(name,0,60,True,'coordinate_template')
            got,_=shape_run(name,shift,60+shift,True,'coordinate_template')
            self.assertEqual(got[2],base[2]);self.assertEqual(got[1],tuple(p+shift for p in base[1]))
    def test_measurement_surface(self):
        for d,span in [(d,None) for d in range(13)]+sorted(BY_PAIR):
            expected=d if span is None else (d,span)
            a,c=measure_run(d,span,'traditional_cached');b,e=measure_run(d,span,'coordinate_shared_surface')
            self.assertEqual((a,c),(b,e));self.assertEqual(a,expected)
            self.assertEqual(measure_run(d,span,'coordinate_native')[0],expected)
    def test_ordinal_normalization(self):
        for ds in MOVES:
            for ordinal,mode in ((True,'direct'),(True,'normalize'),(False,'direct')):
                c=MergeCounts();self.assertEqual(merge(ds,ordinal,c,mode),sum(ds))
                if mode=='normalize':self.assertEqual(c.corrections,0);self.assertEqual(c.ordinal_decodes,len(ds))
    def test_frame_reuse(self):
        for a,s in product(range(12),(-25,26)):
            ops=workload(PATTERNS['mixed'],24,'all_states');expected=frame_reference(a,s,ops)
            for p in ('fixed_star','dual_cache','switching'):
                self.assertEqual(Machine(a,s,p).run(ops)[0],expected)
    def test_partial_remedy_residual(self):
        for base,o,p,r in product(range(5),repeat=4):
            if r>p:continue
            A,B,C,D=base+o+p,base+p,base+o+r,base+r
            self.assertEqual(C-D,o);self.assertEqual(B-D,p-r);self.assertEqual(A-D,o+p-r)
    def test_adapter_break_even(self):
        for base,old,adapter in product(range(8),repeat=3):
            self.assertEqual(base+adapter<=base+old,adapter<=old)
            self.assertLessEqual(min(base,base+adapter),base+adapter)
    def test_full_census(self):
        rows=census();self.assertEqual(len(rows),4074)
        self.assertEqual(len({(r['family'],r['case']) for r in rows}),1210)
        by={(r['family'],r['profile']):r for r in summarize(rows)}
        for family,p,q in [('functional_views','traditional_cached','coordinate_cached'),('physical_shapes','physical_template','coordinate_template'),('frame_cache','traditional_cache','coordinate_cache'),('spelling_required','traditional_cached','coordinate_shared_surface')]:
            a,b=by[family,p],by[family,q];self.assertEqual({k:v for k,v in a.items() if k!='profile'},{k:v for k,v in b.items() if k!='profile'})
        self.assertEqual(by['spelling_required','coordinate_shared_surface']['chars'],52)
        self.assertEqual(by['spelling_required','coordinate_native']['chars'],98)

if __name__=='__main__':unittest.main()
