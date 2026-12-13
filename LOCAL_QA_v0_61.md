# Publication QA — v0.61

- Both five-page Letter PDFs rendered with Poppler and visually inspected; generated from the same Markdown as the HTML papers.
- 68 relative HTML links checked; all resolve inside this package except 7 expected links to the existing homepage and archived v0.49 hub. Those are intentionally preserved in the repository, not replaced.
- 414 source-linked declarations across 25 recovered modules; added 16 exact repaired v0.60 source entries to the v0.59 inventory; SHA-256 recorded. 32 of 57 root imports remain individually unaudited.
- CITATION.cff parses as YAML; full CFF schema validation not performed. Author metadata uses Robert Steele (Bob Steele).
- Prior updater reused with updated required paths and marked content. Simulated marker replacement against actual v0.49 blocks is idempotent and retains surrounding content. Windows PowerShell execution and live site deployment not tested here.
- Related work checked using publisher, journal, Princeton and arXiv records. Prismriver publication DOI was not accessible, so cite the arXiv record. Direct implementation comparison not performed.
- No Lean, benchmark, test or interactive lab source changes. No fresh Lean compilation or full Python regression rerun in this publication-only release. Verified source checkpoint aadc390 based on author screenshot, previous v0.60 QA reports 314 tests. Current live website could not be fetched.
- ZIP contains only publication files and targeted updater; prior archives remain untouched.
