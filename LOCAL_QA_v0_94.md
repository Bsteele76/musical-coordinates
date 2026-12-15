# Local QA — v0.94

Reconstructed baseline from supplied v0.83 archive and successive v0.84–v0.93 updates (expanded v0.88). Author's screenshot reports v0.93 commit e8b0a52 passed all three workflows; remote files were not independently fetched.

- Node model suite: 54 passed, 0 failed, 1 existing conditional skip, including 8 new tests.
- New model checks include 58,800 generated question cases (12 alignments × 7 homes × 5 bands × 2 pools × 14 indices × 5 tasks), 2,940 paired modal comparison contexts, 6,840 instrument round trips, 420 fixed-motif contexts and 128 balanced seven-mode blocks.
- Three new Chromium browser tests passed using embedded copies of actual page assets. A stray closing brace was corrected after the first browser run; all three passed on rerun. Audio control behavior tested, not audibility, perception or hardware.
- Six existing v0.91 publication integrity tests passed, including source fingerprints. Existing formal proof-placeholder guard passed. No new Lean modules or declarations. Full hosted browser, Lean and Python regression runs remain for GitHub Actions.
- New page/guide local links checked. Existing v0.93 non-navigation files compared to supplied ZIP, unchanged. All other prior files left untouched by this additive package.

Practice scores are informal; no participant testing, validated mastery metric, singing grader or research results. The piano strip is not a spatially accurate keyboard; use v0.93 for that view. Extreme registers can fall outside the supported audio range, and require changing the band or using silent practice. The modal quiz tests scale patterns, not tonal-center inference in real compositions.
