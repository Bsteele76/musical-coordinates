# Local QA — v1.06

Baseline: reconstructed v1.05 repository; all 14 files in the supplied v1.05 update matched byte-for-byte. Three existing navigation files changed, 1,096 existing files preserved (excluding caches), no deletions. No formal source changes.

- 7 new Node model tests: 23,040 coordinate round trips (12 alignments × 5 bands × 3 foregrounds × 128 MIDI notes); 1,440 activity/context combinations; all 2,048 channel/note combinations exercised; 21 root/inversion combinations; 150 guitar positions. Context checks use specified representative exercise parameters, not exhaustive combinations of all controls.
- Full Node model suite: 113 passed, one existing conditional skip.
- 3 new Python integrity tests and 22 prior v1.00–v1.05 integrity tests passed.
- 1 new Chromium browser test with embedded assets and simulated MIDI access: virtual keyboard, registered chord and inversion, channel sustain, device changes, hot-unplug, permission denial/cancellation, foreground home retention, exact map highlights, raw note concealment, responsive widths. No physical hardware tested. Local browser test is not a hosted network navigation test.
- Static scan: 70 HTML pages, 1,006 local references, 145 fragment references; zero missing targets, invalid fragments or duplicate IDs. External URLs not checked by this scan.
- Formal proof-placeholder guard passed. Full Lean/Python regression and hosted browser workflow pending GitHub Actions. No new Lean declarations.

Limitations: one hardware device at a time; MIDI 1.0 note messages and specified controllers only; unison duplicates collapsed for scoring; no timing/velocity grading, inferred guitar fingering, pitch bend, MPE or microphone transcription. Real-device latency, audio monitor audibility and human educational effectiveness unmeasured.
