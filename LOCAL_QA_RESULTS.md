# Local QA — Live Capture and Step Entry

## Verified on this generated package

- **14 pure capture model checks PASS:** note-on/off timing, channel-aware overlap, stop-with-held-notes, MIDI note-on/velocity-zero off, grid quantization, no-quantization, append timing, replace, original-document immutability, unplayable notes rejected, overfull chords rejected, 128-column limit, step-entry placement, and moment advance.
- Prior **editor core**, **score-to-tab**, **11 block-editor checks**, **translation model**, and **15 synchronized playback core checks**: PASS.
- Local Chromium/Playwright interactive test: PASS for standalone editor and homepage embedded editor. Tests covered onscreen step-note selection and insertion, live on-screen note recording and note release, append to existing document, synchronized audio player, saved JSON event provenance, mobile layout, and simulated USB MIDI input permission/selection/note messages/replace/disconnect.
- Prior synced-performance browser regression PASS: score playback, frame-only rotations, sounding pitch edits, sustained notes, score audition, export, desktop/mobile, and embedded page.
- JavaScript syntax and zip contents verified.

**Hardware limitation:** We tested MIDI input with an **emulated Web MIDI port**, not an actual physical keyboard. Real device behavior and browser permission dialogs still require user testing on GitHub Pages HTTPS.

**Other limitations:** Browser CI was not added to GitHub's standard `tests/` discovery. This update makes no new Lean theorem claim. Green Pages builds certify deployment, not physical MIDI-device or audio hardware behavior.
