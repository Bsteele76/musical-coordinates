# Local QA — synchronized score playback

**Result: passed locally; GitHub verification pending.**

- JavaScript `node --check` on the new playback modules and modified editor UI: passed.
- New pure Node playback-model checks (timeline onsets/durations, held notes, active note selection, column and frame lookup, guitar positions, x+1/y+5 torus mapping, identity under reframe, note change): passed.
- Existing editor core, 11 bulk-edit tests, score-to-guitar conversion tests, translator tests: passed.
- Previous spreadsheet browser regression: passed.
- Previous standalone and embedded editor regression with MIDI/MusicXML import, JSON export, alternate fingerings, copy/paste, undo/redo: passed.
- New local Chromium/Playwright browser test: passed for play/pause, beat advance, frame change *without* stopping playback, pitch change *stopping* stale playback, fret edit, chord audition with sound, held note through the following moment, point-label change, new belt/torus/fretboard, and JSON export.
- Homepage embedded editor: the new player loaded, step and chord-audition worked.
- Mobile layout (390 px width): passed; no page-wide horizontal overflow.
- Preview screenshot: `Musical_Coordinates_Synchronized_Performance_Preview.png` (distributed separately).

**Limitations:** The local browser environment restricts file and localhost navigation, so the standalone editor and embedded homepage editor were tested from self-contained HTML with scripts inlined. For the globe preview, the actual `planet.html` source was supplied as an embedded document with its existing compact display class; the website production path is `planet.html?embed=1`. The user should verify this URL in the deployed site. Browser tests are intentionally outside GitHub's Python discovery tree.
