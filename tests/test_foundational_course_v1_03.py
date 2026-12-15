"""Candidate course integrity and reproducible prerequisite audit, not human outcomes."""
import json,re,unittest
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1]; SITE=ROOT/'docs'; COURSE=SITE/'research/v103'
D=json.loads((COURSE/'course.json').read_text());M=D['modules'];MASTER=json.loads((SITE/'research/v101/curriculum.json').read_text());N={n['id']:n for n in MASTER['nodes']}
class FoundationalCourse(unittest.TestCase):
 def test_source_and_browser_data_match(self):
  data=(COURSE/'data.js').read_text(); payload=data.split(' = ',1)[1].split(';\nif(',1)[0];self.assertEqual(json.loads(payload),D)
  self.assertEqual(D['baseline_commit'],'06bbf12');self.assertEqual(len(M),15);self.assertEqual([m['id'] for m in M],[f'm{i:02}' for i in range(1,16)])
 def test_prerequisite_order_and_scope(self):
  seen=set()
  for m in M:
   for k in m['concepts']:
    self.assertIn(k,N);self.assertNotIn(k,seen);self.assertLessEqual(set(N[k]['requires']),seen);seen.add(k)
  self.assertEqual(len(seen),43);self.assertEqual(set(N)-seen,{'texture','voicelead','analysis','extensions','compose','voicing','modulate'});self.assertTrue({'echo','pulse'}<=set(M[0]['concepts']));self.assertIn('perform',M[1]['concepts'])
 def test_content_and_recording_material(self):
  guide=(COURSE/'guide.html').read_text();md=(COURSE/'recording-scripts.md').read_text();self.assertEqual(sum(m['minutes'] for m in M),333);self.assertEqual(sum(len(m['clips']) for m in M),52);self.assertEqual(sum(len(m['questions']) for m in M),45)
  for m in M:
   self.assertGreaterEqual(len(' '.join(m['script']).split()),140);self.assertIn(m['title'],guide);self.assertIn(m['title'],md)
   for k in ['worked','listen','physical','math','exit']:self.assertTrue(m[k])
   for q in m['questions']:
    self.assertEqual(len(set(q['choices'])),3);self.assertIn(q['answer'],range(3));self.assertTrue(q['why']);self.assertIn(q['choices'][q['answer']],md)
 def test_site_integrity(self):
  for p,ref in [(SITE/'index.html','research/v103/'),(SITE/'research/index.html','v103/')]:self.assertIn(ref,Page(p).refs)
  for key in ['missing','bad_fragments','duplicate_ids']:self.assertEqual(audit()[key],[])
  for ref in ['guide.html','recording-scripts.md','../v095/','../v102/']:self.assertIn(ref,Page(COURSE/'index.html').refs)
if __name__=='__main__':unittest.main()
