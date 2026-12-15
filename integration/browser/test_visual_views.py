import os, unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v095'
class VisualViewsBrowser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start();cls.browser=cls.pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox'])
    @classmethod
    def tearDownClass(cls):cls.browser.close();cls.pw.stop()
    def setUp(self):
        self.ctx=self.browser.new_context(viewport={'width':390,'height':844});self.p=self.ctx.new_page();self.errors=[];self.p.on('pageerror',lambda e:self.errors.append(str(e)))
        if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
            h=(ROOT/'index.html').read_text()
            for n in ['../research.css','workspace.css','../v097/views.css']:h=h.replace(f'<link rel="stylesheet" href="{n}">','<style>'+(ROOT/n).read_text()+'</style>')
            scripts=['../v092/curriculum-core.js','../v092/lessons.js','../v093/studio-core.js','../v094/practice-core.js','workspace-core.js','../v098/identity-core.js','workspace.js','../v096/journey-core.js','../v096/journey-ui.js','../v097/views-core.js','../v097/views-ui.js']
            for n in scripts:h=h.replace(f'<script defer src="{n}"></script>','')
            h=h.replace('</body>',''.join('<script>'+(ROOT/n).read_text()+'</script>' for n in scripts)+'</body>');self.p.set_content(h,wait_until='domcontentloaded')
        else:self.p.goto(BASE+'/research/v095/',wait_until='domcontentloaded')
        self.p.locator('#visual-views summary').click()
    def tearDown(self):self.ctx.close();self.assertEqual(self.errors,[])
    def test_all_seven_views_share_state(self):
        p=self.p;p.select_option('#anchor','2');p.select_option('#home','3');p.select_option('#band','1');p.click('#append');before=p.evaluate('state')
        for v in ['house','planet','line','equator','fourths','lattice','instrument']:
            p.locator(f'[data-lens="{v}"]').click();self.assertEqual(p.evaluate('state'),before);self.assertEqual(p.locator('#view-graphic svg').count(),1);self.assertEqual(p.locator(f'[data-lens="{v}"]').get_attribute('aria-pressed'),'true')
        p.locator('[data-view-choice="play"]').click();self.assertEqual(p.evaluate('state'),{**before,'tab':'play'});self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390)
    def test_planet_alignment_and_signed_navigation(self):
        p=self.p;p.locator('[data-lens="planet"]').click();before=p.locator('#view-graphic svg').inner_html();p.select_option('#home','2');self.assertNotEqual(p.locator('#view-graphic svg').inner_html(),before);p.select_option('#anchor','5');self.assertIn('9:3',p.locator('#view-graphic svg').text_content());self.assertNotIn('✦',p.locator('#view-graphic svg').text_content());p.locator('[data-view-choice="stars"]').click();self.assertIn('✦',p.locator('#view-graphic svg').text_content());self.assertIn('MIDI',p.locator('#view-selection').inner_text())
        p.locator('[data-lens="equator"]').click();p.locator('[data-view-choice="r4"]').click();p.locator('[data-view-choice="m-12"]').click();self.assertEqual(p.evaluate('state.p'),-8);self.assertEqual(p.evaluate('W.inspect(state).r'),4);self.assertEqual(p.evaluate('document.activeElement.dataset.viewChoice'),'m-12');p.locator('[data-lens="line"]').click();self.assertIn('relative registered coordinate -8',p.locator('#view-selection').inner_text());p.locator('[data-lens="fourths"]').click();self.assertEqual(p.locator('#view-choices [aria-pressed=true]').inner_text(),'Mi')
