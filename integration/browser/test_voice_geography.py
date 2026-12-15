"""Browser lifecycle with synthetic samples; no physical microphone or recordings."""
import os,re,unittest
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]/'docs/research/v105';BASE=os.environ.get('MC_SITE_URL','http://127.0.0.1:8765').rstrip('/')
MOCK='''window.voiceFixture={hz:329.6275569,deny:false,stops:0,delay:false};
const f=window.voiceFixture;const AC=window.AudioContext;const orig=AC.prototype.createAnalyser;AC.prototype.createAnalyser=function(){const node=orig.call(this),sr=this.sampleRate;node.getFloatTimeDomainData=function(a){for(let i=0;i<a.length;i++)a[i]=f.hz ? .2*Math.sin(2*Math.PI*f.hz*i/sr):0;};return node;};
Object.defineProperty(navigator,'mediaDevices',{configurable:true,value:{getUserMedia:async()=>{if(f.deny)throw Error('Fixture denied');if(f.delay)await new Promise(r=>setTimeout(r,600));const c=new AC(),o=c.createOscillator(),d=c.createMediaStreamDestination();o.connect(d);o.start();for(const t of d.stream.getTracks()){const stop=t.stop.bind(t);t.stop=()=>{f.stops++;stop();try{o.stop();}catch{}c.close().catch(()=>{});};}return d.stream;}}});'''
class VoiceBrowser(unittest.TestCase):
 def test_voice_lifecycle(self):
  with sync_playwright() as pw:
   b=pw.chromium.launch(headless=True,executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None,args=['--no-sandbox']);p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   if os.environ.get('MC_SITE_FIXTURE_MODE')=='1':
    h=(ROOT/'index.html').read_text();scripts=[];h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(ROOT/m.group(1)).read_text()+'</style>',h)
    def script(m):scripts.append((ROOT/m.group(1)).read_text());return ''
    h=re.sub(r'<script defer src="([^"]+)"></script>',script,h);p.set_content(h.replace('</body>','<script>'+MOCK+'</script>'+''.join('<script>'+s+'</script>' for s in scripts)+'</body>'))
   else:p.add_init_script(MOCK);p.goto(BASE+'/research/v105/')
   self.assertEqual(p.locator('#mode option').count(),8);self.assertTrue(p.locator('#capture').is_disabled());p.select_option('#home','5');p.select_option('#foreground','five');p.select_option('#home','2');p.select_option('#foreground','seven');self.assertEqual(p.locator('#home').input_value(),'5');p.select_option('#foreground','five');self.assertEqual(p.locator('#home').input_value(),'2');p.select_option('#foreground','seven')
   p.click('#start');p.wait_for_function("!document.querySelector('#capture').disabled",timeout=15000);self.assertIn('Mi',p.locator('#detected').inner_text());p.click('#capture');self.assertIn('1 registered targets',p.locator('#score').inner_text());p.evaluate('voiceFixture.hz=164.81377845');p.wait_for_function("document.querySelector('#result').textContent.includes('different register')",timeout=10000);p.wait_for_function("!document.querySelector('#capture').disabled");p.click('#capture');self.assertIn('2 matching landmarks',p.locator('#score').inner_text());p.check('#hide');self.assertTrue(p.locator('#map-section').is_hidden());self.assertEqual(p.locator('#detected').inner_text(),'Hidden');p.uncheck('#hide');p.click('#drone-play');self.assertTrue(p.locator('#capture').is_disabled());p.click('#stop-play');p.click('#stop');self.assertTrue(p.locator('#capture').is_disabled());self.assertEqual(p.evaluate('voiceFixture.stops'),1)
   p.evaluate('voiceFixture.deny=true');p.click('#start');p.wait_for_function("document.querySelector('#mic-status').textContent.includes('Fixture denied')");self.assertFalse(p.locator('#start').is_disabled());p.evaluate('voiceFixture.deny=false;voiceFixture.delay=true');p.click('#start');p.click('#stop');p.wait_for_function('voiceFixture.stops===2');self.assertIn('Microphone off',p.locator('#mic-status').inner_text());
   for mode in ['free','match','recall','home','direction','octave','melody','modal']:p.select_option('#mode',mode);self.assertTrue(p.locator('#task').inner_text())
   for w in (360,390,1280):p.set_viewport_size({'width':w,'height':900});self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w)
   self.assertEqual(errors,[]);b.close()
