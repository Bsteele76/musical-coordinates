import os, unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v095'
class ForegroundBrowser(unittest.TestCase):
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
    def tearDown(self):self.ctx.close();self.assertEqual(self.errors,[])
    def test_foregrounds_and_home_retention(self):
        p=self.p;p.select_option('#home','5');p.select_option('#rows','1');p.click('#append');before=p.evaluate('state');q=p.evaluate('question.index')
        for layer,n in [('seven',7),('five',5),('neutral',0)]:
            p.select_option('#foreground',layer);self.assertEqual(p.locator('#map [data-foreground-active=true]').count(),n);self.assertEqual(p.evaluate('state'),before);self.assertEqual(p.evaluate('question.index'),q)
            if layer=='five':p.select_option('#pent-home','4');self.assertIn('home Ri',p.locator('#context').inner_text());self.assertIn('Da',p.locator('[data-cell="1,0"]').inner_text());self.assertIn('4.0',p.locator('[data-cell="1,0"]').inner_text())
        p.select_option('#foreground','five');self.assertEqual(p.locator('#pent-home').input_value(),'4');p.select_option('#foreground','seven');self.assertEqual(p.locator('#home').input_value(),'5');self.assertEqual(p.evaluate('state'),before);self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390)
    def test_views_and_instruments(self):
        p=self.p;p.select_option('#foreground','five');p.select_option('#pent-home','2');p.locator('#visual-views summary').click();p.locator('[data-lens="planet"]').click();svg=p.locator('#view-graphic svg');self.assertEqual(svg.locator('circle[fill="#8000FF"]').count(),1);self.assertEqual(svg.locator('circle[fill="#0080FF"]').count(),0);self.assertIn('P3',svg.text_content());p.select_option('#anchor','5');self.assertEqual(svg.locator('circle[fill="#8000FF"]').count(),1);p.locator('[data-lens="equator"]').click();self.assertIn('♠',svg.text_content());p.locator('[data-lens="fourths"]').click();self.assertEqual(svg.locator('circle[fill="#8000FF"]').count(),1);p.locator('[data-tab="play"]').click();self.assertEqual(p.locator('#projection button').count(),78);self.assertGreater(p.locator('#projection [data-foreground-active=true]').count(),0);p.select_option('#instrument','piano');self.assertEqual(p.locator('#projection [data-foreground-active=true]').count(),15);p.locator('[data-tab="listen"]').click();self.assertIn('Home Li',p.locator('#listening').inner_text());p.select_option('#foreground','neutral');self.assertEqual(svg.locator('circle[fill="#8000FF"]').count(),0)
