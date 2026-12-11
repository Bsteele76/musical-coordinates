# v0.31 Lean repair: PassagePerspective list-map proofs

## Diagnosed failure

GitHub Actions reported syntax errors in `MusicalCoordinates/PassagePerspective.lean`
near lines 83--102 (`unexpected token`, `expected command`) and a residual
induction goal. The prior repair used multiline `change` tactics to expand
list equalities, and the Lean parser did not accept them as written.
`ModalRangeAndDefaults.lean` is not independently listed as failing in the
latest screenshot.

## Change

Only `MusicalCoordinates/PassagePerspective.lean` is replaced.
Two whole-passage proofs now use `simp` over `List.map_map` with the already
proved section theorems:
- `reframe_section_preserves_pitches`
- `transpose_section_moves_pitches`

The theorem statements, musical definitions, section data structures,
Python code, benchmarks, and app pages are unchanged. This repairs the
proof script, not the mathematical claim.

## GitHub Desktop installation

1. Extract this ZIP to a separate folder.
2. In GitHub Desktop select Repository > Show in Explorer.
3. Copy extracted `MusicalCoordinates/PassagePerspective.lean` into the
   matching `MusicalCoordinates` folder of your repository, overwrite it.
4. Do not copy the instructions into the repo unless you want to.
   Do not modify `.git`.
5. Commit summary: `Fix v0.31 Lean passage list-map proof syntax`
6. Commit to main, Push origin, inspect the new Lean/Python Actions run.

## Verification

The Python regression suite was rerun locally: 538 tests run,
537 passed, 1 skipped, zero failures. ZIP integrity checked.
There is no local Lean compiler, so Lean compilation is **not** verified.
If the workflow still fails, capture the first `error:` diagnostic (rather
than the summary at the end) and the module/line number.
