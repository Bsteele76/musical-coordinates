# Musical Coordinates — Spreadsheet-Style Notation Editor

This package updates the verified direct-entry guitar notation editor with **rectangular cell selection, copy/cut/paste, full-chord/whole-moment duplication, blank-moment insertion, and undo/redo**. It also updates the embedded editor on the homepage.

## The website now supports

1. **Direct entry**: click a six-string tablature cell; type a fret `0`–`24`; press Enter. Clearing a fret removes that note. The low/heavy E string (Bass 1) remains the top row.
2. **Select a rectangle**: Shift-click the far corner after selecting a cell. Or use **Select range** (touch-friendly), followed by a second cell click. Buttons **Select chord** (all six strings in the active moment) and **Select all cells** are available.
3. **Copy / Cut / Paste copied block**: copy all selected fret cells, including empties. Internal editor-to-editor clipboard copies retain each note's duration and optional note-level analytical frame. Exact original source-event attribution is *not* falsely copied to new musical events. Paste overwrites exactly the addressed cells, even where the clipboard has blanks. Everything else is unchanged.
4. **Excel-style TSV**: copy writes a tab-and-newline text representation of fret numbers. Use **Paste an Excel/TSV fret grid** to enter rows (physical strings, Bass 1 first) and columns (musical moments), then paste the block starting at the selected cell. Plain TSV does *not* preserve note duration or source metadata: imported numbers become duration-1-beat events, with inherited analytical frames. Paste via Ctrl+V also works when focus is on a selected tablature cell outside an active input. Clipboard permissions may depend on the browser.
5. **Duplicate selected chord/moments**: creates new full columns containing their original chord text, literal construction codes, frame overrides, note durations, and guitar positions. Future beat onsets are shifted as needed to preserve chronological order. Unlike a fret-only paste, this duplicates full column annotations.
6. **Insert blank moments**: choose 4, 8, or 16 new chronological columns, within the editor's 128-column limit.
7. **Undo / Redo**: back out the last 30 changes made through editor transactions. Ctrl/Cmd+Z, Ctrl/Cmd+Shift+Z, or Ctrl/Cmd+Y work when not typing in an input box.
8. Existing **reframe, relabel, transpose, MusicXML/MIDI import, alternate guitar fingering, literal chord-code storage, editable JSON and CSV export** remain.

## Information boundaries

- This is a tablature grid editor, not a complete music engraver. The internal document preserves supported string, fret, onset, note duration, section, chord text, original construction code, and frame fields.
- The fret-position paste reuses **the same fret numbers on destination strings**. Pasting a block to different string rows can change the sounding pitches; it is not automatic pitch-preserving re-fingering.
- External TSV is intentionally **fret-only**. For complete preservation of note duration, exact melodic events, frame overrides, and chord annotations, save the **editable JSON document**.
- Full column duplication preserves explicit chord labels and original construction codes *literally*. It does not verify the musical meaning of the custom chord code.
- Empty entries within a paste clear destination cells. Invalid frets, out-of-bounds strings, or too many columns cause the **whole paste to be rejected** without partial changes.
- The maximum remains 6 physical guitar-string rows, 24 frets, and 128 moment columns. It is not designed to hold an entire long song in one document; import and edit manageable excerpts.

## Publishing

Copy the **four files inside `docs/`** from the ZIP into `musical-coordinates/docs/` in the same relative paths. Do not modify `.git`. Commit in GitHub Desktop with `Add spreadsheet-style chord and tablature block editing`, then **Push origin**. Check GitHub Actions for the usual Lean/Python and Pages workflows. Refresh the live website using Ctrl+F5.

Updated pages: `https://bsteele76.github.io/musical-coordinates/notation_editor.html` and the embedded editor on `https://bsteele76.github.io/musical-coordinates/`.

## Tests

- `node local_qa/bulk_editor_check.js` (11 new pure-data tests)
- `node local_qa/editor_regression.js`
- `node local_qa/score_to_tab_check.js`
- `node local_qa/translation_regression.js`
- `python local_qa/bulk_browser_check.py` (optional Playwright + Chromium)
- `python local_qa/embedded_browser_check.py` (optional Playwright + Chromium)
- `python local_qa/regression_browser_check.py` (optional Playwright + Chromium)

None of the optional Playwright files go into the normal Python `tests/` folder, preventing the earlier missing-dependency CI issue. This update adds no Lean theorem.
