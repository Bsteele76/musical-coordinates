import html
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'docs';QA=ROOT/'qa'
def inline_editor():
  h=(DOCS/'notation_editor.html').read_text()
  names=['translation_reader.js','notation_editor_core.js','musicxml_reader.js','midi_reader.js','score_to_tab_import.js','notation_editor_bulk.js','notation_editor_performance.js','notation_editor_performance_ui.js','notation_editor_ui.js']
  for n in names:
    h=h.replace(f'<script src="{n}"></script>','<script>'+(DOCS/n).read_text()+'</script>')
  # Create the real globe as a self-contained srcdoc, since navigation to local files is restricted in this browser.
  globe=(DOCS/'planet.html').read_text().replace('<body>','<body class="embedded">',1)
  h=h.replace('src="planet.html?embed=1&amp;collection=4&amp;home=4"', 'srcdoc="'+html.escape(globe,quote=True)+'"')
  return h
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
  page=browser.new_page(viewport={'width':1460,'height':980},accept_downloads=True)
  errs=[]
  page.on('pageerror',lambda e:errs.append(str(e)))
  page.set_content(inline_editor(),wait_until='load')
  page.locator('#mc-live-notes .mc-live-note').first.wait_for(timeout=10000)
  assert page.locator('#mc-live-notes .mc-live-note').count()==3
  assert page.locator('#mc-torus .mc-torus-cell').count()==144
  assert page.locator('#mc-belt .mc-slot').count()==12
  assert page.locator('#mc-fretboard .mc-fret-cell').count()==14+6*13
  assert '4:4' in page.locator('#mc-current-frame').inner_text()
  # Actual playable fret source and physical note highlight
  assert page.locator('#mc-fretboard .played').count()==3
  assert page.locator('#mc-globe').count()==1
  page.locator('#mc-sound').uncheck()
  page.locator('#mc-play').click()
  assert 'Pause' in page.locator('#mc-play').inner_text()
  # A frame-only edit must not pause playback or retune existing MIDI notes.
  page.locator('select[aria-label="Moment 1 collection"]').select_option('9')
  assert 'Pause' in page.locator('#mc-play').inner_text()
  page.locator('select[aria-label="Moment 1 collection"]').select_option('4')
  assert 'Pause' in page.locator('#mc-play').inner_text()
  page.wait_for_timeout(750)
  beat=page.locator('#mc-readout').inner_text();assert float(beat.split()[1])>0.7,beat
  page.locator('#mc-play').click()
  assert 'Play' in page.locator('#mc-play').inner_text()
  # Seek to beat 0, edit a note in score, check exact pitch and live view
  page.locator('#mc-stop').click()
  page.locator('#mc-play').click()
  assert 'Pause' in page.locator('#mc-play').inner_text()
  page.locator('button.tabcell[data-col="0"][data-string="1"]').click()
  inp=page.locator('input.cell-fret-input')
  inp.fill('10');inp.press('Enter')
  assert 'Play' in page.locator('#mc-play').inner_text(), 'Pitch edits must stop stale playback'
  assert '10(' in page.locator('button.tabcell[data-col="0"][data-string="1"]').inner_text()
  assert 'G 3' in page.locator('#mc-live-notes').inner_text(),page.locator('#mc-live-notes').inner_text()
  # Reframe the moment and observe no fret changes
  fr=page.locator('.frame-direct-row').locator('td').first
  fr.locator('select').nth(0).select_option('9')
  assert '9:4' in page.locator('#mc-current-frame').inner_text()
  assert '10(' in page.locator('button.tabcell[data-col="0"][data-string="1"]').inner_text()
  page.locator('button.tabcell[data-col="0"][data-string="1"]').click()
  page.locator('input.cell-fret-input').fill('8');page.locator('input.cell-fret-input').press('Enter')
  page.locator('[data-point-view="solfa"]').click()
  assert '8(Do)' in page.locator('button.tabcell[data-col="0"][data-string="1"]').inner_text()
  assert 'F 3' in page.locator('#mc-live-notes').inner_text()
  # Audition changes: turn audio on with an explicit click and ensure no JS error.
  page.locator('#mc-sound').check()
  page.locator('#mc-audition').click()
  assert 'Audition' in page.locator('#mc-play-status').inner_text()
  # Longer note duration persists across beat seek; use note inspector
  page.locator('button.tabcell[data-col="0"][data-string="1"]').click()
  page.locator('input.cell-fret-input').press('Escape')
  page.locator('#note-duration').fill('2.5')
  page.locator('#save-note').click()
  page.locator('#mc-scrub').fill('300');page.locator('#mc-scrub').dispatch_event('input')
  assert 'F 3' in page.locator('#mc-live-notes').inner_text()
  # Score is editable and still exportable
  with page.expect_download() as d:
   page.locator('#save-json').click()
  path=QA/'playback_saved_example.json';d.value.save_as(str(path))
  assert 'duration' in path.read_text()
  page.locator('#mc-stop').click()
  page.screenshot(path=str(QA/'editor_synced_performance_desktop.png'),full_page=True)
  page.locator('#coordinate-performance').screenshot(path=str(QA/'performance_dock_preview.png'))
  page.set_viewport_size({'width':390,'height':850})
  page.screenshot(path=str(QA/'editor_synced_performance_mobile.png'),full_page=True)
  assert page.evaluate('document.documentElement.scrollWidth')<=410
  assert not errs,errs
  # Homepage embeds the identical new editor with working playback.
  home=browser.new_page(viewport={'width':1390,'height':900})
  homeErr=[];home.on('pageerror',lambda e:homeErr.append(str(e)))
  home.set_content((DOCS/'index.html').read_text(),wait_until='domcontentloaded')
  home.locator('a[href="#notation-editor-inline"]').first.click()
  frame=home.frame_locator('iframe[title="Editable Coordinate Notation Workbench"]')
  frame.locator('#mc-play').wait_for(timeout=20000)
  assert frame.locator('#mc-torus .mc-torus-cell').count()==144
  frame.locator('#mc-sound').uncheck()
  frame.locator('#mc-next').click()
  assert 'Beat 1.00' in frame.locator('#mc-readout').inner_text()
  frame.locator('#mc-audition').click()
  assert 'Audition' in frame.locator('#mc-play-status').inner_text()
  assert not homeErr,homeErr
  print('PASS: standalone and homepage embedded synced playback, exact-pitch edits, frame-only changes, sustained notes, sound audition, JSON export, desktop/mobile')
  browser.close()
finally:
 pass
