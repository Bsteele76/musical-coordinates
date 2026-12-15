import os, unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v095'
class EducationalAuditBrowser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start();cls.browser=cls.pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox'])
    @classmethod
    def tearDownClass(cls):cls.browser.close();cls.pw.stop()
    def setUp(self):
        self.ctx=self.browser.new_context(viewport={'width':390,'height':844});self.p=self.ctx.new_page();self.errors=[];self.p.on('pageerror',lambda e:self.errors.append(str(e)))
        if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
            h=(ROOT/'index.html').read_text()
            for n in ['../research.css','workspace.css']:h=h.replace(f'<link rel="stylesheet" href="{n}">','<style>'+(ROOT/n).read_text()+'</style>')
            scripts=['../v092/curriculum-core.js','../v092/lessons.js','../v093/studio-core.js','../v094/practice-core.js','workspace-core.js','../v098/identity-core.js','workspace.js','../v096/journey-core.js','../v096/journey-ui.js']
            for n in scripts:h=h.replace(f'<script defer src="{n}"></script>','')
            h=h.replace('</body>',''.join('<script>'+(ROOT/n).read_text()+'</script>' for n in scripts)+'</body>');self.p.set_content(h,wait_until='domcontentloaded')
        else:self.p.goto(BASE+'/research/v095/',wait_until='domcontentloaded')
    def tearDown(self):self.ctx.close();self.assertEqual(self.errors,[])
    def test_journey_retains_context_and_quiz(self):
        p=self.p;p.select_option('#anchor','2');p.select_option('#home','3');p.select_option('#band','1');p.click('#append');p.locator('[data-tab="practice"]').click();ans=p.evaluate('question.answer');p.locator(f'#choices input[value="{ans}"]').check();q=p.evaluate('question.index');before=p.evaluate('({...state,lesson:null,rows:null,tab:null})');p.locator('#journey summary').click()
        for i in range(6):
            p.select_option('#journey-stage',str(i));p.click('#journey-open');self.assertEqual(p.evaluate('({...state,lesson:null,rows:null,tab:null})'),before);self.assertEqual(p.evaluate('question.index'),q);p.check('#journey-check')
        self.assertIn('6 of 6',p.locator('#journey-progress').inner_text());self.assertTrue(p.locator('#journey-next').is_disabled());p.locator('[data-tab="practice"]').click();self.assertTrue(p.locator(f'#choices input[value="{ans}"]').is_checked());p.click('#check');self.assertEqual(p.evaluate('document.activeElement.id'),'next');self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390)
    def test_identity_stripe_and_exact_instrument_focus(self):
        p=self.p;p.locator('summary',has_text='Permanent landmark color').click();self.assertEqual(p.locator('#identity-legend .legend-item').count(),12);cell=p.locator('[data-cell="4,0"]');color=cell.evaluate("e=>getComputedStyle(e).getPropertyValue('--identity').trim()");self.assertEqual(color,'#0080FF');p.select_option('#home','2');p.select_option('#anchor','5');self.assertEqual(cell.evaluate("e=>getComputedStyle(e).getPropertyValue('--identity').trim()"),color);p.locator('[data-tab="play"]').click();p.locator('[data-position="g-5-0"]').click();self.assertEqual(p.evaluate('W.inspect(state).m'),64);self.assertEqual(p.evaluate('document.activeElement.dataset.position'),'g-5-0');self.assertGreater(p.locator('#projection [aria-pressed=true]').count(),1)
