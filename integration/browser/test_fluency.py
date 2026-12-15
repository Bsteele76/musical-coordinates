"""Local fluency trainer and shared mansion room, using actual assets."""
import os,json,unittest
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
from test_mansion import inline,MOCK,ROOMS
ROOT=Path(__file__).resolve().parents[2]/'docs/research';BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
class FluencyBrowser(unittest.TestCase):
 def test_practice_and_room_retention(self):
  with sync_playwright() as pw:
   b=pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':850});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
    frames={f'../{v}/':inline(ROOT/v).replace('</head>','<script>'+MOCK+'</script></head>') for v in [*ROOMS.values(),'v111']};data=json.dumps(frames).replace('</','<\\/')
    boot='<script>'+MOCK+'</script><script>const fixtureFrames='+data+''';const native=Object.getOwnPropertyDescriptor(HTMLIFrameElement.prototype,'src');Object.defineProperty(HTMLIFrameElement.prototype,'src',{...native,set(v){if(fixtureFrames[v])this.srcdoc=fixtureFrames[v];else native.set.call(this,v);}});const storage=new Map();Object.defineProperty(window,'localStorage',{value:{setItem:(k,v)=>storage.set(k,v),getItem:k=>storage.has(k)?storage.get(k):null,removeItem:k=>storage.delete(k)}});</script>'''
    # srcdoc inherits about:blank opaque storage; provide same-origin in-memory storage fixture in each child.
    boot=boot.replace("if(fixtureFrames[v])this.srcdoc=fixtureFrames[v];", "if(fixtureFrames[v])this.srcdoc=fixtureFrames[v].replace('</head>','<script>Object.defineProperty(window,\\'localStorage\\',{value:parent.localStorage});<\\/script></head>');")
    p.set_content(inline(ROOT/'v110').replace('</head>',boot+'</head>'))
   else:p.add_init_script(MOCK);p.goto(BASE+'/research/v110/')
   def switch(room):
    p.locator(f'button[data-room="{room}"]').click();p.wait_for_function("r=>document.querySelector('#room-status').textContent.startsWith(r[0].toUpperCase()+r.slice(1)+' room ready')",arg=room);return p.frame_locator('#frame-host iframe')
   p.wait_for_function("document.querySelector('#room-status').textContent.startsWith('Melody room ready')")
   m=p.frame_locator('#frame-host iframe');m.locator('#alignment').select_option('2');m.locator('#foreground').select_option('five');m.locator('#home').select_option('4');m.locator('#band').select_option('-1');original=p.locator('#phrase').text_content()
   f=switch('fluency');expect(f.locator('#context')).to_contain_text('Collection 6');self.assertEqual(f.locator('#home').input_value(),'4');self.assertTrue(p.locator('#material-details').is_hidden())
   f.locator('#stage').select_option('recall');self.assertTrue(f.locator('#map-panel').is_hidden());f.locator('#consult').click();self.assertTrue(f.locator('#map-panel').is_visible());f.locator('#options input').first.check();f.locator('#grade').click();expect(f.locator('#totals')).to_contain_text('/ 1 independent');expect(f.locator('#records')).to_contain_text('Full map');expect(f.locator('#metrics')).to_contain_text('1 explicit full-map reveals')
   f.locator('#next').click();self.assertTrue(f.locator('#map-panel').is_hidden());f.locator('#reveal').click();expect(f.locator('#totals')).to_contain_text('/ 1 independent')
   f.locator('#pair').click();f.locator('#options input').first.check();f.locator('#grade').click();f.locator('#next').click();f.locator('#options input').first.check();self.assertTrue(f.locator('#grade').is_disabled());f.locator('#play').click();expect(f.locator('#audio-status')).to_contain_text('Completed playbacks: 1',timeout=8000);f.locator('#grade').click();expect(f.locator('#totals')).to_contain_text('/ 2 paired responses');expect(f.locator('#totals')).to_contain_text('/ 1 independent')
   f.locator('#alignment').select_option('7');expect(p.locator('#context')).to_contain_text('Collection 11');f.locator('#save').click();expect(f.locator('#status')).to_contain_text('Practice saved locally');
   m=switch('melody');self.assertEqual(m.locator('#alignment').input_value(),'7');self.assertEqual(p.locator('#phrase').text_content(),original);f=switch('fluency');expect(f.locator('#totals')).to_contain_text('/ 1 independent');self.assertEqual(f.locator('#stage').input_value(),'recall')
   f.locator('#clear').click();expect(f.locator('#totals')).to_contain_text('/ 0 independent');f.locator('#restore').click();expect(f.locator('#totals')).to_contain_text('/ 1 independent');
   with p.expect_download(timeout=10000) as dl:f.locator('#export').click()
   record=json.loads(Path(dl.value.path()).read_text());self.assertEqual(sum(r['n'] for r in record['records'].values()),1);self.assertTrue(any(e['paired'] for e in record['events']));self.assertEqual(record['events'][0]['outcome'],'skip')
   for w in (360,1280):p.set_viewport_size({'width':w,'height':900});self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w);self.assertLessEqual(f.locator('html').evaluate('(e)=>e.scrollWidth'),f.locator('html').evaluate('(e)=>e.clientWidth'))
   self.assertEqual(errors,[]);b.close()
 def test_standalone_four_assistance_levels(self):
  with sync_playwright() as pw:
   b=pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox']);p=b.new_page(viewport={'width':360,'height':850});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':p.set_content(inline(ROOT/'v111'))
   else:p.goto(BASE+'/research/v111/')
   expect(p.locator('#prompt')).not_to_be_empty();self.assertEqual(p.locator('#map .cell').count(),36);self.assertEqual(p.locator('#map .cell small').count(),72)
   p.select_option('#stage','symbols');self.assertEqual(p.locator('#map .cell small').count(),0);self.assertEqual(p.locator('#map .cell strong').count(),36)
   p.select_option('#skill','spatial');p.select_option('#stage','selected');self.assertEqual(p.locator('#map .cell strong').count(),3);p.select_option('#stage','recall');self.assertTrue(p.locator('#map-panel').is_hidden());self.assertEqual(p.locator('#map .cell').count(),0)
   p.select_option('#skill','listening');p.select_option('#foreground','neutral');self.assertEqual(p.locator('#options input').count(),12);p.locator('#options input').first.check();self.assertTrue(p.locator('#grade').is_disabled());p.click('#reveal');expect(p.locator('#totals')).to_contain_text('/ 0 independent');self.assertEqual(errors,[]);self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),360);b.close()
