# Install the live note capture update via GitHub Desktop

This update starts from the existing verified **Synchronized Coordinate Notation Editor**. It does not replace Lean modules or benchmark results.

1. Download `Musical_Coordinates_Live_Recording_Step_Entry_and_MIDI_GitHub_Update.zip` and choose **Extract All**.
2. In GitHub Desktop, select `Bsteele76/musical-coordinates`, then **Repository → Show in Explorer**.
3. Open the extracted package's `docs` folder. Copy these five files into the repository's `docs` folder, preserving names:
   - `index.html` (replace)
   - `notation_editor.html` (replace)
   - `notation_editor_ui.js` (replace)
   - `notation_editor_capture_core.js` (new)
   - `notation_editor_capture_ui.js` (new)
4. Do not replace `.git`, the existing Lean modules, or other JavaScript modules.
5. Commit summary: `Add live MIDI recording and step entry to coordinate notation editor`
6. **Commit to main** → **Push origin**.
7. Inspect https://github.com/Bsteele76/musical-coordinates/actions for green Lean/Python and Pages runs.
8. Open https://bsteele76.github.io/musical-coordinates/notation_editor.html#coordinate-capture and hard-refresh with **Ctrl+F5**.
9. For a hardware-free test: choose **Step entry**, click C4 and E4, click **Place chord & move to next moment**, then Play. For live capture: choose **Start recording**, press and hold A3 on the onscreen keyboard, release, Stop, and insert the recorded take into tablature.
10. If using an external MIDI keyboard, test in Chrome/Edge over HTTPS, click Connect MIDI input, approve the browser permission, and select the correct input port. External hardware behavior has not been tested here.

README and local QA files are outside `docs` and do not need to be copied to publish the site. No standalone server or packages are needed on the published GitHub Pages site.
