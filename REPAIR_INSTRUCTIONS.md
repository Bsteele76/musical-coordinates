# v0.25 Lean repair — character roundtrip

GitHub reported `LegacySurfaceGrammar.lean:47:45: unsolved goals` for `unlex_lexChars`. The original one-line `simp` did not discharge the list-map reconstruction goal. The replacement proves the same statement by structural induction over the source list and reuses the induction hypothesis. No theorem statements or musical models were changed.

## Install using GitHub Desktop
1. Download and extract this ZIP.
2. In GitHub Desktop choose `musical-coordinates` → Repository → Show in Explorer.
3. Copy `MusicalCoordinates/LegacySurfaceGrammar.lean` from the extracted ZIP into the repo's `MusicalCoordinates` folder, replacing the existing file.
4. GitHub Desktop should show **one modified Lean file**. Leave `.git` untouched.
5. Commit summary: `Fix v0.25 Lean character roundtrip by induction`
6. Commit to main and Push origin. Check GitHub Actions.

## Verification scope
The patch was checked to touch only the proof body, and ZIP integrity was tested locally. Lean is not installed in this runtime, so the theorem has not yet been compiled here. The next GitHub Actions build will confirm whether compilation succeeds. The separate `home` unused-variable warning in an older module is unrelated and nonfatal.
