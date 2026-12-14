# v0.85 local verification

- Baseline reconstructed from the supplied v0.83 repository and v0.84 update archive. User's screenshot reports v0.84 commit `96b1879` passed all workflows; no live git checkout is assumed.
- 13/13 new Python tests passed (including exact JSON reproduction, 3,612 independent codec reference cases, fiber counts, closed-form churn, independently counted overlap, cache validation, and fixed-context counterexamples).
- 10/10 v0.84 geometry tests and 10/10 v0.83 cognitive-protocol tests passed.
- Formal-source guard passed. Eleven new Lean theorem declarations are present; Lean/lake are unavailable locally, so compilation is pending GitHub Actions.
- Initial JSON test failure from integer versus string histogram keys was corrected and the test rerun successfully. No mathematical counts were changed.
- v0.84 archive files other than the root import, README and research navigation/homepage are byte-identical. Existing app code and all earlier Lean modules are preserved.
- New research page generated from Markdown; local link targets verified. Browser suite and full Python regression suite not run locally.
- No human data; equal local tasks are an assumption. Typed-key rebinding counts are conditional representation-level opportunities, not cognitive steps or universal lower bounds. Warm cache, fixed-context and shared-core ties included.
