# Local verification

- Baseline: actual v0.41 package root; user screenshot shows green commit 834bdad.
- New Python tests: 12 passed. Historical v0.36–v0.41: 72 passed. Total 84 passed, no failures, run in merged temporary Python test tree.
- 960 synthetic workload instances; 2,160 profile comparisons against independent arithmetic reference; both endpoint and full-output contracts.
- 5,929 registered coordinate pairs tested in both round-trip directions. Further tests cover negative register, distance and octave invariance, reframing and translation.
- 22 Lean theorem candidates; no placeholder proof terms. Lean unavailable locally; compilation pending GitHub Actions. No fresh live repository audit. Historical suites before v0.36 were not rerun.
- Cost model counts explicit logical conversions, not physical runtime or cognitive effort. Scope and limitations are in docs/REFERENCE_FRAME_LOCALITY_v0_42.md.
