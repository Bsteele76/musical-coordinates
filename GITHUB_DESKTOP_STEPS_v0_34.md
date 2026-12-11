# GitHub Desktop — Research v0.34 update

1. Download and **Extract All** from `Musical_Coordinates_v0_34_Canonical_Chord_Modifications_GitHub_Update.zip`.
2. GitHub Desktop → **Repository → Show in Explorer**.
3. Copy the extracted files/folders into the existing `musical-coordinates` repository root. Preserve folders `MusicalCoordinates`, `benchmark`, `tests`, `docs`, `results`.
4. Replace `MusicalCoordinates.lean` when prompted. Do not touch `.git`.
5. Commit summary:
   `Add v0.34 directed chord grammar and bounded compact encoder`
6. Click **Commit to main**, **Push origin**, then check https://github.com/Bsteele76/musical-coordinates/actions.
7. Check the **first error line** if Lean reports a compile failure; later `lake` failure summaries often reflect a single error upstream.

The ZIP is an incremental source update only; no published website/application files are overwritten. It retains older research modules and test APIs.
