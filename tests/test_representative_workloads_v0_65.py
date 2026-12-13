import sys,unittest
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import representative_workloads_v0_65 as v

class RepresentativeTests(unittest.TestCase):
    def setUp(self):self.pieces=v.corpus();self.guitar=next(p for p in self.pieces if p['id']=='guitar')
    def test_corpus(self):
        self.assertEqual(len(self.pieces),8);self.assertEqual(sum(bool(p['source']) for p in self.pieces),5)
    def test_metadata(self):
        for p in self.pieces:
            self.assertIn(p['home'],v.LAND)
            self.assertTrue(all(t>0 and g for t,g in p['events']))
            if p['roots']:self.assertEqual(len(p['roots']),len(p['events']));self.assertTrue(all(i<len(g) for i,(_,g) in zip(p['roots'],p['events'])))
    def test_round_durations(self):
        p=next(p for p in self.pieces if p['id']=='frere');self.assertEqual(sum(d for d,_ in p['events']),64)
    def test_bach_repeated_groups(self):
        p=next(p for p in self.pieces if p['id']=='bach');self.assertEqual(len(p['events']),8);self.assertTrue(all(p['events'][i]==p['events'][i+1] for i in range(0,8,2)))
    def test_chromatic_retained(self):
        p=next(p for p in self.pieces if p['id']=='greensleeves');self.assertIn(68,v.flatten(p['events']))
    def test_roundtrip(self):
        for src in v.VIEWS:
            for dst in v.VIEWS:
                x=(-12,0,7,12,12);c=Counter();y=v.convert(x,src,dst,60,9,c);self.assertEqual(v.convert(y,dst,src,60,9,c),x)
    def test_registered_order(self):self.assertEqual(v.unpack(v.flatten(self.guitar['events']),self.guitar['events']),self.guitar['events'])
    def test_all_profiles(self):
        for p in self.pieces:
            for exercise in ('relay','transpose','reframe','rehome','octave'):
                for contract in v.CONTRACTS:
                    ref=v.run(p,0,'mixed',exercise,'local_core',contract)[1]
                    for profile in v.PROFILES:self.assertEqual(v.run(p,0,'mixed',exercise,profile,contract)[1],ref)
    def test_common_control(self):
        for contract in v.CONTRACTS:self.assertEqual(v.run(self.guitar,2,'analysis','transpose','local_core',contract),v.run(self.guitar,2,'analysis','transpose','retained_conventional',contract))
    def test_normalization(self):
        f,_=v.run(self.guitar,0,'analysis','relay','forced','local');s,_=v.run(self.guitar,0,'analysis','relay','forced_signed','local');self.assertGreater(f['ordinal_adds'],0);self.assertEqual(s['ordinal_adds'],0)
    def test_cache_reduces_conversion(self):
        a,_=v.run(self.guitar,0,'mixed','relay','local_core','external');b,_=v.run(self.guitar,0,'mixed','relay','local_cached','external');self.assertLess(b['conversion_adds'],a['conversion_adds']);self.assertGreater(b['cache_reads'],0)
    def test_active_invariance(self):
        e=v.Engine(self.guitar['events'],60,0,'local_cached');before=e.ps;absolute=e.view('absolute');e.edit('transpose',2);self.assertEqual(e.ps,before);self.assertEqual(e.view('absolute'),tuple(p+2 for p in absolute))
    def test_passive_invariance(self):
        e=v.Engine(self.guitar['events'],60,0,'absolute_cached');before=e.ps;local=e.view('collection');e.edit('reframe',5);self.assertEqual(e.ps,before);self.assertEqual(e.view('collection'),tuple(p-5 for p in local))
    def test_rehome_cache(self):
        e=v.Engine(self.guitar['events'],60,0,'local_cached');before=e.ps;old=e.view('tonic');e.edit('rehome',2);self.assertEqual(e.ps,before);self.assertEqual(e.view('tonic'),tuple(p-2 for p in old))
    def test_exact_root_offsets(self):
        p=next(p for p in self.pieces if p['id']=='chromatic');r,_=v.oracle(p['events'],60,9,'construction','local',p['roots']);self.assertEqual(r[1],(-8,-5,-2))
    def test_guitar_range(self):
        x,_=v.oracle(((1,(40,)),),60,0,'guitar','local');self.assertEqual(x,(((0,0),),))
    def test_summary(self):
        rows=v.census();self.assertEqual(len(rows),5040);s=v.summarize(rows)
        self.assertEqual(s['all/local/local_cached']['overhead'],26136)
        self.assertLess(s['all/external/absolute_core']['overhead'],s['all/external/local_core']['overhead'])
        self.assertEqual(s['all/local/local_core'],s['all/local/retained_conventional'])
if __name__=='__main__':unittest.main()
