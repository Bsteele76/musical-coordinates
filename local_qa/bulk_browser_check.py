from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'docs';QA=ROOT/'qa';QA.mkdir(exist_ok=True)
SCRIPTS=['translation_reader.js','notation_editor_core.js','musicxml_reader.js','midi_reader.js','score_to_tab_import.js','notation_editor_bulk.js','notation_editor_ui.js']
def html():
 s=(D/'notation_editor.html').read_text()
 for n in SCRIPTS:
  needle=f'<script src="{n}"></script>'
  assert needle in s,n
  s=s.replace(needle,'<script>'+ (D/n).read_text()+'</script>')
 return s
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,executable_path=which('chromium') or which('google-chrome'),args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1440,'height':920},accept_downloads=True)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(html(),wait_until='load')
 assert page.locator('#bulk-chord').count()==1
 # Select a full chord, copy, paste into next moment, check labels and no chord text overwrite.
 page.locator('#bulk-chord').click()
 assert '6 strings × 1 moment' in page.locator('#bulk-selection-status').inner_text()
 page.locator('#bulk-copy').click()
 assert 'Copied' in page.locator('#status').inner_text()
 page.locator('#bulk-range').click()
 # Use shift-click on selected chord to extend two columns; verify range.
 page.locator('button.tabcell[data-col="2"][data-string="4"]').click()
 assert '5 strings × 3 moments' in page.locator('#bulk-selection-status').inner_text(),page.locator('#bulk-selection-status').inner_text()
 # Select destination via standard inline editing then Escape, then paste original chord.
 page.locator('button.tabcell[data-col="2"][data-string="0"]').click()
 assert page.locator('input.cell-fret-input').count()==1
 page.locator('input.cell-fret-input').press('Escape')
 page.locator('#bulk-paste').click()
 assert page.locator('button.tabcell[data-col="2"][data-string="1"]').inner_text().startswith('8(')
 # Paste TSV with multiple rows/columns into frets, source unchanged elsewhere.
 page.locator('button.tabcell[data-col="0"][data-string="0"]').click()
 page.locator('input.cell-fret-input').press('Escape')
 page.locator('details.bulk-tsv summary').click()
 page.locator('#bulk-tsv-data').fill('2\t4\t6\n0\t1\t3')
 page.locator('#bulk-paste-tsv').click()
 assert page.locator('button.tabcell[data-col="2"][data-string="0"]').inner_text().startswith('6(')
 assert page.locator('button.tabcell[data-col="1"][data-string="1"]').inner_text().startswith('1(')
 # Undo, redo
 page.locator('#bulk-undo').click();assert page.locator('button.tabcell[data-col="2"][data-string="0"]').inner_text().strip()=='·'
 page.locator('#bulk-redo').click();assert page.locator('button.tabcell[data-col="2"][data-string="0"]').inner_text().startswith('6(')
 # select chord and duplicate full moment; show +1 moment
 page.locator('button.tabcell[data-col="0"][data-string="1"]').click();page.locator('input.cell-fret-input').press('Escape')
 page.locator('#bulk-chord').click()
 page.locator('#bulk-duplicate').click()
 assert '6 moments' in page.locator('#score-stats').inner_text()
 # insert 8 blank moments
 page.locator('#bulk-insert').click()
 assert '14 moments' in page.locator('#score-stats').inner_text()
 # point modes still work
 page.locator('[data-point-view="solfa"]').click()
 assert 'Fa' in page.locator('button.tabcell').all_inner_texts().__str__() or page.locator('button.tabcell .main').count()>0
 # editable cell after bulk
 c=page.locator('button.tabcell[data-col="0"][data-string="1"]');c.click();inp=page.locator('input.cell-fret-input');inp.fill('10');inp.press('Enter');assert '10(' in c.inner_text()
 # export JSON
 with page.expect_download() as dl:page.locator('#save-json').click()
 path=QA/'bulk_example.json';dl.value.save_as(str(path));assert 'paste-fret-block' in path.read_text()
 page.screenshot(path=str(QA/'bulk_desktop.png'),full_page=True)
 page.set_viewport_size({'width':390,'height':810})
 page.screenshot(path=str(QA/'bulk_mobile.png'),full_page=True)
 assert page.evaluate('document.documentElement.scrollWidth')<410
 assert not errors,errors
 print('PASS browser: selected-chord copy, shift-range, block paste, TSV paste, undo/redo, duplicate moments, insert 8, export JSON, mobile')
 browser.close()
