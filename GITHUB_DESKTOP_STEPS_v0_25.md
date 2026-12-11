# Install Research v0.25 — GitHub Desktop

**Scope:** New chord-code surface research only. It does not update the website, MIDI tools, v1.0.0 application package, earlier Lean theorems, or historical v0.24 code.

1. Download `Musical_Coordinates_v0_25_Chord_Surface_Grammar_GitHub_Update.zip` and choose **Extract All**.
2. Open GitHub Desktop, select `musical-coordinates`, then choose **Repository → Show in Explorer**.
3. Copy the extracted contents to the **repository root**, preserving the `MusicalCoordinates`, `benchmark`, `tests`, `docs`, and `results` folders. When prompted, replace `MusicalCoordinates.lean` only. Do **not** delete or modify `.git`.
4. Check in GitHub Desktop that the root file `MusicalCoordinates.lean` has one new import for `MusicalCoordinates.LegacySurfaceGrammar` and that all other research files are newly added.
5. Commit summary: `Add v0.25 lossless chord-code surface grammar and Lean audit proofs`.
6. Click **Commit to main**, then **Push origin**.
7. At `https://github.com/Bsteele76/musical-coordinates/actions`, check Lean/Python results. This ZIP contains new Lean proof candidates; **only a green GitHub build establishes their compilation**.

If GitHub reports a Lean error, share the full error line and file location. The Python suite passed locally, but Lean could not be compiled locally.
