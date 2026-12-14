v0.78 Lean Proof Repair 02

Based on logs_133144356880.zip, lean/5_Verify every formal module.txt.
Only compiler diagnostic: ArchitecturalNecessity.lean:27:4 Type mismatch.
Introduce the explicit equality hypothesis before applying the injectivity hypothesis.
The theorem statement and all other source lines are unchanged.

Extract into the existing repository root, merging directories, and replace
MusicalCoordinates/ArchitecturalNecessity.lean. Do not delete directories or
replace the root library. This patch assumes Repair 01 has been applied.
Commit: Fix v0.78 invariant key injectivity proof
Push origin and check GitHub Actions.

Previous CI: 1198 Python tests, 1197 passed, 1 skipped.
Local Lean unavailable; corrected proof requires CI verification.
