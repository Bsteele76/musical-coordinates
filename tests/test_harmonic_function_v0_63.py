import sys, unittest
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import harmonic_function_v0_63 as m

class HarmonicFunctionAudit(unittest.TestCase):
    def test_partition(self):
        for k in (3,4): self.assertEqual(sorted(d for b in m.BUCKETS[k] for d in b),list(range(7)))
    def test_lossless(self):
        for k,d in product((3,4),range(7)): self.assertEqual(m.decode(m.encode(d,k),k),d)
    def test_collision(self):
        self.assertEqual(m.CLASS[3][0],m.CLASS[3][5]);self.assertEqual(m.CLASS[4][2],m.CLASS[4][5])
    def test_invalid(self):
        for code in ((0,-1),(-1,0),(3,0),(0,3)):
            with self.assertRaises(ValueError): m.decode(code,3)
    def test_census(self):
        rows,_=m.census(); r=next(r for r in rows if r['buckets']==3 and r['length']==4)
        self.assertEqual((r['root_sequences'],r['function_messages'],r['max_fibre']),(2401,81,81))
        self.assertEqual(r['unique_root_sequences'],0)
    def test_four_classes(self):
        rows,_=m.census(); r=next(r for r in rows if r['buckets']==4 and r['length']==4)
        self.assertEqual((r['function_messages'],r['unique_root_sequences'],r['max_fibre']),(256,1,16))
    def test_bits_tradeoff(self):
        rows,_=m.census();self.assertTrue(all((r['lossless_bits_total']>r['direct_bits_total'])==(r['buckets']==3) for r in rows))
    def test_entropy(self):
        rows,_=m.census();self.assertAlmostEqual(rows[0]['conditional_entropy_bits'],1.2506982145947811)
    def test_home_roundtrip(self):
        for p,h in product(range(7),repeat=2):self.assertEqual(m.recover(m.degree(p,h),h),p)
    def test_home_relabels(self):
        rows=m.home_census();self.assertEqual(sum(r['degree_relabels'] for r in rows if r['buckets']==3),3528)
        self.assertEqual(sum(r['permanent_relabels'] for r in rows),0)
    def test_home_functions(self):
        rows=m.home_census();self.assertEqual(sum(r['function_changes'] for r in rows if r['buckets']==3),2688)
        self.assertEqual(sum(r['function_changes'] for r in rows if r['buckets']==4),3024)
    def test_triad(self):
        self.assertEqual(m.triad(0,5),(9,12,16));self.assertEqual(m.triad(0,6),(11,14,17))
    def test_context(self):
        self.assertEqual(m.context_role(3,0,0),'L');self.assertEqual(m.context_role(3,0,4),'P')
        self.assertEqual(m.context_role(0,2,4),'D');self.assertEqual(m.context_role(0,0,4),'T')
    def test_search(self):
        rows=m.role_search();self.assertEqual(len(rows),337)
        self.assertEqual(next(r['outputs'] for r in rows if r['buckets']==3 and r['message']=='TPDT'),36)
        self.assertEqual(next(r['outputs'] for r in rows if r['buckets']==4 and r['message']=='TPDT'),4)
    def test_workflow_parity(self):
        rows=m.workflow_census();self.assertEqual(len(rows),40);self.assertEqual(sum(r['events'] for r in rows),188160)
    def test_workflow_cost(self):
        rows=m.workflow_census();r={x['policy']:x for x in rows if x['buckets']==3 and x['contract']=='exact' and x['home_schedule']=='rotating'}
        self.assertEqual(r['function_residual']['runtime_arithmetic'],18816)
        self.assertEqual(r['retained_root']['runtime_arithmetic'],9408)
        self.assertEqual(r['retained_index']['runtime_arithmetic'],0)
        self.assertEqual(r['retained_index']['index_setup_arithmetic'],98)
        self.assertEqual(r['function_residual']['inverse_reads'],4704)
        self.assertEqual(r['conventional_retained']['runtime_arithmetic'],r['retained_root']['runtime_arithmetic'])
    def test_index_parity(self):
        for k,h,p in product((3,4),range(7),range(7)): self.assertEqual(m.INDEX[k][h,p],m.CLASS[k][m.degree(p,h)])
    def test_function_only_no_recovery(self):
        for pol in ('function_residual','degree_relay','retained_root','retained_index','conventional_retained'):
            obs,c=m.workflow(3,0,(0,5),(0,0),pol,'function')
            self.assertEqual(obs,[(0,),(0,)]);self.assertEqual(c['inverse_reads'],0);self.assertEqual(c['add'],0)

if __name__=='__main__': unittest.main()
