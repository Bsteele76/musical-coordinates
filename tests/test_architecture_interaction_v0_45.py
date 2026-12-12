import sys, unittest
from itertools import product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
from architecture_interaction_v0_45 import *

class TestArchitectureInteraction(unittest.TestCase):
    def test_merge_pair(self):
        for a,b in product(range(-18,19),repeat=2):
            c=Counts();self.assertEqual(merge((a,b),True,c),a+b)
            self.assertEqual((c.additions,c.corrections,c.ordinal_decodes),(1,1,1))
    def test_merge_triple(self):
        for ds in product(range(-5,6),repeat=3):
            c=Counts();self.assertEqual(merge(ds,True,c),sum(ds))
            self.assertEqual(c.corrections,2)
    def test_signed_cost(self):
        for ds in MOVES:
            c=Counts();self.assertEqual(merge(ds,False,c),sum(ds));self.assertEqual(c.additions,len(ds)-1);self.assertEqual(c.ordinal_decodes,0)
    def test_normalization(self):
        for ds in MOVES:
            c=Counts();self.assertEqual(merge(ds,True,c,'normalize'),sum(ds));self.assertEqual(c.ordinal_decodes,len(ds));self.assertEqual(c.corrections,0)
    def test_empty_workload(self):
        for h,p in product(FRAMES,PROFILES):
            got,c=run(60,64,h,(),p);self.assertEqual(got,reference(60,64,h,()));self.assertEqual(c.total,0)
    def test_local_reference(self):
        for a,s,d in product(range(-4,5),range(-15,16),range(-8,9)):
            gs=(Group('planet','walk',(d,)),)
            self.assertEqual(run(a,s,'star',gs,'D')[0],reference(a,s,'star',gs))
    def test_schedule(self):
        for n in range(9):
            for fs in product(FRAMES,repeat=n):
                gs=tuple(Group(f,'chromatic',(0,)) for f in fs)
                for h in FRAMES:
                    _,a=run(0,0,h,gs,'A');_,d=run(0,0,h,gs,'D')
                    self.assertEqual(a.conversions,schedule_cost(h,gs,True));self.assertEqual(d.conversions,schedule_cost(h,gs,False));self.assertLessEqual(d.conversions,a.conversions)
    def test_both_home_directions(self):
        for h in FRAMES:
            f=next(x for x in FRAMES if x!=h);gs=(Group(f,'chromatic',(2,-1)),)*3
            _,a=run(60,64,h,gs,'A');_,d=run(60,64,h,gs,'D')
            self.assertEqual((a.conversions,d.conversions),(6,2))
    def test_fusion(self):
        for h,p in product(FRAMES,PROFILES):
            gs=tuple(Group(f,'chromatic',(2,-3,12)) for f in FRAMES)*5
            got,c=run(60,64,h,gs,p,fuse=True);self.assertEqual(got,reference(60,64,h,gs));self.assertEqual(c.conversions,0)
    def test_factorial_census(self):
        rows=benchmark();self.assertEqual(len(rows),4608)
        sums={r['profile']:r['total'] for r in summarize(rows)}
        self.assertEqual(sums,{'A':76896,'B':44352,'C':70416,'D':37872})
        self.assertEqual(sums['A']+sums['D']-sums['B']-sums['C'],0)
    def test_controls(self):
        rows=controls();self.assertEqual(len(rows),12)
        for p in PROFILES:
            a,b,c=[x for x in rows if x['profile']==p]
            self.assertEqual(a['total'],b['total']);self.assertEqual(b['correction_tests'],0);self.assertLessEqual(c['conversions'],a['conversions'])
    def test_synergy_counterexample(self):
        a,b,c,d=40,70,80,50
        self.assertLess(d,b);self.assertLess(d,c);self.assertLess(a,d)
        for d,o,c,credit in product(range(5),repeat=4):
            self.assertEqual(d<=d+o+c-credit,credit<=o+c)

if __name__=='__main__':unittest.main()
