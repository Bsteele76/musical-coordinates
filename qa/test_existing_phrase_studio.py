from pathlib import Path
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from functools import partial
import html
site=Path('/mnt/data/musical_coordinates_midi_import/docs')
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(site)))
Thread(target=server.serve_forever,daemon=True).start()
origin=f'http://127.0.0.1:{server.server_address[1]}'
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
  for viewport in [{'width':1440,'height':900},{'width':390,'height':844}]:
   page=browser.new_page(viewport=viewport,permissions=['clipboard-read','clipboard-write'])
   errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   planet_data=(site/'planet.html').read_text().replace('<body>','<body class="embedded">')
   workbench=(site/'coordinate_bridge.html').read_text().replace('src="planet.html?embed=1&amp;collection=4&amp;home=1"','srcdoc="'+html.escape(planet_data,quote=True)+'"')
   page.set_content(workbench,wait_until='domcontentloaded')
   page.locator('#studio-planet').wait_for()
   page.frame_locator('#studio-planet').locator('#keyName').wait_for(state='attached',timeout=12000)
   assert page.locator('.belt-item').count()==12
   assert page.locator('.torus-cell').count()==144
   assert page.locator('.g-fret').count()==78
   assert page.locator('.timeline-beat').count()==8
   assert 'opposite directions' in page.locator('#studio-description').inner_text()
   assert '4:1' in page.locator('#frame-text').inner_text()
   assert 'C3' in page.locator('#studio-voice-list').inner_text()
   assert 'E4' in page.locator('#studio-voice-list').inner_text()
   # frame synchronize to embedded 3D globe on initial loading
   assert page.frame_locator('#studio-planet').locator('#keyName').text_content()=='C4', page.frame_locator('#studio-planet').locator('#keyName').text_content()
   page.locator('#studio-next').click()
   assert 'Beat 2 of 8' in page.locator('#studio-now').inner_text()
   assert 'D3' in page.locator('#studio-voice-list').inner_text()
   assert 'D4' in page.locator('#studio-voice-list').inner_text()
   page.locator('#studio-prev').click()
   assert 'Beat 1 of 8' in page.locator('#studio-now').inner_text()
   # Source-independent 3 voice test
   page.locator('#studio-preset').select_option('three')
   assert page.locator('.studio-voice').count()==3
   page.locator('#studio-next').click()
   assert 'Beat 2 of 8' in page.locator('#studio-now').inner_text()
   assert '+2 semitones' in page.locator('#studio-voice-list').inner_text()
   page.locator('#studio-loop').uncheck()
   page.locator('#studio-sound').uncheck()
   # animation moves on wall clock, pause stops it
   page.locator('#studio-bpm').fill('170');page.locator('#studio-bpm').dispatch_event('input')
   page.locator('#studio-play').click()
   page.wait_for_timeout(850)
   assert 'Pause' in page.locator('#studio-play').inner_text(),page.locator('#studio-play').inner_text()
   beat=page.locator('#studio-now').inner_text()
   assert 'Beat 1' not in beat,beat
   page.locator('#studio-play').click()
   assert 'Play' in page.locator('#studio-play').inner_text()
   frozen=page.locator('#studio-now').inner_text()
   page.wait_for_timeout(520)
   assert page.locator('#studio-now').inner_text()==frozen
   page.locator('#studio-preset').select_option('home-drift')
   assert '4:6' in page.locator('#frame-text').inner_text()
   original=page.locator('.studio-voice').first.inner_text()
   page.locator('#studio-next').click();page.locator('#studio-next').click()
   assert '4:1' in page.locator('#frame-text').inner_text()
   assert page.locator('.studio-voice').first.inner_text().split(' · ')[1]==original.split(' · ')[1]
   page.locator('#studio-next').click();page.locator('#studio-next').click()
   assert '4:2' in page.locator('#frame-text').inner_text()
   # manual home change preserves actual note events
   old=page.locator('.studio-voice').first.inner_text()
   page.locator('#home').select_option('7')
   assert '4:7' in page.locator('#frame-text').inner_text()
   assert page.locator('.studio-voice').first.inner_text()==old
   # register changes pitch, independent of fixed addresses
   page.locator('#register').select_option('1')
   assert 'A4' in page.locator('.studio-voice').first.inner_text()
   # chromatic ocean example
   page.locator('#studio-preset').select_option('chromatic')
   page.locator('#studio-next').click();page.locator('#studio-next').click()
   assert 'ocean' in page.locator('#studio-voice-list').inner_text().lower()
   # same-coordinate clickable editor stays functional
   page.locator('.voice-choice[data-event="highEnd"]').click()
   page.locator('.g-fret').first.click()
   assert 'E4 → E4' in page.locator('#high-readout').inner_text()
   # body should not overflow because of SVG/controls
   w=page.evaluate('document.documentElement.scrollWidth')
   assert w<=viewport['width']+2,(viewport,w)
   assert not errors,(viewport,errors)
   if viewport['width']>800:page.screenshot(path='/mnt/data/musical_phrase_studio_desktop.png',full_page=True)
   else:page.screenshot(path='/mnt/data/musical_phrase_studio_mobile.png',full_page=True)
   print('PASS workbench',viewport,'studio, globe sync, timeline, 2/3 voices, home changes, register, animation, manual edit')
   page.close()
  page=browser.new_page(viewport={'width':1360,'height':900})
  errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
  page.set_content((site/'index.html').read_text(),wait_until='domcontentloaded')
  assert page.get_by_role('link',name='Animated voice leading',exact=True).get_attribute('href')=='coordinate_bridge.html#phrase-studio'
  page.locator('.tab[data-scene="distance"]').click()
  assert page.locator('.scene.active').get_attribute('id')=='distance'
  frame=page.frame_locator('#embedded-planet');frame.locator('#up1').wait_for(timeout=12000);old=frame.locator('#keyName').text_content();frame.locator('#up1').click();new=frame.locator('#keyName').text_content();assert old!=new
  assert not errs,errs
  print('PASS homepage links and legacy research + globe')
  browser.close()
finally:
 server.shutdown()
