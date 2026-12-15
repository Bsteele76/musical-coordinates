import unittest
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1]; SITE=ROOT/'docs'; VOICE=SITE/'research/v105'
class VoiceGeography(unittest.TestCase):
 def test_navigation(self):
  self.assertIn('research/v105/',Page(SITE/'index.html').refs);self.assertIn('v105/',Page(SITE/'research/index.html').refs);self.assertIn('../v104/',Page(VOICE/'index.html').refs)
  for key in ('missing','bad_fragments','duplicate_ids'):self.assertEqual(audit()[key],[])
 def test_scope(self):
  guide=(VOICE/'guide.html').read_text();self.assertIn('Real voices have not been validated',guide);self.assertIn('not measured',guide.replace('do not establish measured','not measured'));self.assertIn('1,200 cents',guide);self.assertIn('not recorded or transmitted',guide)
 def test_local_only(self):
  s=(VOICE/'app.js').read_text();self.assertIn('getUserMedia',s);self.assertIn('getTracks()',s);self.assertIn('visibilitychange',s)
  for term in ('MediaRecorder','fetch(','XMLHttpRequest','WebSocket','localStorage'):self.assertNotIn(term,s)
