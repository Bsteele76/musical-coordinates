"""v0.95 unified workspace, local practice only."""
import os, unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v095'
class UnifiedWorkspaceBrowser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start();cls.browser=cls.pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox'])
    @classmethod
    def tearDownClass(cls): cls.browser.close();cls.pw.stop()
    def setUp(self):
        self.ctx=self.browser.new_context(viewport={'width':390,'height':844});self.page=self.ctx.new_page();self.errors=[];self.page.on('pageerror',lambda e:self.errors.append(str(e)))
        if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
            h=(ROOT/'index.html').read_text()
            for n in ['../research.css','workspace.css']:h=h.replace(f'<link rel="stylesheet" href="{n}">','<style>'+(ROOT/n).read_text()+'</style>')
            scripts=['../v092/curriculum-core.js','../v092/lessons.js','../v093/studio-core.js','../v094/practice-core.js','workspace-core.js','../v098/identity-core.js','workspace.js']
            for n in scripts:h=h.replace(f'<script defer src="{n}"></script>','')
            h=h.replace('</body>',''.join('<script>'+(ROOT/n).read_text()+'</script>' for n in scripts)+'</body>');self.page.set_content(h,wait_until='domcontentloaded')
        else:self.page.goto(BASE+'/research/v095/',wait_until='domcontentloaded')
    def tearDown(self): self.ctx.close();self.assertEqual(self.errors,[])
    def tab(self,k):self.page.locator(f'[data-tab="{k}"]').click()
    def test_shared_state_and_registered_projection(self):
        p=self.page;p.select_option('#anchor','2');p.select_option('#home','3');p.select_option('#band','1');p.locator('[data-cell="9,0"]').click();p.click('#set-root');p.click('#append');expected=p.evaluate('({...state,tab:null})')
        for k in ['listen','play','build','practice','explore','learn']:
            self.tab(k);self.assertEqual(p.evaluate('({...state,tab:null})'),expected);self.assertTrue(p.locator('#panel-'+k).is_visible())
        self.tab('play');p.select_option('#band','0');p.select_option('#instrument','guitar');self.assertEqual(p.locator('#projection button').count(),78);p.locator('#projection button[data-midi="64"]').first.click();self.assertEqual(p.evaluate('W.inspect(state).m'),64);self.assertEqual(p.locator('#projection button[aria-pressed=true]').count(),p.evaluate('S.matches(64).length'));p.select_option('#instrument','piano');self.assertEqual(p.locator('#projection button').count(),36);self.assertEqual(p.locator('#projection button[aria-pressed=true]').count(),1)
    def test_pan_and_phrase_and_chord(self):
        p=self.page;self.tab('build');p.locator('[data-cell="4,0"]').click();p.click('#set-root');self.assertIn('Mi',p.locator('#chord-detail').inner_text());p.click('#append-chord');self.assertEqual(p.evaluate('state.phrase'),[4,7,4,4,7,11]);p.click('#right');p.click('#up');self.assertEqual(p.evaluate('[state.p,state.root,state.x,state.y]'),[4,4,1,-1]);p.select_option('#rows','12');self.assertEqual(p.locator('#map button').count(),144);p.check('#stars');self.assertIn('MIDI',p.locator('#selected').inner_text());self.tab('explore');p.click('#undo');p.click('#clear');self.assertEqual(p.evaluate('state.phrase'),[]);self.assertTrue(p.locator('#play-phrase').is_disabled());self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390)
    def test_learning_and_question_continuity(self):
        p=self.page;p.select_option('#lesson','12');p.select_option('#path','conventional');self.assertIn('Conventional',p.locator('#path option:checked').inner_text().title());self.tab('practice');q=p.evaluate('question.index');ans=p.evaluate('question.answer');p.locator(f'#choices input[value="{ans}"]').check();self.tab('listen');self.tab('practice');self.assertEqual(p.evaluate('question.index'),q);self.assertTrue(p.locator(f'#choices input[value="{ans}"]').is_checked());p.click('#check');self.assertIn('1 correct / 1 answered',p.locator('#score').inner_text());self.tab('learn');self.assertEqual(p.locator('#lesson').input_value(),'12');self.tab('practice');self.assertIn('Correct.',p.locator('#feedback').inner_text());p.select_option('#home','2');self.assertNotEqual(p.evaluate('question.index'),q);self.assertTrue(p.locator('#check').is_disabled());p.select_option('#format','audio');self.assertIn('0 correct / 0 answered',p.locator('#score').inner_text());self.tab('listen');p.locator('[data-sound="target"]').click();p.click('#stop');self.assertEqual(p.locator('#sound').inner_text(),'Sound stopped.')
