# Musical Coordinates v0.31 — Lean reserved-keyword repair

## Root cause

The v0.30 `PassagePerspective.lean` code used `section` as a lambda binder and an induction-case variable. In Lean 4, `section` is a reserved command keyword. The parser lost track of the surrounding declarations, leading to `unexpected token ')'`, secondary unsolved goals, and `invalid name after end` errors. Earlier repairs did not eliminate this root cause.

## What changed

- Restored the compact v0.30 passage implementation and section-level theorem statements.
- Renamed every code-level `section` binder in this file to `sec`.
- Proved the passage-level reframing and transposition results using `List.cons` induction, `rw`, and `congrArg`, following the pattern already present in the verified `DualTransformations.lean` module.
- Left mathematical theorem statements and the musical model unchanged.
- Did not modify `ModalRangeAndDefaults.lean`, other modules, Python, benchmarks, or the site.

## Install using GitHub Desktop

1. Download and extract the ZIP.
2. In GitHub Desktop use Repository → Show in Explorer.
3. Copy `MusicalCoordinates/PassagePerspective.lean` from the extracted ZIP into your repo's `MusicalCoordinates` directory and replace the existing file.
4. Make sure GitHub Desktop shows ONE modified file.
5. Commit: `Fix Lean reserved section identifiers in passage proofs`
6. Push origin, then inspect GitHub Actions → Lean 4 proofs and Python finite cross-checks.

## Verification

- Local Python historical regression suite: 537 passed, 1 intentional skip, 0 failures.
- Static source checks: all `section` binders removed; namespace endings balanced; no `sorry`/`admit`; proof statements unchanged from original v0.30 version.
- ZIP CRC/integrity: checked.
- Lean compile: **not available locally**. This is a source-level repair proposal; GitHub CI is the formal verification gate.

If CI still fails, inspect the FIRST compiler `error:` entry (before final build summary), not only the bottom of the log.
