"""End-to-end user journeys. Run ONLY from the dedicated browser workflow.

Requires: pip install playwright==1.57.0 && python -m playwright install chromium
Then run: python -m http.server 8765 --directory docs (in background)
          MC_SITE_URL=http://127.0.0.1:8765 python -m unittest discover -s integration/browser -v
No network / hosted account / physical MIDI device needed.
"""
import json
import os
import unittest
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = os.environ.get('MC_SITE_URL', 'http://127.0.0.1:8765').rstrip('/')
ROOT = Path(__file__).resolve().parents[2]

class EditorWorkflows(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._pw = sync_playwright().start()
        cls.browser = cls._pw.chromium.launch(headless=True, executable_path=os.environ.get('MC_CHROMIUM_EXECUTABLE') or None, args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls._pw.stop()

    def setUp(self):
        self.context = self.browser.new_context(viewport={'width':1350, 'height':900}, accept_downloads=True)
        self.page = self.context.new_page()
        self.errors = []
        self.page.on('pageerror', lambda error: self.errors.append(str(error)))
    def tearDown(self):
        if self.errors:
            self.fail('Browser JavaScript errors: ' + '; '.join(self.errors[:4]))
        self.context.close()

    def local_editor_html(self):
        import html
        source=(ROOT/'docs/notation_editor.html').read_text(encoding='utf8')
        modules=['translation_reader.js','notation_editor_core.js','musicxml_reader.js',
                 'midi_reader.js','score_to_tab_import.js','notation_editor_bulk.js',
                 'notation_editor_performance.js','notation_editor_performance_ui.js',
                 'notation_editor_capture_core.js','notation_editor_capture_ui.js',
                 'notation_integrity.js','notation_editor_ui.js']
        for name in modules:
            marker=f'<script src="{name}"></script>'
            assert source.count(marker)==1, name
            source=source.replace(marker,'<script>'+ (ROOT/'docs'/name).read_text(encoding='utf8')+'</script>')
        globe=(ROOT/'docs/planet.html').read_text(encoding='utf8')
        source=source.replace('src="planet.html?embed=1&amp;collection=4&amp;home=4"',
                              'srcdoc="'+html.escape(globe, quote=True)+'"')
        return source

    def open_editor(self):
        if os.environ.get('MC_SITE_FIXTURE_MODE') == '1':
            self.page.set_content(self.local_editor_html(), wait_until='domcontentloaded')
        else:
            self.page.goto(BASE+'/notation_editor.html', wait_until='domcontentloaded')
        self.page.locator('button.tabcell[data-col="0"][data-string="1"]').wait_for(timeout=15000)
        self.assertEqual(self.page.locator('#mc-belt .mc-slot').count(),12)
        self.assertEqual(self.page.locator('#mc-torus .mc-torus-cell').count(),144)

    def get_document(self):
        with self.page.expect_download(timeout=12000) as info:
            self.page.locator('#save-json').click()
        return json.loads(info.value.path().read_text(encoding='utf8'))

    def test_01_controls_and_reframe_preserve_played_music(self):
        self.open_editor()
        self.page.locator('#run-score-integrity').click()
        result=self.page.locator('#score-integrity-result').inner_text()
        self.assertIn('Model check passed', result)
        self.assertIn('Source-score transcription not audited', result)
        original=self.get_document()
        self.page.locator('select[aria-label="Moment 1 collection"]').select_option('9')
        self.page.locator('[data-point-view="solfa"]').click()
        self.assertIn('8(Do)',self.page.locator('button.tabcell[data-col="0"][data-string="1"]').inner_text())
        after=self.get_document()
        self.assertEqual([(c['beat'], [(n['string'],n['fret'],n['duration']) for n in c['notes']]) for c in original['columns']],
                         [(c['beat'], [(n['string'],n['fret'],n['duration']) for n in c['notes']]) for c in after['columns']])
        self.assertEqual(after['columns'][0]['frame']['collection'],9)
        self.page.locator('#run-score-integrity').click()
        self.assertIn('Model check passed',self.page.locator('#score-integrity-result').inner_text())

    def test_02_direct_entry_undo_save_and_reopen(self):
        self.open_editor()
        before=self.get_document()
        cell=self.page.locator('button.tabcell[data-col="0"][data-string="1"]')
        cell.click()
        entry=self.page.locator('input.cell-fret-input')
        entry.fill('10')
        entry.press('Enter')
        edited=self.get_document()
        self.assertEqual(next(n['fret'] for n in edited['columns'][0]['notes'] if n['string']==1),10)
        self.page.locator('#bulk-undo').click()
        undid=self.get_document()
        self.assertEqual(next(n['fret'] for n in undid['columns'][0]['notes'] if n['string']==1),8)
        self.page.locator('#bulk-redo').click()
        restored=self.get_document()
        self.assertEqual(next(n['fret'] for n in restored['columns'][0]['notes'] if n['string']==1),10)
        json_bytes=json.dumps(restored,ensure_ascii=False).encode('utf-8')
        self.page.locator('#import-json').set_input_files({'name':'saved.coordinates.json','mimeType':'application/json','buffer':json_bytes})
        self.page.wait_for_function("document.querySelector('#status')?.textContent?.includes('Opened saved.coordinates.json')",timeout=10000)
        reopened=self.get_document()
        self.assertEqual(reopened,restored)
        self.assertNotEqual(before,restored)

    def test_03_bulk_copy_paste_and_reject_invalid_data(self):
        self.open_editor()
        self.page.locator('button.tabcell[data-col="0"][data-string="1"]').click()
        self.page.locator('input.cell-fret-input').press('Escape')
        self.page.locator('#bulk-chord').click()
        self.page.locator('#bulk-copy').click()
        self.page.locator('button.tabcell[data-col="4"][data-string="0"]').click()
        self.page.locator('input.cell-fret-input').press('Escape')
        self.page.locator('#bulk-paste').click()
        self.assertIn('Pasted',self.page.locator('#status').inner_text())
        pasted=self.get_document()
        for n in pasted['columns'][0]['notes']:
            matched=[z for z in pasted['columns'][4]['notes'] if z['string']==n['string']]
            self.assertEqual(len(matched),1)
            self.assertEqual(matched[0]['fret'],n['fret'])
        self.page.locator('#run-score-integrity').click()
        self.assertIn('Model check passed',self.page.locator('#score-integrity-result').inner_text())

    def test_04_musicxml_import_playback_and_json(self):
        self.open_editor()
        score=ROOT/'docs/examples/sample_two_voice.musicxml'
        self.page.locator('#performance-file').set_input_files(str(score))
        self.page.locator('#performance-import-panel').wait_for(state='visible',timeout=13000)
        self.page.locator('#performance-import').click()
        self.assertIn('source',self.get_document()['columns'][0]['notes'][0])
        self.page.locator('#run-score-integrity').click()
        self.assertIn('Model check passed',self.page.locator('#score-integrity-result').inner_text())
        self.page.locator('#mc-sound').uncheck()
        self.page.locator('#mc-play').click()
        self.assertIn('Pause',self.page.locator('#mc-play').inner_text())
        self.page.locator('#mc-play').click()
        self.assertIn('Play',self.page.locator('#mc-play').inner_text())

    def test_05_midi_import_then_reframe_preserves_source_pitches(self):
        self.open_editor()
        score=ROOT/'docs/examples/two_parts_tempo_chords.mid'
        self.page.locator('#performance-file').set_input_files(str(score))
        self.page.locator('#performance-import-panel').wait_for(state='visible',timeout=13000)
        self.page.locator('#performance-import').click()
        before=self.get_document()
        self.page.locator('#global-collection').select_option('10')
        self.page.locator('#global-home').select_option('7')
        self.page.locator('#apply-frame').click()
        after=self.get_document()
        self.assertEqual([[c['beat'],[(n['string'],n['fret'],n['duration']) for n in c['notes']]] for c in before['columns']],
                         [[c['beat'],[(n['string'],n['fret'],n['duration']) for n in c['notes']]] for c in after['columns']])
        self.page.locator('#run-score-integrity').click()
        self.assertIn('Model check passed',self.page.locator('#score-integrity-result').inner_text())

    def test_06_step_entry_and_playback(self):
        self.open_editor()
        self.page.locator('#capture-keys [data-pitch="60"]').click()
        self.page.locator('#capture-keys [data-pitch="64"]').click()
        self.page.locator('#capture-place-step').click()
        self.assertIn('Inserted',self.page.locator('#capture-status').inner_text())
        after=self.get_document()
        self.assertTrue(any(n.get('source',{}).get('format')=='step-entry' for c in after['columns'] for n in c['notes']))
        self.page.locator('#mc-sound').uncheck()
        self.page.locator('#mc-audition').click()
        self.assertIn('Audition',self.page.locator('#mc-play-status').inner_text())

    def test_07_historical_laboratory_embedded_workbench_and_navigation(self):
        if os.environ.get('MC_SITE_FIXTURE_MODE') == '1':
            self.page.set_content((ROOT/'docs/labs.html').read_text(encoding='utf8'),wait_until='domcontentloaded')
        else:
            self.page.goto(BASE+'/labs.html',wait_until='domcontentloaded')
        self.page.locator('a[href="#notation-editor-inline"]').first.click()
        frame=self.page.frame_locator('iframe[title="Editable Coordinate Notation Workbench"]')
        frame.locator('#run-score-integrity').wait_for(timeout=30000)
        frame.locator('#run-score-integrity').click()
        self.assertIn('Model check passed',frame.locator('#score-integrity-result').inner_text())
        frame.locator('#mc-next').click()
        self.assertIn('Beat 1.00',frame.locator('#mc-readout').inner_text())
        self.assertTrue(self.page.locator('a[href="#translator-inline"]').count()>0)

if __name__=='__main__':
    unittest.main(verbosity=2)
