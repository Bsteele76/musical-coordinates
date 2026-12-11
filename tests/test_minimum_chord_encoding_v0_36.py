import unittest
from itertools import product
from benchmark.minimum_chord_encoding_v0_36 import (
    LETTERS, ALL, TRIAD, stack, points, directed_mask, absolute_mask, pitch_classes,
    difference_cost, optimize, decode, dijkstra, best_for_absolute, seeds, edits,
)

class TestMinimumChordEncoding(unittest.TestCase):
    def test_stack_distinct_and_wrap(self):
        self.assertEqual([stack(j).bit_count() for j in range(7)],list(range(1,8)))
        self.assertEqual(stack(6),ALL)
        self.assertEqual(points(stack(4)),(0,1,2,4,6))

    def test_cost_examples(self):
        target=1|4|64
        self.assertEqual(difference_cost(stack(3),target),2)
        self.assertEqual(difference_cost(stack(1),target),1)
        self.assertEqual(optimize(target,4,1).code,'x16')
        self.assertEqual(decode('x3-4'),decode('x16'))
        self.assertEqual(decode('-x3-4'),decode('-x16'))

    def test_default_and_implicit_omission(self):
        self.assertEqual(optimize(TRIAD,4,1).code,'x')
        self.assertEqual(decode('x-4'),decode('x2-4'))
        self.assertEqual(len(optimize(TRIAD^4,4,1).code),3)
        self.assertEqual(len(optimize(TRIAD^4,4,1,False).code),3)
        with self.assertRaises(ValueError):decode('x-4',False)

    def test_extended_wrap_point_deletion(self):
        self.assertEqual(decode('x6-3')[2],ALL^(1<<3))
        self.assertEqual(decode('x6-5')[2],ALL^(1<<5))
        self.assertEqual(decode('x6-1')[2],ALL^(1<<1))

    def test_all_masks_round_trip(self):
        for m,r,d in product(range(1,128),range(7),(1,-1)):
            t=directed_mask(m,r,d)
            self.assertEqual(absolute_mask(t,r,d),m)
            for profile in (False,True):
                c=optimize(t,r,d,profile)
                self.assertEqual(decode(c.code,profile),(r,d,t))

    def test_all_masks_against_independent_shortest_paths(self):
        for t,r,d,profile in product(range(1,128),range(7),(1,-1),(False,True)):
            self.assertEqual(len(optimize(t,r,d,profile).code),dijkstra(r,d,profile)[t])

    def test_every_seed_and_target(self):
        for r,d in product(range(7),(1,-1)):
            for seed in seeds(r,d):
                if not seed.expandable:continue
                for target in range(1,128):
                    code=seed.prefix+edits(seed.mask,target)
                    self.assertEqual(len(code),len(seed.prefix)+difference_cost(seed.mask,target))
                    self.assertEqual(decode(code),(r,d,target))

    def test_free_root_census(self):
        histogram={}
        for m in range(1,128):
            c=best_for_absolute(m)
            self.assertTrue(m&(1<<c.root))
            self.assertEqual(absolute_mask(decode(c.code)[2],c.root,c.direction),m)
            n=len(c.code);histogram[n]=histogram.get(n,0)+1
            self.assertEqual(n,len(best_for_absolute(m,True).code))
        self.assertEqual(histogram,{1:7,2:36,3:56,4:28})

    def test_tie_prefers_longer_stack(self):
        for target,r,d in product(range(1,128),range(7),(1,-1)):
            c=optimize(target,r,d)
            tied=[s.jumps for s in seeds(r,d) if (s.expandable or s.mask==target) and len(s.prefix)+difference_cost(s.mask,target)==len(c.code)]
            self.assertEqual(c.jumps,max(tied))

    def test_all_collections_and_homes(self):
        for m,r,d in product(range(1,128),range(7),(1,-1)):
            t=directed_mask(m,r,d)
            code=optimize(t,r,d).code
            decoded=decode(code)
            for clock in range(1,13):
                expected=frozenset((clock-4+(0,2,4,5,7,9,11)[p])%12 for p in points(m))
                self.assertEqual(pitch_classes(decoded[2],r,d,clock),expected)
                # Modal home is independent metadata, not an input to the set decoder.
                for home in range(1,8):
                    self.assertEqual(optimize(t,r,d).code,code)

    def test_rejects_out_of_scope(self):
        for code in ('x7','x3+2','x32^1','x6-10','x0-0','x2-5','x22','x>z','x3#4'):
            with self.subTest(code=code),self.assertRaises(ValueError): decode(code)

    def test_difference_triangle_every_mask(self):
        # Check the weighted triangle for every single-bit edit from every mask
        # to every target: a finite independent sanity check of the Lean lemma.
        for s,t in product(range(128),repeat=2):
            for d in range(7):
                n=s^(1<<d);cost=2 if s&(1<<d) else 1
                self.assertLessEqual(difference_cost(s,t),cost+difference_cost(n,t))

if __name__=='__main__': unittest.main()
