"""Publication integrity checks, not evidence of independent usability or learning outcomes."""
import re,unittest,json
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1]/'docs'; CUR=ROOT/'research/v112'
class PublicRefinement(unittest.TestCase):
 def test_site_integrity(self):
  r=audit()
  for k in ['missing','bad_fragments','duplicate_ids']: self.assertEqual(r[k],[])
  self.assertNotIn('<iframe', (ROOT/'index.html').read_text())
  self.assertIn('<iframe', (ROOT/'labs.html').read_text())
 def test_current_and_legacy_routes(self):
  home=Page(ROOT/'index.html');lab=Page(ROOT/'labs.html')
  for route in ['why.html','teaching.html','reference.html','research/current.html','research/v112/','research/v110/','research/v103/','labs.html']:self.assertIn(route,home.refs)
  for target in ['notation-editor-inline','translator-inline','planet-preview','guided-demo','labs']:
   self.assertIn(target,lab.ids);self.assertIn(target,home.ids);self.assertIn('labs.html#'+target,home.refs)
  for target in ['../v103/','../v112/','../v110/','../current.html']:self.assertIn(target,Page(ROOT/'research/v100/index.html').refs)
 def test_lesson_downloads_exact(self):
  text=(CUR/'recording-syllabus.md').read_text();parts=list(re.finditer(r'^### (L\d{2}) — (.+)$',text,re.M));self.assertEqual(len(parts),39)
  guide=Page(CUR/'guide.html');course=Page(CUR/'index.html')
  for i,m in enumerate(parts):
   lid=m.group(1);end=parts[i+1].start() if i+1<len(parts) else len(text);original=re.split(r'\n## Level \d',text[m.start():end].strip(),maxsplit=1)[0].strip()
   self.assertTrue((CUR/f'lessons/{lid}.md').read_text().strip().endswith(original));self.assertIn(lid,course.ids);self.assertIn(lid,guide.ids);self.assertIn(f'lessons/{lid}.md',guide.refs)
 def test_current_evidence_scope(self):
  s=(ROOT/'research/current.html').read_text();self.assertIn('Awaiting empirical evaluation',s);self.assertIn('logical record-count model',s);self.assertIn('conventional shared-state architecture could tie',s)
  source=json.loads((ROOT/'research/v091/evidence.json').read_text())['claims'];from html import escape
  for c in source:
   if c['kind']=='Finite model':self.assertIn(escape(c['scope']),s)
  self.assertIn('Da is the current display alias of historical De',(ROOT/'reference.html').read_text())
if __name__=='__main__':unittest.main()
