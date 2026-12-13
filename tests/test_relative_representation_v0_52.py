import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import relative_representation_v0_52 as m

class RelativeAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows=list(m.rows()); cls.report=m.summarize(cls.rows)
    def test_registered_roundtrips(self):
        for kind,profiles in m.PROFILES.items():
            for p in range(-14,15):
                for h in range(7):
                    for profile in profiles:
                        e=m.encode(profile,kind,p,11,h)
                        self.assertEqual(m.decode(profile,kind,e,11,h),p)
    def test_record_count(self): self.assertEqual(len(self.rows),18144)
    def test_transposition(self):
        for r in self.rows:
            self.assertEqual(r['transpose_writes'],r['events'] if r['profile']=='absolute' else 0)
    def test_rehome(self):
        for r in self.rows:
            self.assertEqual(r['rehome_writes'],r['events'] if r['profile'] in ('roman_tonic','nashville_tonic_control','solfege_do') else 0)
    def test_minor_nashville(self):
        self.assertEqual(m.encode('nashville_collection','chord',5,0,5)[0],'6-')
        self.assertEqual(m.encode('roman_tonic','chord',5,0,5)[0],'i')
    def test_solfeges(self):
        self.assertEqual(tuple(m.encode('solfege_do','melody',p,0,5)[0] for p in range(5,12)),('Do','Re','Me','Fa','Sol','Le','Te'))
        self.assertEqual(tuple(m.encode('solfege_la_collection','melody',p,0,5)[0] for p in range(5,12)),('La','Ti','Do','Re','Mi','Fa','Sol'))
    def test_modes(self):
        for h in range(7):
            labels=[m.encode('solfege_do','melody',p,0,h)[0] for p in range(h,h+7)]
            self.assertEqual(labels[0],'Do'); self.assertEqual(len(set(labels)),7)
    def test_sounding_triads(self):
        self.assertEqual(m.observation('chord',5,0,0)[-1],(9,12,16))
        self.assertEqual(m.observation('chord',6,0,0)[-1],(11,14,17))
    def test_required_rendering(self):
        # Even with permanent internal addresses a demanded Roman view changes.
        for p in range(-7,14):
            for old in range(7):
                e=m.encode('coordinate','chord',p,0,old)
                for new in range(7):
                    q=m.decode('coordinate','chord',e,0,new)
                    self.assertEqual(q,p)
                    self.assertEqual(m.encode('roman_tonic','chord',q,0,new),m.encode('roman_tonic','chord',p,0,new))
    def test_header_necessary(self):
        e=m.encode('coordinate','melody',0,0,0)
        self.assertEqual(e,m.encode('coordinate','melody',0,1,5))
        self.assertNotEqual(m.observed('coordinate','melody',(e,),0,0),m.observed('coordinate','melody',(e,),1,5))
    def test_storage(self):
        self.assertEqual((self.report['absolute_slots'],self.report['shared_slots']),(828,245))
    def test_shared_root_projection(self):
        for p in range(-14,15):
            for h in range(7):
                self.assertEqual(m.degree(p,m.basis('roman_tonic',h)),m.degree(p,m.basis('solfege_do',h)))
                self.assertEqual(m.degree(p,m.basis('nashville_collection',h)),m.degree(p,m.basis('coordinate',h)))
    def test_minor_subset(self):
        for kind,p,n in [('chord','roman_tonic',552),('melody','solfege_do',720),('chord','nashville_collection',0),('melody','solfege_la_collection',0)]:
            self.assertEqual(self.report['profiles'][kind+'/'+p]['major_minor_writes'],n)
if __name__=='__main__': unittest.main()
