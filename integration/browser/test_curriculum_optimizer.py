"""Hosted or embedded browser exercise of the actual v1.02 assets."""
import os,re,unittest,json
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v102'
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
class CurriculumOptimizerBrowser(unittest.TestCase):
    def test_search_and_export(self):
        with sync_playwright() as pw:
            b=pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844},accept_downloads=True);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
            if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
                h=(ROOT/'index.html').read_text();scripts=[]
                h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(ROOT/m.group(1)).read_text()+'</style>',h)
                def script(m):scripts.append((ROOT/m.group(1)).read_text());return ''
                h=re.sub(r'<script defer src="([^"]+)"></script>',script,h);p.set_content(h.replace('</body>',''.join('<script>'+s+'</script>' for s in scripts)+'</body>'))
            else:p.goto(BASE+'/research/v102/')
            p.wait_for_selector('#sequence li');self.assertEqual(p.locator('#sequence li').count(),50);self.assertEqual(p.locator('#milestones tr').count(),12);self.assertIn('24.20',p.locator('#summary').inner_text())
            p.select_option('#samples','500');p.select_option('#profile','performance');p.check('#review');self.assertTrue(p.locator('#download').is_disabled());p.get_by_role('button',name='Search teaching orders').click();self.assertEqual(p.locator('#sequence .review-slot').count(),9);self.assertIn('59 units',p.locator('#summary').inner_text())
            with p.expect_download() as info:p.click('#download')
            r=json.loads(Path(info.value.path()).read_text());self.assertEqual(r['settings']['review'],5);self.assertEqual(len(r['best']['order']),50);self.assertTrue(r['best']['eligible'])
            p.select_option('#track','harmony');self.assertEqual(p.locator('#sequence li').count(),7)
            for w in (390,1280):p.set_viewport_size({'width':w,'height':900});self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w)
            self.assertEqual(errors,[]);b.close()
