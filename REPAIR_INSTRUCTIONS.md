# v0.31 — Lean proof elaboration repair (best-effort; CI not yet verified)

The user screenshot shows build failures for `PassagePerspective` and `ModalRangeAndDefaults`, but cuts off the actual first Lean error message. This patch changes *only proof scripts* in those two modules, making existing statement rewrites more explicit. No theorem propositions, definitions, musical mapping, benchmark logic, Python tests, or GitHub Pages files change.

1. Download and extract this ZIP.
2. Open GitHub Desktop, choose Repository > Show in Explorer.
3. Copy the extracted `MusicalCoordinates/` folder into the repo root, **replacing only the two identically named `.lean` files**.
4. Commit as `Make v0.30-v0.31 Lean proof steps explicit` and Push origin.
5. Watch the Lean/Python GitHub Actions workflow.
6. If it fails again, click `Verify every formal module` and scroll to the *first* red `error:` line **above** `Some required targets logged failures`. Send that line and the next several log lines; the visible summary cannot pinpoint the actual theorem.

IMPORTANT: This repair was constructed by source review, not compiler-validated. No Lean executable is installed in this runtime. Do not interpret this ZIP or the previously passing Python tests as Lean verification.
