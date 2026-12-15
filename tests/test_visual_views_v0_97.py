"""Navigation and asset integrity; no educational efficacy claim."""
import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]/'docs'
class Page(HTMLParser):
    def __init__(self,p):
        super().__init__();self.ids=[];self.links=[];self.feed(p.read_text(encoding='utf-8'))
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag in ('a','link','script'):
            link=a.get('href',a.get('src'))
            if link:self.links.append(link)
class VisualViews(unittest.TestCase):
    def test_local_links(self):
        for p in [ROOT/'research/v095/index.html',ROOT/'research/v097/index.html']:
            pg=Page(p);self.assertEqual(len(pg.ids),len(set(pg.ids)))
            for link in pg.links:
                u=urlsplit(link)
                if u.scheme or u.netloc:continue
                t=(p.parent/u.path).resolve() if u.path else p
                if t.is_dir():t=t/'index.html'
                self.assertTrue(t.is_file(),(p,link))
                if u.fragment:self.assertIn(u.fragment,Page(t).ids)
        self.assertIn('research/v097/',Page(ROOT/'index.html').links)
        self.assertIn('v097/',Page(ROOT/'research/index.html').links)
    def test_workspace_reuses_existing_models(self):
        p=ROOT/'research/v095/index.html';links=Page(p).links
        for l in ['workspace-core.js','../v096/journey-core.js','../v097/views-core.js','../v097/views-ui.js']:self.assertIn(l,links)
        self.assertLess(links.index('workspace-core.js'),links.index('../v097/views-core.js'))
        self.assertLess(links.index('../v096/journey-core.js'),links.index('../v097/views-core.js'))
