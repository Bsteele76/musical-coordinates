# Install the synchronized notation-editor playback update

1. Download and **Extract All** from `Musical_Coordinates_Editor_Synchronized_Performance_GitHub_Update.zip`.
2. In GitHub Desktop select your `musical-coordinates` repository, then choose **Repository → Show in Explorer**.
3. Open the extracted package's `docs` folder and the GitHub repository's `docs` folder.
4. Copy **all six** files listed below into the repository's `docs` folder; preserve the exact names and replace matching files. Do **not** touch the `.git` folder.

   - `index.html` (updated main-site embedded editor)
   - `notation_editor.html` (standalone editor)
   - `notation_editor_ui.js` (editor-to-player integration)
   - `notation_editor_performance.js` (NEW)
   - `notation_editor_performance_ui.js` (NEW)
   - `planet.html` (existing synchronized globe; included for compatibility)

   The rest of the site and research code remain unchanged. Do not copy the root `local_qa` folder into a `tests/` folder; the Playwright browser tests are local-only.

5. Enter the commit summary: `Connect editable tablature to synchronized musical performance`
6. Click **Commit to main**, then **Push origin**.
7. Check https://github.com/Bsteele76/musical-coordinates/actions — both Lean/Python workflow and Pages deployment should be green.
8. Open https://bsteele76.github.io/musical-coordinates/notation_editor.html and press **Ctrl+F5**. Use the top navigation **Play edited score** to jump to section 5.

## Live smoke test

- Play the five-column example; a beat display and note highlights should advance while the globe, belt, torus, and fretboard show the current notes.
- Stop and change Bass 2 fret 8 to fret 10. The sounding pitch should change from F3 to G3 and should preview when **Hear edited chords** is checked.
- Change the moment frame from `4:4` to `9:4`. The fret and sounding note should stay put while the coordinate label changes.
- Select a note and increase its duration to 2.5 beats. Seek into the next moment; the sustained note should remain highlighted.
- Import a MIDI or MusicXML excerpt as before, and use this same player to hear the resulting editable guitar-tab interpretation.

## If something doesn't load

Confirm that the new `notation_editor_performance.js` and `notation_editor_performance_ui.js` files are **alongside** `notation_editor_ui.js` inside `docs`, not inside a nested `docs/docs` folder. The globe needs `docs/planet.html`, included in the ZIP.
