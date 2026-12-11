# Install v0.31 using GitHub Desktop

1. Download and extract `Musical_Coordinates_v0_31_Point_Defaults_and_Modal_Ranges_GitHub_Update.zip`.
2. In GitHub Desktop open the musical-coordinates repository, then Repository > Show in Explorer.
3. Copy the extracted `MusicalCoordinates.lean`, `MusicalCoordinates/`, `benchmark/`, `tests/`, `docs/`, and `results/` into the repository ROOT, preserving paths and replacing the root `MusicalCoordinates.lean`. Do NOT touch `.git`.
4. Review changes. Commit message: `Add v0.31 equal-default triad benchmark and modal-range proofs`.
5. Commit to main, Push origin, and inspect the Lean 4 proofs and Python finite cross-checks GitHub workflow.
6. The Lean model has NOT been compiled locally. If red, open the failed job and share its FIRST real `error:` diagnostic (not only the final build summary).

This update is research-only. Application v1.0.0 and website pages are not modified.
