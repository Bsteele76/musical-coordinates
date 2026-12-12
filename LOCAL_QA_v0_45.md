# Local QA
- Source baseline: actual v0.44 ZIP root, repair 01 preserved (no overwrite of ContextTransmission.lean).
- Python: `python -m unittest discover -s tests -v` in a merged local regression tree of v0.36–45; 120 methods passed (108 prior + 12 new), 0 failures. Earlier versions not rerun.
- Benchmark: 1,152 matched workloads; 4,608 base comparisons, 13,824 control comparisons including baseline repetitions. Independent registered semantic reference and cost-schedule checks passed. 1,152 zero interactions in the defined separable model.
- Lean: no local Lean/Lake executable. The new module has theorem candidates, not local compile verification. CI required. Existing earlier proof files left untouched.
- ZIP: root-path entries, no caches, no website changes; integrity and root import preservation checked during packaging.
