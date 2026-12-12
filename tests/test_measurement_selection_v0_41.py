import sys, unittest
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
from measurement_selection_v0_41 import *

class TestMeasurementSelection(unittest.TestCase):
    def test_independent_reference(self):
        self.assertEqual({d:set(s.text for s in v) for d,v in ALIASES.items()}, {d:set(v) for d,v in REFERENCE.items()})
    def test_bounded_census(self):
        self.assertEqual(len(VOCAB),26)
        self.assertEqual(len(BY_TEXT),26)
        self.assertEqual([len(ALIASES[d]) for d in range(13)],[2]*13)
    def test_quality_families(self):
        for span,q in product(range(8),QUALITIES):
            self.assertEqual(adjustment(span,q) is not None, q in ('P','A','d') if span in PERFECT else q in ('M','m','A','d'))
    def test_canonical_unique_complete(self):
        self.assertEqual(len(set(CANON)),12)
        self.assertEqual([simple_decode(canonical_simple(d)) for d in range(13)],list(range(13)))
    def test_registered(self):
        codes=set()
        for d in range(-1200,1201):
            c=encode_registered(d)
            self.assertEqual(decode_registered(c),d)
            self.assertNotIn(c,codes);codes.add(c)
            self.assertEqual(c[0],d<0)
        self.assertEqual(len(codes),2401)
    def test_octaves_and_direction(self):
        for d in range(0,121):
            sign,q,r=encode_registered(d)
            self.assertEqual(encode_registered(d+12),(False,q+1,r))
            if d:self.assertEqual(encode_registered(-d),(True,q,r))
        self.assertEqual(canonical_text(0),'0')
        self.assertEqual(canonical_text(12),'1o')
        self.assertEqual(canonical_text(-19),'-1o:l4')
    def test_invalid_registered(self):
        for code in ((True,0,'0'),(False,-1,'s1')):
            with self.assertRaises(ValueError):decode_registered(code)
    def test_distance_only_roundtrip(self):
        for d,p in product(range(13),('signed_numeric','canonical_table','traditional_preferred')):
            out,c=distance_only(d,p)
            self.assertEqual(decode_distance_only(out,p),d)
            self.assertEqual(c.chars,len(out))
    def test_full_spelling_roundtrip(self):
        for (d,s),p in product(BY_PAIR,('traditional_rules','traditional_pair_table','canonical_plus_span')):
            out,c=spelling_required(d,s,p)
            self.assertEqual(decode_spelling_required(out,p),(d,s))
        self.assertEqual(len(BY_PAIR),len(VOCAB))
    def test_information_collision(self):
        for d,vs in ALIASES.items():
            a,b=vs
            self.assertNotEqual(a,b)
            self.assertNotEqual(a.span,b.span)
            self.assertEqual(sounding(a),sounding(b))
            self.assertNotEqual(spelling_required(d,a.span,'canonical_plus_span')[0],spelling_required(d,b.span,'canonical_plus_span')[0])
    def test_rule_trace_cost(self):
        for d,s in BY_PAIR:
            out,c=spelling_rules(d,s)
            self.assertEqual(out,BY_PAIR[d,s].text)
            self.assertEqual((c.lookups,c.arithmetic),(1,1))
            self.assertTrue(2<=c.tests<=5)
    def test_benchmark_results(self):
        rows,s=analyze();self.assertEqual(len(rows),117)
        self.assertEqual(s['average_conditional_bits_uniform_distance_then_spelling'],1)
        a=s['totals']['distance_only'];b=s['totals']['spelling_required']
        self.assertEqual(a['canonical_table']['encode']['lookups'],a['traditional_preferred']['encode']['lookups'])
        self.assertEqual(b['traditional_rules']['encode']['tests'],85)
        self.assertEqual(b['traditional_rules']['encode']['arithmetic'],26)
        self.assertEqual(b['canonical_plus_span']['encode']['chars'],98)
        self.assertEqual(b['traditional_pair_table']['encode']['chars'],52)

if __name__=='__main__':unittest.main()
