# Musical Coordinates · MIDI Performance Studio

## New feature

The existing connected-workbench Performance Studio supports **local, offline-capable MIDI import**. Select a MIDI file on your computer; the page reads its notes entirely in the browser and does not upload the file. It updates the same coordinates across the 3D Musical Planet, 12-location belt, 12×12 modular torus and guitar fretboard.

### Supported

- Standard MIDI Files **type 0 and type 1**, PPQ timing (ticks per quarter note).
- Explicit note-on and note-off, note-on with velocity zero as note-off, variable-length tick encoding and running status.
- Global tempo events, including mid-song tempo changes (default 120 BPM where absent).
- Chords, multiple overlapping notes, multiple MIDI tracks and channels, actual note-on/note-off durations.
- Part selection by **track+channel** (these are *not* inferred independent contrapuntal voices).
- A time-scaled piano roll, seek slider, previous/next onset, pause/play, adjustable speed, repeat and optional browser-synth audio.
- Frame controls 1–12 collections / 1–7 home modes remain manual; neither key nor tonic is inferred automatically.
- Restore the original four teaching exercises using **Back to lessons**.

### Deliberate limitations

- Type 2 / SMPTE-timed MIDI files are rejected with a clear explanation.
- Damper/sustain pedal CC64, pitch bends, program patches, controller automation and percussion instruments are not faithfully synthesized. For files containing CC64, the interface warns that the displayed duration follows note-offs, not pedal sustain.
- Sound is produced using browser oscillators; it is not General MIDI or actual instrument audio. A maximum of 48 currently scheduled tones are synthesized to keep the browser usable.
- The globe overlay shows at most three currently sounding pitches in its supported MIDI 28–96 range. The modular belt and torus show all imported active pitch classes, and the fretboard shows exact pitches in its displayed range. Notes outside the range still appear in the readout and time-scaled roll.
- The piano roll displays a moving window (up to 10 seconds), showing at most 250 notes in that window for responsive performance. Playback data is not truncated by this rendering limit.
- Built-in example phrases remain separate from imported timing and arrangement metadata. The page cannot infer a unique key, collection, mode or melodic voice from MIDI events alone.
- Import limits: 3 MB, 128 tracks, 30,000 note-on events; these protect interactive browser performance.
- MusicXML and audio-derived notes are not yet supported.

### Samples

`sample_midi/two_parts_tempo_chords.mid` is a newly constructed three-track, two-part testing example (overlapping high notes, sustained lower note, mid-piece tempo change). `sample_midi/ode_to_joy_4bars.mid` is a previously generated 15-note example. Neither is an original publisher's performance recording.

### Technical verification

`docs/midi_reader.js` has a CommonJS export as well as `window.MusicalMIDI` for browser use; tests reside in `qa/` (not run by the existing Lean/Python GitHub Actions). Manual browser checks used headless Chromium desktop and mobile widths. No new Lean theorem, machine-checked property or comparative compression result is asserted here.

Reference: [MIDI Association, Standard MIDI Files](https://midi.org/standard-midi-files).
