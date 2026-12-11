# Research v0.27 — Local verification record

- New Python tests: **58 passed**.
- Previous/new local regression: **291 discovered, 290 passed, 1 pre-existing intentional skip, 0 failures**.
- 12 collection frames × 12 pitch classes = 144 encode/decode cases.
- 12 old frames × 12 new frames × 12 pitch classes = 1,728 passive reframe cases.
- 7 starts × 29 signed step values (-14 through +14) = 203 seven-continent checks.
- 5 starts × 29 signed step values = 145 seven-continent-from-ocean checks, and 145 alternative five-ocean checks.
- Six continental step distances × seven starts = 42 Lo/Sho checks.
- 12 × 7 modal homes × 7 starts × 4 transposition values = 2,352 construction tests.
- Additional Python assertions check registered exact distances, negative steps, octave wrapping, user-confirmed mode letters, and provenance retention.
- The application and website are not modified.
- **Lean 4 is unavailable locally**. New theorem proofs are candidates; verification requires GitHub Actions to compile the module. The successful v0.26 CI status does not verify this version.
- Python is not extracted from Lean, and Python tests do not prove all implementation equivalence.
