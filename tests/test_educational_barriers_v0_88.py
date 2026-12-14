import json
import unittest
from pathlib import Path
from benchmark.educational_barriers_v0_88 import audit,registered,decode_year,historical_label

class EducationalBarriers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result=audit()
        cls.cases={c['name']:c for c in cls.result['cases']}
    def test_natural_gaps(self):
        self.assertEqual(self.result['natural_note_gaps'],[2,2,1,2,2,2,1])
        self.assertEqual(registered(-1),-1)
    def test_collisions(self):
        for name,maximum in [('signed_chromatic_displacement',2),('permanent_relative_identity_from_degree',7),('permanent_relative_identity_from_absolute',12),('registered_displacement',5),('lattice_location',12)]:
            c=self.cases[name]
            self.assertFalse(c['raw']['decodable'],name)
            self.assertEqual(c['raw']['max_answers'],maximum,name)
            self.assertTrue(c['enriched']['decodable'],name)
            self.assertTrue(c['coordinate']['decodable'],name)
    def test_cyclic_absolute_control(self):
        c=self.cases['directed_cyclic_distance']
        self.assertTrue(c['raw']['decodable'])
        self.assertEqual(c['raw']['keys'],144)
    def test_calendar(self):
        self.assertEqual(decode_year(('BC',1)),0)
        self.assertEqual(decode_year(('BC',2)),-1)
        self.assertEqual(historical_label(1),('AD',1))
        self.assertEqual(self.result['year_arithmetic'],dict(ordered_pairs=441,naive_signed_label_failures=220,normalized_failures=0))
        self.assertTrue(self.cases['historical_year_displacement']['raw']['decodable'])
    def test_spelling_control(self):
        c=self.cases['spelling_recovery_control']
        self.assertTrue(c['raw']['decodable'])
        self.assertFalse(c['coordinate']['decodable'])
        self.assertTrue(c['enriched']['decodable'])
    def test_exact_json(self):
        p=Path(__file__).resolve().parents[1]/'results'/'educational_barriers_v0_88.json'
        self.assertEqual(json.loads(json.dumps(self.result)),json.loads(p.read_text()))
