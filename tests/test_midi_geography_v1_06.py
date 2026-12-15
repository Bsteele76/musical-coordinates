import unittest
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1]; SITE=ROOT/'docs'; MIDI=SITE/'research/v106'
class MidiGeography(unittest.TestCase):
 def test_navigation(self):
  self.assertIn('research/v106/',Page(SITE/'index.html').refs);self.assertIn('v106/',Page(SITE/'research/index.html').refs);self.assertIn('../v105/',Page(MIDI/'index.html').refs)
  for k in ('missing','bad_fragments','duplicate_ids'):self.assertEqual(audit()[k],[])
 def test_local_only(self):
  s=(MIDI/'app.js').read_text();self.assertIn('requestMIDIAccess({sysex:false})',s);self.assertIn('visibilitychange',s);self.assertIn('onmidimessage=null',s)
  for t in ('fetch(','XMLHttpRequest','WebSocket','localStorage','getUserMedia','MediaRecorder'):self.assertNotIn(t,s)
 def test_scope(self):
  s=(MIDI/'guide.html').read_text();self.assertIn('not a proposed fingering',s);self.assertIn('do not establish physical device reliability',s);self.assertIn('Repeated note-ons',s);self.assertIn('No MIDI output or SysEx',s)
