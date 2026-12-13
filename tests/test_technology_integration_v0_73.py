import sys, unittest
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import technology_integration_v0_73 as v

class TechnologyIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.f=v.FEATURES[0];self.ctx=v.Context(12,v.DIATONIC,v.STANDARD,60,5,4)
    def test_registered_negative_and_positive(self):
        for f in v.FEATURES:
            c=v.Context(f.period,f.land,f.tuning,60,0,0)
            for k in range(-50,51):self.assertEqual(v.registered(c,k),v.walk_pitch(c,k))
    def test_octave_and_transposition(self):
        for f in v.FEATURES:
            c=v.Context(f.period,f.land,f.tuning,60,0,0)
            for k in range(-15,16):
                self.assertEqual(v.registered(c,k+len(f.land)),v.registered(c,k)+f.period)
                self.assertEqual(v.registered(v.replace(c,anchor=63),k),v.registered(c,k)+3)
    def test_signed_inclusive_roundtrip(self):
        for d in range(-100,101):self.assertEqual(v.from_ordinal(v.to_ordinal(d,Counter()),Counter()),d)
    def test_reject_invalid_ordinal(self):
        for d in (0,-1):
            with self.assertRaises(ValueError):v.from_ordinal(d,Counter())
    def test_regular_stack(self):self.assertEqual(v.make_stack(self.ctx,4,(0,2,4),(0,0,0)),(67,71,74))
    def test_reverse_altered_stack(self):self.assertEqual(v.make_stack(self.ctx,4,(0,-2,-4,-6),(0,1,0,-1)),(67,65,60,56))
    def test_bad_stack(self):
        with self.assertRaises(ValueError):v.make_stack(self.ctx,4,(0,2),(0,))
    def test_rehome_preserves_registered_root(self):
        new,pitch=v.core(self.ctx,v.Command('rehome',(0,)));self.assertEqual(new.root,self.ctx.root);self.assertEqual(pitch,67)
    def test_register(self):
        new,pitch=v.core(self.ctx,v.Command('register',(-1,)));self.assertEqual(new.root,-3);self.assertEqual(pitch,55)
    def test_fret_and_tuning(self):
        self.assertIn((0,2),v.fret_positions(self.ctx,42));self.assertIn((0,4),v.fret_positions(v.replace(self.ctx,tuning=(38,45,50,55,59,64)),42))
    def test_chromatic_membership(self):
        self.assertIsNone(v.core(self.ctx,v.Command('membership',(61,)))[1]);self.assertEqual(v.core(v.replace(self.ctx,land=tuple(range(12))),v.Command('membership',(61,)))[1],1)
    def test_command_roundtrip(self):
        for f,c,s in v.cases():
            for cmd in v.commands(f,c,s):self.assertEqual(v.decode_request(c,v.encode_request(c,cmd),Counter()),cmd)
    def test_all_workflows(self):
        rows=list(v.workflow_rows());self.assertEqual(len(rows),29880);self.assertEqual(sum(r['stages'] for r in rows),209160);self.assertTrue(all(r['exact'] for r in rows))
    def test_input_and_external_costs(self):
        cmd=v.Command('melody',(4,1));a,b,c=Counter(),Counter(),Counter()
        self.assertEqual(v.native_external(self.ctx,cmd,a),v.ordinal_external(self.ctx,v.encode_request(self.ctx,cmd),b));self.assertEqual(v.native_external(self.ctx,cmd,c),v.conventional_external(self.ctx,cmd,Counter()));self.assertEqual(b-a,Counter(ordinal_arithmetic=2,sign_predicates=2,frame_arithmetic=2));self.assertEqual(a,c)
    def test_local_direct_zero_adapter(self):
        c=Counter();v.native_local(self.ctx,v.Command('construct',(4,(0,2,4),(0,0,0))),c);self.assertFalse(c)
    def test_extension_probe(self):
        rows=list(v.extension_rows());self.assertEqual(len(rows),4980);self.assertTrue(all(r['named_exact'] and r['typed_exact'] and not r['stale_matches'] for r in rows));self.assertEqual(sum(r['ordinal_arithmetic'] for r in rows),19920)
    def test_dependency_inventory(self):
        rows=list(v.dependency_rows());n=Counter((r['profile'],r['contract']) for r in rows);self.assertEqual(n['native','local'],5);self.assertEqual(n['ordinal_shared','local'],7);self.assertEqual(n['conventional_direct','external'],8);self.assertEqual(n['ordinal_shared','external'],10)
    def test_feature_contexts(self):
        self.assertEqual(len(list(v.cases())),4980)
        for f,c,s in v.cases():self.assertIn(v.commands(f,c,s)[3].args[0],f.homes)
    def test_economic_reconciliation(self):
        rows=list(v.innovation_rows());self.assertEqual(len(rows),324)
        for r in rows:
            factor=1+(r['apps']-1)*(1-F(r['reuse']));self.assertEqual(F(r['increment']),(r['old_units']-r['new_units'])*factor-r['extra_setup']);self.assertEqual(F(r['stay'])-F(r['adopt']),F(r['increment']))
    def test_full_reuse_equal_control(self):
        for r in v.innovation_rows():
            if r['reuse']=='1':self.assertEqual(F(r['increment']),r['old_units']-r['new_units']-r['extra_setup'])
            if r['old_units']==r['new_units']:self.assertLessEqual(F(r['increment']),0)

if __name__=='__main__':unittest.main()
