import sys
import unittest
from itertools import product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
from permanent_point_identity_v0_40 import *

class TestPermanentPointIdentity(unittest.TestCase):
    def test_roundtrip_and_independent_walk(self):
        for period,home,p in product((7,12),range(7),range(-84,85)):
            h=home_location(period,home)
            a=address(p,h,period)
            self.assertEqual(a,independent_address(p,h,period))
            self.assertEqual(recover(a,h,period),p)
    def test_octaves(self):
        for period,home,p in product((7,12),range(7),range(-48,49)):
            h=home_location(period,home);d,q=address(p,h,period)
            self.assertEqual(address(p+period,h,period),(d,q+1))
            self.assertEqual(address(p-period,h,period),(d,q-1))
    def test_all_home_changes(self):
        for period in (7,12):
            for a,b in product(range(7),repeat=2):
                h,k=home_location(period,a),home_location(period,b)
                for p in range(-3*period,4*period):
                    self.assertEqual(address(p,h,period)[0]!=address(p,k,period)[0],a!=b)
                self.assertEqual(changed_count(range(period),h,k,period),period if a!=b else 0)
    def test_one_cycle_census(self):
        for period in (7,12):
            self.assertEqual(sum(changed_count(range(period),home_location(period,a),home_location(period,b),period) for a,b in product(range(7),repeat=2)),42*period)
    def test_land_and_oceans(self):
        self.assertEqual(len(set(LAND)),7)
        self.assertEqual([p for p in range(12) if knowledge(12,p)[0]=='ocean'],[1,3,6,8,10])
        for n in range(-28,29):self.assertEqual(lift(n+7),lift(n)+12)
    def test_modal_tables(self):
        for period in (7,12):
            m=modal_maps(period);base=shared_map(period)
            self.assertEqual(sum(map(len,m)),7*period)
            for h,p in product(range(7),range(-36,37)):
                d,q=address(p,home_location(period,h),period)
                self.assertEqual(m[h][d-int(period==7)],base[p%period])
    def test_chord_signatures(self):
        self.assertEqual([knowledge(7,r)[2][:3] for r in range(7)],[(0,4,7),(0,3,7),(0,3,7),(0,4,7),(0,4,7),(0,3,7),(0,3,6)])
    def test_profiles_equivalent(self):
        for name,p,pts,h,events,*_ in workloads():
            expect=reference(p,pts,h,events)
            for profile in PROFILES:
                out,c=simulate(p,pts,h,events,profile)
                self.assertEqual(out,expect,(name,profile))
                if profile.startswith('eager'):self.assertEqual(c.relabel_writes,c.header_updates*len(pts))
                else:self.assertEqual(c.relabel_writes,0)
    def test_lazy_tie(self):
        for _,p,pts,h,events,*_ in workloads():
            self.assertEqual(simulate(p,pts,h,events,'permanent'),simulate(p,pts,h,events,'lazy_ordinal'))
    def test_repeated_function_advantage(self):
        events=(('function',0),)*100
        a,c=simulate(7,(0,),0,events,'permanent');b,d=simulate(7,(0,),0,events,'eager_shared')
        self.assertEqual(a,b);self.assertEqual(c.online_derivations,100);self.assertEqual(d.online_derivations,0)
        self.assertEqual(d.initial_address_derivations,1)
    def test_same_home_no_rewrite(self):
        for profile in PROFILES:
            _,c=simulate(12,(-1,0,12),4,(('home',4),)*8,profile)
            self.assertEqual(c.header_updates,0);self.assertEqual(c.relabel_writes,0)
    def test_results(self):
        rows,s=analyze();self.assertEqual(len(rows),384);self.assertEqual(s['workloads'],96)
        self.assertEqual(s['totals']['permanent'],s['totals']['lazy_ordinal'])
        self.assertEqual(s['totals']['permanent']['relabel_writes'],0)
        self.assertGreater(s['online_comparison']['eager_shared_less'],0)
        self.assertGreater(s['online_comparison']['eager_shared_more'],0)

if __name__=='__main__':unittest.main()
