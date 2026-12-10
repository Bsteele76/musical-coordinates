# Spreadsheet Editor — Local QA

Completed against files in this update package, 2026-12-10.

- PASS: `node --check docs/notation_editor_bulk.js` and `node --check docs/notation_editor_ui.js`.
- PASS: 11 new bulk-editor core tests: rectangular copy, metadata preservation, fret-only TSV, atomic paste, selective clearing, long passage extension, moment duplication, strict bounds, Solfa reframing and JSON round-trip.
- PASS: Existing editor core regression.
- PASS: Score-to-guitar conversion regression.
- PASS: Original translation logic regression.
- PASS: Standalone Playwright browser test: rectangular select/copy/paste, TSV paste, chord duplication, eight-moment insertion, undo/redo, fret direct editing, JSON export, desktop and mobile.
- PASS: Homepage embedded editor Playwright browser test: copy/paste, undo/redo and MIDI import.
- PASS: Earlier direct-entry browser regression: MIDI/MusicXML import, refingering, input keyboard navigation, JSON, embedded homepage and mobile.
- PASS: One-off manual browser test of Shift-click range selection immediately after an inline fret edit.

Notes: Tests were executed locally, *not* in GitHub Actions. The package touches only website files, no Lean proofs. Browser-only QA remains outside the repository's standard Python test-discovery folder.
