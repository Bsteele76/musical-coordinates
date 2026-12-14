"""v0.90 synthetic rehearsal browser checks; no participant data."""
import json, os, unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
class PilotProtocol(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start()
        cls.browser=cls.pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox'])
    @classmethod
    def tearDownClass(cls):
        cls.browser.close();cls.pw.stop()
    def setUp(self):
        self.ctx=self.browser.new_context(accept_downloads=True,viewport={'width':390,'height':844});self.page=self.ctx.new_page();self.errors=[]
        self.page.on('pageerror',lambda err:self.errors.append(str(err)))
        if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
            root=Path(__file__).resolve().parents[2]/'docs/research/v090'
            html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="../v089/lab.css">','<style>'+ (root.parent/'v089/lab.css').read_text()+'</style>').replace('<script defer src="pilot-core.js"></script>','<script>'+ (root/'pilot-core.js').read_text()+'</script>').replace('<script defer src="pilot.js"></script>','')
            html=html.replace('</body>','<script>'+ (root/'pilot.js').read_text()+'</script></body>')
            self.page.set_content(html,wait_until='domcontentloaded')
        else:self.page.goto(BASE+'/research/v090/',wait_until='domcontentloaded')
    def tearDown(self):
        self.ctx.close();self.assertEqual(self.errors,[])
    def test_synthetic_rehearsal_and_export(self):
        self.assertTrue(self.page.locator('#download').is_disabled());self.page.click('#config button');self.assertIn('candidate green',self.page.locator('#results').inner_text());self.page.select_option('#scenario','attrition');self.page.click('#config button');self.assertIn('candidate amber',self.page.locator('#results').inner_text())
        with self.page.expect_download() as dl:self.page.click('#download')
        out=json.loads(dl.value.path().read_text());self.assertEqual(out['status'],'synthetic_not_participant_data');self.assertEqual(len(out['plan']),40);self.assertEqual(sum(x['returned']['k'] for x in out['summary']['arms'].values()),30)
    def test_candidate_instruments_and_navigation(self):
        self.assertEqual(self.page.locator('#baseline li').count(),12);self.assertEqual(self.page.locator('#fixed li').count(),17);self.assertEqual(self.page.locator('nav a[href="../v089/"]').count(),1);self.assertIn('No study is open',self.page.locator('main').inner_text());self.assertEqual(self.page.locator('input').count(),1)
