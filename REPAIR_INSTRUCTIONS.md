# v0.24 Lean proof repair

GitHub reported `MusicalCoordinates/LegacyCodeReview.lean:73:2: no goals to be solved`.

The preceding `simp only [reviewAndRestore, optional_label_roundtrip]` already proves
`reviewAndRestore_eq`, so the subsequent `cases chord` and `rfl` are redundant.
This package **only removes those two tactic lines**. No theorem statement,
mathematical model, benchmark, website file, or other module is changed.
The unused `home` variable warning at a later line is nonfatal.

## GitHub Desktop
1. Download ZIP and Extract All.
2. In GitHub Desktop select your `musical-coordinates` repository; Repository > Show in Explorer.
3. Copy the ZIP's `MusicalCoordinates/LegacyCodeReview.lean` into your repository's `MusicalCoordinates` folder and replace the existing file.
4. Verify GitHub Desktop shows exactly **one changed file**.
5. Commit summary: `Fix v0.24 Lean proof with redundant tactics`
6. Commit to main and Push origin. Check GitHub Actions (Lean/Python workflow).

Lean is not installed in the preparation environment, so this patch is **not
formally verified locally**. GitHub Actions will verify compilation.
