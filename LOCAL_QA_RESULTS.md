# Local QA — Animated Voice-Leading Studio

Validation performed against the three HTML files in this package.

- Node.js `--check`: passed for all inline scripts in `index.html`, `coordinate_bridge.html`, and `planet.html`.
- Headless Chromium at 1440×900 and 390×844: passed.
- Verified 12 belt positions, 144 torus buttons, 78 fretboard buttons, and 8 timeline beats.
- Verified 2- and 3-voice presets, manual step forward/backward, play/pause, register changes, signed-step readouts, and explicit per-beat modal-home changes without changing the sounding bass.
- Verified a representative ocean-coordinate beat and retained two-event workbench editing.
- Verified original homepage research tabs and original globe rotation still function.
- Verified the phrase advances with **Sound on**, without JavaScript runtime errors.
- Verified globe state messaging while using an inline local iframe for browser tests.

**Important:** Because this environment's browser blocked local-server navigation, the QA harness loaded the HTML directly and used an inline `srcdoc` equivalent of the globe inside the iframe. This validates the scripts, animation, and message handling, but does not validate actual deployment or networking on GitHub Pages. Review the public page after deployment.

No Lean proof or Python research benchmark files are changed in this update.
