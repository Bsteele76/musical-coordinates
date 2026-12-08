# Musical Coordinates — clean GitHub upload instructions

The user-created **new** repository is `Bsteele76/musical-coordinates`; the older `Bsteele76/musical-coordinates-lean` must remain private.

## Upload the clean package

1. Download `Musical_Coordinates_Public_Candidate_v0_5_2.zip` and right-click it in Windows **Extract All**.
2. Open the extracted **`Musical_Coordinates_Public_Candidate_v0_5_2`** folder.
3. Open the **new** repository: https://github.com/Bsteele76/musical-coordinates.
4. In **Quick setup**, click **uploading an existing file**.
5. Select/drag **the contents of the extracted folder**, not the ZIP or its outer folder. Ensure the `.github/workflows/verify.yml` workflow is uploaded. Windows can hide folders starting with a dot, but this package includes it.
6. Click **Commit changes**. Since this is the new repository's first commit, it should have its own clean history.
7. In **Code**, check the folder structure: `MusicalCoordinates/` with six `.lean` modules, `benchmark/`, `baseline_v0_2/`, `tests/`, `paper/`, `docs/`, and `.github/workflows/`. The project root must contain `MusicalCoordinates.lean`, `lakefile.toml` and `lean-toolchain`.
8. Open **Actions** and verify that **both `lean` and `python` are green**. This fresh run is essential: the candidate contains a corrected v0.5 Python test-discovery arrangement not previously exercised by the private repository workflow.
9. Inspect the commit and the main README to confirm the copyright holder should appear as `Bsteele76` and nothing unintended was uploaded.
10. Only after both jobs pass and after your review: **Settings > General > Danger Zone > Change repository visibility > Make public**. Create a **new** release tag in the public repository (for example `v0.5.2`), pointing to the newly green commit. The old private tag is not automatically transferred.

## If the workflow does not appear

Open the new repository's **Code** tab and check whether `.github/workflows/verify.yml` exists. If it was omitted during drag-and-drop, use **Add file > Create new file** with filename `.github/workflows/verify.yml` and copy in the file from the extracted folder. Commit, then open **Actions** again.

## What's different from the original archive

- Canonical Lean proof modules were copied unmodified; stale root-level duplicates and historical upload notes were removed.
- The Version 0.5 test `test_efficiency_formal_v0_5.py` was **moved to `tests/`** so CI discovers it.
- The census generator `export_chord_census_lean.py` was **moved to `benchmark/`** to match that test's expected import and source paths.
- The historical Version 0.4 paper PDF was re-rendered to correct garbled punctuation, preserving its mathematical prose.
- Licensed original code is MIT. Research manuscripts, datasets and third-party material remain separately reserved; see `LICENSING.md`.

**Status:** Local Python checks passed. Lean is not installed in the assistant's current runtime, so the new clean repository must receive its own Lean compilation result in GitHub Actions before publication.
