"""Current public journeys: real HTTP in CI; exact embedded assets in local fixture mode."""
import os,re,json,unittest
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[2]/'docs';FIXTURE=os.environ.get('MC_SITE_FIXTURE_MODE')=='1';BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
class PublicRefinementBrowser(unittest.TestCase):
 def setUp(self):
  self.pw=sync_playwright().start();self.browser=self.pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox']);self.ctx=self.browser.new_context(viewport={'width':390,'height':900});self.p=self.ctx.new_page();self.errors=[];self.p.on('pageerror',lambda e:self.errors.append(str(e)));self.storage={}
 def tearDown(self):self.ctx.close();self.browser.close();self.pw.stop()
 def open(self,path):
  p=self.p
  if not FIXTURE:p.goto(BASE+path,wait_until='domcontentloaded');return
  self.storage=p.evaluate('window.fixtureStorage || {}') if p.url=='about:blank' else self.storage
  u=urlsplit(path);f=ROOT/u.path.lstrip('/');f=f/'index.html' if f.is_dir() else f;h=f.read_text();scripts=[]
  h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(f.parent/m.group(1)).read_text()+'</style>',h)
  def script(m):scripts.append((f.parent/m.group(1)).read_text());return ''
  h=re.sub(r'<script(?: defer)? src="([^"]+)"></script>',script,h)
  boot='(()=>{window.fixtureStorage='+json.dumps(self.storage)+';Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem:k=>window.fixtureStorage[k]??null,setItem:(k,v)=>window.fixtureStorage[k]=v,removeItem:k=>delete window.fixtureStorage[k]}})})();'
  p.set_content(h.replace('</body>','<script>'+boot+'</script>'+''.join('<script>'+s+'</script>' for s in scripts)+'</body>'),wait_until='domcontentloaded')
  if u.fragment:p.evaluate('(h)=>location.hash=h',u.fragment)
 def test_introduction_and_public_layout(self):
  p=self.p;self.open('/why.html');expect(p.locator('#why-ordinal tr')).to_have_count(7);p.select_option('#why-home','5');expect(p.locator('#why-ordinal tr[data-point="9"] td').nth(0)).to_have_text('6');expect(p.locator('#why-ordinal tr[data-point="9"] td').nth(1)).to_have_text('1')
  for c in range(1,13):
   p.select_option('#why-alignment',str(c));expect(p.locator('#why-wheel g[data-point="4"]')).to_have_attribute('data-slot',str((4+c-4)%12));expect(p.locator('#why-frame-readout')).to_contain_text('+3 semitones')
  p.select_option('#why-alignment','4');expect(p.locator('#why-frame-readout')).to_contain_text('E → G');p.uncheck('#why-stars');expect(p.locator('#why-frame-readout')).not_to_contain_text('E → G')
  for path in ['/','/why.html','/teaching.html','/reference.html','/research/current.html','/research/v112/','/research/v112/guide.html']:
   self.open(path)
   for w in (320,390,1280):
    p.set_viewport_size({'width':w,'height':900});self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w,path)
  self.open('/');p.keyboard.press('Tab');expect(p.locator('.public-skip')).to_be_focused();p.keyboard.press('Enter');expect(p.locator('#main')).to_be_focused();self.assertEqual(p.locator('iframe').count(),0);self.assertEqual(self.errors,[])
 def test_search_resume_and_recording_access(self):
  p=self.p;self.open('/research/v112/');p.locator('[data-lesson="L01"]').check();expect(p.locator('#next-unreviewed')).to_have_attribute('href','#L02');p.locator('#collapse-levels').click();self.assertEqual(p.locator('.level-collapse[open]').count(),0);p.locator('#lesson-search').fill('capstone');expect(p.locator('#lesson-search-status')).to_have_text('1 matching lessons');expect(p.locator('#L39')).to_be_visible();p.locator('#lesson-search').fill('');p.locator('#expand-levels').click();self.assertEqual(p.locator('.level-collapse[open]').count(),9)
  self.open('/');expect(p.locator('#resume-link')).to_have_attribute('href','research/v112/#L02');expect(p.locator('#resume-summary')).to_contain_text('1 of 39');
  if not FIXTURE:p.locator('#resume-link').click();expect(p.locator('#L02')).to_be_visible()
  self.open('/research/v112/guide.html');p.select_option('#guide-select','L39');p.locator('#guide-focus').click();expect(p.locator('#L39')).to_be_visible();expect(p.locator('#L01')).to_be_hidden();expect(p.locator('#L39 a[download]')).to_have_attribute('href','lessons/L39.md');p.select_option('#guide-select','L02');expect(p.locator('#L02')).to_be_visible();p.locator('#guide-focus').click();expect(p.locator('#L39')).to_be_visible();self.assertEqual(self.errors,[])
 def test_legacy_bookmark(self):
  if FIXTURE:self.skipTest('Actual page navigation requires HTTP; old anchors are checked statically.')
  self.open('/#notation-editor-inline');self.p.wait_for_url('**/labs.html#notation-editor-inline');expect(self.p.locator('#notation-editor-inline')).to_be_visible();expect(self.p.locator('iframe[title="Editable Coordinate Notation Workbench"]')).to_be_visible()
if __name__=='__main__':unittest.main()
