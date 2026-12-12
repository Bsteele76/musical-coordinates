# Install the featured research-paper update (v0.49)

This ZIP supersedes the earlier v0.49 public research resources ZIP. It works whether or not you installed that earlier public update. Prerequisite: consolidated v0.49 research (commit 432560f). No mathematical or application code is changed.

1. Extract the ZIP. GitHub Desktop > Repository > Show in Explorer.
2. Copy the extracted contents into the repository root (merge folders; never replace the repository or delete `.git`). If prompted, replace only matching resource files supplied by this ZIP.
3. Double-click `UPDATE_RESEARCH_LINKS_v0_49.cmd` in the repository root. It runs a local PowerShell updater, with no administrator permission or manual coding. Wait for SUCCESS. On failure stop and share the message.
4. Review the GitHub Desktop diff. The only intended changes to existing main files are the marked research blocks in README.md and docs/index.html. Commit and push.

Summary: `Feature v0.49 plain English research paper and permanent research links`

After GitHub Pages deployment, open the main website and verify the prominent Read the Research Paper link, PDF and research hub. Stable addresses:
- https://bsteele76.github.io/musical-coordinates/research/paper/
- https://bsteele76.github.io/musical-coordinates/research/paper/musical-coordinates-research.pdf
- https://bsteele76.github.io/musical-coordinates/research/
- https://bsteele76.github.io/musical-coordinates/research/mathematics/
- https://bsteele76.github.io/musical-coordinates/research/evidence/
- https://bsteele76.github.io/musical-coordinates/research/proofs/

The prior research-v049 addresses remain accessible as versioned archives. Future releases should update the stable links without deleting the archives. The paper body is unchanged from the v0.49 Markdown; public title, PDF layout and navigation are new. The actual homepage/README source was not available for inspection; the updater checks the existing anchors and preserves content outside its marked block. Windows execution and live deployment require verification on your machine. No Lean, lab or workflow files are replaced.
