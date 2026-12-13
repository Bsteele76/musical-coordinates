import sys, unittest
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import prismriver_comparison_v0_62 as m

class IndependentComparison(unittest.TestCase):
    def test_natural_gaps(self):
        for n in range(-50,51): self.assertEqual(m.natural(n+1)-m.natural(n),m.SPACES[n%7])
    def test_octave(self):
        for n in range(-50,51): self.assertEqual(m.natural(n+7),m.natural(n)+12)
    def test_walk_formula(self):
        for n in range(-20,21):
            for k in range(-20,21): self.assertEqual(m.walk_distance(n,k,Counter()),m.natural(n)-m.natural(k))
    def test_roundtrip(self):
        for n in range(-20,21):
            for a in range(-3,4): self.assertEqual(m.flat_to_pitch(m.pitch_to_flat((n,a))),(n,a))
    def test_enharmonic_collision(self):
        a,b=m.pitch_to_flat((0,1)),m.pitch_to_flat((1,-1))
        self.assertNotEqual(a,b);self.assertEqual(a[1],b[1])
    def test_augmented_second_minor_third(self):
        a=m.apply_flat((0,0),(1,3),Counter());b=m.apply_flat((0,0),(2,3),Counter())
        self.assertEqual(a[1],b[1]);self.assertNotEqual(a,b)
    def test_action(self):
        self.assertEqual(m.apply_spelled((6,0),(4,7),Counter(),m.walk_distance),(10,1))
    def test_interval_counts(self):
        r=m.interval_census();self.assertEqual(r['cases'],625);self.assertEqual(r['spelling_pair_cases'],50625)
        self.assertEqual(r['scalar_add_sub'],r['projected_pair_add_sub']);self.assertEqual(r['source_pair_add_sub'],r['matched_pair_add_sub'])
    def test_full_spelling_census(self):
        r=m.spelled_census();self.assertEqual(r['cases'],71485);self.assertEqual(r['costs']['flat_spelling_core']['scalar_add_sub'],142970)
    def test_sequence_boundary_costs(self):
        rows=m.spelled_sequence_census();self.assertEqual(len(rows),9)
        self.assertTrue(all(r['boundary_add_sub']==580 for r in rows if r['profile']=='flat_spelling_core'))
    def test_context_collision(self): self.assertEqual(m.collections_for((0,4,7)),(0,5,7))
    def test_context_counts(self):
        rows,r=m.context_census();self.assertEqual(len(rows),4095);self.assertEqual(r['fits_multiple'],390);self.assertEqual(r['fits_any'],762)
    def test_frame_contracts(self):
        for contract in ('local','absolute','both'):
            results=[m.translate_workflow((3,8,15),2,(3,-5,4),p,contract)[0] for p in ('local','eager_absolute','deferred_absolute')]
            self.assertEqual(results[0],results[1]);self.assertEqual(results[0],results[2])
    def test_frame_short_counterexample(self):
        a=m.translate_workflow((3,8,15),2,(3,), 'eager_absolute','absolute')[1]
        b=m.translate_workflow((3,8,15),2,(3,), 'local','absolute')[1]
        self.assertLess(a['resident_note_updates'],b['frame_additions'])
    def test_frame_long_tie(self):
        rows=m.frame_census(); lookup={(r['contract'],r['profile'],r['steps']):r['noncommon_add_sub'] for r in rows}
        self.assertEqual(lookup['local','local',12],6336);self.assertEqual(lookup['local','deferred_absolute',12],6336)
        self.assertEqual(lookup['local','eager_absolute',12],82368)

if __name__=='__main__': unittest.main()
