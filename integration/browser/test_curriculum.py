"""v0.92 educational demo; no actual learner data."""
import os, unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v092'
class CurriculumBrowser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start();cls.browser=cls.pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox'])
    @classmethod
    def tearDownClass(cls):
        cls.browser.close();cls.pw.stop()
    def setUp(self):
        self.ctx=self.browser.new_context(viewport={'width':390,'height':844});self.page=self.ctx.new_page();self.errors=[];self.page.on('pageerror',lambda e:self.errors.append(str(e)))
        if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
            html=(ROOT/'index.html').read_text()
            for href,p in [('../research.css',ROOT.parent/'research.css'),('curriculum.css',ROOT/'curriculum.css')]:html=html.replace(f'<link rel="stylesheet" href="{href}">','<style>'+p.read_text()+'</style>')
            for name in ['curriculum-core.js','lessons.js','curriculum.js']:html=html.replace(f'<script defer src="{name}"></script>','')
            html=html.replace('</body>',''.join('<script>'+ (ROOT/n).read_text()+'</script>' for n in ['curriculum-core.js','lessons.js','curriculum.js'])+'</body>');self.page.set_content(html,wait_until='domcontentloaded')
        else:self.page.goto(BASE+'/research/v092/',wait_until='domcontentloaded')
    def tearDown(self):
        self.ctx.close();self.assertEqual(self.errors,[])
    def test_all_lessons_and_paired_feedback(self):
        p=self.page;self.assertTrue(p.locator('#prev').is_disabled());self.assertEqual(p.locator('#lesson option').count(),12)
        p.locator('input[name=q0][value="1"]').check();self.assertIn('1 of 3',p.locator('#score').inner_text());p.locator('input[name=q0][value="0"]').check();self.assertIn('0 of 3',p.locator('#score').inner_text());self.assertIn('Try again',p.locator('.feedback').first.inner_text())
        for mode in ['coordinate','conventional']:
            p.select_option('#path',mode)
            for i in range(12):
                p.select_option('#lesson',str(i));self.assertTrue(p.locator('#lesson-title').inner_text().startswith(f'{i+1}.'));self.assertEqual(p.locator('fieldset.q').count(),3);self.assertGreaterEqual(p.locator('#map button').count(),12)
        self.assertTrue(p.locator('#next').is_disabled());self.assertEqual(p.locator('nav a[href="guide.html"]').count(),1)
    def test_alignment_home_registration_and_triad(self):
        p=self.page;p.select_option('#lesson','11');self.assertIn('Do',p.locator('#readout').inner_text());p.select_option('[aria-label="Collection alignment"]','2');self.assertIn('absolute D',p.locator('#readout').inner_text());p.select_option('[aria-label="Modal home"]','5');self.assertIn('III',p.locator('#readout').inner_text());p.select_option('[aria-label="Octave band"]','1');self.assertIn('MIDI 74',p.locator('#readout').inner_text());p.select_option('[aria-label="Visible rows"]','12');self.assertEqual(p.locator('#map button').count(),144)
        p.locator('#map button[data-pitch="4"]').first.click();self.assertIn('Mi–Sol–Ti',p.locator('#readout').inner_text());p.locator('#map button[data-pitch="1"]').first.click();self.assertTrue(p.locator('#play-triad').is_disabled());p.click('#stop');self.assertIn('Sound stopped',p.locator('#sound-status').inner_text());p.select_option('#path','conventional');self.assertIn('C · absolute class 0',p.locator('#readout').inner_text())
    def test_mobile_and_session_progress(self):
        p=self.page;self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390);p.select_option('#lesson','5');p.select_option('[aria-label="Visible rows"]','12');self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390);p.select_option('#lesson','0');
        for i,j in enumerate([1,2,1]):p.locator(f'input[name=q{i}][value="{j}"]').check()
        self.assertIn('1 lesson with all',p.locator('#progress').inner_text());p.click('#next');p.click('#prev');self.assertIn('3 of 3',p.locator('#score').inner_text());p.select_option('#path','conventional');self.assertIn('0 of 3',p.locator('#score').inner_text())
