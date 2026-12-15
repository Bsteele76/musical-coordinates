"""Classroom navigation and interactive model in Chromium."""
import os,re,unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v109';BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
class InterdisciplinaryBrowser(unittest.TestCase):
 def test_all_lessons(self):
  with sync_playwright() as pw:
   b=pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
    h=(ROOT/'index.html').read_text();scripts=[];h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(ROOT/m.group(1)).read_text()+'</style>',h)
    def script(m):scripts.append((ROOT/m.group(1)).read_text());return ''
    h=re.sub(r'<script defer src="([^"]+)"></script>',script,h);p.set_content(h.replace('</body>',''.join('<script>'+s+'</script>' for s in scripts)+'</body>'))
   else:p.goto(BASE+'/research/v109/')
   self.assertEqual(p.locator('#menu button').count(),12);self.assertNotIn('−3',p.locator('#exercises').inner_text());self.assertIn('distance 7',p.locator('#results').inner_text());p.locator('#exercises summary').first.click();self.assertTrue(p.locator('#exercises details').first.evaluate('(e)=>e.open'));self.assertIn('−3',p.locator('#exercises').inner_text())
   for i in range(12):
    p.locator('#menu button').nth(i).click();self.assertIn(f'Lesson {i+1} of 12',p.locator('#meta').inner_text());self.assertEqual(p.locator('#visual svg').count(),1);self.assertEqual(p.locator('#exercises details').count(),2)
    for k in ('a','b'):
     p.locator('#'+k).evaluate('(e)=>{e.value=e.max;e.dispatchEvent(new Event("input",{bubbles:true}));}')
    self.assertTrue(p.locator('#results').inner_text());p.click('#reset');self.assertFalse(p.locator('#exercises details').first.evaluate('(e)=>e.open'))
    for w in (360,1280):p.set_viewport_size({'width':w,'height':900});self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w)
   self.assertIn('movement 3 semitones',p.locator('#results').inner_text());p.click('#play');p.wait_for_function("document.querySelector('#audio-status').textContent.includes('Playback scheduled')");p.click('#compare');p.wait_for_function("document.querySelector('#audio-status').textContent.includes('Playback scheduled')");p.click('#stop');self.assertEqual(p.locator('#audio-status').inner_text(),'');self.assertTrue(p.locator('#next').is_disabled());self.assertEqual(errors,[]);b.close()
