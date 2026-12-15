"""Static classroom integrity and independently specified worksheet checks."""
import json,re,unittest
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1];SITE=ROOT/'docs';STUDIO=SITE/'research/v109'
class Interdisciplinary(unittest.TestCase):
 def test_lesson_source(self):
  s=(STUDIO/'lessons.js').read_text();l=json.loads(s.split('const lessons=',1)[1].split(';if(typeof module=',1)[0]);self.assertEqual([d['id'] for d in l],list(range(1,13)));self.assertEqual(sum(d['minutes'] for d in l),305);self.assertTrue(all(len(d['exercises'])==2 and d['barrier'] and d['transfer'] for d in l));self.assertEqual(len(set(d['title'] for d in l)),12)
 def test_navigation_and_printables(self):
  for k in ('missing','bad_fragments','duplicate_ids'):self.assertEqual(audit()[k],[])
  self.assertIn('research/v109/',Page(SITE/'index.html').refs);self.assertIn('v109/',Page(SITE/'research/index.html').refs);g=(STUDIO/'guide.html').read_text();w=(STUDIO/'worksheet.html').read_text();self.assertEqual(g.count('class="guide-lesson"'),12);self.assertEqual(w.count('<div class="space">'),36);self.assertNotIn('<strong>Answer:</strong>',w);self.assertIn('Answer key: independent worksheet transfer tasks',g);self.assertIn('No human learning-transfer evidence is established',g)
 def test_no_external_audio_or_data(self):
  s=(STUDIO/'app.js').read_text();self.assertIn('AudioContext',s);self.assertIn('visibilitychange',s)
  for t in ('fetch(','XMLHttpRequest','WebSocket','localStorage','getUserMedia','MediaRecorder'):self.assertNotIn(t,s)
