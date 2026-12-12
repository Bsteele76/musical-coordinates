# Local QA — v0.46

- Baseline: actual v0.45 root imports, preserved byte-for-byte as prefix. The existing v0.44 repaired proof is not overwritten.
- Python: merged local v0.36–v0.46 regression tree; `python -m unittest discover -s tests -v`: 132 methods passed, 0 failures (120 previous + 12 new). Earlier suites not rerun.
- Benchmark: 1,210 cases, 4,074 profile comparisons. CSV and JSON produced by the new benchmark; semantic assertions passed.
- Lean: 22 theorem candidates, local Lean/Lake unavailable, no compile verification. GitHub Actions required.
- Scope: shared adapters, residual costs in v0.45 model, cache and storage tradeoffs; no universal dominance claim.
- ZIP integrity and paths checked; no previous theorem files or website files included.
