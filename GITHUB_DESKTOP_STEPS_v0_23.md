# Musical Coordinates Research v0.23 — GitHub Desktop instructions

This package adds a **separate research grammar layer**, not a website/application update. It leaves the published `v1.0.0` release unchanged.

1. Download and **Extract All** `Musical_Coordinates_v0_23_Chord_Grammar_GitHub_Update.zip`.
2. In GitHub Desktop, select your `musical-coordinates` repository. Choose **Repository → Show in Explorer**.
3. Copy the extracted package's `MusicalCoordinates.lean` and the `MusicalCoordinates`, `benchmark`, `tests`, `results`, `docs` folders **into the repository root**, preserving paths. Replace **only** `MusicalCoordinates.lean` if asked. **Never touch `.git`.**
4. Expected changes: seven files total—one existing root Lean import list modified and six new research files. No website files should change.
5. Commit summary:
   `Add v0.23 typed chord grammar and lossless legacy-code parity tests`
6. **Commit to main → Push origin.**
7. Open https://github.com/Bsteele76/musical-coordinates/actions and inspect the **Lean 4 proofs and Python finite cross-checks** run. A green GitHub Pages run is not a substitute for the Lean result.

If the Lean workflow is red, open the failed run, expand **Verify every formal module**, and send a screenshot with the **first** `error: MusicalCoordinates/ChordGrammar.lean` line, its line number, and context. The new Lean proof file was not compiled in the local packaging environment.

The new Python tests are in `tests/test_chord_grammar_v0_23.py` and use **no Playwright dependency**. Browser integration tests remain separate.

Research boundary: legacy user codes such as `y034` are retained verbatim but **not semantically decoded**. The explicit `MC23` syntax is an experimental typed-reference grammar, not the final user-ratified chord shorthand.
