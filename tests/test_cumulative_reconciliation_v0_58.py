import sys,unittest
from itertools import product
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import cumulative_reconciliation_v0_58 as m

class CumulativeReconciliation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ss,cls.d,cls.rows,cls.counts,cls.req=m.census()
    def test_census(self):self.assertEqual((len(self.ss),len(self.rows),len(self.d),self.d.fields),(1008,64,23,143))
    def test_events(self):self.assertTrue(all(c['events']==8064 for c in self.counts.values()))
    def test_common(self):self.assertTrue(all(c['common_additions']==38640 and c['common_membership']==38640 for c in self.counts.values()))
    def test_explicit_baseline(self):self.assertEqual(m.total(self.counts[False,frozenset()]),69216)
    def test_template_baseline(self):self.assertEqual(m.total(self.counts[True,frozenset()]),8064)
    def test_complete(self):
        for t in (False,True):self.assertEqual(m.total(self.counts[t,m.FULL]),0)
    def test_bounds(self):
        for r in self.rows:self.assertEqual(r['primary_removed']+r['primary_residual'],8064 if r['templates'] else 69216)
    def test_overlap(self):
        for t in (False,True):
            r=next(x for x in self.rows if x['templates']==t and len(x['remedies'].split(';'))==5)
            self.assertEqual(r['overlap'],4032)
    def test_alias(self):
        for t in (False,True):
            self.assertEqual(self.counts[t,frozenset(['relative_chords'])],self.counts[t,frozenset(['relative_chords','relative_chords_alias'])])
    def test_template_bypass(self):self.assertEqual(self.counts[True,frozenset()]['ordinal_additions'],0)
    def test_fields(self):self.assertEqual((self.counts[False,m.FULL]['fields'],self.counts[True,m.FULL]['fields']+self.d.fields),(46704,16271))
    def test_accesses(self):self.assertEqual(self.counts[True,m.FULL]['template_lookups']+self.counts[True,m.FULL]['template_encode_lookups'],16128)
    def test_required(self):self.assertEqual(self.req,self.counts[False,frozenset()])
    def test_rules(self):self.assertEqual(m.knowledge(m.FULL,False)['adapters'],0)
    def test_unmatched_counterexample(self):
        # Storage-only metric: a patched profile with a shared dictionary beats
        # corrected explicit-only. With the dictionary shared, the fields tie.
        self.assertLess(self.counts[True,frozenset()]['fields']+self.d.fields,self.counts[False,m.FULL]['fields'])
        self.assertEqual(self.counts[True,frozenset()]['fields'],self.counts[True,m.FULL]['fields'])
    def test_template_roundtrip(self):
        for ds,i in self.d.items():self.assertEqual(self.d.reverse[i],ds)
    def test_signed_and_doubled(self):
        self.assertTrue(any(min(ds)<0 and len(set(ds))<len(ds) for ds in self.d))
if __name__=='__main__':unittest.main()
