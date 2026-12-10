# Version 0.21 — GitHub Desktop update

1. Extract the ZIP. Copy its eight files INTO the repository root, preserving the folders.
2. Replace only the root `MusicalCoordinates.lean`; do not modify `.git`, old proofs, or `docs/index.html`.
3. GitHub Desktop -> Summary: `Add independent score pilot and comparative benchmarks`.
4. Commit 8 files to main and Push origin.
5. Check Actions for both Lean and Python green results.

If Lean fails, read the FIRST error in the `Verify every formal module` job; do not infer the cause from the final line. If Python fails, inspect which historical dependency or fixture is missing.

SOURCE NOTE: The two new manually normalized score excerpts need independent note audits; compilation cannot establish transcription accuracy.
