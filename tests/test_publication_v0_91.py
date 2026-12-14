"""Publication integrity, not new mathematical or educational proof."""
import hashlib
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'docs'
PUB = SITE / 'research/v091'

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(); self.ids=[]; self.links=[]
        self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if tag in ('a','link') and 'href' in a: self.links.append(a['href'])

class Publication(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((PUB/'evidence.json').read_text(encoding='utf-8'))
    def test_claim_ids_and_categories(self):
        rows=self.data['claims']; self.assertEqual(len(rows),25)
        self.assertEqual(len({r['id'] for r in rows}),25)
        self.assertEqual(sum(r['kind']=='Formal' for r in rows),12)
        self.assertEqual(sum(r['kind']=='Finite model' for r in rows),9)
        self.assertTrue(all(r['scope'] and r['sources'] for r in rows))
    def test_source_fingerprints_and_declarations(self):
        count=0
        for r in self.data['claims']:
            for s in r['sources']:
                p=ROOT/s['path']; self.assertTrue(p.is_file(),p)
                self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),s['sha256'],str(p))
                if 'line' in s:
                    self.assertRegex(p.read_text(encoding='utf-8').splitlines()[s['line']-1],r'^theorem '+re.escape(s['declaration'].split('.')[-1])+r'\b'); count+=1
        self.assertEqual(count,33)
    def test_publication_links_and_anchors(self):
        for p in PUB.glob('*.html'):
            page=Page(p); self.assertEqual(len(page.ids),len(set(page.ids)),p)
            for href in page.links:
                u=urlsplit(href)
                if u.scheme or u.netloc: continue
                target=(p.parent/unquote(u.path)).resolve() if u.path else p
                if target.is_dir():target=target/'index.html'
                self.assertTrue(target.is_file(),(p,href))
                if u.fragment: self.assertIn(u.fragment,Page(target).ids,(p,href))
    def test_navigation_and_archived_tools(self):
        for p,href in [(SITE/'index.html','research/v091/'),(SITE/'research/index.html','v091/')]:
            self.assertIn(href,Page(p).links)
        for v in ('v089','v090'):
            self.assertTrue((SITE/'research'/v/'index.html').is_file())
    def test_selected_published_numbers(self):
        def data(stem):return json.loads((ROOT/'results'/f'{stem}.json').read_text())
        w=data('representational_invariance_v0_85')['workflows']['static']
        self.assertEqual((w['patchwork']['direct_points'],w['patchwork']['shared_points'],w['coordinates']['direct_points']),(19152,107604,107604))
        d=data('knowledge_acquisition_v0_86')
        self.assertEqual(d['full_materialized_records'],dict(task_private=4312,native_pooled=1953,canonical_pooled=325))
        self.assertEqual(d['rule_backend']['precomputed_answer_records'],0)
        d=data('interdisciplinary_overlap_v0_88');self.assertEqual((d['totals']['private'],d['totals']['shared']),(52,26))
        self.assertEqual(data('educational_barriers_v0_88')['total_states'],3257)
    def test_status_separation(self):
        p=(SITE/'CONSOLIDATED_THESIS_v0_91.md').read_text()
        self.assertIn('No participants have been tested',p)
        self.assertIn('not peer reviewed',p)
        self.assertIn('introduces no new Lean theorems',p)
        self.assertEqual(len(re.findall(r'^## \d+\.',p,re.M)),12)

if __name__=='__main__':unittest.main()
