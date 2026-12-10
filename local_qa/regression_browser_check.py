from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright, expect
BASE=Path(__file__).resolve().parents[1]; D=BASE/'docs'; QA=BASE/'qa'; QA.mkdir(exist_ok=True)
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,executable_path=which('chromium') or which('google-chrome'),args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1420,'height':900},accept_downloads=True)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 html=(D/'notation_editor.html').read_text()
 for n in ['translation_reader.js','notation_editor_core.js','musicxml_reader.js','midi_reader.js','score_to_tab_import.js','notation_editor_bulk.js','notation_editor_ui.js']:
  html=html.replace(f'<script src="{n}"></script>','<script>'+ (D/n).read_text()+'</script>')
 page.set_content(html,wait_until='load')
 assert page.locator('.frame-direct-row').count()==1
 cell=page.locator('button.tabcell[data-col="0"][data-string="1"]')
 assert '8(4)' in cell.inner_text(),cell.inner_text()
 cell.click();i=page.locator('input.cell-fret-input');assert i.count()==1;i.fill('10');i.press('Enter')
 assert '10(' in cell.inner_text(),cell.inner_text()
 assert 'G3' in page.locator('#selected-description').inner_text() or 'G 3' in page.locator('#selected-description').inner_text()
 cell.click();i=page.locator('input.cell-fret-input');i.fill('');i.press('Enter');assert '·' in cell.inner_text()
 cell.click();i=page.locator('input.cell-fret-input');i.fill('8');i.press('Tab');assert page.locator('input.cell-fret-input').count()==1
 # close navigation input, and confirm core label changes
 page.locator('input.cell-fret-input').press('Escape')
 page.locator('[data-point-view="solfa"]').click();assert '8(Fa)' in cell.inner_text()
 page.locator('select[aria-label="Moment 1 collection"]').select_option('9');assert '8(Do)' in cell.inner_text()
 # Import sample MusicXML through built-in upload flow, groups and selected excerpt.
 page.locator('#performance-file').set_input_files(str(D/'examples/sample_two_voice.musicxml'))
 expect(page.locator('#performance-import-panel')).to_be_visible(timeout=10000)
 assert page.locator('.performance-group').count()>=2
 # Only first part to avoid ambiguous overlaps in the full two-voice engraving
 groups=page.locator('.performance-group')
 for j in range(groups.count()):groups.nth(j).uncheck() if j else None
 page.locator('#performance-count').fill('4');page.locator('#performance-import').click()
 status=page.locator('#status').inner_text();assert 'Import' in status or 'source' in status.lower(),status
 assert page.locator('#score-stats').inner_text().find('moments')>=0
 assert page.locator('button.tabcell .main').count()>=6
 # Edit notes AFTER importing the score
 target=page.locator('button.tabcell[data-col="0"]:not(.empty)').first
 target.click();inp=page.locator('input.cell-fret-input');inp.fill('5');inp.press('Enter')
 assert page.locator('#status').inner_text().find('fret 5 saved')>=0
 # Other positions: select a source note, test a physically valid alternative if one exists.
 alt=page.locator('#fingering-choices button:not([disabled])')
 if alt.count():
  before=page.locator('#selected-description').inner_text();alt.first.click();after=page.locator('#selected-description').inner_text()
  assert before.split('MIDI ')[1].split(')')[0]==after.split('MIDI ')[1].split(')')[0],(before,after)
 page.screenshot(path=str(QA/'editor_direct_entry_desktop.png'),full_page=True)
 with page.expect_download() as di:page.locator('#save-json').click()
 output=QA/'imported_editable_example.json';di.value.save_as(str(output));assert 'importInfo' in output.read_text()
 # MIDI import, entire test snippet
 page.locator('#performance-file').set_input_files(str(D/'examples/two_parts_tempo_chords.mid'))
 page.locator('#performance-import').click()
 assert 'Imported' in page.locator('#status').inner_text() or 'Source excerpt' in page.locator('#status').inner_text(),page.locator('#status').inner_text()
 page.set_viewport_size({'width':390,'height':860});page.screenshot(path=str(QA/'editor_direct_entry_mobile.png'),full_page=True)
 assert page.evaluate('document.documentElement.scrollWidth')<=405
 assert not errors,errors
 print('PASS standalone editor direct cell editing, keyboard, MusicXML, MIDI, alternatives, JSON, mobile')
 # Test embedded homepage version independently
 page=browser.new_page(viewport={'width':1320,'height':850});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((D/'index.html').read_text(),wait_until='domcontentloaded')
 page.locator('a[href="#notation-editor-inline"]').first.click()
 iframe=page.frame_locator('iframe[title="Editable Coordinate Notation Workbench"]')
 iframe.locator('button.tabcell[data-col="0"][data-string="1"]').click()
 inp=iframe.locator('input.cell-fret-input');inp.fill('11');inp.press('Enter')
 assert '11(' in iframe.locator('button.tabcell[data-col="0"][data-string="1"]').inner_text()
 iframe.locator('#performance-file').set_input_files(str(D/'examples/two_parts_tempo_chords.mid'))
 expect(iframe.locator('#performance-import-panel')).to_be_visible(timeout=10000)
 iframe.locator('#performance-import').click()
 assert 'Imported' in iframe.locator('#status').inner_text(),iframe.locator('#status').inner_text()
 assert not errors,errors
 print('PASS embedded homepage editor direct entry + MIDI import')
 browser.close()
