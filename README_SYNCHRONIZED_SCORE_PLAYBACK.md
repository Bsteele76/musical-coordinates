# Musical Coordinates — Synchronized Score Playback

This update gives the existing bass-first, Excel-like tablature editor an integrated performance panel. **The editor document is the only authoritative pitch/timing source.** There is no export/import copy between two independent apps: playback derives sounding MIDI notes directly from string + fret in each validated score column.

## New features

- Play/pause/stop a passage with a beat timeline, forward/back by onset, loop, tempo (40–240 BPM), and 0.5×–2× speed.
- Hear one selected chord; optionally preview the changed chord when its note pitches or durations are edited.
- During playback, the tablature highlights sounding notes, including notes sustained across later columns.
- Follow those same sounding notes through (a) twelve permanent solfa/ocean locations, (b) a 12×12 flat wrapped-coordinate grid with x +1 / y +5 semitones, (c) the actual bass-first guitar fingering with alternative exact-pitch positions, and (d) the existing 3D Musical Planet embedded with its performance-message API.
- Each active note shows its own effective frame, note name, permanent point and duration, preserving note/column/section/global inheritance.
- Change a collection or modal-center frame while playing: sounding pitches stay put and the coordinate display changes. Changing a note, note duration or column onset pauses playback and rebuilds the timing sequence, preventing stale audio.
- Same functionality in `docs/notation_editor.html` and the embedded editor on `docs/index.html`.

## Important precision boundaries

1. **The player treats column `beat` and note `duration` as the rhythm.** It does not reconstruct an exact source tempo map. Imported MIDI/MusicXML may retain beat-based timing but playback has one manually selected tempo; a changing MIDI tempo map is not carried into this editor player.
2. **Plain ASCII guitar tablature lacks authoritative timing.** Imported tab columns are labeled `symbol order` and played as editable, illustrative beats unless their timing is changed manually.
3. **This is a simple Web Audio tone synthesizer, not guitar instrument simulation.** It does not replicate original MIDI instrument patches, sustain pedals, bends, note articulations, or MusicXML engraving. Play from a browser click to enable audio.
4. **The globe visual API accepts at most three notes in MIDI 28–96.** The belt, torus grid, and guitar fretboard show all currently modeled notes; the globe uses the active **column** frame, while per-note overrides remain visible in the note chips.
5. The 12×12 grid is a flat repeating coordinate projection, not the separately hosted fully interactive torus prototype. Its pitch function is `(collection origin + x + 5*y) mod 12`.
6. Overlapping note durations are displayed and heard exactly as modelled, but guitar fingering ergonomics for long overlapping passages may require human review.
7. Transposition still means changing sounding MIDI pitches and refingering the guitar. Reframing or switching notation does not change pitches.
8. Changes remain in memory until the user downloads the editable JSON. No automatic cloud save or external upload.

## Source modules

- `docs/notation_editor_performance.js`: pure Node/browser timeline model, event index, frame lookup, wrapped-coordinate and fretboard math.
- `docs/notation_editor_performance_ui.js`: playback controller, Web Audio and visual synchronization.
- `docs/notation_editor_ui.js`: integrates the player with editor transactions and selection.
- `docs/notation_editor.html`: new controls and visual components.
- `docs/index.html`: embeds the same updated editor source for the main website.
- `docs/planet.html`: existing interactive globe; included in the package because it handles `mc:performance-frame` messages.

## Testing and deployment

We ran Node core checks, the older editor/translation/import regression tests, and local Playwright browser checks on both direct and homepage-embedded editors. Browser-only scripts live under `local_qa/` (not GitHub's `tests/` discovery directory), avoiding the previous optional Playwright CI dependency issue.

There is **no new Lean theorem** in this package. Green GitHub Actions after upload establishes only that the repository's configured CI and Pages deployment passed; we still recommend a brief live-browser smoke test.
