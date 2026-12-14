import json
import unittest
from collections import Counter
from itertools import product
from benchmark import cognitive_protocol_v0_83 as c

class CognitiveProtocol(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.bank=c.generate()
    def test_deterministic(self): self.assertEqual(self.bank,c.generate())
    def test_counts(self): self.assertEqual(c.audit(self.bank),dict(unique_prompts=184,practice=48,lead_in=8,scored=128,forms=2,blocks=8,participants=0))
    def test_saved(self):
        stored=json.loads((c.BASE/'results/cognitive_assessment_bank_v0_83.json').read_text())
        self.assertEqual(stored['audit'],c.audit(self.bank))
        self.assertEqual(stored['forms'],self.bank['forms'])
    def test_all_form_transitions(self):
        for blocks in self.bank['forms'].values():
            for b in blocks:
                scored=b['trials'][1:]
                self.assertEqual(Counter(r['transition'] for r in scored),{'repeat':4,'switch':12})
                self.assertEqual(Counter(r['task'] for r in scored),dict.fromkeys(c.TASKS,4))
    def test_novelty_disjoint(self):
        self.assertFalse(set(c.TRAIN_A)&set(c.HOLD_A)); self.assertFalse(set(c.TRAIN_H)&set(c.HOLD_H))
        self.assertEqual(set(c.TRAIN_A+c.HOLD_A),set(range(12)))
        self.assertEqual(set(c.TRAIN_H+c.HOLD_H),set(range(7)))
    def test_practice_all_familiar(self):
        for r in self.bank['training_examples']:
            self.assertIn(r['semantic_state'][0],c.TRAIN_A); self.assertIn(r['semantic_state'][1],c.TRAIN_H)
    def test_exhaustive_scores(self):
        for n,t in product(c.NOVELTY,c.TASKS):
            for s in c.pool(t,n): self.assertEqual(c.oracle(t,s),c.independent_score(t,c.stimulus(t,s)))
    def test_neutral_stimulus(self):
        for t in c.TASKS:
            s=(4,6,1,3,2); z=c.stimulus(t,s)
            self.assertFalse({'a','h','p','q','t','answer','semantic_state'}&set(z))
            self.assertEqual(len(z['collection']),7)
    def test_seed_variation(self):
        for seed in (1,2,999): self.assertEqual(c.audit(c.generate(seed))['scored'],128)
    def test_bad_answer_detected(self):
        bank=c.generate(); bank['training_examples'][0]['answer']=-99
        with self.assertRaises(AssertionError): c.audit(bank)

if __name__=='__main__': unittest.main()
