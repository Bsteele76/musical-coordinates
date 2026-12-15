# v1.08 local verification

- Reconstructed source from supplied archive and update packages; all 14 files of v1.07 matched byte-for-byte. Of 1,121 baseline files, only README and two navigation HTML files changed (1,118 unchanged).
- 7 new Node tests passed, full model suite: 127 passed, 1 pre-existing conditional skip.
- Python-generated corpus: 3,648 tokens, 2,187 accepted and 1,461 rejected, checked against browser model. 98 regular stacks and 98 endpoint equivalents; 1,176 stack/alignment cases. 4,096 pairs of three-voice lists compared against all 6 permutations (24,576 evaluations, including repeats).
- 3 new Python integrity tests and 53 existing canonical grammar tests passed.
- New Chromium test and previous melody Chromium test passed in embedded fixture mode, with simulated MIDI. Mobile widths 360, 390 and desktop 1280 checked. Actual hardware and hosted navigation not tested locally.
- Static scan: 74 HTML pages, 1,056 local references, 148 fragment references; no missing targets, invalid fragments or duplicate IDs. External/nonlocal links excluded.
- Proof-placeholder guard passed; no Lean compilation performed locally. Full Python regression and hosted GitHub workflows pending.
