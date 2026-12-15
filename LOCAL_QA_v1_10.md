# Local QA — v1.10

- All 17 files from the supplied verified v1.09 update matched the reconstructed baseline byte-for-byte before editing.
- 5 new Node model tests passed, including 6,300 full context combinations, round trips, rest and duplicate-voice preservation, strict import validation and explicit workload counting.
- Full Node suite: 135 passed, 1 existing conditional skip.
- 37 targeted Python tests from v1.00–v1.10 passed (including 3 new tests), with the original v1.00 selected source fingerprints preserved. Proof-placeholder guard passed. Lean and the complete Python suite were not executed locally.
- New Chromium integration journey passed: all six rooms; actual existing studio scripts; exact registered phrase and rest, both homes, tempo, foreground, star and assistance settings; authored chord and edited provenance; progression; simulated microphone and MIDI release on room switch; local save/restore; valid and invalid import; actual JSON download; desktop/mobile outer layout. Five previous standalone studio browser tests passed separately.
- Local Chromium HTTP navigation is blocked by administrator policy. Browser checks used actual static assets embedded into same-origin srcdoc frames; storage and hardware were mocked locally. Hosted CI tests real served navigation and browser storage with simulated devices. Real audio, hardware, latency, accessibility certification, and human outcomes are not established.
- Static audit: 79 HTML pages, 1,135 local reference occurrences, 152 fragment links; zero missing targets, invalid fragments or duplicate HTML IDs.
- Model audit excludes unsupported listening star preference: 49 record occurrences, 13 distinct acquisitions, 36 repeat acquisitions avoided (73.5% rounded); no measured click/time/learning claims.
