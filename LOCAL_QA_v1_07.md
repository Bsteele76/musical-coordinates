# Local QA — v1.07

Baseline: reconstructed local v1.06 repository; all 14 files in the supplied v1.06 update ZIP matched byte-for-byte. Of 1,110 inventoried existing files (excluding Python caches), 1,107 remain unchanged; only README.md, docs/index.html and docs/research/index.html changed. No Lean declarations added or existing formal modules changed.

Results:
- `node --test integration/model/*.test.js`: 120 passed, 1 existing conditional skip, 0 failures (7 new tests). New finite cases include 2,401 signed path pairs, 1,875 transformation parameter combinations, 180 playback alignment/band/tempo combinations and 960 capture alignment/band/channel combinations.
- 28 targeted platform integrity tests (v1.00 through v1.07) passed, including 3 new tests.
- Chromium fixture-mode tests: new melody test and previous MIDI test passed; manual editing, comparison snapshot, octave transform, undo, foreground home retention, playback scheduling, simulated MIDI key timing, overlap rejection, cancellation, permission denial and phone/desktop widths covered. No physical MIDI device was connected. Audio audibility and actual latency not measured.
- Static audit: 72 HTML pages, 1,030 local references, 146 HTML fragment occurrences; zero missing targets, invalid fragments or duplicate IDs. External and dynamic URLs not audited.
- `python tests/check_proof_holes.py`: passed.
- Initial tests used exact floating-point equality and negative-zero equality; these assertions were corrected. A browser fixture initially retained half-beat duration for the next note; test explicitly sets the intended duration. No remaining failures in targeted checks.

Run `python -m unittest discover -s tests -p 'test_melody_geography_v1_07.py' -v` and `node --test integration/model/melody-geography.test.js` to reproduce focused model checks. Hosted browser test: serve docs at localhost:8765 and use `MC_SITE_URL=http://127.0.0.1:8765 python -m unittest discover -s integration/browser -p test_melody_geography.py -v` with Playwright Chromium installed. Local run used fixture mode embedding the actual assets. Full Lean build, full Python suite, hosted browser suite and Pages deployment remain pending GitHub Actions.
