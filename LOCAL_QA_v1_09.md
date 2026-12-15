# Local verification — v1.09

- Reconstructed local baseline; all 15 files in the installed v1.08 ZIP matched before editing. 1,130 existing tracked-by-inventory files unchanged; only README and two site navigation pages modified; no deletions (ignores generated Python caches).
- 3 new JS tests passed; 5,082 allowed control pairs enumerated; 12 explicit worked cases, invalid controls and original registry checked.
- Full JS test suite: 130 passes, 1 existing skip.
- 3 new Python tests passed; 15 targeted earlier publication, curriculum and grammar tests passed.
- 1 new Chromium journey passed using embedded copies of the site assets, all 12 lesson screens, answer reveal/reset, mobile and desktop width, and audio scheduling/stop controls. Initial test wrongly expected hidden answer text to be visible; corrected to assert concealment and reveal.
- Static audit: 77 HTML pages, 1,105 local references, 150 fragments; no missing targets, invalid fragments or duplicate IDs.
- Proof-placeholder guard passed; no new Lean declarations. Full Python and Lean suites and hosted browser integration remain for GitHub Actions.
- Audio scheduling was exercised, but sound audibility and classroom use were not independently validated. No empirical learning or transfer results.
