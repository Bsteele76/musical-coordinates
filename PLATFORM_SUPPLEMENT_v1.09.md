# v1.09 — Music across the curriculum

Built on the author-reported verified v1.08 commit `019bb4a`. This additive platform supplement translates the v0.88 interdisciplinary audit into twelve practical lessons with 305 suggested instructional minutes, 24 musical questions and 12 independent nonmusical worksheet tasks. No instrument is required. The teacher guide contains the narration, worked examples, conventional-representation barriers, fair controls, activities and answers.

## Scope

The browser reuses the established v0.92 coordinate functions, v0.98 identity registry, and v1.08 bounded chord grammar and voice-leading engine. It provides a number line, circular views, weighted lattice, registered paths and voice-leading diagrams, adjustable inputs, numerical results and locally synthesized audio. The five- and seven-note sets are highlighted separately. The classroom page does not require an account, MIDI input or microphone. The worksheet has no answers; the teacher guide supplies them.

The mathematical kernels are shared operations. The house, geographic travel, astronomical rotation and historical indexing illustrate carefully scoped analogies, not physical equivalences. Historical BCE/CE labels have no year zero; assigning 1 BCE an arithmetic index of 0 is a bridge for counting corresponding year boundaries. Frequency examples assume A4=440 Hz and 12-tone equal temperament. Enharmonic equality of pitch class does not imply identical semantic or harmonic function. The voice-leading search is restricted to equal voice counts and ±1 octave per destination occurrence.

A conventional curriculum explicitly using equivalent numerical coordinates, stable identities and independent frames is a legitimate integrated control. No claim of measured learning advantage, general-education transfer, official standards alignment or peer review is made. Teachers should use novel nonmusical assessment items and matched instructional controls before drawing such conclusions. The teacher scripts and planning durations are proposed, not validated.

## Verification

Run `node --test integration/model/*.test.js`, `python -m unittest discover -s tests -p 'test_*.py' -v`, and the established browser workflow. The new model test enumerates 5,082 permitted control combinations, with separate explicit expected worked cases. The 7 new automated tests (3 JS, 3 Python, 1 Chromium journey) passed locally. See `LOCAL_QA_v1_09.md` for scope. No formal modules or existing model cores were edited. No new Lean declarations.
