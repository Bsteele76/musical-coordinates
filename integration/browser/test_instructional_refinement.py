"""v0.93 instructional companion. No actual learner data."""
import os, unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v093'
class InstructionalRefinementBrowser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start();cls.browser=cls.pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox'])
    @classmethod
    def tearDownClass(cls):
        cls.browser.close();cls.pw.stop()
    def setUp(self):
        self.ctx=self.browser.new_context(viewport={'width':390,'height':844});self.page=self.ctx.new_page();self.errors=[];self.page.on('pageerror',lambda e:self.errors.append(str(e)))
        if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
            h=(ROOT/'index.html').read_text()
            for n,path in [('../research.css',ROOT.parent/'research.css'),('studio.css',ROOT/'studio.css')]:h=h.replace(f'<link rel="stylesheet" href="{n}">','<style>'+path.read_text()+'</style>')
            scripts=['../v092/curriculum-core.js','studio-core.js','audit.js','studio.js']
            for n in scripts:h=h.replace(f'<script defer src="{n}"></script>','')
            h=h.replace('</body>',''.join('<script>'+(ROOT/n).read_text()+'</script>' for n in scripts)+'</body>');self.page.set_content(h,wait_until='domcontentloaded')
        else:self.page.goto(BASE+'/research/v093/',wait_until='domcontentloaded')
        self.page.locator('summary',has_text='Explore alignment').click()
    def tearDown(self):
        self.ctx.close();self.assertEqual(self.errors,[])
    def test_lessons_and_perspective(self):
        p=self.page
        for path in ['coordinate','conventional']:
            p.select_option('#path',path)
            for i in range(1,13):
                p.select_option('#lesson',str(i));self.assertIn('Before starting:',p.locator('#needs').inner_text());self.assertTrue(p.locator('#activity').inner_text());p.click('#prompt');self.assertTrue(p.locator('#answer').is_visible())
        p.select_option('#path','coordinate');p.locator('#map button[data-position="4"]').first.click();self.assertIn('Mi · relative class 4',p.locator('#readout').inner_text());p.select_option('#home','5');self.assertIn('ascending cyclic distance 7',p.locator('#readout').inner_text());p.check('#stars');p.select_option('#anchor','2');self.assertIn('F♯/G♭ · MIDI 66',p.locator('#readout').inner_text());self.assertIn('Mi',p.locator('#readout').inner_text());p.select_option('#rows','12');self.assertEqual(p.locator('#map button').count(),144);self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390)
    def test_instrument_roundtrip(self):
        p=self.page;p.select_option('#instrument','guitar');self.assertEqual(p.locator('#projection button').count(),78);p.locator('#map button[data-position="4"]').first.click();self.assertEqual(p.locator('#projection button[aria-pressed=true]').count(),3);p.locator('#projection button[data-position="-20"]').first.click();self.assertIn('registered relative position -20',p.locator('#readout').inner_text());p.check('#stars');self.assertIn('MIDI 40',p.locator('#readout').inner_text());p.select_option('#instrument','piano');self.assertEqual(p.locator('#projection button').count(),36);self.assertIn('outside',p.locator('#projection-status').inner_text());p.locator('#projection button[data-position="0"]').click();self.assertIn('MIDI 60',p.locator('#readout').inner_text());self.assertEqual(p.locator('#map button[aria-pressed=true]').count(),1);self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390)
    def test_audio_controls(self):
        p=self.page;p.locator('#map button[data-position="1"]').first.click();self.assertTrue(p.locator('#triad').is_disabled());p.locator('#map button[data-position="4"]').first.click();self.assertFalse(p.locator('#triad').is_disabled());p.click('#drone');p.click('#stop');self.assertEqual(p.locator('#sound-status').inner_text(),'Sound stopped.');p.select_option('#band','2');p.select_option('#rows','12');p.locator('#map button[data-position="66"]').first.click();p.click('#note');self.assertIn('Outside',p.locator('#sound-status').inner_text())
