"""Local v0.89 browser smoke checks (no human observations)."""
import json, os, unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
class LearningLab(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start()
        cls.browser=cls.pw.chromium.launch(headless=True, executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox'])
    @classmethod
    def tearDownClass(cls):
        cls.browser.close();cls.pw.stop()
    def setUp(self):
        self.ctx=self.browser.new_context(accept_downloads=True,viewport={'width':390,'height':844});self.page=self.ctx.new_page();self.errors=[]
        self.page.on('pageerror',lambda err:self.errors.append(str(err)))
        self.open_lab()
    def open_lab(self):
        if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
            root=Path(__file__).resolve().parents[2]/'docs/research/v089'
            html=(root/'index.html').read_text()
            html=html.replace('<link rel="stylesheet" href="lab.css">','<style>'+ (root/'lab.css').read_text()+'</style>')
            bank=(root/'bank.json').read_text()
            html=html.replace('<script defer src="lab-core.js"></script>','<script>window.fetch=async()=>({ok:true,json:async()=>('+bank+')});'+(root/'lab-core.js').read_text()+'</script>')
            html=html.replace('<script defer src="lab.js"></script>','')
            html=html.replace('</body>','<script>'+ (root/'lab.js').read_text()+'</script></body>')
            self.page.set_content(html,wait_until='domcontentloaded')
        else:self.page.goto(BASE+'/research/v089/',wait_until='domcontentloaded')
    def tearDown(self):
        self.ctx.close();self.assertEqual(self.errors,[])
    def start(self,arm='D',mode='full',form='A'):
        self.page.select_option('#arm',arm);self.page.select_option('#mode',mode);self.page.select_option('#form',form);self.page.check('#adult');self.page.click('#config button')
        self.page.locator('#lesson' if mode=='full' else '#trial').wait_for(state='visible')
    def export(self):
        with self.page.expect_download() as dl:self.page.click('#export')
        return json.loads(dl.value.path().read_text())
    def test_01_all_four_conditions_show_matched_worked_examples(self):
        for a in ['A','B','C','D']:
            self.start(a)
            self.assertEqual(self.page.locator('#lesson-content > h3').count(),4)
            self.assertEqual(self.page.locator('#lesson-content .map-grid').count(),int(a in 'BD'))
            self.assertEqual(self.page.locator('#lesson-content table').count(),int(a=='C'))
            self.page.close();self.page=self.ctx.new_page();self.page.on('pageerror',lambda err:self.errors.append(str(err)));self.open_lab()
    def test_02_practice_hint_and_first_answer_local_export(self):
        self.start();self.page.click('#practice-start');self.page.click('#hint');self.assertTrue(self.page.locator('#hint').is_disabled());self.page.click('#skip');self.assertIn('Answer:',self.page.locator('#feedback').inner_text());self.page.click('#next');self.assertTrue(self.page.locator('#hint').is_enabled())
        data=self.export();self.assertEqual(data['arm'],'D');self.assertEqual(len(data['rows']),1);self.assertEqual(data['rows'][0]['hints'],1);self.assertIsNone(data['rows'][0]['response']);self.assertFalse(data['completed']);self.assertFalse(data['rows'][0]['correct'])
    def test_03_assessment_and_transfer_complete_without_feedback(self):
        self.start('B','delayed','B');self.assertFalse(self.page.locator('#hint').is_visible());self.assertEqual(self.page.locator('#feedback').inner_text(),'');
        # Exercise the real submit path for the first item; the rest are explicitly skipped.
        inputs=self.page.locator('#answer select');nums=self.page.locator('#answer input')
        if inputs.count():
            for i in range(inputs.count()):inputs.nth(i).select_option('0')
        else:nums.first.fill('1')
        self.page.click('#submit')
        self.page.evaluate("for(let i=0;i<67;i++)document.getElementById('skip').click()")
        self.page.locator('#pause').wait_for(state='visible');self.page.click('#continue');self.page.evaluate("for(let i=0;i<8;i++)document.getElementById('skip').click()")
        self.page.locator('#done').wait_for(state='visible');data=self.export();self.assertTrue(data['completed']);self.assertEqual(len(data['rows']),76);self.assertEqual(data['summary']['assessment']['n'],64);self.assertEqual(data['summary']['held_both']['n'],16);self.assertEqual(data['summary']['transfer']['n'],8);self.assertEqual(data['status'],'adult_demonstration_not_research_data');self.assertTrue(all(r['hints']==0 for r in data['rows']))
