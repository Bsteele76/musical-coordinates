from pathlib import Path
import html
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from functools import partial

root=Path(__file__).resolve().parents[1]
site=root/'docs'
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(site)))
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_address[1]}'
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
  for w,h in [(1440,900),(390,844)]:
   page=browser.new_page(viewport={'width':w,'height':h})
   errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   planet=(site/'planet.html').read_text()
   workbench=(site/'coordinate_bridge.html').read_text().replace('<script src="midi_reader.js"></script>','<script>'+ (site/'midi_reader.js').read_text()+'</script>')
   workbench=workbench.replace('src="planet.html?embed=1&amp;collection=4&amp;home=1"','srcdoc="'+html.escape(planet,quote=True)+'"')
   page.set_content(workbench,wait_until='domcontentloaded')
   page.locator('#studio-planet').wait_for()
   page.frame_locator('#studio-planet').locator('#keyName').wait_for(timeout=20000)
   assert page.locator('.belt-item').count()==12
   assert page.locator('.torus-cell').count()==144
   assert page.locator('.g-fret').count()==78
   assert page.locator('.timeline-beat').count()==8
   assert page.locator('#midi-session').is_hidden()
   f=root/'sample_midi/two_parts_tempo_chords.mid'
   page.locator('#midi-import-file').set_input_files(str(f))
   page.locator('#midi-session').wait_for(state='visible')
   assert '4 sounding note events' in page.locator('#midi-stats').inner_text(),page.locator('#midi-stats').inner_text()
   assert page.locator('#studio-example-controls').is_hidden()
   assert page.locator('#studio-lesson-visuals').is_hidden()
   assert page.locator('#midi-parts input').count()==2
   assert page.locator('.studio-voice').count()==3,page.locator('#studio-voice-list').inner_text()
   assert 'C4' in page.locator('#studio-voice-list').inner_text()
   assert 'E4' in page.locator('#studio-voice-list').inner_text()
   assert 'C3' in page.locator('#studio-voice-list').inner_text()
   assert page.locator('#midi-total').inner_text()=='00:01.50'
   assert page.locator('#midi-roll rect').count()==4
   # Playback with the Web Audio synthesizer enabled.
   page.locator('#midi-play').click()
   page.wait_for_timeout(140)
   assert 'Pause MIDI' in page.locator('#midi-play').inner_text()
   page.locator('#midi-play').click()
   page.locator('#midi-reset').click()
   page.locator('#midi-forward').click()
   assert '00:00.50' in page.locator('#studio-now').inner_text()
   assert 'G4' in page.locator('#studio-voice-list').inner_text()
   assert page.locator('.studio-voice').count()==2
   page.locator('#midi-back').click()
   assert '00:00.00' in page.locator('#studio-now').inner_text()
   page.locator('#midi-position').fill('750')
   page.locator('#midi-position').dispatch_event('input')
   assert '00:01.12' in page.locator('#studio-now').inner_text(),page.locator('#studio-now').inner_text()
   page.locator('#home').select_option('6')
   assert '4:6' in page.locator('#studio-now').inner_text()
   assert 'G4' in page.locator('#studio-voice-list').inner_text()
   if w==1440:page.screenshot(path='/mnt/data/Musical_Coordinates_MIDI_Import_Live_Desktop.png',full_page=True)
   else:page.screenshot(path='/mnt/data/Musical_Coordinates_MIDI_Import_Live_Mobile.png',full_page=True)
   # Filter one MIDI part, all coordinates are recomputed
   page.locator('.midi-part input').nth(1).uncheck()
   assert page.locator('.studio-voice').count()==1
   assert 'G4' in page.locator('#studio-voice-list').inner_text()
   # Audio disabled: visual animation respects imported tempo/duration and speed.
   page.locator('#studio-sound').uncheck()
   page.locator('#midi-reset').click()
   page.locator('#midi-speed').select_option('2')
   page.locator('#midi-play').click()
   page.wait_for_timeout(360)
   assert 'Pause MIDI' in page.locator('#midi-play').inner_text()
   assert '00:00.00' not in page.locator('#studio-now').inner_text()
   page.locator('#midi-play').click()
   frozen=page.locator('#studio-now').inner_text()
   page.wait_for_timeout(230)
   assert frozen==page.locator('#studio-now').inner_text(),(frozen,page.locator('#studio-now').inner_text())
   # Selected collection moved, but same imported note stays sounding
   page.locator('#collection').select_option('8')
   assert '8:6' in page.locator('#studio-now').inner_text()
   # Malformed input surfaces an error and preserves the prior valid performance.
   page.locator('#midi-import-file').set_input_files({'name':'not_midi.mid','mimeType':'audio/midi','buffer':b'not a midi'})
   page.get_by_text('Could not import MIDI',exact=False).wait_for(timeout=7000)
   assert 'Could not import MIDI' in page.locator('#midi-import-status').inner_text()
   assert 'G4' in page.locator('#studio-voice-list').inner_text()
   # Return to the existing original teaching experience.
   page.locator('#midi-exit').click()
   assert page.locator('#midi-session').is_hidden()
   assert page.locator('#studio-example-controls').is_visible()
   assert page.locator('.timeline-beat').count()==8
   assert page.locator('.studio-voice').count()==2
   page.locator('#studio-preset').select_option('home-drift')
   page.locator('#studio-next').click();page.locator('#studio-next').click()
   assert '4:1' in page.locator('#studio-now').inner_text()
   assert not errors,(w,errors)
   assert page.evaluate('document.documentElement.scrollWidth')<=w+2
   if w==1440:page.screenshot(path='/mnt/data/Musical_Coordinates_MIDI_Import_Desktop.png',full_page=True)
   else:page.screenshot(path='/mnt/data/Musical_Coordinates_MIDI_Import_Mobile.png',full_page=True)
   print('PASS browser',w,h,'MIDI upload, metadata, concurrent notes, seek, parts, play/pause, modal home, legacy lessons, responsive')
   page.close()
  # Legacy research and homepage preserved.
  page=browser.new_page();errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
  page.set_content((site/'index.html').read_text(),wait_until='domcontentloaded');assert 'Import & play MIDI' in page.locator('.site-nav').inner_text()
  page.locator('.tab[data-scene="distance"]').click();assert page.locator('.scene.active').get_attribute('id')=='distance'
  assert not errs,errs
  page.close()
  browser.close()
finally:server.shutdown()
