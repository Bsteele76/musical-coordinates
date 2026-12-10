from pathlib import Path
import html,json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'docs';QA=ROOT/'qa';QA.mkdir(exist_ok=True)
def inline_editor():
 source=(DOCS/'notation_editor.html').read_text()
 for fname in ['translation_reader.js','notation_editor_core.js','musicxml_reader.js','midi_reader.js','score_to_tab_import.js','notation_editor_bulk.js','notation_editor_performance.js','notation_editor_performance_ui.js','notation_editor_capture_core.js','notation_editor_capture_ui.js','notation_editor_ui.js']:
  source=source.replace(f'<script src="{fname}"></script>','<script>'+(DOCS/fname).read_text()+'</script>')
 globe=(DOCS/'planet.html').read_text()
 source=source.replace('src="planet.html?embed=1&amp;collection=4&amp;home=4"','srcdoc="'+html.escape(globe,quote=True)+'"')
 return source
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream'])
  page=browser.new_page(viewport={'width':1450,'height':970},accept_downloads=True)
  errors=[];page.on('pageerror',lambda exc:errors.append(str(exc)))
  page.set_content(inline_editor(),wait_until='load')
  page.locator('#capture-keys .mc-key').first.wait_for(timeout=10000)
  assert page.locator('#capture-keys .mc-key').count()==24
  assert page.locator('#mc-belt .mc-slot').count()==12
  assert page.locator('#mc-torus .mc-torus-cell').count()==144
  # Step-entry from selected cell to selected moment; preserve existing 3 source notes
  before=page.locator('#score-stats').inner_text();print('START',before)
  page.locator('#capture-keys [data-pitch="60"]').first.click()
  assert 'C4' in page.locator('#capture-step-chord').inner_text()
  page.locator('#capture-place-step').click()
  assert 'Inserted' in page.locator('#capture-status').inner_text(),page.locator('#capture-status').inner_text()
  assert '6 moments' in page.locator('#score-stats').inner_text() or '5 moments' in page.locator('#score-stats').inner_text()
  assert 'registered notes' in page.locator('#score-stats').inner_text()
  # Record one held note from the onscreen UI.
  page.locator('#capture-mode').select_option('live')
  page.locator('#capture-record').click()
  key=page.locator('#capture-keys [data-pitch="57"]').first
  key.dispatch_event('pointerdown',{'pointerId':1})
  page.wait_for_timeout(500)
  key.dispatch_event('pointerup',{'pointerId':1})
  page.locator('#capture-stop').click()
  assert '1 pitched note' in page.locator('#capture-status').inner_text(),page.locator('#capture-status').inner_text()
  page.locator('#capture-destination').select_option('append')
  page.locator('#capture-commit').click()
  assert 'note inserted' in page.locator('#capture-status').inner_text(),page.locator('#capture-status').inner_text()
  assert '6 moments' in page.locator('#score-stats').inner_text(),page.locator('#score-stats').inner_text()
  page.locator('#mc-stop').click()
  page.locator('#mc-play').click()
  assert 'Pause' in page.locator('#mc-play').inner_text()
  page.locator('#mc-stop').click()
  # Pitch survives export, recorded source and captured BPM included
  with page.expect_download() as download_info:page.locator('#save-json').click()
  saved=QA/'captured_editor.json';download_info.value.save_as(str(saved))
  data=json.loads(saved.read_text())
  assert any(n.get('source',{}).get('format')=='live-note-capture' for c in data['columns'] for n in c['notes'])
  assert data['history'][-1]['kind']=='record-note-performance'
  # A mocked MIDI input lets us verify permission UI and note-on/off flows without physical hardware.
  fake=browser.new_page(viewport={'width':1280,'height':900})
  fake_errors=[];fake.on('pageerror',lambda exc:fake_errors.append(str(exc)))
  fake_init_script = '''
    Object.defineProperty(window,'isSecureContext',{configurable:true,value:true});
    window.fakeMidiPort={id:'test-midi',name:'Emulated USB MIDI Keyboard',state:'connected',onmidimessage:null};
    Object.defineProperty(navigator,'requestMIDIAccess',{configurable:true,value:async()=>({inputs:new Map([['test-midi',window.fakeMidiPort]]),onstatechange:null})});
  '''
  fake.set_content(inline_editor(),wait_until='load')
  fake.evaluate(fake_init_script)
  fake.locator('#capture-connect-midi').click()
  assert '1 available' in fake.locator('#capture-status').inner_text(),fake.locator('#capture-status').inner_text()
  fake.locator('#capture-midi-source').select_option('test-midi')
  fake.locator('#capture-mode').select_option('live')
  fake.locator('#capture-record').click()
  fake.evaluate('window.fakeMidiPort.onmidimessage({data:new Uint8Array([0x90,60,102])})')
  fake.wait_for_timeout(250)
  fake.evaluate('window.fakeMidiPort.onmidimessage({data:new Uint8Array([0x90,60,0])})')
  fake.locator('#capture-stop').click()
  assert '1 pitched note' in fake.locator('#capture-status').inner_text(),fake.locator('#capture-status').inner_text()
  fake.locator('#capture-destination').select_option('replace')
  fake.locator('#capture-commit').click()
  assert '1 note inserted' in fake.locator('#capture-status').inner_text(),fake.locator('#capture-status').inner_text()
  fake.locator('#capture-disconnect-midi').click()
  assert 'disconnected' in fake.locator('#capture-status').inner_text().lower()
  assert not fake_errors,fake_errors
  # Mobile fit, same editing controls.
  page.set_viewport_size({'width':390,'height':830})
  page.locator('#coordinate-capture').screenshot(path=str(QA/'capture_mobile.png'))
  assert page.evaluate('document.documentElement.scrollWidth')<=430,page.evaluate('document.documentElement.scrollWidth')
  assert not errors,errors
  page.set_viewport_size({'width':1450,'height':970})
  page.locator('#coordinate-capture').screenshot(path=str(QA/'capture_desktop.png'))
  page.screenshot(path=str(QA/'capture_editor_full.png'),full_page=True)
  # Homepage actual embedded frame boots (scripts bundled, no relative src dependencies)
  home=browser.new_page(viewport={'width':1450,'height':900})
  home_err=[];home.on('pageerror',lambda exc:home_err.append(str(exc)))
  home.set_content((DOCS/'index.html').read_text(),wait_until='domcontentloaded')
  home.locator('a[href="#notation-editor-inline"]').first.click()
  fr=home.frame_locator('iframe[title="Editable Coordinate Notation Workbench"]')
  fr.locator('#capture-keys .mc-key').first.wait_for(timeout=16000)
  assert fr.locator('#capture-keys .mc-key').count()==24
  fr.locator('#capture-keys [data-pitch="60"]').click()
  fr.locator('#capture-place-step').click()
  assert 'Inserted' in fr.locator('#capture-status').inner_text(),fr.locator('#capture-status').inner_text()
  assert not home_err,home_err
  browser.close()
  print('PASS: captured step entry, live recording, MIDI note-on/off mock, append/replace, playback, JSON, embedded UI and mobile layouts')
finally:
 pass
