# Musical Coordinates v0.17 — Lean recursion-depth repair

## Problem shown in GitHub Actions

- Python job: passed.
- Lean job: failed in `MusicalCoordinates/PermanentAddressReuse.lean` at the original line 120.
- Error: `maximum recursion depth has been reached` while proving
  `materialized_degree_relabels_count` with one large `decide`.

## What changed

This package replaces only `MusicalCoordinates/PermanentAddressReuse.lean`.
It keeps the original definition of `materializedDegreeRelabels` and the
294-relabel theorem statement unchanged. The replacement proof is factored:

1. Show that for any distinct modal centers, all seven point labels change.
2. Show every listed transition has distinct centers.
3. Apply `List.length_flatMap`, then add the seven relabels over 42 transitions.

No `sorry`, `admit`, axiom, or benchmark-definition modification is introduced.

## Upload steps

1. Extract the ZIP (do not upload the ZIP as the source replacement).
2. In GitHub Desktop, choose the `musical-coordinates` repository.
3. Click **Repository → Show in Explorer**.
4. Copy `MusicalCoordinates/PermanentAddressReuse.lean` from the extracted ZIP
   into the identically named `MusicalCoordinates` subfolder of the repository.
5. Choose **Replace the file in the destination**. Leave `.git` untouched.
6. In GitHub Desktop, check that only this Lean file changed.
7. Commit with summary `Fix v0.17 Lean relabel-count proof depth` and **Push origin**.
8. Open https://github.com/Bsteele76/musical-coordinates/actions and check the
   new Lean and Python jobs.

## Verification status

The existing available v0.16 and v0.17 Python tests passed locally
(33 passed and 42 additional subtests). This replacement Lean proof was
**not compiled locally** because the Lean toolchain is unavailable in this
runtime. GitHub Actions is the definitive check. If it reports another
error, inspect the first error (not just the bottom summary).
