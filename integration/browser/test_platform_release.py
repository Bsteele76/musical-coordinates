"""Hosted release introduction; fixture mode exercises the exact local assets."""
import os,re,unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v100'
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
FIXTURE=os.environ.get('MC_SITE_FIXTURE_MODE')=='1'
class PlatformBrowser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start();cls.browser=cls.pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox'])
    @classmethod
    def tearDownClass(cls):cls.browser.close();cls.pw.stop()
    def setUp(self):
        self.ctx=self.browser.new_context(viewport={'width':390,'height':844});self.p=self.ctx.new_page();self.errors=[];self.p.on('pageerror',lambda e:self.errors.append(str(e)))
        if FIXTURE:
            h=(ROOT/'index.html').read_text();scripts=[]
            h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(ROOT/m.group(1)).read_text()+'</style>',h)
            def script(m):scripts.append((ROOT/m.group(1)).read_text());return ''
            h=re.sub(r'<script defer src="([^"]+)"></script>',script,h)
            self.p.set_content(h.replace('</body>',''.join('<script>'+s+'</script>' for s in scripts)+'</body>'),wait_until='domcontentloaded')
        else:self.p.goto(BASE+'/research/v100/',wait_until='domcontentloaded')
        self.p.wait_for_selector('#planet g[data-class]')
    def tearDown(self):self.ctx.close()
    def test_foreground_alignment_home_and_register(self):
        p=self.p;self.assertEqual(p.locator('#planet g[data-active="true"]').count(),7);self.assertEqual(p.locator('#grid g[data-active="true"]').count(),84);self.assertIn('MIDI 64',p.locator('#readout').inner_text());self.assertIn('signed displacement -5',p.locator('#readout').inner_text());self.assertEqual(p.locator('#planet g[data-class="0"]').get_attribute('data-slot'),'4')
        p.select_option('#alignment','2');self.assertEqual(p.locator('#planet g[data-class="0"]').get_attribute('data-slot'),'6');self.assertIn('MIDI 66',p.locator('#readout').inner_text())
        p.select_option('#band','1');self.assertIn('MIDI 78',p.locator('#readout').inner_text())
        p.select_option('#foreground','five');self.assertEqual(p.locator('#planet g[data-active="true"]').count(),5);self.assertEqual(p.locator('#grid g[data-active="true"]').count(),60);p.select_option('#home5','2');self.assertIn('home Li',p.locator('#readout').inner_text());self.assertEqual(p.locator('#home7').input_value(),'5')
        p.select_option('#foreground','neutral');self.assertEqual(p.locator('#grid g[data-active="true"]').count(),0);self.assertIn('home La',p.locator('#readout').inner_text())
        p.select_option('#foreground','five');self.assertEqual(p.locator('#home5').input_value(),'2');p.uncheck('#stars');self.assertNotIn('MIDI',p.locator('#readout').inner_text());self.assertEqual(p.locator('#planet g[data-class]').count(),12);self.assertEqual(self.errors,[])
    def test_layout_and_keyboard(self):
        p=self.p;p.keyboard.press('Tab');self.assertEqual(p.evaluate('document.activeElement.className'),'skip');p.keyboard.press('Enter');self.assertEqual(p.evaluate('document.activeElement.id'),'main')
        for width in [390,1280]:
            p.set_viewport_size({'width':width,'height':900});self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),width);self.assertEqual(p.locator('#identity-table tr').count(),12);self.assertEqual(p.locator('#grid g[data-class]').count(),144)
        self.assertEqual(self.errors,[])
