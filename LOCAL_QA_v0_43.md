# Local verification

- Baseline: actual v0.42 update root, user screenshot shows green commit 5b07aae.
- New Python test methods: 12 passed. Historical v0.36–0.42: 84 passed. Total 96 passed in merged test tree, no failures.
- 1,536 synthetic workloads; 6,144 profile comparisons, identical registered final outputs and query traces.
- Exhaustive binary frame-visit schedules of lengths 0–10 under both initial frames; 4,094 cases.
- 24 new Lean theorem candidates, no placeholder proofs. Lean unavailable locally; compilation pending GitHub Actions. No live repository audit. Historical tests before v0.36 not rerun.
- The Lean visit-count proof and mixed-operation semantics do not certify the Python cache policy. Python instrumentation is separate.
- Model assumptions, counterexamples to simplistic dominance, and separate cost categories in docs/COLLECTION_TRANSITIONS_v0_43.md.
