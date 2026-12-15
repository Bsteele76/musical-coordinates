"""Targeted release and keyboard journeys, not a full accessibility audit."""
import os, unittest, re
from pathlib import Path
from urllib.parse import urlsplit, unquote
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]/'docs'
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
FIXTURE=os.environ.get('MC_SITE_FIXTURE_MODE')=='1'
if FIXTURE:BASE='https://musical-fixture.invalid'
class ReleaseBrowser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start();cls.browser=cls.pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox'])
    @classmethod
    def tearDownClass(cls):cls.browser.close();cls.pw.stop()
    def setUp(self):
        self.ctx=self.browser.new_context(viewport={'width':390,'height':844},reduced_motion='reduce');self.p=self.ctx.new_page();self.errors=[];self.p.on('pageerror',lambda e:self.errors.append(str(e)))
    def tearDown(self):self.ctx.close()
    def open(self,path):
        if not FIXTURE:
            self.p.goto(BASE+path,wait_until='domcontentloaded');return
        u=urlsplit(path);target=ROOT/u.path.lstrip('/')
        if target.is_dir():target=target/'index.html'
        h=target.read_text(encoding='utf8')
        def css(m):
            f=target.parent/m.group(1)
            return '<style>'+f.read_text()+'</style>' if f.is_file() else ''
        h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',css,h)
        if 'v095' in path:
            scripts=[]
            def script(m):
                scripts.append((target.parent/m.group(1)).read_text());return ''
            h=re.sub(r'<script defer src="([^"]+)"></script>',script,h)
            h=h.replace('</body>',''.join('<script>'+s+'</script>' for s in scripts)+'</body>')
        else:
            # Static navigation/layout fixture only; original homepage labs are exercised by existing CI.
            h=re.sub(r'<script\b[^>]*>.*?</script>','',h,flags=re.S|re.I)
            h=re.sub(r'<iframe\b[^>]*>.*?</iframe>','',h,flags=re.S|re.I)
        self.p.set_content(h,wait_until='domcontentloaded')
        if u.fragment:
            self.p.evaluate('(h)=>location.hash=h',u.fragment)
            self.p.wait_for_function('(id)=>document.getElementById(id).querySelector("details").open',arg=u.fragment)
    def test_routes_mobile_and_desktop(self):
        p=self.p
        for width in (390,1280):
            p.set_viewport_size({'width':width,'height':900});self.open('/')
            self.assertEqual(p.locator('.platform-paths section').count(),4)
            self.assertEqual(p.locator('.platform-paths a[href="research/v095/#journey"]').count(),1)
            self.assertLessEqual(p.locator('.platform-entry').evaluate('e=>e.scrollWidth'),width)
            self.open('/research/');self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),width)
            self.assertGreater(p.locator('a[href="v099/"]').count(),0)
            if FIXTURE:self.open('/research/v099/')
            else:p.locator('a[href="v099/"]').first.click()
            self.assertIn('coherent educational platform',p.locator('h1').inner_text());self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),width)
    def test_keyboard_grid_and_section_jump(self):
        p=self.p;self.open('/research/v095/');before=p.evaluate('state');p.keyboard.press('Tab');self.assertEqual(p.evaluate('document.activeElement.className'),'workspace-skip');p.keyboard.press('Enter');self.assertEqual(p.evaluate('document.activeElement.id'),'workspace-main')
        p.locator('[data-cell="4,0"]').focus();p.keyboard.press('ArrowRight');self.assertEqual(p.evaluate('document.activeElement.dataset.cell'),'5,0');p.keyboard.press('ArrowDown');self.assertEqual(p.evaluate('document.activeElement.dataset.cell'),'5,1');self.assertEqual(p.evaluate('state'),before);p.keyboard.press('Enter');self.assertEqual(p.evaluate('state.p'),10);self.assertEqual(p.evaluate('document.activeElement.dataset.cell'),'5,1');self.assertIn('muted background',p.locator('[data-cell="5,1"]').get_attribute('aria-label'))
        p.locator('.workspace-jump a[href="#journey"]').click();self.assertTrue(p.locator('#journey details').evaluate('e=>e.open'));p.locator('#journey summary').click();p.locator('.workspace-jump a[href="#journey"]').click();self.assertTrue(p.locator('#journey details').evaluate('e=>e.open'));p.locator('.workspace-jump a[href="#visual-views"]').click();self.assertTrue(p.locator('#visual-views details').evaluate('e=>e.open'));p.locator('.workspace-jump a[href="#activity"]').click();self.assertEqual(p.evaluate('document.activeElement.id'),'activity');self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390);self.assertEqual(self.errors,[])
    def test_disclosure_and_phrase_focus(self):
        p=self.p;self.open('/research/v095/#journey');self.assertTrue(p.locator('#journey details').evaluate('e=>e.open'));p.locator('#lesson-content summary').click();p.select_option('#home','2');self.assertTrue(p.locator('#lesson-content details').evaluate('e=>e.open'));p.select_option('#lesson','2');self.assertFalse(p.locator('#lesson-content details').evaluate('e=>e.open'));p.locator('[data-tab="explore"]').click();p.locator('[data-phrase-index="1"]').focus();p.keyboard.press('Enter');self.assertEqual(p.evaluate('state.p'),7);self.assertEqual(p.evaluate('document.activeElement.dataset.phraseIndex'),'1');p.select_option('#foreground','five');self.assertIn('foreground',p.locator('[data-cell="6,0"]').get_attribute('aria-label'));self.assertIn('muted background',p.locator('[data-cell="4,0"]').get_attribute('aria-label'));self.assertEqual(self.errors,[])
