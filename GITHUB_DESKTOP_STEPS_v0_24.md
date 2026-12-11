# Musical Coordinates v0.24 — GitHub Desktop update

This is a **research-only** package. It does not replace the v1.0.0 downloadable application or website.

1. Download `Musical_Coordinates_v0_24_Legacy_Code_Research_GitHub_Update.zip` and choose **Extract All**.
2. Open **GitHub Desktop**, select your `musical-coordinates` repository, then **Repository → Show in Explorer**.
3. Copy the extracted contents into your **repository root**, preserving folders. Replace **only** `MusicalCoordinates.lean` when prompted. Do **not** replace or delete `.git`.
4. GitHub Desktop should show **one modified file** plus **six new research files** (Lean, Python, tests, results, report, and review CSV). The instructions file itself does not need to be copied into the repository, though including it is harmless.
5. Commit summary: `Add v0.24 evidence-gated chord-code decoding and Lean proofs`
6. Click **Commit to main** then **Push origin**.
7. Check https://github.com/Bsteele76/musical-coordinates/actions for Lean/Python, Chromium browser, and GitHub Pages. The new Lean module cannot be considered GitHub-verified until the Lean workflow turns green.

## Included repository files

- `MusicalCoordinates.lean` — adds one import for the new research module
- `MusicalCoordinates/LegacyCodeReview.lean`
- `benchmark/legacy_chord_decoding_v0_24.py`
- `tests/test_legacy_chord_decoding_v0_24.py`
- `results/legacy_chord_decoding_v0_24.json`
- `docs/LEGACY_CHORD_DECODING_v0_24.md`
- `docs/LEGACY_CODE_REVIEW_v0_24.csv`

The source of the old code symbols is incomplete. Only `62` is interpreted; other legacy strings are losslessly preserved but are **not assigned chord meanings**.
