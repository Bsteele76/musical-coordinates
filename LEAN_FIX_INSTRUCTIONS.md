# Musical Coordinates v0.18 — Lean Import Fix

## What failed
The GitHub Actions Lean job failed while building `MusicalCoordinates.VoiceRelativeReuse` and reported a missing/failed dependency target named `Mathlib.Tactic.Omega`. The v0.18 file imported `Mathlib.Tactic.Omega`, which is not the correct module path for this tactic in this Lean toolchain.

## One-line correction
File: `MusicalCoordinates/VoiceRelativeReuse.lean` (line 3)

Replace:
```lean
import Mathlib.Tactic.Omega
```
with:
```lean
import Lean.Elab.Tactic.Omega
```

The proof statements, code below the imports, and Python benchmarks are unchanged.

## How to apply
1. Download and extract this ZIP.
2. In GitHub Desktop select the `musical-coordinates` repository and choose **Repository → Show in Explorer**.
3. Copy the extracted `MusicalCoordinates/VoiceRelativeReuse.lean` into the matching repository folder, replacing the old file.
4. Leave `.git` and all other repository files untouched.
5. GitHub Desktop should show **1 changed file**. Enter the Summary: `Fix v0.18 Lean omega import`.
6. Click **Commit 1 file to main**, then **Push origin**.
7. Check https://github.com/Bsteele76/musical-coordinates/actions for the new Lean and Python statuses.

## Verification status
The import path was checked against published Lean sources. No local Lean compiler is installed in this environment, so this **is not yet a compiled proof repair**. GitHub Actions is the verification gate. If another Lean error appears after this correction, inspect the first error, not only the final `build failed` message.
