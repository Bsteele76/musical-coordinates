# Publish Research v0.29 with GitHub Desktop

1. Download `Musical_Coordinates_v0_29_Dual_Transformations_GitHub_Update.zip` and choose **Extract All**.
2. In GitHub Desktop, open your `musical-coordinates` repository and choose **Repository → Show in Explorer**.
3. Copy the **contents** of the extracted ZIP into the repository's top level. Preserve the `MusicalCoordinates`, `benchmark`, `tests`, `docs`, and `results` folders. Replace `MusicalCoordinates.lean` when prompted.
4. **Do not** overwrite or remove your repository's hidden `.git` directory. The ZIP contains no `.git` files.
5. In GitHub Desktop review the changed files and enter the commit summary:

   `Add v0.29 dual-transformation proofs and fair shared-context comparison`

6. Choose **Commit to main**, then **Push origin**.
7. Review `https://github.com/Bsteele76/musical-coordinates/actions` for **Lean/Python**, **Pages**, and browser integration.

### Expected changed files

- `MusicalCoordinates.lean` — adds import for the new module; earlier imports retained.
- `MusicalCoordinates/DualTransformations.lean` — new Lean module with active/passive theorems.
- `benchmark/dual_transformations_v0_29.py` — self-contained v0.29 benchmark.
- `tests/test_dual_transformations_v0_29.py` — regression and finite invariants.
- `docs/DUAL_TRANSFORMATIONS_v0_29.md`
- `docs/SHARED_CONTEXT_FAIRNESS_v0_29.md`
- `results/dual_transformations_v0_29.json`
- `results/dual_transformations_v0_29.csv`
- `results/dual_transformations_frames_v0_29.csv`
- `LOCAL_QA_v0_29.md`
- `GITHUB_DESKTOP_STEPS_v0_29.md`

The new module uses existing `MusicalCoordinates.PerspectiveParity` (v0.28) and earlier v0.27 definitions. **No application / docs homepage pages or release-tag files are altered.**

### What to expect from GitHub verification

The Python suite passed locally. There is **no local Lean binary** in the build environment, so the new Lean proof candidates have not yet been kernel-verified. If GitHub turns red, inspect the first Lean error's file and line number. The GitHub workflow result, not the ZIP's existence, determines formal verification status.
