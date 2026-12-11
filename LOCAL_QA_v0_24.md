# v0.24 local quality report — 2026-12-11

## Tests

- New v0.24 Python tests: **27 passed, 0 failed**.
- Combined available v0.16–v0.24 regression suite: **164 discovered, 163 passed, 1 intentional skip, 0 failures**, completed locally in 6.623 seconds.
- The skipped test belongs to previously installed tests and is not a v0.24 failure.
- Report regeneration comparison to committed `results/legacy_chord_decoding_v0_24.json`: **exact match**.
- Sourced code/frame checks: **588** (`7 spellings x 12 collections x 7 homes`).
- Confirmed `62` typed packet round-trips: **168** (84 frames x 2 previous v0.23 text encodings).
- Deterministic lexical fuzz corpus: **2,000 distinct-or-repeated generated labels checked**.

## Boundaries

- The Lean module is a **candidate until GitHub Actions runs `lake build`**. Lean toolchain unavailable in this local build environment.
- We did NOT interpret `y034`, `a#/y034`, `v034`, `i/v034`, `i/y034`, or `4:4034` beyond literal preservation.
- The Python canonical text encoding is tested, but **not formally proved by Lean**.
- No website files or official application v1.0.0 artifacts are modified.
- No claim of notation superiority, full historical decoding, or a verified score transcription.
