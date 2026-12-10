# Fix for the first Musical Planet launch button

## What changed

The original homepage linked its first card to the relative file `planet.html`. That URL works only if `docs/planet.html` was uploaded and GitHub Pages has published it. Your screenshot doesn't show the resulting error, so we cannot confirm whether missing file, cache, or browser behavior was the cause.

The repaired homepage no longer depends on that file for its main globe interaction:
- "Launch the interactive globe" takes you to the embedded 3D globe on the same page.
- The globe's complete original HTML is embedded into `docs/index.html` using an iframe `srcdoc`, including its JavaScript and audio code.
- "Expand globe to full screen" uses the browser's fullscreen interface and does not request `planet.html`.
- `docs/planet.html` is included as an unchanged standalone copy for later direct access, but it is not required to make the main button work.
- Existing research tabs, proofs, links, and the rest of the homepage are left intact.

## Publish with GitHub Desktop

1. Download ZIP and choose Extract All.
2. Open the `musical-coordinates` repository in GitHub Desktop. Select Repository → Show in Explorer.
3. Open `docs` inside the repository.
4. Copy `docs/index.html` from the extracted ZIP over your repository's `docs/index.html`. Choose Replace.
5. Also copy `docs/planet.html` into the same `docs` folder (recommended for the standalone URL).
6. Return to GitHub Desktop. Summary: `Fix globe launch button with embedded standalone globe`.
7. Commit to main and Push origin.
8. After GitHub Pages finishes, reload https://bsteele76.github.io/musical-coordinates/ using Ctrl+F5.
9. Click the first card. It should scroll to the interactive globe farther down on the same page. Try the +1 button and Expand globe to full screen.

The original torus and fretboard hosted links are unchanged. No Lean/Python source files are replaced.
