import unittest
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1]/'docs'; F=ROOT/'research/v111'
class Fluency(unittest.TestCase):
 def test_links(self):
  r=audit();self.assertEqual(r['missing'],[]);self.assertEqual(r['bad_fragments'],[]);self.assertEqual(r['duplicate_ids'],[]);self.assertIn('research/v111/',Page(ROOT/'index.html').refs);self.assertIn('v111/',Page(ROOT/'research/index.html').refs)
 def test_scope(self):
  s=(F/'guide.html').read_text();self.assertIn('not an independent transfer test',s);self.assertIn('not pure retrieval latency',(F/'index.html').read_text());self.assertIn('not a measure of cognitive retrieval latency',s);self.assertIn('not an estimated forgetting curve',s);self.assertIn('No new Lean theorem',s)
 def test_privacy_and_bridge(self):
  s=(F/'app.js').read_text();self.assertIn("bridge.claim('fluency',window)",s);self.assertIn("bridge.register('fluency',window",s);self.assertIn('bridge.setFluency(window,state)',s);self.assertIn('localStorage.setItem',s)
  for bad in ['fetch(','XMLHttpRequest','WebSocket','MediaRecorder','getUserMedia','requestMIDIAccess']:self.assertNotIn(bad,s)
