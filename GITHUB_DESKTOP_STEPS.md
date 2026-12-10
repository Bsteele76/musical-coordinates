# Musical Coordinates — Connected Coordinate Workbench Update

The package contains three website files (no Lean/Python files are replaced):
- `docs/index.html`: adds a prominent Connected Workbench panel and navigation, corrects the v0.21 verification status, preserves the original six-chapter research tutorial and the embedded globe.
- `docs/coordinate_bridge.html`: new synchronized three-view interactive demonstration (12-location belt, 12×12 torus grid, 6-string fretboard), two voices, signed semitone changes and playback.
- `docs/planet.html`: retains the original 3D globe and adds optional `?collection=4&home=6&register=0` initial-frame parameters so the workbench can open the globe in a matching frame.

## GitHub Desktop upload
1. Download the ZIP and choose **Extract All**.
2. Open the `musical-coordinates` repository in GitHub Desktop, then Repository → Show in Explorer.
3. In the extracted ZIP, open `docs` and copy all three HTML files into your repository's `docs` folder. Choose **Replace** for `index.html` and `planet.html`.
4. Summary: `Add connected coordinate workbench across globe torus and fretboard`.
5. Commit to main and **Push origin**.
6. Wait for GitHub Pages deployment, then refresh https://bsteele76.github.io/musical-coordinates/ using Ctrl+F5.
7. Click **Connected workbench** and try: choose 4:6 or 6:2, choose a voice event, click a fret or torus cell, play the voices, then click **Open 3D globe at this frame**.

## Expected boundaries
- Original ChatGPT-hosted Solfa Torus Lab and Coordinate Fretboard are linked but not modified, and their settings do **not** synchronize automatically with this new page.
- New workbench contains its own internally synchronized three-view explanation implementing the project's stated coordinate rules.
- The 12x12 torus is mathematically a modulo-12 grid (one semitone horizontally, five semitones down); it is not a literal 3D torus rendering.
- Collection and modal-center changes do not change the 4 registered pitches; register changes shift all four by ±12 MIDI semitones.
- The original research tutorial is retained as a historical instructional snapshot; newer Lean modules live in main.
- The links and HTML behavior were locally browser-tested. The live GitHub Pages publishing result requires the GitHub Actions run and a user-side check.
