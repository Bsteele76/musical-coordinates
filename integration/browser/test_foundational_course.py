"""Browser tests exercise actual course page; fixtures support blocked local HTTP."""
import os,re,unittest,json
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v103';BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
D=json.loads((ROOT/'course.json').read_text())
class FoundationalCourseBrowser(unittest.TestCase):
 def test_learning_journey(self):
  with sync_playwright() as pw:
   b=pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
    h=(ROOT/'index.html').read_text();scripts=[];h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(ROOT/m.group(1)).read_text()+'</style>',h)
    def script(m):scripts.append((ROOT/m.group(1)).read_text());return ''
    h=re.sub(r'<script defer src="([^"]+)"></script>',script,h);p.set_content(h.replace('</body>',''.join('<script>'+s+'</script>' for s in scripts)+'</body>'))
   else:p.goto(BASE+'/research/v103/')
   p.wait_for_selector('#module-list button');self.assertEqual(p.locator('#module-list button').count(),15);self.assertEqual(p.locator('#pitch-map button').count(),2)
   self.assertTrue(p.locator('#complete').is_disabled());p.get_by_role('button',name='Play Same pitch').click();p.wait_for_function("document.querySelector('#audio-status').textContent.length>0");p.click('#stop');self.assertIn('stopped',p.locator('#audio-status').inner_text())
   for i,q in enumerate(D['modules'][0]['questions']):
    p.locator(f'input[name="question-{i}"][value="{q["answer"]}"]').check();p.get_by_role('button',name=f'Check answer {i+1}').click()
   self.assertIn('3 of 3',p.locator('#score').inner_text());p.check('#exit-check');p.click('#complete');self.assertIn('1 of 15',p.locator('#progress').inner_text());p.click('#next');self.assertEqual(p.locator('#pitch-map button').count(),3);p.locator('#pitch-map button[data-p="4"]').click();p.click('#append');self.assertIn('Mi',p.locator('#phrase-display').inner_text());p.click('#previous');self.assertIn('3 of 3',p.locator('#score').inner_text());self.assertTrue(p.locator('#exit-check').is_checked())
   for i,m in enumerate(D['modules']):
    p.locator('#module-list button').nth(i).click();self.assertEqual(p.locator('#lesson-title').inner_text(),m['title']);self.assertEqual(p.locator('#clips button').count(),len(m['clips']));self.assertEqual(p.locator('#questions fieldset').count(),3)
   p.locator('#module-list button').nth(10).click();p.select_option('#foreground','five');self.assertEqual(p.locator('#home option').count(),5);p.select_option('#home','2');p.select_option('#alignment','2');p.select_option('#band','1');p.locator('#pitch-map button[data-p="4"]').first.click();self.assertIn('home Li',p.locator('#context').inner_text());self.assertIn('MIDI 78',p.locator('#selection').inner_text());self.assertIn('Mi',p.locator('#phrase-display').inner_text());p.select_option('#foreground','seven');self.assertEqual(p.locator('#home').input_value(),'0');p.select_option('#home','5');p.select_option('#foreground','five');self.assertEqual(p.locator('#home').input_value(),'2');p.select_option('#foreground','seven');self.assertEqual(p.locator('#home').input_value(),'5');p.click('#play-scale');p.click('#stop')
   for w in (390,1280):
    p.set_viewport_size({'width':w,'height':900});self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w)
   self.assertEqual(errors,[]);b.close()
 def test_direct_module_route(self):
  with sync_playwright() as pw:
   b=pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox']);p=b.new_page()
   for query,expected in [('?module=m11',10),('?module=invalid',0)]:
    if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
     h=(ROOT/'index.html').read_text();scripts=[]
     h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(ROOT/m.group(1)).read_text()+'</style>',h)
     def script(m):
      source=(ROOT/m.group(1)).read_text();scripts.append(source.replace('new URLSearchParams(location.search)',f'new URLSearchParams({json.dumps(query)})'));return ''
     h=re.sub(r'<script defer src="([^"]+)"></script>',script,h);p.set_content(h.replace('</body>',''.join('<script>'+s+'</script>' for s in scripts)+'</body>'))
    else:p.goto(BASE+'/research/v103/'+query)
    self.assertEqual(p.locator('#lesson-title').inner_text(),D['modules'][expected]['title'])
   b.close()
