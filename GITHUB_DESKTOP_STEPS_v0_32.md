# Install Musical Coordinates Research v0.32 via GitHub Desktop

1. Download and **Extract All** the `Musical_Coordinates_v0_32_Extended_Chords_and_Registered_Voicings_GitHub_Update.zip` file.
2. In GitHub Desktop select the existing `musical-coordinates` repository, then **Repository → Show in Explorer**.
3. Copy the ZIP's contents from the **top extracted folder** into the **repository root**, preserving the folder structure: the root `MusicalCoordinates.lean`, plus `MusicalCoordinates/`, `benchmark/`, `tests/`, `docs/`, and `results/`.
4. **Replace the existing `MusicalCoordinates.lean`** (it adds a single import). Do **not** delete or overwrite `.git`. Do not replace any other previously verified Lean module.
5. Confirm `MusicalCoordinates/ExtendedChordConstruction.lean` is new; existing v0.31 Lean files should remain untouched. Commit as:
   `Add v0.32 extended chord construction and registered voicing proofs`
6. **Commit to main**, then **Push origin**.
7. Check https://github.com/Bsteele76/musical-coordinates/actions and the workflow **Lean 4 proofs and Python finite cross-checks**. The new Lean proofs are **not locally compiled**. If red, find the first **`error:`** line in the log (not just the build-summary failure) and share it.

Research-only update: this package does not change GitHub Pages website/app v1.0.0, and it does not define the original historical `034` shorthand.
