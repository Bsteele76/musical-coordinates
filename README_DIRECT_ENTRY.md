# Musical Coordinates · Direct-Entry Tablature and Score Import (website update)

## What changed

The editor now accepts direct fret editing inside its bass-first six-string tablature. Click any fret cell, type 0–24, press **Enter** to save, **Tab** to move, **arrow keys** to move to nearby strings, **Escape** to cancel, or clear the input and press Enter to remove a note. The edited note recalculates its absolute MIDI pitch and the collection-relative location; switching a location-label display or reframing never changes its physical pitch.

The **Import source material** section now accepts local uncompressed MusicXML (`.musicxml`, `.xml`) and Standard MIDI (`.mid`, `.midi`) files. Select parts/voices/channels and a 1–128-onset excerpt; click **Import selected score events as editable tab**. Every selected sounding attack must fit the six-string standard-tuned guitar representation (open E2, A2, D3, G3, B3, E4; frets 0–24). The importer rejects unplayable notes, >6 attacks at one onset, unavailable string combinations, and durations outside the editor bounds rather than silently deleting pitches. You can change auto-chosen fingerings using the **Same pitch, different fret** suggestions in the selected note inspector.

Only selected onset events are imported. The original file remains on your computer. Other score features (written beaming, spelling, dynamics, bends, pedal, controllers, voice-leading intentions, original guitar fingering when unspecified) are not all represented in this editor. Section, measure and continuous written rhythm semantics beyond preserved quarter-note onset and duration are not re-engraved. Import does not infer key, collection or modal center. Simultaneous attacks are placed as guitar chords; possible clashes from notes sustaining over successive attacks are reported, and a position preview is not a proof of a playable real-time fingering.

Imported source event provenance is preserved in each modeled note under `source` in the JSON export. Hand edits mark `sourceEdited: true` to distinguish current edited pitches from the original source event. The old literal chord-construction codes remain unchanged and are not guessed.

## Publishing

Copy only everything **inside `docs/`** from this ZIP into `musical-coordinates/docs/`, preserving subfolders and replacing matching files. Do not overwrite `.git`. GitHub Desktop summary: `Add direct tablature cell entry and MusicXML MIDI score-to-guitar import`. Commit to main, then Push origin. Check GitHub Actions for the Lean/Python workflow and GitHub Pages deploy. Refresh the website with Ctrl+F5.

Standalone page: https://bsteele76.github.io/musical-coordinates/notation_editor.html
Main page with embedded editor: https://bsteele76.github.io/musical-coordinates/#notation-editor-inline

## Local checks

The `local_qa/` folder contains Node tests and an optional Playwright browser check. These are **not** copied into your repository's `tests/` folder or wired into the Python-only Actions job. Node checks: `node local_qa/score_to_tab_check.js`, `node local_qa/editor_regression.js`, `node local_qa/translation_regression.js`. Browser check: `python local_qa/browser_check.py` in an environment with Playwright and Chromium. No new Lean proof version is claimed.
