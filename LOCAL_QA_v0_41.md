# Local verification

- Baseline: actual v0.40 package root, corresponding to user-reported green commit 69cbcf9.
- New Python tests: 12 passed. Historical v0.36–v0.40: 60 passed. Total 72 passed, no failures.
- Exhaustive bounded reference comparison: 26 spellings, 13 magnitudes; all 117 matched encoding/decoding rows checked.
- Registered round trips: 2,401 signed distances, -1,200 through +1,200 inclusive.
- Lean: 19 theorem candidates; no proof placeholders. Lean unavailable locally and live GitHub git access failed (DNS); compilation pending CI. Earlier suites before v0.36 were not rerun locally.
- The two cost tasks are not compared against each other. Storage and formatting are excluded from online operation counts and disclosed in the report.
