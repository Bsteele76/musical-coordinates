# Local QA — Integration & Reliability Candidate 1

Test source: the browser/JavaScript code in the last published recording/capture website package, plus the incremental integrity check module and UI changes here. Runtime: Node 22.16, Python 3.13, Playwright Python 1.57, system Chromium.

- **Node model tests:** 17 defined; **16 passed, 1 skipped, 0 failed**. The skipped MusicXML test requires browser `DOMParser` and is covered by a Playwright user journey.
- **Chromium browser integration:** **7 passed, 0 failed**. Tested source-entry, instant model audit, reframe-only pitch stability, JSON saving/reopening, direct fret edit and undo/redo, copy/paste, MIDI and MusicXML imports, basic playback, step entry, homepage embedded editor.
- **Browser runtime variant:** Due to restrictions on loopback HTTP navigation in this container, local Playwright tests used `MC_SITE_FIXTURE_MODE=1` to inline the static HTML/JS. The GitHub Actions workflow uses a real HTTP server instead, so **that CI path remains to be confirmed by GitHub**.
- **JavaScript syntax:** checked `notation_integrity.js` and `notation_editor_ui.js` with Node `--check`.
- **Not yet run locally:** actual USB MIDI keyboard, external hosted GitHub Pages navigation, real microphone audio, Linux GitHub runner, and score-source transcription audit.

The **website artifact** is tested locally; the new GitHub Actions browser workflow and deployment are unverified until the user uploads the files.
