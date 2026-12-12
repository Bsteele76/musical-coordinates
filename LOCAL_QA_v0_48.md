# Local QA — v0.48 revised intrinsic-efficiency release

- Verified v0.47 is the installation baseline. Root imports and the original v0.48 Lean file are byte-for-byte unchanged from the initial v0.48 ZIP. No earlier modules, website assets, or workflows are replaced.
- Re-executed the intrinsic census: 2,914 workloads, 11,656 executed profile comparisons. All semantic traces and final states matched the reference.
- The principal CSV and JSON have only four matched-native-input profiles; historical migration charges are excluded. Optimized source: 135,195; optimized target: 112,986; difference 22,209 (16.43%); target wins 1,613, ties 1,301, loses 0.
- Deferred adoption appendix runs separately; its 2,914 scenarios are not part of the main census or totals. Reproduced the original illustrative legacy-fee calculation.
- Python regression: 156 test methods passed, including 144 previous tests and 12 v0.48 tests with revised scope assertions. Earlier than v0.36 not rerun.
- Lean/Lake unavailable locally; the original 12 new theorem statements remain pending GitHub CI. The finite optimizer is tested, not formally certified in Lean.
- No universal efficiency, cognitive-load, or adoption forecast is claimed.
