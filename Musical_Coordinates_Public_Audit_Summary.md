# Musical Coordinates clean publication audit

**Input:** `musical-coordinates-lean-main (1).zip` uploaded by the repository owner.

**Input inventory:** 87 non-directory entries, including 34 redundant copies (32 duplicate-content groups). The original ZIP contained multiple root-level duplicates of Lean modules, the benchmark scripts, and paper exports.

**Clean output:** `Musical_Coordinates_Public_Candidate_v0_5_2.zip` with **38 files**. It is a separate public-candidate tree with no inherited Git history.

**Important code correction:** In the source snapshot, `test_efficiency_formal_v0_5.py` was at the root and would not be discovered by `.github/workflows/verify.yml`, which only discovers tests in `tests/`. The test has been moved to `tests/`, and the corresponding code generator moved to `benchmark/` to match the test's imports. This produced **8/8 baseline tests and 16/16 current Python tests passing locally**, plus a clean proof-placeholder scan and benchmark run.

**Lean provenance:** All **six** canonical `.lean` modules are byte-for-byte identical to those in the supplied repository snapshot. The `lakefile.toml` project version was updated from `0.3.0` to `0.5.2` (toolchain and pinned Mathlib unchanged). **No Lean compiler was run locally; fresh GitHub Actions verification is REQUIRED.** The development repository's previous green check does not certify this new public tree without a new CI run.

**Security/rights:** Heuristic inspection of the source and cleaned tree found no obvious email addresses or common API-token/private-key patterns; this is not a complete security guarantee. The clean ZIP excludes the exploratory Excel workbooks and all copied musical transcriptions. Only a constructed 168-case chord CSV and reproducible benchmark outputs are included. The MIT License is explicitly limited to original software and its use documentation; the historical paper, analytical dataset, and other research expression remain separately reserved. The author should confirm that `Bsteele76` is the desired copyright attribution.

**Paper:** Existing v0.4 research note retained under `paper/`, with its PDF regenerated from its unchanged Markdown source to eliminate garbled punctuation. This is a historical v0.4 working paper; it predates formal cost proofs and does not claim to be peer reviewed.

**Repository instructions:** See `Musical_Coordinates_Public_Upload_Instructions.md`. Upload to the **new** private `Bsteele76/musical-coordinates` repo, not to the old archive. Check `.github/workflows/verify.yml`, require green `lean` + `python`, inspect first commit, then decide whether to change visibility to Public and tag a **new** public release.
