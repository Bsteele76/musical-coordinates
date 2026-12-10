# Publish Musical Coordinates — Integration & Reliability Candidate 1

1. Download and **Extract All** from the ZIP.
2. In GitHub Desktop select `musical-coordinates` → **Repository** → **Show in Explorer**.
3. Copy the *contents* of the extracted package root into the repository root, preserving these paths:
   - `docs/index.html` (replace)
   - `docs/notation_editor.html` (replace)
   - `docs/notation_editor_ui.js` (replace)
   - `docs/notation_integrity.js` (NEW)
   - `integration/model/score_integrity.test.js` (NEW)
   - `integration/browser/test_site_workflows.py` (NEW)
   - `.github/workflows/browser-integration.yml` (NEW)
   - `docs/examples/sample_two_voice.musicxml` and `docs/examples/two_parts_tempo_chords.mid` (test fixtures; preserve their folders)
   - `README_INTEGRATION_RELIABILITY.md` (NEW)
   Do **not** replace/delete `.git` or any existing Lean, benchmark, `tests`, or CI files.
4. Ensure GitHub Desktop shows changes under `docs`, `integration`, and `.github/workflows`. If hidden `.github` was missed by Windows Explorer, manually copy its new workflow file.
5. Commit summary: **Add independent website integration and score integrity checks**
6. Click **Commit to main**, then **Push origin**.
7. Open https://github.com/Bsteele76/musical-coordinates/actions . Expect the existing Lean/Python workflow and Pages workflow, **plus the new separate Browser integration workflow**. The browser workflow installs Playwright in its own job; normal mathematical tests stay dependency-free.
8. After all checks pass, press Ctrl+F5 on https://bsteele76.github.io/musical-coordinates/notation_editor.html . At the top, click **Check score consistency** and try the Enter / Translate / Play shortcuts.

If one workflow fails, open the red job and share its error details. Do not replace the entire site or change other tests without diagnosing that job.
