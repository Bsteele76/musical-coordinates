# v0.31 — Passage congruence proof repair (revision 3)

The GitHub screenshot for the preceding repair reported two unfinished proof goals
in `MusicalCoordinates/PassagePerspective.lean` around lines 80–87 and later
`Invalid name after end` messages.

This update replaces ONLY the two passage-level theorems
`reframe_passage_preserves_pitches` and `transpose_passage_moves_pitches`
with explicit pointwise function equality (`funext`) lifted to a passage
using `congrArg` on `List.map`. It does not alter either theorem statement,
other definitions, musical rules, or benchmark data.

## Install
1. Extract this ZIP.
2. In GitHub Desktop choose Repository > Show in Explorer.
3. Copy `MusicalCoordinates/PassagePerspective.lean` to your repository's
   `MusicalCoordinates` folder. Replace that one file; do not touch `.git`.
4. Commit as `Repair v0.31 passage proofs using function congruence`,
   then Push origin.
5. Open the newest Lean 4 proofs and Python cross-checks run in GitHub Actions.

## Verification
- The package is a one-Lean-file repair.
- No local Lean executable or mathlib installation is available in the build
  environment, so Lean has NOT been compiled. The GitHub run is decisive.
- If the workflow fails, use the first error with its exact file and line.
