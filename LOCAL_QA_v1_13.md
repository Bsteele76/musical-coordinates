# Local QA v1.13

- All 35 files of v1.12 matched local baseline.
- 89 HTML pages; 1,985 local references; 384 fragment links; zero missing, invalid fragments or duplicate IDs. 1,837 external/nonlocal references skipped (not independently validated).
- Homepage raw HTML: 346,323 → 10,783 bytes (96.9% smaller); 3 embedded frames relocated to the preserved lab; this is not a measured page speed.
- 39 lesson Markdown extracts verified against original syllabus; all original competencies and scripts unchanged.
- 57 targeted Python tests passed, including four new public refinement checks and prior v0.96–v1.12 checks.
- 141 JavaScript tests passed; one existing conditional skip.
- 12 local Chromium fixture tests passed, including two new public journeys, prior syllabus, release navigation, platform, mansion, fluency, and relocated embedded notation editor tests. New public pages checked at widths 320, 390, and 1280 pixels. One new real HTTP legacy-bookmark test skipped in fixture mode. An attempted local HTTP run was blocked by the runtime (ERR_BLOCKED_BY_ADMINISTRATOR); the test remains in the normal hosted CI suite.
- Formal proof-placeholder guard passed; no new Lean declarations or changes to existing Lean files. Complete Lean and full Python regressions not run locally.
- 1,151 existing repository files unchanged (excluding caches); no file deletions. Existing application/core JS engines, curriculum JSON, recording syllabus and citation files byte-identical.
- Public web response returned older homepage; current v1.12 URL and two external prototype URLs could not be independently retrieved. Hosted deployment and full external-link checks pending. Independent usability/accessibility testing, hardware validation and human learning experiments remain outstanding.
