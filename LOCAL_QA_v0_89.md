# Local verification v0.89

- Node model integration: 24 passed, 1 existing skipped, 0 failures (25 tests); 5 new lab tests include 184 original answers, 16 exploratory answers, form counts, transition completeness and export aggregation.
- Three new Chromium fixture browser journeys passed: all 4 lesson conditions, practice hint and local export, assessment-only and transfer completion with 76 exported rows and no hints. The latter uses automated skips, not participant performance.
- Local HTTP-mode browser tests initially failed due to `net::ERR_BLOCKED_BY_ADMINISTRATOR` in this environment. Fixture tests passed after isolating each page context. Normal HTTP delivery remains for GitHub Actions to check. The fixture does not test actual fetch, routing, or hosted deployment.
- Node syntax checks and existing Lean proof-placeholder/custom axiom guard passed. Lean compiler unavailable locally; no formal code changed, so GitHub must rerun existing Lean and Python suites. No complete Python/browser regression run locally.
- No participant observations, consent, recruitment, learning outcomes, new Lean theorems or validated psychometric instruments. Self-paced lessons and transfer items are prototype design choices; no causal claims.
