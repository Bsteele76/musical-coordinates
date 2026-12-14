v0.78 Repair 01 -- restore missing v0.77 dependencies

The CI log reports a missing MusicalCoordinates/GenerativeGeometry.lean, followed by bad imports in ArchitecturalNecessity and the root library. No Lean proof diagnostics were reached. The v0.77 Python test module is also absent from the verbose test log.

This cumulative bundle contains all original v0.77 and v0.78 files, with the v0.78 root library (70 imports). All original file contents are unchanged.

1. Extract this ZIP to a temporary folder.
2. In GitHub Desktop choose Repository > Show in Explorer.
3. Copy the CONTENTS of the extracted folder into the existing repository root. MERGE directories; do not delete or replace whole directories. Replace matching individual files if prompted.
4. Confirm MusicalCoordinates/GenerativeGeometry.lean and MusicalCoordinates/ArchitecturalNecessity.lean both exist, and tests/test_generative_geometry_v0_77.py exists.
5. Review GitHub Desktop changes; no unrelated deletions should be included.
6. Commit: Restore v0.77 geometry dependencies for v0.78
7. Push origin and check GitHub Actions.

No proofs altered. Lean compilation of v0.78 remains pending.
