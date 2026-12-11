# v0.27 — Lean sequence round-trip proof repair

GitHub failure: `MusicalCoordinates/PerspectiveCompleteness.lean:96:69: unsolved goals`.

## Diagnosis
The prior theorem `all_sequences_recover` used a `simp` script that left a
`List.map` equality unsolved. The underlying per-pitch round-trip theorem
`decode_encode_any_pitch` was already stated and proven earlier in the file.

## Repair
Replace only the proof of `all_sequences_recover` with structural induction
on the input list.

- Empty list: both sides are definitionally equal (`rfl`).
- Cons list: expand both sequence functions at the head; apply the existing
  single-pitch round-trip theorem; lift the induction hypothesis through
  `List.cons`.

The mathematical theorem statement, definitions, and all other content are
unchanged. This ZIP carries the **entire corrected Lean source file** at its
existing repo path; there is no need to copy any v0.27 files again.

## Install in GitHub Desktop
1. Download and extract this repair ZIP.
2. GitHub Desktop -> Repository -> Show in Explorer.
3. Copy `MusicalCoordinates/PerspectiveCompleteness.lean` into the matching
   repository folder, replacing the existing file.
4. Check that exactly one tracked Lean file is modified.
5. Commit: `Fix v0.27 Lean sequence roundtrip proof by induction`.
6. Push origin, then inspect the new Lean/Python GitHub Actions workflow.

## Verification boundaries
Source diff and ZIP consistency were checked locally. There is **no local
Lean compiler**, so the corrected theorem must still be verified by GitHub
Actions. This repair does not alter the data model, tests, benchmark, webpage,
or the v1.0.0 application.
