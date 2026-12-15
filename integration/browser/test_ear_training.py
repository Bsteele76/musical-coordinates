"""Ear-training browser journey, without audio hardware or user recordings."""
import os,re,unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v104';BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
class EarTrainingBrowser(unittest.TestCase):
 def test_practice(self):
  with sync_playwright() as pw:
   b=pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
    h=(ROOT/'index.html').read_text();scripts=[];h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(ROOT/m.group(1)).read_text()+'</style>',h)
    def script(m):scripts.append((ROOT/m.group(1)).read_text());return ''
    h=re.sub(r'<script defer src="([^"]+)"></script>',script,h);p.set_content(h.replace('</body>',''.join('<script>'+s+'</script>' for s in scripts)+'</body>'))
   else:p.goto(BASE+'/research/v104/')
   p.wait_for_selector('#stage-list button');self.assertEqual(p.locator('#stage-list button').count(),8);self.assertEqual(p.locator('#study-map button').count(),12);self.assertEqual(p.locator('#study-lattice div').count(),36)
   p.select_option('#home','5');p.select_option('#foreground','five');p.select_option('#home','2');p.select_option('#foreground','seven');self.assertEqual(p.locator('#home').input_value(),'5');p.select_option('#foreground','five');self.assertEqual(p.locator('#home').input_value(),'2');p.select_option('#foreground','seven')
   p.locator('#answers input').first.check();self.assertTrue(p.locator('#grade').is_disabled());p.click('#play');p.wait_for_function("document.querySelector('#plays').textContent.includes('1')",timeout=10000);p.click('#grade');self.assertIn('of 1 scored',p.locator('#summary').inner_text());self.assertTrue(p.locator('#grade').is_disabled());p.click('#next');p.click('#reveal');self.assertIn('Revealed without score',p.locator('#feedback').inner_text());self.assertIn('of 1 scored',p.locator('#summary').inner_text())
   p.select_option('#assist','recall');self.assertTrue(p.locator('#quiz-map').is_hidden());self.assertTrue(p.locator('#study-section').is_hidden());p.locator('#answers input').first.check();p.click('#play');p.wait_for_function("document.querySelector('#plays').textContent.includes('1')",timeout=10000);p.click('#grade');self.assertIn('of 2 scored',p.locator('#summary').inner_text());self.assertIn('Map hidden',p.locator('#scores').inner_text());self.assertIn('Map assisted',p.locator('#scores').inner_text())
   p.select_option('#assist','map');p.locator('#stage-list button').nth(3).click();self.assertEqual(p.locator('#answers input').count(),7);self.assertNotIn('· home',p.locator('#quiz-map').inner_text());p.select_option('#comparison','parallel');self.assertIn('Same reference pitch',p.locator('#question-context').inner_text());p.locator('#stage-list button').nth(4).click();self.assertEqual(p.locator('#answers input').count(),5);self.assertNotIn('· home',p.locator('#quiz-map').inner_text());p.click('#play');p.click('#stop');self.assertTrue(p.locator('#grade').is_disabled())
   p.click('#study-motif');p.click('#stop');self.assertIn('Audio stopped',p.locator('#audio-status').inner_text());
   for i in range(8):p.locator('#stage-list button').nth(i).click();self.assertGreaterEqual(p.locator('#answers input').count(),2)
   p.click('#reset');self.assertIn('of 0 scored',p.locator('#summary').inner_text());
   for w in (360,390,1280):
    p.set_viewport_size({'width':w,'height':900});self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w)
   self.assertEqual(errors,[]);b.close()
