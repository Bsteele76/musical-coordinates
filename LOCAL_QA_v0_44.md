# Local QA
- Actual v0.43 ZIP/root used as baseline; screenshot confirms green 49cc0ea. No live repository audit.
- 19 Lean theorem candidates, no proof placeholders. Lean/Lake unavailable locally, compilation pending GitHub Actions.
- 12 new Python test methods + 96 existing v0.36–v0.43 regression methods = 108 passed, 0 failures (unittest discover -s tests, merged tree).
- 336 workloads, 16,128 matched profile comparisons; 9,261 schedule collision/roundtrip checks; 1,568 registered section roundtrips.
- Full semantic contract and limitations in docs/CONTEXT_TRANSMISSION_v0_44.md. Earlier historical suites before v0.36 not rerun. Python wire and cache tested independently, not certified by Lean.
- Reproduce benchmark: python benchmark/context_transmission_v0_44.py
- Reproduce new tests: python -m unittest discover -s tests -p 'test_context_transmission_v0_44.py' -v
