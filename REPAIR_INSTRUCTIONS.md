# v0.29 Lean dependency repair — PerspectiveParity

The failed job lists `MusicalCoordinates.PerspectiveParity` and the dependent
`MusicalCoordinates.DualTransformations`. This patch changes only the
`PerspectiveParity.lean` proof scripts. Its theorem statements, named records,
construction definitions, sound projection, and Python benchmark are unchanged.

## Install

1. Download and extract the ZIP.
2. Open GitHub Desktop -> Repository -> Show in Explorer.
3. Copy `MusicalCoordinates/PerspectiveParity.lean` into the repository's
   `MusicalCoordinates` folder, replacing that one file.
4. Commit: `Harden v0.28 parity proofs for v0.29 Lean dependency build`.
5. Push and check the Lean/Python workflow.

## Limits

The provided screenshot shows downstream failed targets but does not show
an actual `error: file:line:column` diagnostic. This is a conservative
proof-script repair, NOT a confirmed diagnosis. No Lean binary is available
in this environment, so GitHub Actions must validate the patch. If the run
still fails, capture the *first* `error:` line near the top of the job log,
not just the final list of failed targets, and provide that line and its
surrounding context. The root cause may be a different issue.
