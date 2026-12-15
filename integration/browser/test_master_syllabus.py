"""Test visitor journeys using the deployed path or equivalent same-origin assets."""
import os,re,json,unittest
from pathlib import Path
from urllib.parse import urljoin,urlsplit,unquote
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[2]/'docs'
FIXTURE=os.environ.get('MC_SITE_FIXTURE_MODE')=='1'
BASE='https://syllabus-fixture.invalid/musical-coordinates' if FIXTURE else os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
class MasterSyllabusBrowser(unittest.TestCase):
 def test_visitor_routes_and_progress(self):
  with sync_playwright() as pw:
   b=pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox']);ctx=b.new_context(viewport={'width':390,'height':900});p=ctx.new_page()
   current='/'; storage={}
   def open_page(path):
    nonlocal current,storage
    if not FIXTURE:
     p.goto(BASE+path,wait_until='domcontentloaded');return
    if current.startswith('/research/v112/') and current.split('#')[0].endswith('/'): storage=p.evaluate('window.fixtureStorage||{}')
    current=path;u=urlsplit(path);f=ROOT/unquote(u.path).lstrip('/')
    if f.is_dir():f=f/'index.html'
    h=f.read_text();h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(f.parent/m.group(1)).read_text()+'</style>' if (f.parent/m.group(1)).is_file() else '',h)
    h=re.sub(r'<script\b[^>]*>.*?</script>','',h,flags=re.S|re.I);h=re.sub(r'<iframe\b[^>]*>.*?</iframe>','',h,flags=re.S|re.I)
    if f==ROOT/'research/v112/index.html':
     boot='const fixtureStorage=window.fixtureStorage='+json.dumps(storage)+';Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem:k=>fixtureStorage[k]??null,setItem:(k,v)=>fixtureStorage[k]=v,removeItem:k=>delete fixtureStorage[k]}});'
     # Use separate script scope for repeated fixture loads.
     h=h.replace('</body>','<script>(()=>{'+boot+'})();</script><script>'+(f.parent/'progress.js').read_text()+'</script></body>')
    p.set_content(h,wait_until='domcontentloaded')
    if u.fragment:p.locator('#'+u.fragment).scroll_into_view_if_needed()
   def follow(locator):
    if not FIXTURE:locator.click();return
    expect(locator).to_be_visible();href=locator.get_attribute('href');self.assertIsNotNone(href);open_page(urljoin(current,href))
   def reload():
    if FIXTURE:open_page(current)
    else:p.reload(wait_until='domcontentloaded')
   open_page('/');expect(p.locator('.platform-paths section').first.get_by_role('link',name='Start the beginner course →')).to_be_visible();self.assertLessEqual(p.locator('.platform-entry').evaluate('e=>e.scrollWidth'),390)
   follow(p.locator('.platform-paths').get_by_role('link',name='Complete nine-level curriculum'));expect(p.get_by_role('heading',name='Master music curriculum')).to_be_visible();self.assertEqual(p.locator('[data-lesson]').count(),39)
   p.locator('[data-lesson="L01"]').check();expect(p.locator('#progress-summary')).to_contain_text('1 of 39');reload();expect(p.locator('[data-lesson="L01"]')).to_be_checked()
   p.once('dialog',lambda d:d.accept());p.locator('#reset-progress').click();expect(p.locator('#progress-summary')).to_contain_text('0 of 39')
   for w in (390,1280):
    p.set_viewport_size({'width':w,'height':900});self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w)
    follow(p.locator('a[href="guide.html#L39"]').first);expect(p.locator('#L39')).to_be_visible();self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w);follow(p.get_by_role('link',name='Return to curriculum'))
   follow(p.get_by_role('link',name='Start the interactive beginner course'));expect(p.locator('header a[href="../v112/"]')).to_be_visible();follow(p.locator('header a[href="../v112/"]'));expect(p.get_by_role('heading',name='Master music curriculum')).to_be_visible()
   follow(p.get_by_role('link',name='Open the integrated practice mansion'));expect(p.locator('header a[href="../v112/"]')).to_be_visible();follow(p.locator('header a[href="../v112/"]'));expect(p.get_by_role('heading',name='Master music curriculum')).to_be_visible()
   follow(p.locator('header').get_by_role('link',name='Research'));expect(p.get_by_role('link',name='Complete teaching syllabus')).to_be_visible();follow(p.get_by_role('link',name='Complete teaching syllabus'));expect(p.get_by_role('heading',name='Master music curriculum')).to_be_visible();b.close()
