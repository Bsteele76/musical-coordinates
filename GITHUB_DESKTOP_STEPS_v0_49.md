# GitHub Desktop — v0.49

1. Extract this update ZIP.
2. In GitHub Desktop, select the musical-coordinates repository and choose Repository → Show in Explorer.
3. Copy the extracted contents into that root. This is an additive package; no existing files should need replacing. No root Lean file is included.
4. Summary: `Add v0.49 consolidated intrinsic efficiency thesis and theorem inventory`
5. Commit to main → Push origin.
6. Inspect Actions if a workflow runs. Some workflows may ignore documentation-only updates; absence of a new run is not itself a failure. No prior proof is changed.

Optional reproducibility audit: `python benchmark/consolidation_audit_v0_49.py` from repo root. This is not required for installation. It checks the unchanged v0.48 baseline source snapshots and finite results, not Lean proof compilation.
