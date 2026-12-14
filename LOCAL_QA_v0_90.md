# Local QA v0.90

Baseline v0.89 `ea65552` per author screenshot. All ten v0.89 package files other than three navigation/README files remain byte-identical. No existing Lean, Python or laboratory source modified. New prototype operates on synthetic records only.

- `node --test integration/model/pilot_protocol.test.js integration/model/learning_lab.test.js`: 13 passed (8 new + 5 existing).
- `node --test integration/model/*.test.js`: 32 passed, 1 skipped (existing conditional test); zero failures.
- `MC_SITE_FIXTURE_MODE=1 MC_CHROMIUM_EXECUTABLE=/usr/bin/chromium python -m unittest discover -s integration/browser -p 'test_pilot_protocol.py' -v`: 2 passed.
- Same fixture mode, `test_learning_lab.py`: 3 passed.
- 100 synthetic seeds × five eight-slot blocks checked; two fixed-context forms compared with v0.89 independent scoring implementation. No human data.
- Local fixture tests embed the actual page scripts and CSS; they do not verify HTTP delivery. Existing GitHub Actions discovers new model and browser tests. Full Lean/Python and hosted browser suites not run locally; pending CI. No new Lean declarations.
