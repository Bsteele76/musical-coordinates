"""Matched-information and structural complexity regression checks."""
import sys
from pathlib import Path
from itertools import product
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
from rule_complexity_v0_38 import (PROFILES, TEMPLATES, LAND, encode, decode, rows,
    analyze, quality, signature, root_pc, home_degree, absolute_context_census)
from chromatic_registered_v0_37 import Frame, parse, lift_walk, LETTERS

class TestRuleComplexity(unittest.TestCase):
    def test_all_roundtrips(self):
        count=0
        for row in rows():
            c,h,r,j,p,t=(row[k] for k in ('clock','home','root','jumps','profile','token'))
            r-=1
            target=frozenset((c-4+lift_walk(r+2*k))%12 for k in range(j+1))
            self.assertEqual(decode(p,c,h,t),(r,target),(p,c,h,r,j,t))
            count+=1
        self.assertEqual(count,8232)
    def test_template_derivation(self):
        self.assertEqual([quality(r,2) for r in range(7)],['maj','min','min','maj','maj','min','dim'])
        self.assertEqual([quality(r,3) for r in range(7)],['maj7','min7','min7','maj7','dom7','min7','halfDim7'])
        for r,j in product(range(7),(2,3)):
            self.assertEqual(signature(r,j),tuple(lift_walk(r+2*k)-lift_walk(r) for k in range(j+1)))
        self.assertEqual(len({signature(r,j) for r,j in product(range(7),(2,3))}),7)
    def test_home_inverse_and_injectivity(self):
        for r in range(7):
            self.assertEqual(len({home_degree(r,h) for h in range(1,8)}),7)
            for h in range(1,8):self.assertEqual((home_degree(r,h)+h-1)%7,r)
    def test_absolute_rotation(self):
        for r,c in product(range(7),range(1,13)):
            self.assertEqual(len({root_pc((c-1+d)%12+1,r) for d in range(12)}),12)
    def test_fixed_and_home_numeric_parity(self):
        for c,h,r,j in product(range(1,13),range(1,8),range(7),(2,3)):
            self.assertEqual(len(encode('coordinate',c,h,r,j)),len(encode('fixed_numeric',c,h,r,j)))
            self.assertEqual(len(encode('coordinate',c,h,r,j)),len(encode('home_numeric',c,h,r,j)))
    def test_transposition_and_home_change_counts(self):
        a=analyze();p=a['profiles'];t=a['transposition_opportunities_per_profile'];h=a['home_change_opportunities_per_profile']
        for name in PROFILES:
            self.assertEqual(p[name]['transposition_token_changes'],t if name in ('absolute_symbol','absolute_stack') else 0)
            self.assertEqual(p[name]['home_token_changes'],h if name in ('home_numeric','home_roman') else 0)
    def test_context_included_equally(self):
        a=analyze()
        for p in a['profiles'].values():self.assertEqual(p['total_characters']-p['token_characters'],a['shared_header_and_separator_characters'])
        for profile in PROFILES:
            total=0
            for c,h in product(range(1,13),range(1,8)):
                total+=len(' '.join([f'{c}:{h}']+[encode(profile,c,h,r,j) for r,j in product(range(7),(2,3))]))
            self.assertEqual(total,a['profiles'][profile]['total_characters'])
    def test_example_and_context_dependence(self):
        self.assertEqual([encode(p,4,1,4,3) for p in PROFILES],['x3','53','53','G7','V7','V7','G3'])
        self.assertEqual(encode('home_roman',4,3,2,2),'i')
        self.assertEqual(encode('fixed_roman',4,3,2,2),'iii')
        self.assertEqual(encode('coordinate',4,3,2,2),'p')
        self.assertNotEqual(decode('coordinate',4,1,'x3')[1],decode('coordinate',5,1,'x3')[1])
    def test_symbol_rejects_wrong_quality(self):
        with self.assertRaises(ValueError):decode('absolute_symbol',4,1,'Gmaj7')
        with self.assertRaises(ValueError):decode('home_roman',4,1,'v')
    def test_absolute_context_census(self):
        a=absolute_context_census()
        self.assertEqual(a['unique_tokens'],84)
        self.assertEqual(a['tokens_by_compatible_collection_count'],{1:36,2:12,3:36})
        self.assertEqual(a['examples']['G7']['collections'],[4])
        self.assertEqual(a['examples']['G7']['compatible_contexts'],7)
        self.assertEqual(a['examples']['G']['collections'],[4,6,11])
        self.assertEqual(a['examples']['G']['compatible_contexts'],21)
    def test_same_grammar_as_v37_regular(self):
        for c,h,r,j in product(range(1,13),range(1,8),range(7),(2,3)):
            f=Frame(c,h,48+c-4)
            self.assertEqual(decode('coordinate',c,h,encode('coordinate',c,h,r,j))[1],frozenset(p%12 for p in parse(LETTERS[r]+str(j)).pitches(f)))

if __name__=='__main__':unittest.main()
