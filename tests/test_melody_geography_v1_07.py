import unittest
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1]; SITE=ROOT/'docs'; MELODY=SITE/'research/v107'
class MelodyGeography(unittest.TestCase):
 def test_navigation(self):
  self.assertIn('research/v107/',Page(SITE/'index.html').refs);self.assertIn('v107/',Page(SITE/'research/index.html').refs);self.assertIn('../v106/',Page(MELODY/'index.html').refs)
  for k in ('missing','bad_fragments','duplicate_ids'):self.assertEqual(audit()[k],[])
 def test_local_only(self):
  s=(MELODY/'app.js').read_text();self.assertIn('requestMIDIAccess({sysex:false})',s);self.assertIn('visibilitychange',s);self.assertIn('onmidimessage=null',s)
  for t in ('fetch(','XMLHttpRequest','WebSocket','localStorage','getUserMedia','MediaRecorder'):self.assertNotIn(t,s)
 def test_scope(self):
  s=(MELODY/'guide.html').read_text();self.assertIn('no automatic rhythm quantization',s);self.assertIn('do not establish physical hardware reliability',s);self.assertIn('preserving the old phrase',s)
