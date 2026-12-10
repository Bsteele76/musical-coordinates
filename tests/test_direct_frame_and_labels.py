"""Direct-frame editor tests with optional browser QA.

This module is imported by the repository's stdlib unittest discovery. Browser QA
must never require Playwright during that default Lean/Python CI workflow.
To run the full interactive browser checks intentionally, install Playwright and
Chromium, then set RUN_BROWSER_TESTS=1.
"""
from pathlib import Path
import os
import unittest
from shutil import which

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
QA = ROOT / 'qa'


def standalone_html():
    """Return a self-contained editor page for browser QA."""
    s = (DOCS / 'notation_editor.html').read_text(encoding='utf-8')
    for k in ['translation_reader.js', 'notation_editor_core.js', 'notation_editor_ui.js']:
        s = s.replace(f'<script src="{k}"></script>', '<script>' + (DOCS / k).read_text(encoding='utf-8') + '</script>')
    return s


class TestDirectFrameAndLabels(unittest.TestCase):
    def test_editor_sources_present(self):
        """Run in every CI job, without Playwright or browser dependencies."""
        needed = ('notation_editor.html', 'notation_editor_ui.js',
                  'notation_editor_core.js', 'translation_reader.js', 'index.html')
        for name in needed:
            with self.subTest(file=name):
                self.assertTrue((DOCS / name).is_file(), f'Missing docs/{name}')

    def test_direct_controls_wired_in_source(self):
        """Check critical control identifiers independently of browser QA."""
        ui = (DOCS / 'notation_editor_ui.js').read_text(encoding='utf-8')
        html = (DOCS / 'notation_editor.html').read_text(encoding='utf-8')
        for feature in ('frame-direct-row', 'data-point-view', 'inherit-btn'):
            with self.subTest(feature=feature):
                self.assertIn(feature, ui + html)
        for label in ('number', 'solfa', 'mode', 'symbol'):
            with self.subTest(label=label):
                self.assertIn(f'data-point-view="{label}"', html)

    @unittest.skipUnless(os.environ.get('RUN_BROWSER_TESTS') == '1',
                         'Playwright browser QA is optional; set RUN_BROWSER_TESTS=1 to opt in')
    def test_interactive_editor_with_playwright(self):
        """Interactive regression checks, intentionally outside default CI."""
        try:
            from playwright.sync_api import sync_playwright
        except ImportError as exc:
            self.fail(f'RUN_BROWSER_TESTS=1 requires installing playwright: {exc}')
        chrome = which('chromium') or which('google-chrome')
        if not chrome:
            self.fail('RUN_BROWSER_TESTS=1 requires chromium or google-chrome on PATH')
        QA.mkdir(exist_ok=True)
        with sync_playwright() as p:
         browser=p.chromium.launch(headless=True,executable_path=chrome,args=['--no-sandbox'])
         page=browser.new_page(viewport={'width':1450,'height':900},accept_downloads=True)
         errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
         page.set_content(standalone_html(),wait_until='load')
         assert page.locator('.frame-direct-row').count()==1
         assert page.locator('.frame-direct-row select').count()==10
         assert page.locator('[data-point-view]').count()==4
         cell=page.locator('button.tabcell[data-col="0"][data-string="1"]')
         assert '8(4)' in cell.inner_text()
         assert page.locator('.frame-direct-row select[aria-label="Moment 1 collection"]').input_value()=='4'
         assert page.locator('.frame-direct-row select[aria-label="Moment 2 collection"]').input_value()=='9'
         page.locator('[data-point-view="solfa"]').click()
         assert '8(Fa)' in cell.inner_text()
         page.locator('[data-point-view="mode"]').click()
         assert '8(Lydian)' in cell.inner_text()
         page.locator('[data-point-view="symbol"]').click()
         assert '8(F)' in cell.inner_text()
         # Export respects selected view and original event positions.
         assert '8(F)' in page.locator('#export-preview').inner_text()
         page.locator('[data-point-view="solfa"]').click()
         page.locator('select[aria-label="Moment 1 collection"]').select_option('9')
         assert '8(Do)' in cell.inner_text(),cell.inner_text()
         assert 'F 3' in page.locator('#selected-description').inner_text()
         assert page.locator('#status').inner_text().startswith('Moment 1 reframed to 9:4')
         assert page.locator('select[aria-label="Moment 1 collection"]').input_value()=='9'
         assert page.locator('select[aria-label="Moment 1 modal home"]').input_value()=='4'
         page.locator('select[aria-label="Moment 1 modal home"]').select_option('6')
         assert '8(Do)' in cell.inner_text()
         assert 'Frame 9:6' in page.locator('#selected-description').inner_text()
         assert 'F 3' in page.locator('#selected-description').inner_text()
         # Inherit returns to global 4:4, without pitch mutation.
         page.locator('.frame-direct-row button.inherit-btn').first.click()
         assert '8(Fa)' in cell.inner_text()
         assert page.locator('select[aria-label="Moment 1 collection"]').input_value()=='4'
         assert 'F 3' in page.locator('#selected-description').inner_text()
         # User-specific ocean example at collection C, pitch Bb2 on Bass2 fret 1.
         cell.click();page.locator('#note-fret').fill('1');page.locator('#save-note').click()
         assert '1(Li)' in cell.inner_text()
         page.locator('[data-point-view="number"]').click();assert '1(6.5)' in cell.inner_text()
         page.locator('[data-point-view="mode"]').click();assert '1(Li)' in cell.inner_text()
         page.locator('[data-point-view="symbol"]').click();assert '1(ab)' in cell.inner_text()
         assert '1(ab)' in page.locator('#export-preview').inner_text()
         # Note override wins over inline column ref change.
         page.locator('#note-frame-mode').select_option('explicit');page.locator('#note-collection').select_option('4');page.locator('#note-home').select_option('2');page.locator('#save-note').click()
         page.locator('select[aria-label="Moment 1 collection"]').select_option('9')
         assert '1(ab)' in cell.inner_text(),cell.inner_text()
         assert 'Frame 4:2' in page.locator('#selected-description').inner_text()
         # ensure editor JSON retains moment frame and event frame through save/open
         with page.expect_download(timeout=4000) as di:page.locator('#save-json').click()
         downloaded=QA/'direct_editor_test.coordinates.json';di.value.save_as(str(downloaded))
         payload=downloaded.read_text();assert '"collection": 9' in payload and '"home": 2' in payload
         page.screenshot(path=str(QA/'direct_frame_and_labels_desktop.png'),full_page=True)
         page.set_viewport_size({'width':390,'height':850})
         page.screenshot(path=str(QA/'direct_frame_and_labels_mobile.png'),full_page=True)
         assert page.evaluate('document.documentElement.scrollWidth') <= 400
         assert not errors,errors
         print('PASS standalone editor direct frames, label modes, ocean, inheritance, note override, JSON, mobile')
         # Homepage current buttons should still open embedded copy of the newly updated UI.
         page=browser.new_page(viewport={'width':1450,'height':1000});errors2=[];page.on('pageerror',lambda e:errors2.append(str(e)))
         page.set_content((DOCS/'index.html').read_text(),wait_until='domcontentloaded')
         page.locator('a[href="#notation-editor-inline"]').first.click()
         assert page.locator('#notation-editor-inline').is_visible()
         iframe=page.frame_locator('iframe[title="Editable Coordinate Notation Workbench"]')
         iframe.locator('[data-point-view="solfa"]').wait_for(timeout=15000)
         assert '8(4)' in iframe.locator('button.tabcell[data-col="0"][data-string="1"]').inner_text()
         iframe.locator('[data-point-view="solfa"]').click()
         assert '8(Fa)' in iframe.locator('button.tabcell[data-col="0"][data-string="1"]').inner_text()
         iframe.locator('select[aria-label="Moment 1 collection"]').select_option('9')
         assert '8(Do)' in iframe.locator('button.tabcell[data-col="0"][data-string="1"]').inner_text()
         assert not errors2,errors2
         print('PASS embedded homepage editor and direct navigation')
         browser.close()


if __name__ == '__main__':
    unittest.main()
