# Musical Coordinates — Live Capture and Step-Entry Editor

**Website feature update; no new Lean theorem.** This release adds a note-entry panel to the already verified bass-first tablature editor. The published coordinate frame remains separate from sounding MIDI pitches and from physical string/fret positions.

## Two ways to compose

### Step entry

1. Open the Coordinate Notation Editor and scroll to **5 · Play it in. Edit it in the score.**
2. Choose **Step entry**.
3. Click notes on the two-octave on-screen chromatic keyboard (or check **Enable computer-keyboard notes** and use A W S E D F T G Y H U J).
4. Choose the duration, then click **Place chord & move to next moment**.
5. The notes are entered at the selected moment with distinct standard-tuned guitar strings, keeping any existing notes and their fingerings. The selection advances to the next moment, creating a new moment after the end when needed.
6. Continue editing or use the existing spreadsheet cells, modal-frame controls, and synchronized Performance dock.

### Live pitched-note recording

1. Choose **Live: play or record held notes** or click **Start recording** (which selects Live automatically).
2. Enter the capture BPM, then click **Start recording**.
3. Play and release on-screen keys, enabled computer keys, or a connected external MIDI input. The recorder collects pitched note-on/note-off events with beat-relative timing and overlap.
4. Click **Stop take**. Review the note events.
5. Choose beat quantization (**Off / ¼ / ½ / 1 beat**) and **Append** or **Replace**. Click **Insert recorded notes into tablature**. The Performance dock BPM updates to the capture BPM.
6. The captured notes are now regular editor notes: edit pitches, durations, positions, chord codes, and analytical frames; save the editor as JSON or export CSV.
7. **Save raw take JSON** downloads the captured pitched events independently of guitar-string assignment.

## Hardware MIDI input

- Web MIDI permission is requested **only when the user clicks Connect MIDI input**.
- Choose an attached input device from the dropdown, then press MIDI keys. Standard note-on (0x90), note-off (0x80), and velocity-zero note-on as note-off are supported; channels are tracked independently.
- The feature requires an HTTPS/secure browser supporting Web MIDI. Chrome and Edge on desktop are recommended; browser extension or permission restrictions may prevent access in other browsers. The standalone editor is preferred for device permission issues.
- No SysEx permission is requested, no MIDI output is sent, and no captured data is sent to a server.
- On-screen and computer-keyboard entry **do not require** external MIDI hardware.

## Precise boundaries

- Captures **pitched MIDI-style events**, *not* microphone waveforms, singing, acoustic guitar audio, velocity-accurate sampled instruments, sustain-pedal performance, pitch bends, or full DAW controller automation.
- Captured timing is converted to beat units using the fixed BPM chosen at record start; expressive variations remain in the unquantized take. This is not a full tempo-map recorder or quantizing DAW.
- A MIDI/keyboard note has no inherent unique guitar fingering. Each onset is assigned to standard E2–E4 six-string guitar positions within frets 0–24. If it cannot be represented (e.g., outside range, more than six simultaneous attacks, or conflicting playable strings), import fails **without modifying the score**. Save the raw take JSON and retry with another excerpt or format.
- Physical hand-position transitions and overlapping long sustains across successive columns are not guaranteed ergonomic. Review suggested fingerings.
- At most **128 onset moments** per score, 6 notes per onset, and 128 beat maximum per note. Longer takes should be divided into excerpts.
- Analytic collection/modal home is not guessed from a note sequence. Imported and recorded notes inherit the existing frame, or the user may reframe them independently.
- The existing synchronized playback is a simple browser synthesizer; not an exact reproduction of a MIDI instrument patch.
- Captured events and edits remain local in browser memory until downloaded. Refreshing without saving can lose unsaved work. Saved editor JSON is the editable project format; raw-take JSON contains the capture events but is not yet an editable score project.

## Files changed

- `docs/notation_editor_capture_core.js` — pure pitch-event recorder, timing grid, safe guitar assignments, step-entry, MIDI-message decoding.
- `docs/notation_editor_capture_ui.js` — recording/step keyboard, Web MIDI permissions and device selection, visual feedback, raw-take download.
- `docs/notation_editor_ui.js` — connects capture transactions to the existing undo/editor model and synchronized player.
- `docs/notation_editor.html` — capture panel, controls, guidance, and script imports.
- `docs/index.html` — updates the already-embedded editor source and homepage navigation; its fully self-contained notation iframe can be used without a separate notation-editor link.

Run browser tests locally from `local_qa/` using Chromium/Playwright. These files are intentionally **not** installed into GitHub's `tests/` directory: CI previously lacked Playwright and the mathematical workflows do not need it.
