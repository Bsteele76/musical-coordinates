"""Static integration and independent pattern checks for v1.04."""
import unittest,re
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1];SITE=ROOT/'docs';EAR=SITE/'research/v104'
class EarTraining(unittest.TestCase):
 def test_navigation_and_static_integrity(self):
  self.assertIn('research/v104/',Page(SITE/'index.html').refs);self.assertIn('v104/',Page(SITE/'research/index.html').refs);self.assertIn('../v103/',Page(EAR/'index.html').refs)
  for key in ['missing','bad_fragments','duplicate_ids']:self.assertEqual(audit()[key],[])
 def test_guide_patterns_independent(self):
  guide=(EAR/'guide.html').read_text();patterns=[]
  for order in ([0,2,4,5,7,9,11],[6,8,10,1,3]):
   for h in order:
    p=' '.join(map(str,sorted((n-h)%12 for n in order)));self.assertIn('<td>'+p+'</td>',guide);patterns.append(p)
  self.assertEqual(len(set(patterns)),12)
 def test_preserve_scope(self):
  s=(ROOT/'PLATFORM_SUPPLEMENT_v1.04.md').read_text();self.assertIn('no account, microphone or network audio',s);self.assertIn('not a controlled recall test',s);self.assertIn('701fc3b',s)
