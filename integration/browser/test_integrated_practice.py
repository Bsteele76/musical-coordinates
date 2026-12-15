"""v0.94 practice studio: no actual learner data."""
import os, unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v094'
class IntegratedPracticeBrowser(unittest.TestCase):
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
            for n in ['../research.css','practice.css']:h=h.replace(f'<link rel="stylesheet" href="{n}">','<style>'+(ROOT/n).read_text()+'</style>')
            scripts=['../v092/curriculum-core.js','../v093/studio-core.js','practice-core.js','practice.js']
            for n in scripts:h=h.replace(f'<script defer src="{n}"></script>','')
            h=h.replace('</body>',''.join('<script>'+(ROOT/n).read_text()+'</script>' for n in scripts)+'</body>');self.page.set_content(h,wait_until='domcontentloaded')
        else:self.page.goto(BASE+'/research/v094/',wait_until='domcontentloaded')
    def tearDown(self):
        self.ctx.close();self.assertEqual(self.errors,[])
    def test_five_question_types_and_separate_scores(self):
        p=self.page;p.select_option('#format','visual');self.assertTrue(p.locator('#listen').is_disabled());p.select_option('#pool','all');self.assertEqual(p.locator('#choices input').count(),12)
        for task in ['landmark','direction','mode','rotation','harmony']:
            p.select_option('#task',task);self.assertEqual(p.locator('#map .marked').count(),0);self.assertTrue(p.locator('#check').is_disabled());answer=p.evaluate('item.answer');p.locator(f'#choices input[value="{answer}"]').check();p.click('#check');self.assertIn('Correct.',p.locator('#feedback').inner_text());self.assertIn('1 correct / 1 answered',p.locator('#score').inner_text());self.assertTrue(p.locator('#check').is_disabled());p.click('#next');self.assertEqual(p.locator('#map .marked').count(),0);self.assertIn('1 correct / 1 answered',p.locator('#score').inner_text())
        p.select_option('#task','landmark');p.select_option('#format','audio');self.assertIn('0 correct / 0 answered',p.locator('#score').inner_text());p.select_option('#format','visual');self.assertIn('1 correct / 1 answered',p.locator('#score').inner_text());self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390)
    def test_modal_reference_and_visibility(self):
        p=self.page;p.select_option('#task','free');p.select_option('#rows','12');self.assertEqual(p.locator('#map button').count(),144);p.locator('#map button[data-cell="4,0"]').click();p.locator('#map button[data-cell="7,0"]').click();p.locator('#map button[data-cell="4,0"]').click();self.assertEqual(p.locator('#phrase').inner_text(),'Mi (4) → Sol (7) → Mi (4)');p.locator('#mode-reference button[data-mode="5"]').click();self.assertEqual(p.locator('#home').input_value(),'5');self.assertIn('unchanged collection',p.locator('#mode-status').inner_text());p.click('#stop-mode');p.select_option('#mode-kind','parallel');p.locator('#mode-reference button[data-mode="0"]').click();self.assertEqual(p.locator('#home').input_value(),'5');self.assertIn('same reference pitch',p.locator('#mode-status').inner_text());p.click('#stop-mode');p.select_option('#anchor','2');p.check('#stars');self.assertIn('Mi',p.locator('#map button[data-cell="4,0"]').inner_text());self.assertEqual(p.locator('#phrase').inner_text(),'Mi (4) → Sol (7) → Mi (4)');p.click('#motif');p.click('#stop-mode');self.assertEqual(p.locator('#sound').inner_text(),'Sound stopped.')
    def test_free_phrase_instruments_and_limit(self):
        p=self.page;p.select_option('#task','free');p.select_option('#instrument','guitar');self.assertEqual(p.locator('#projection button').count(),78);p.locator('#projection button[data-midi="64"]').first.click();self.assertEqual(p.locator('#phrase').inner_text(),'Mi (4)');p.select_option('#instrument','piano');self.assertEqual(p.locator('#projection button').count(),36);p.locator('#projection button[data-midi="67"]').click();self.assertEqual(p.locator('#phrase').inner_text(),'Mi (4) → Sol (7)');p.select_option('#band','1');self.assertEqual(p.locator('#phrase').inner_text(),'Mi (16) → Sol (19)');p.select_option('#band','0');p.click('#undo');self.assertEqual(p.locator('#phrase').inner_text(),'Mi (4)');p.click('#clear');self.assertTrue(p.locator('#play-phrase').is_disabled());p.select_option('#rows','1');
        for i in range(9):p.locator('#map button[data-cell="0,0"]').click()
        self.assertEqual(p.evaluate('phrase.length'),8);self.assertIn('Phrase is full',p.locator('#sound').inner_text());p.check('#drone');p.click('#play-phrase');p.click('#stop-free');self.assertEqual(p.locator('#sound').inner_text(),'Sound stopped.');self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390)
