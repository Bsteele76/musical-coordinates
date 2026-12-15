# Local QA — v1.02

- Python reference independently evaluated 76 saved schedules across 19 settings; 4 new Python unit tests passed.
- 5 new JavaScript model tests passed; full model suite: 89 passed, 0 failed, 1 existing conditional skip.
- 1 new Chromium browser test passed using embedded actual page assets at 390 and 1280 px, with controls, review slots, JSON download and track filter exercised.
- 4 prior v1.01 and 4 prior v1.00 Python tests passed, including existing fingerprint manifest.
- Proof placeholder guard passed. No new Lean declarations. Lean/full Python regression and hosted browser suite deferred to GitHub Actions.
- Static scan: 62 HTML pages, 880 local reference occurrences, 126 HTML fragment references, no missing local targets, invalid fragments or duplicate IDs. External URLs and dynamic resources are outside scope.
- 31,723 search attempts across 19 settings, 31,485 distinct orders counted within each setting (not globally deduplicated); 17,783 eligible under their respective settings. Counts include baselines and adjacent-swap attempts. Only the 76 saved output schedules were independently rescored in Python.
- Baseline reconstructed from supplied repository archive and successive updates including expanded v0.88. All 18 files of supplied v1.01 ZIP were present; 15 remain byte-identical, three navigation files intentionally modified. Not independently fetched/compared to remote.
- Models assume fixed acquisition costs, proposed dependencies and weights; not a global optimality proof or human learning outcome. Review budget is time accounting only. No independent review completed.
