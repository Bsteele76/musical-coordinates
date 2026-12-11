# Install Research v0.33 in GitHub Desktop

1. Download `Musical_Coordinates_v0_33_Full_Information_Equivalence_GitHub_Update.zip` and select **Extract All**.
2. Open GitHub Desktop → **Repository → Show in Explorer**.
3. Copy the ZIP's `MusicalCoordinates`, `benchmark`, `tests`, `docs`, `results` folders and `MusicalCoordinates.lean` file **into the existing repository root**, preserving folder structure.
4. Replace `MusicalCoordinates.lean` when prompted. **Never overwrite or delete `.git`.**
5. Verify the changes list: the one new Lean module, root import, new Python module/test, new documentation and results; **no website/application changes**.
6. Commit summary: `Add v0.33 full-information chord equivalence and provenance proofs`
7. Commit to main, then **Push origin**.
8. Check https://github.com/Bsteele76/musical-coordinates/actions for **Lean 4 proofs and Python finite cross-checks**, browser integration and Pages.
9. If the Lean job is red, capture the **first actual compiler `error:` line**, not just the summary of failed targets.

## Notes

- Historical `034`/`v` shorthand has intentionally **not** been decoded.
- Collection and modal-home declarations are shared **once per passage**.
- Lean compilation has **not** been executed in the local packaging container; GitHub must verify it.
- Existing v0.32 Python/Lean code is unchanged by this patch.
