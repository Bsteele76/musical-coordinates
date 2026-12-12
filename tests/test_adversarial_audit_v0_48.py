import sys, unittest
from itertools import product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import adversarial_audit_v0_48 as m
import architectural_dominance_v0_47 as v
import adoption_appendix_v0_48 as adoption

class TestAdversarialAudit(unittest.TestCase):
    def test_fused_arithmetic(self):
        for vals in product(range(-5,6),repeat=3):
            for method in ('direct','normalize','bias'):
                self.assertEqual(m.group_value(vals,True,method)[0],sum(vals))
    def test_zero_and_direction(self):
        for vals in [(0,),(-7,7),(0,0,0),(-17,-12),(12,24),(1,-1,0)]:
            for method in ('direct','normalize','bias'):
                self.assertEqual(m.group_value(vals,True,method)[0],sum(vals))
    def test_schedule_brute_force(self):
        # Independently enumerate all permitted frame paths for small programs.
        alphabet=[v.Event('chromatic','planet',(4,)),v.Event('group','planet',(1,2),'snap'),v.Event('active',values=(2,)),v.Event('passive',values=(-3,)),v.Event('shortcut','star',(5,),'reflect',fee=3)]
        for n in range(5):
            for es in product(alphabet,repeat=n):
                for home in m.FRAMES:
                    weights={'switches':3,'local':2}
                    brute=[]
                    for path in product(*(m.choices(e) for e in es)):
                        changes=sum(a!=b for a,b in zip((home,)+path,path+(home,)))
                        base=sum(m.local_cost(e,f).score(weights) for e,f in zip(es,path))
                        brute.append(base+3*changes)
                    self.assertEqual(m.schedule(es,home,True,weights)[0],min(brute))
    def test_fusion_counterexample(self):
        es=[v.Event('chromatic','planet',(4,))]
        a=m.optimized(es,60,64,'star',True)[2]; d0=m.baseline(es,60,64,'star',False,False)[2]; d=m.optimized(es,60,64,'star',False)[2]
        self.assertEqual((a.score(),d0.score(),d.score()),(3,5,3))
    def test_shared_cache_cost(self):
        es=[v.Event('group','planet',(2,-3,7),'snap')]*32
        for o in (True,False):
            _,method,ds,c=m.choose_arithmetic(es,o)
            self.assertTrue(method.endswith('-memo')); self.assertEqual(ds,[6]*32)
            self.assertEqual((c.cache_reads,c.cache_writes,c.cache_entries),(32,1,1))
    def test_active_passive_observations(self):
        es=[v.Event('active',values=(12,),payload=(5,)),v.Event('passive',values=(-7,),payload=(3,))]
        for home,o in product(m.FRAMES,(False,True)):
            self.assertEqual(m.optimized(es,60,64,home,o)[:2],v.oracle(es,60,64))
    def test_weighted_matched(self):
        for pattern,home,o in product(v.PATTERNS,m.FRAMES,(False,True)):
            es=v.workload(pattern,17)
            for w in ({'local':10,'switches':0},{'decode':0,'correction':0,'cache_entries':10},{'switches':5,'local':1,'cache_reads':0,'decode':8}):
                a=m.optimized(es,1,-23,home,True,w); d=m.optimized(es,1,-23,home,False,w)
                self.assertEqual(a[:2],d[:2]); self.assertLessEqual(d[2].score(w),a[2].score(w))
    def test_real_reductions(self):
        for name,shift,a,s,es in m.passages():
            notes=[row[1] for row,e in zip(v.oracle(es,a,s)[0],es) if e.kind=='group']
            expected=m.ODE if name.startswith('ode') else [n for bar in m.BACH for n in bar] if name.startswith('bach') else [64,67,71]*4
            self.assertEqual(notes,[n+shift for n in expected])
    def test_migration_counterexample(self):
        es=[v.Event('group','planet',(2,-3,7),'snap')]*128
        a=m.optimized(es,60,64,'star',True)[2]; d=m.optimized(es,60,64,'star',False)[2]
        self.assertLess(d.score(),a.score()); self.assertGreater(d.score()+384,a.score())
    def test_empty(self):
        for home,o in product(m.FRAMES,(False,True)):
            self.assertEqual(m.optimized([],0,-7,home,o)[:3],([], (0,-7),m.Cost()))
    def test_full_census(self):
        rows=m.census(); stats=m.summarize(rows)['all']; self.assertEqual(stats['workloads'],2914)
        self.assertEqual(len(rows),11656)
        self.assertEqual(set(r['profile'] for r in rows),set(m.PROFILES))
        self.assertTrue(all('adapter' not in r for r in rows))
        self.assertEqual(stats['totals'],dict(A_fixed=173813,D_fixed=117140,A_best=135195,D_best=112986))
        self.assertEqual(stats['matched_optimized']['first_lower'],0)
        self.assertGreater(stats['optimized_source_vs_fixed_target']['first_lower'],0)
        self.assertNotIn('migration',stats)
        appendix=adoption.summarize(adoption.census(rows))
        self.assertEqual((appendix['target_wins'],appendix['ties'],appendix['target_losses']),(0,2622,292))
        self.assertEqual(appendix['target_with_legacy_fee'],152035)
    def test_no_more_scheduled_cost(self):
        for pattern in v.PATTERNS:
            es=v.workload(pattern,19)
            for home in m.FRAMES:
                self.assertLessEqual(m.schedule(es,home,True)[0],m.schedule(es,home,False)[0])

if __name__=='__main__': unittest.main()
