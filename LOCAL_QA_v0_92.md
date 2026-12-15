# v0.92 local QA

Baseline assembled from the supplied repository archive plus v0.84–v0.91 updates (expanded v0.88); author screenshot confirms v0.91 commit 49ffb02 checks. The remote tree was not independently compared. No new Lean code. Only three existing navigation files are changed; 30 non-navigation files from v0.89, v0.90 and v0.91 were verified byte-identical against their update archives.

- `node --test integration/model/curriculum.test.js`: 7 pass, including 12 paired lessons, 36 practice prompts and 1,728 grid/alignment combinations. Hand-specified answer key cross-check (not independent pedagogical validation).
- `node --test integration/model/*.test.js`: 39 pass, 0 fail, 1 pre-existing conditional skip.
- `MC_SITE_FIXTURE_MODE=1 MC_CHROMIUM_EXECUTABLE=/usr/bin/chromium python -m unittest discover -s integration/browser -p test_curriculum.py -v`: 3 pass; checks both paths and all lessons, answer feedback, registration/home/alignment, mobile width and in-session progress. Embedded actual page assets; hosted HTTP journey pending GitHub Actions. Audio audibility not independently measured; browser interaction/stop controls checked, sound limited to MIDI 24–108.
- `python -m unittest discover -s tests -p test_publication_v0_91.py -v`: 6 pass; evidence fingerprints retained.
- `python tests/check_proof_holes.py`: pass.
- Relative links/assets on the new pages resolve in reconstructed tree; no external link availability audit.

Full Lean build, full Python regression suite, full hosted browser suite and deployment not run locally. No human testing or pedagogical validation. Two candidate teaching paths are not all four trial arms; the conventional path intentionally permits an integrated mathematical geography. Equal scheduled teaching time is a design target, not verified equivalence. No new evidence of learning efficiency. Current lessons use two paragraphs per path, exploration and 3 common questions; teacher guide supplies pacing and facilitation. The map is a progressive teaching visualization with optional absolute name overlays, not a replacement for the full existing dual-lattice tools.
