# Musical Coordinates — Research v0.22 GitHub Update

This update resumes the **Lean/Python mathematical research**, not the website or the already published application v1.0.0. Your GitHub release `v1.0.0` remains unchanged. The earlier `v0.21` mathematics remains intact.

1. Download `Musical_Coordinates_v0_22_Frame_Workloads_GitHub_Update.zip`, then Extract All.
2. Open GitHub Desktop, choose the `musical-coordinates` repository, then **Repository → Show in Explorer**.
3. Copy all extracted source files into the **root of the repository** (preserve `MusicalCoordinates/`, `benchmark/`, `tests/`, `results/`, `docs/`). Replace only `MusicalCoordinates.lean` when asked. Leave `.git` untouched.
4. GitHub Desktop commit Summary: `Add v0.22 chromatic frame workload parity proofs and benchmarks`.
5. Click **Commit to main**, then **Push origin**.
6. Open https://github.com/Bsteele76/musical-coordinates/actions and inspect the **Lean 4 proofs and Python finite cross-checks** run. The new Lean module is a **candidate until it compiles in GitHub Actions**. The main site and `v1.0.0` GitHub release are not modified by this update.

## Files added/changed

- `MusicalCoordinates.lean` — adds one import to the existing verified root.
- `MusicalCoordinates/AddressWorkloads.lean` — new finite reversibility and workload theorems.
- `benchmark/frame_workloads_v0_22.py` — fair primitive-operation comparison.
- `tests/test_frame_workloads_v0_22.py` — 17 new Python tests.
- `results/frame_workloads_v0_22.json` — reproducible benchmark output.
- `docs/FRAME_WORKLOADS_v0_22.md` — findings and limitations.
- `GITHUB_DESKTOP_STEPS_v0_22.md` — this guide.

The two GitHub workflows for website integration and Pages should remain unchanged; no HTML/JS is touched.
