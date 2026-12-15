import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]/'docs'
class Page(HTMLParser):
    def __init__(self,p):
        super().__init__();self.ids=[];self.links=[];self.feed(p.read_text(encoding='utf-8'))
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if t in ('a','link','script'):
            v=a.get('href',a.get('src'))
            if v:self.links.append(v)
class Foreground(unittest.TestCase):
    def test_navigation_and_assets(self):
        for p in [ROOT/'research/v098/index.html',ROOT/'research/v095/index.html']:
            pg=Page(p);self.assertEqual(len(pg.ids),len(set(pg.ids)))
            for link in pg.links:
                u=urlsplit(link)
                if u.scheme or u.netloc:continue
                t=(p.parent/u.path).resolve() if u.path else p
                if t.is_dir():t=t/'index.html'
                self.assertTrue(t.is_file(),(p,link))
                if u.fragment:self.assertIn(u.fragment,Page(t).ids)
        self.assertIn('research/v098/',Page(ROOT/'index.html').links)
        self.assertIn('v098/',Page(ROOT/'research/index.html').links)
    def test_registry_loaded_before_workspace(self):
        p=Page(ROOT/'research/v095/index.html');self.assertLess(p.links.index('../v098/identity-core.js'),p.links.index('workspace.js'));self.assertIn('foreground',p.ids);self.assertIn('pent-home',p.ids)
