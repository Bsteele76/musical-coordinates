# Local QA results — MIDI Performance Studio

- **Node parser test: PASS.** Valid type 0 and type 1, tempo change at tick 480, 4 concurrent/overlapping note events across two selected parts, zero-velocity note-off, running status, exact onset and release timestamps, rejection of unsupported type 2/SMPTE/truncated/oversized files.
- **Chromium desktop 1440×900: PASS.** Local file import, metadata display, 2 selected MIDI parts, simultaneous chord tones, piano roll, time slider, step forward/backward between note onsets, tempo-aware seeking, sound-enabled play/pause, audio-disabled visual animation, playback-speed selection, repeat control presence, part filtering, manual mode/collection changes, malformed MIDI errors, restore four original lessons, no JavaScript page exceptions or horizontal viewport overflow.
- **Chromium mobile 390×844: PASS.** Same UI workflow with no viewport overflow or JavaScript exceptions.
- **Legacy research page: PASS.** Six-chapter tutorial still switches between tabs, local website navigation reflects the new MIDI import.
- **Existing 3D globe: PASS.** Iframe loaded and earlier tests verified frame communication; imported notes pass through the same known three-voice message format, with only the supported pitch/range subset displayed.
- **ZIP integrity:** checked after building.

## Not covered

Full General MIDI hardware rendering, pedal-sustain expressivity, MusicXML, arbitrary live audio recognition, all web browsers, and full real-world-file corpus testing. GitHub CI still needs to run after upload; passing browser tests do not equal production deployment verification.
