"""Release integrity, not new proofs or validation of human learning."""
import hashlib,json,unittest
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1]; SITE=ROOT/'docs'; PUB=SITE/'research/v100'
class PlatformRelease(unittest.TestCase):
    def test_versions_and_claim_boundaries(self):
        m=json.loads((PUB/'manifest.json').read_text());self.assertEqual(m['baseline_commit'],'6f0bcf6');self.assertEqual((ROOT/'PLATFORM_VERSION').read_text().strip(),m['platform_version']);self.assertEqual(m['new_lean_declarations'],0)
        for k in ['independent_review_completed','human_outcomes_established','release_ci_verified']:self.assertFalse(m[k])
        self.assertIn('separate release series',(PUB/'index.html').read_text());self.assertIn('not a fresh census',(PUB/'index.html').read_text())
    def test_preserved_source_manifest(self):
        m=json.loads((PUB/'manifest.json').read_text());self.assertGreaterEqual(len(m['source_sha256']),90)
        for p,h in m['source_sha256'].items():self.assertEqual(hashlib.sha256((ROOT/p).read_bytes()).hexdigest(),h,p)
    def test_site_routes(self):
        for p,ref in [(SITE/'index.html','research/v100/'),(SITE/'research/index.html','v100/')]:self.assertIn(ref,Page(p).refs)
        page=Page(PUB/'index.html')
        for ref in ['../v095/#journey','../v095/','../v091/','../v091/evidence.html','../v091/review.html','../v096/review.html','../v089/','../v090/','../v098/','manifest.json']:self.assertIn(ref,page.refs)
        r=audit();self.assertGreaterEqual(r['html_pages'],58)
        for k in ['missing','bad_fragments','duplicate_ids']:self.assertEqual(r[k],[])
    def test_static_identity_reference(self):
        p=(PUB/'index.html').read_text();self.assertEqual(p.count('class="identity-swatch"'),12)
        for color in ['80FF00','00FF00','00FF80','00FFFF','0080FF','0000FF','8000FF','FF00FF','FF0080','FF0000','FF8000','FFFF00']:self.assertIn('#'+color,p)
if __name__=='__main__':unittest.main()
