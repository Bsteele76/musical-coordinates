import json
import unittest
from pathlib import Path
from benchmark import task_information_v0_79 as m

class TaskInformationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result=m.audit()
        cls.tasks={t['name']:t for t in cls.result['tasks']}
    def minimal(self, name, *fields):
        self.assertEqual(self.tasks[name]['minimal_sufficient_subsets'],[sorted(fields)])
    def test_local_interval(self): self.minimal('ascending_local_interval','p','q')
    def test_triad(self): self.minimal('local_triad','p')
    def test_degree(self): self.minimal('tonic_relative_degree','p','h')
    def test_absolute(self): self.minimal('absolute_pitch_class','p','a')
    def test_transposition(self): self.minimal('transposed_absolute_class','p','a','t')
    def test_local_voice(self): self.minimal('same_frame_voice_delta','p','q','k','l')
    def test_cross_voice(self): self.minimal('cross_frame_voice_delta','p','q','k','l','a','b')
    def test_ideal_input(self): self.minimal('ideal_relative_pitch_input','heard','a')
    def test_foreground(self): self.minimal('foreground_membership','x','pattern')
    def test_absolute_only(self): self.minimal('absolute_chromatic_step','absolute','t')
    def test_guitar(self): self.minimal('guitar_positions','p','a','k')
    def test_registered_triad(self): self.minimal('registered_relative_triad','p','k')
    def test_exact_counts(self):
        self.assertEqual(self.result['totals'],dict(task_domain_rows=29673,profiles=640,field_subset_observations=2456496,collision_witnesses=461))
    def test_lower_bound(self):
        for t in self.tasks.values():
            n=t['distinct_answers']; b=t['answer_bits']
            self.assertGreaterEqual(2**b,n)
            if b: self.assertLess(2**(b-1),n)
            self.assertEqual(t['profiles'][0]['max_answers_per_observation'],n)
    def test_projection_monotonicity(self):
        audits=list(self.tasks.values())+self.result['derived_views']+[t for v in self.result['matched_layouts'].values() for t in v]
        for t in audits:
            for p in t['profiles']:
                for q in t['profiles']:
                    if set(p['fields'])<=set(q['fields']):
                        self.assertGreaterEqual(p['max_answers_per_observation'],q['max_answers_per_observation'])
    def test_matched_output_counts(self):
        for ts in self.result['matched_layouts'].values():
            for t in ts:
                self.assertEqual(t['distinct_answers'],self.tasks[t['name']]['distinct_answers'])
                self.assertTrue(t['profiles'][-1]['sufficient'])
    def test_matched_complete_states(self):
        for fields in m.ARCH.values():
            self.assertEqual(len({tuple(m.enrich(s)[f] for f in fields) for s in m.PAIR}),len(m.PAIR))
    def test_conventional_direct_readouts(self):
        a={t['name']:t for t in self.result['matched_layouts']['A_ordinal_star']}
        self.assertIn(['degree_p'],a['tonic_relative_degree']['minimal_sufficient_subsets'])
        self.assertIn(['star_p'],a['absolute_pitch_class']['minimal_sufficient_subsets'])
    def test_derived_deltas(self):
        a,b=self.result['derived_views']
        self.assertEqual(a['minimal_sufficient_subsets'],[['p','q','register_delta']])
        self.assertEqual(b['minimal_sufficient_subsets'],[['anchor_delta','p','q','register_delta']])
    def test_registered_examples(self):
        self.assertEqual(m.registered_triad(dict(p=6,k=0)),(11,14,17))
        self.assertEqual(m.local_voice(dict(p=5,q=1,k=0,l=1)),5)
        self.assertEqual(m.cross_voice(dict(p=5,q=1,k=0,l=1,a=0,b=2)),7)
        self.assertEqual(m.guitar(dict(p=0,a=0,k=0)),((1,8),(2,3)))
    def test_collision_example(self):
        t=self.tasks['same_frame_voice_delta']
        p=next(x for x in t['profiles'] if x['fields']==('p','q'))
        self.assertFalse(p['sufficient'])
        self.assertGreater(p['worst_case_additional_bits'],0)
    def test_saved_results(self):
        saved=Path(__file__).resolve().parents[1]/'results'/'task_information_v0_79.json'
        self.assertEqual(json.loads(saved.read_text()),json.loads(json.dumps(self.result)))

if __name__=='__main__': unittest.main()
