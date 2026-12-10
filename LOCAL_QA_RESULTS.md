# Direct frame and point-name controls · test report

- JS syntax check: `node --check docs/notation_editor_ui.js` and `node --check docs/notation_editor_core.js`: **passed**.
- Chromium standalone browser test: **passed**, including 5 moment frame selectors, in-place 4:4 → 9:4 changes, modal home 4 → 6, resetting to inherited frame, and F3 pitch preservation.
- Label switching: **passed** for `8(4)`, `8(Fa)`, `8(Lydian)`, `8(F)`.
- Ocean node: **passed** for point 6.5 as `Li`, and original point abbreviation `ab`. Mode labels retain ocean solfa names. Point 7 is `Ti`/Locrian.
- Note-specific override precedence over column frame: **passed**.
- JSON export and current notation text export: **passed**.
- Mobile document overflow check at 390px: **passed** (table scrolls horizontally inside its container).
- Embedded homepage editor via button and `iframe srcdoc`: **passed** with the same frame and label controls.
- No new Lean proofs; existing mathematical research files were not modified.

Tests were run locally against the exact files in this package. GitHub Pages deployment needs the user's normal GitHub Desktop commit/push and Actions verification.
