"""Independent Python grammar conformance fixture and static integration checks."""
import json,sys,unittest
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1]; SITE=ROOT/'docs'; STUDIO=SITE/'research/v108'; FIX=ROOT/'integration/fixtures/harmony-v108.json'
sys.path.insert(0,str(ROOT/'benchmark'))
from canonical_chord_grammar_v0_34 import parse,realize,extended_semitones,LETTERS

def cases():
    tokens=set()
    for r in LETTERS:
        for sign in ('','-'):
            for j in range(7):
                b=f'{sign}{r}{j}';tokens.add(b)
                tokens.add(f'{sign}{r}>{LETTERS[(LETTERS.index(r)+(1 if not sign else -1)*2*j)%7]}')
                for d in range(7):
                    for suffix in (str(d),f'-{d}',f'+{d}',f'{d}^1',f'+{d}^-1'):
                        tokens.add(b+suffix)
            tokens.add(sign+r)
    tokens.update(['x3+2-2','x3+22^1','x32^12','x3+2^1','-x3-4','x32^1','x32^12','x7','v034','x0-0','x3+2+2','x32^1+2^-1'])
    out=[]
    for t in sorted(tokens):
        try:
            p=parse(t); result=[extended_semitones(p.root+p.direction*v.distance)+12*v.octave_adjustment for v in realize(p)]
        except ValueError:result=None
        out.append([t,result])
    return out

class HarmonyGeography(unittest.TestCase):
    def test_python_reference_fixture(self):
        data=json.loads(FIX.read_text());self.assertEqual(data,cases());self.assertGreater(len(data),3500)
    def test_navigation(self):
        self.assertIn('research/v108/',Page(SITE/'index.html').refs);self.assertIn('v108/',Page(SITE/'research/index.html').refs);self.assertIn('../v107/',Page(STUDIO/'index.html').refs)
        for k in ('missing','bad_fragments','duplicate_ids'):self.assertEqual(audit()[k],[])
    def test_local_only_and_scope(self):
        s=(STUDIO/'app.js').read_text();self.assertIn('requestMIDIAccess({sysex:false})',s);self.assertIn('visibilitychange',s);self.assertIn('onmidimessage=null',s)
        for t in ('fetch(','XMLHttpRequest','WebSocket','localStorage','getUserMedia','MediaRecorder'):self.assertNotIn(t,s)
        g=(STUDIO/'guide.html').read_text();self.assertIn('not the unresolved historical Excel codes',g);self.assertIn('not a global musical optimum',g);self.assertIn('Physical MIDI hardware and real audibility remain untested',g)
