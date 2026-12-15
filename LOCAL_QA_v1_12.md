# Local QA — v1.12

- All 16 files in the v1.11 update matched the reconstructed baseline byte-for-byte before editing.
- 43 v1.x Python tests passed, including three new syllabus tests; four v0.99 release-audit tests also passed.
- Existing JavaScript suite: 141 passed, one existing conditional skip, zero failed (run before the direct-module startup change; that startup change was subsequently exercised in the course browser tests).
- Nine local Chromium tests passed: one new syllabus route/checklist test, three earlier release-navigation tests, two foundational-course tests (including one new direct-module test), one mansion round-trip and two fluency tests.
- Local browser network navigation was blocked (`ERR_BLOCKED_BY_ADMINISTRATOR`); tests used embedded copies of the local website assets. The syllabus fixture resolves actual link hrefs to local pages rather than performing HTTP clicks; its storage is mocked. CI uses actual HTTP navigation and browser storage. Direct-module fixture supplies the URL query string to the actual parser. The initial navigation attempt failed due to the browser restriction, not an established website defect.
- 83 HTML pages, 1,441 local references, 252 HTML fragment links. No missing local targets, bad fragments or duplicate HTML IDs. 1,817 external or nonlocal reference occurrences were excluded by the static audit. All original homepage and research-hub link destinations remain present. No claim that all external URLs are live.
- The public homepage retrieved via web appeared to show an older v0.91 snapshot; the v1.10 URL could not be retrieved. Current deployed v1.11 could not be independently browser-verified here. The author's screenshot verifies the configured workflows, not every physical use case.
- No new Lean modules or proofs; full Lean/Python/browser CI is pending after installation.
