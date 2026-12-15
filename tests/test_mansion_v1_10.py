"""Static integration and documented workload checks."""
import unittest,re
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1];SITE=ROOT/'docs';STUDIO=SITE/'research/v110'
class Mansion(unittest.TestCase):
 def test_links(self):
  r=audit();self.assertEqual(r['missing'],[]);self.assertEqual(r['bad_fragments'],[]);self.assertEqual(r['duplicate_ids'],[]);self.assertIn('research/v110/',Page(SITE/'index.html').refs);self.assertIn('v110/',Page(SITE/'research/index.html').refs)
 def test_opt_in_adapters_and_privacy(self):
  for n,room in [(104,'listening'),(105,'voice'),(106,'midi'),(107,'melody'),(108,'harmony')]:
   s=(SITE/f'research/v{n}/app.js').read_text();self.assertIn('window.parent!==window&&window.parent.MCMansion',s);self.assertIn(f"bridge.claim('{room}',window)",s);self.assertIn(f"bridge.register('{room}',window,snapshot,dispose)",s);self.assertNotIn('localStorage',s)
  p=(STUDIO/'app.js').read_text();self.assertIn('localStorage.setItem',p);self.assertIn('S.parse',p);self.assertIn('adapter.dispose()',p);self.assertIn('frame.contentWindow===w',p)
  for bad in ['fetch(','XMLHttpRequest','WebSocket','MediaRecorder','getUserMedia']:self.assertNotIn(bad,p)
 def test_documented_scope(self):
  g=(STUDIO/'guide.html').read_text();self.assertIn('49 logical record occurrences',g);self.assertIn('36 repeated acquisitions',g);self.assertIn('Any architecture with equivalent shared state can tie',g);self.assertIn('not observed clicks',g);self.assertIn('No new Lean theorem',g)
