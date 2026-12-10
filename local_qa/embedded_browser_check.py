from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parents[1]/'docs'
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,executable_path=which('chromium') or which('google-chrome'),args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1380,'height':850},accept_downloads=True)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((D/'index.html').read_text(),wait_until='domcontentloaded')
 page.locator('a[href="#notation-editor-inline"]').first.click()
 iframe=page.frame_locator('iframe[title="Editable Coordinate Notation Workbench"]')
 assert iframe.locator('#bulk-chord').count()==1
 iframe.locator('button.tabcell[data-col="0"][data-string="1"]').click()
 iframe.locator('input.cell-fret-input').press('Escape')
 iframe.locator('#bulk-chord').click()
 iframe.locator('#bulk-copy').click()
 iframe.locator('button.tabcell[data-col="3"][data-string="0"]').click()
 iframe.locator('input.cell-fret-input').press('Escape')
 iframe.locator('#bulk-paste').click()
 assert iframe.locator('button.tabcell[data-col="3"][data-string="1"]').inner_text().startswith('8(')
 iframe.locator('#bulk-undo').click()
 assert '8(' not in iframe.locator('button.tabcell[data-col="3"][data-string="1"]').inner_text()
 iframe.locator('#bulk-redo').click()
 assert '8(' in iframe.locator('button.tabcell[data-col="3"][data-string="1"]').inner_text()
 # Old import and editor functionality still work after bulk edits.
 iframe.locator('#performance-file').set_input_files(str(D/'examples/two_parts_tempo_chords.mid'))
 assert iframe.locator('#performance-import-panel').is_visible()
 iframe.locator('#performance-import').click()
 assert 'Imported' in iframe.locator('#status').inner_text()
 assert not errors,errors
 print('PASS embedded homepage: block copy/paste, undo/redo, MIDI import')
 b.close()
