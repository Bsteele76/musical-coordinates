# Installing Research v0.27 in GitHub Desktop

1. Download and extract `Musical_Coordinates_v0_27_Perspective_Completeness_GitHub_Update.zip`.
2. In GitHub Desktop, open the `musical-coordinates` repository, select **Repository > Show in Explorer**.
3. Copy the ZIP's contents, preserving folder structure, to the repository root. Confirm replacement of **only** the root `MusicalCoordinates.lean` library import file; other paths are new v0.27 files.
4. Do not overwrite or delete `.git`. Do not import the package into a nested folder.
5. Commit summary: `Add v0.27 perspective-complete coordinate proofs and conformance tests`.
6. Click **Commit to main**, then **Push origin**.
7. Open https://github.com/Bsteele76/musical-coordinates/actions and inspect the **Lean 4 and Python cross-checks** workflow. Green must be observed for this actual commit before claiming Lean verification.

This is a research-only patch. The public website and the official v1.0.0 application files are not changed.
