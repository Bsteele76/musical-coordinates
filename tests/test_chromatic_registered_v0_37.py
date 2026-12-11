"""v0.37 regression suite, standard-library unittest (also pytest compatible)."""
import sys
from pathlib import Path
from itertools import product
from dataclasses import replace
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
from chromatic_registered_v0_37 import (
    LAND,OCEAN,Frame,Voice,lift,lift_walk,parse,format_source,optimize,
    exhaustive_cost,scenarios,addr,shifts
)


class TestChromaticRegistered(unittest.TestCase):
    def test_lift_independent_walk(self):
        for n in range(-350,351): self.assertEqual(lift(n),lift_walk(n))
    def test_period_and_partition(self):
        self.assertEqual(set(LAND)|set(OCEAN),set(range(12)))
        self.assertFalse(set(LAND)&set(OCEAN))
        for n,q in product(range(-35,36),range(-9,10)):
            self.assertEqual(lift(n+7*q),lift(n)+12*q)
    def test_regular_and_modal_range(self):
        for root,direction,j in product(range(7),(1,-1),range(7)):
            letters='idpyxan'; base=('-' if direction==-1 else '')+letters[root]
            a=parse(base+str(j));b=parse(base+'>'+letters[(root+direction*2*j)%7]);f=Frame()
            self.assertEqual(a.pitches(f),b.pitches(f))
            self.assertEqual(a.pitches(f),tuple(48+lift_walk(root+direction*2*k) for k in range(j+1)))
            if j==2:self.assertEqual(parse(base).pitches(f),a.pitches(f))
    def test_projection_matches_verified_v36(self):
        from minimum_chord_encoding_v0_36 import stack, pitch_classes
        for root,direction,clock,j in product(range(7),(1,-1),range(1,13),range(7)):
            f=Frame(clock,1,48+clock-4)
            code=('-' if direction==-1 else '')+'idpyxan'[root]+str(j)
            projected=frozenset(p%12 for p in parse(code).pitches(f))
            self.assertEqual(projected,pitch_classes(stack(j),root,direction,clock))
    def test_legacy_examples(self):
        f=Frame()
        for code,expected in {
            'x':(55,59,62),'x3':(55,59,62,65),'-x3':(55,52,48,45),
            'x3-4':(55,59,65),'x16':(55,59,65),'x25':(55,59,62,64),
            'x32^1':(55,71,62,65),'x3+2^1':(55,59,62,65,71),
            'a>p':(57,60,64),'a22~+1':(57,61,64),
            '-x3-4':(55,52,45),'-x16':(55,52,45),
        }.items(): self.assertEqual(parse(code).pitches(f),expected,code)
    def test_compound_and_address_validation(self):
        for sign in ('','-'):
            s=parse(sign+'x6'); v=s.voices();self.assertEqual([a.distance for a in v],list(range(0,13,2)))
            for d in (8,10,12):
                self.assertNotIn(d,[v.distance for v in parse(sign+'x6-'+addr(d)).voices()])
            self.assertEqual(parse(sign+'x6-[10]').voices(),tuple(a for a in v if a.distance!=10))
            with self.assertRaises(ValueError):parse(sign+'x6-3')
        self.assertEqual(Voice(10).pitch(Frame(),4,1)-Voice(3).pitch(Frame(),4,1),12)
        self.assertEqual(Voice(10).pitch(Frame(),4,-1)-Voice(3).pitch(Frame(),4,-1),-12)
    def test_all_oceans_reachable(self):
        for clock,root,direction in product(range(1,13),range(7),(1,-1)):
            f=Frame(clock,1,48+clock-4)
            reached={(Voice(d,c).pitch(f,root,direction)-f.do_midi)%12 for d,c in product(range(7),(-1,1)) if Voice(d,c).is_ocean(f,root,direction)}
            self.assertEqual(reached,set(OCEAN))
        self.assertFalse(Voice(0,1).is_ocean(Frame(),2,1)) # Mi->Fa is land, not ocean
    def test_all_contexts_transposition_and_home(self):
        for root,direction,clock in product(range(7),(1,-1),range(1,13)):
            f=Frame(clock,1,48+clock-4); v=Voice(10,-1,1)
            for home in range(1,8):
                self.assertEqual(v.pitch(replace(f,home=home),root,direction),v.pitch(f,root,direction))
            for delta in (-13,-1,1,12,13):
                self.assertEqual(v.pitch(f.transpose(delta),root,direction),v.pitch(f,root,direction)+delta)
            for d in range(13):
                self.assertEqual(Voice(d,1,-1).pitch(f,root,direction),f.do_midi+lift_walk(root+direction*d)+1-12)
    def test_octave_and_chromatic_independence(self):
        for root,direction,d,c,q in product(range(7),(1,-1),range(13),(-2,-1,0,1,2),(-4,-1,0,1,4)):
            v=Voice(d); base=v.pitch(Frame(),root,direction); moved=v.shift(c,q)
            self.assertEqual(moved.distance,d)
            self.assertEqual(moved.pitch(Frame(),root,direction),base+c+12*q)
            self.assertEqual(moved.pitch(Frame(),root,direction)%12,(base+c)%12)
    def test_duplicate_selection_and_history(self):
        a=parse('x32~+1+2^1');self.assertEqual(a.pitches(Frame()),(55,60,62,65,72))
        b=parse('x3+2^1-2#1');self.assertEqual(b.pitches(Frame()),(55,62,65,71))
        c=parse('x3+2^12#2^-1');self.assertEqual(c.pitches(Frame()),(55,59,62,65,59))
        self.assertEqual(len(a.voices()),5)
        self.assertEqual(len(parse('x32^1').voices()),4)
        self.assertNotEqual(parse('x3-4'),parse('x16'))
        self.assertEqual(parse('x3-4').pitches(Frame()),parse('x16').pitches(Frame()))
        # Selector may precede a bare digit; fixed width avoids greedy merging.
        s=parse('x3+2^1-2#15'); self.assertEqual(parse(format_source(s)),s)
        # Large selector uses brackets; repeated unison copies are intentional.
        s=parse('x0'+'+0#1'*9+'-0#[10]1'); self.assertEqual(parse(format_source(s)),s)
    def test_invalid_and_midi_boundaries(self):
        for code in ('','X3','x7','x3-9','x32','x3+5','x3+2^1-2','x3-2#2','x3-2^1','x3[13]','x3[02]','x3^2','x-4','x0-0','x3+2^0','x3~+1','x3-2~+1'):
            with self.assertRaises(ValueError,msg=code):parse(code)
        with self.assertRaises(ValueError):Frame(4,1,49)
        f=Frame(4,1,120)
        self.assertGreater(max(parse('x6').pitches(f)),127)
        with self.assertRaises(ValueError):parse('x6').pitches(f,midi=True)
    def test_full_normal_form_census(self):
        count=0
        for label,voices in scenarios():
            for root,direction in product(range(7),(1,-1)):
                code=optimize(voices,root,direction); p=parse(code)
                self.assertEqual((p.root,p.direction),(root,direction))
                self.assertEqual(sorted(p.voices()),sorted(voices),label)
                self.assertEqual(len(code),exhaustive_cost(voices,root,direction),label)
                self.assertLessEqual(len(code),len(optimize(voices,root,direction,0)))
                self.assertEqual(parse(format_source(p)),p)
                count+=1
        self.assertEqual(count,7294)
    def test_optimization_contract(self):
        self.assertEqual(optimize((Voice(0),Voice(2),Voice(6)),4,1),'x16')
        for target in ((),(Voice(0),Voice(0,0,1)),(Voice(0,3),),(Voice(0,0,5),)):
            with self.assertRaises(ValueError): optimize(target,4,1)
        # Two typed voices at distinct addresses can sound the same note.
        self.assertEqual(Voice(0,0,1).pitch(Frame(),4,1),Voice(7).pitch(Frame(),4,1))
        self.assertNotEqual(Voice(0,0,1),Voice(7))

if __name__=='__main__':unittest.main()
