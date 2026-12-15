"""Hosted or embedded fixture test of the same curriculum assets."""
import os,re,unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v101'
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
class MasterCurriculumBrowser(unittest.TestCase):
    def test_explore_and_compare(self):
        with sync_playwright() as pw:
            browser=pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox']);p=browser.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
            if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
                h=(ROOT/'index.html').read_text();scripts=[]
                h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(ROOT/m.group(1)).read_text()+'</style>',h)
                def script(m):scripts.append((ROOT/m.group(1)).read_text());return ''
                h=re.sub(r'<script defer src="([^"]+)"></script>',script,h);p.set_content(h.replace('</body>',''.join('<script>'+s+'</script>' for s in scripts)+'</body>'))
            else:p.goto(BASE+'/research/v101/')
            p.wait_for_selector('#sequence li');self.assertEqual(p.locator('#sequence li').count(),50);self.assertEqual(p.locator('#milestones tr').count(),12)
            p.select_option('#concept','triads');self.assertIn('Chord root versus modal home',p.locator('#concept-detail').inner_text())
            p.select_option('#policy','task');self.assertIn('Steady pulse',p.locator('#sequence li').first.inner_text());p.select_option('#scenario','ear');self.assertIn('72 units',p.locator('#comparison').inner_text())
            p.select_option('#track','harmony');self.assertEqual(p.locator('#sequence li').count(),7)
            for w in [390,1280]:p.set_viewport_size({'width':w,'height':900});self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w)
            self.assertEqual(errors,[]);browser.close()
