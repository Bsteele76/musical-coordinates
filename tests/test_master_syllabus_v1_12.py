"""Curriculum integrity and navigation, not a validation of human learning."""
import json,unittest
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1]/'docs'; F=ROOT/'research/v112'
class MasterSyllabus(unittest.TestCase):
 def test_coverage_and_order(self):
  data=json.loads((F/'syllabus.json').read_text()); lessons=data['lessons']; nodes={x['id']:x for x in json.loads((ROOT/'research/v101/curriculum.json').read_text())['nodes']}; seen=set()
  self.assertEqual([x['id'] for x in lessons],[f'L{i:02}' for i in range(1,40)]);self.assertEqual(len(data['levels']),9);self.assertEqual(sum(x['minutes'] for x in lessons),1098)
  for x in lessons:
   self.assertLessEqual(set(x['review']),seen)
   for k in x['new']:
    self.assertNotIn(k,seen);self.assertLessEqual(set(nodes[k]['requires']),seen);seen.add(k)
   for k in ['script','demo','practice','check','answer']:self.assertTrue(x[k])
  self.assertEqual(seen,set(nodes));self.assertEqual(sum(len(x['new']) for x in lessons[15:]),7)
 def test_original_beginner_content_preserved(self):
  lessons=json.loads((F/'syllabus.json').read_text())['lessons']; source=json.loads((ROOT/'research/v103/course.json').read_text())['modules']
  for a,b in zip(lessons[:15],source):
   self.assertEqual(a['source'],b['id']);self.assertEqual(a['new'],b['concepts']);self.assertEqual(a['script'],'\n\n'.join(b['script']));self.assertEqual(a['questions'],b['questions']);self.assertEqual(a['demo'],b['worked'])
 def test_routes_and_guide(self):
  for path,prefix in [(ROOT/'index.html','research/'),(ROOT/'research/index.html','')]:
   refs=Page(path).refs
   for v in ['v103/','v110/','v112/','v112/guide.html','v109/','v091/']:self.assertIn(prefix+v,refs)
  for v in range(103,112):
   for name in ('index.html','guide.html'):self.assertIn('../v112/',Page(ROOT/f'research/v{v}/{name}').refs)
  guide=Page(F/'guide.html'); index=Page(F/'index.html')
  for i in range(1,40):self.assertIn(f'L{i:02}',guide.ids);self.assertIn(f'guide.html#L{i:02}',index.refs)
  for k in ['missing','bad_fragments','duplicate_ids']:self.assertEqual(audit()[k],[])
if __name__=='__main__':unittest.main()
