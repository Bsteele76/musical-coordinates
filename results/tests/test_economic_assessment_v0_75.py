import unittest
from fractions import Fraction as F
from benchmark.economic_assessment_v0_75 import annuity, ledger, integrated, census, outcome

class EconomicAssessmentTests(unittest.TestCase):
    def test_annuity_no_discount(self): self.assertEqual(annuity(12,F(0)),12)
    def test_annuity_discount(self): self.assertEqual(annuity(2,F(1,10)),F(210,121))
    def test_transfer_cancels(self):
        p,total=ledger([('work','developer',10)],[('fee','musician','developer',3)])
        self.assertEqual((p['musician'],p['developer'],total),(3,7,10))
    def test_duplicate_cost_rejected(self):
        with self.assertRaisesRegex(ValueError,'duplicate'): ledger([('work','developer',10),('work','musician',2)],[])
    def test_duplicate_transfer_rejected(self):
        with self.assertRaisesRegex(ValueError,'duplicate'): ledger([('fee','developer',10)],[('fee','musician','developer',2)])
    def test_negative_cost_rejected(self):
        with self.assertRaises(ValueError): ledger([('work','developer',-1)],[])
    def test_fee_invariance(self):
        a,b=[integrated('beginner','cheap',F(1,2),F(i),12,F(0)) for i in (0,3)]
        self.assertEqual((a['group'],b['group']), (122,122));self.assertEqual(a['musician']-b['musician'],36);self.assertEqual(b['developer']-a['developer'],36)
    def test_prior_knowledge_effect(self):
        a,b,c=[integrated(k,'cheap',F(1,2),F(0),12,F(0)) for k in ('beginner','experienced_semantic','experienced_domain')]
        self.assertEqual(a['musician']-b['musician'],3);self.assertEqual(b['musician']-c['musician'],13)
    def test_group_private_diverge(self):
        r=integrated('experienced_domain','cheap',F(1,2),F(3),12,F(0))
        self.assertEqual((r['musician'],r['group']),(-14,106));self.assertEqual((r['private_outcome'],r['group_outcome']),('stay','adopt'))
    def test_reverse_divergence_possible(self):
        s,st=ledger([('old','musician',10)],[]);a,at=ledger([('new','musician',5),('setup','developer',10)],[])
        self.assertEqual((s['musician']-a['musician'],st-at),(5,-5))
    def test_full_reuse(self):
        r=integrated('beginner','free',F(1),F(0),12,F(0));self.assertEqual(r['developer'],-2)
    def test_grid_reconciles(self):
        data=census();self.assertEqual(len(data),216)
        for x in data:self.assertEqual(x['musician']+x['educator']+x['developer'],x['group'])
        self.assertEqual(sum(x['private_outcome']=='stay' and x['group_outcome']=='adopt' for x in data),44)
    def test_sign(self): self.assertEqual([outcome(i) for i in (-1,0,1)],['stay','tie','adopt'])
