# Install the v0.49 public research resources

Prerequisite: v0.49 research already committed (432560f, as shown by green Actions). This is an additive website/navigation update, not v0.50 and not a change to mathematical sources.

1. Extract this ZIP. In GitHub Desktop choose Repository > Show in Explorer.
2. Copy the extracted contents (not the enclosing extraction directory) into the existing repository. Merge folders, do not replace the repository or delete `.git`. No existing files need replacement during the copy.
3. In the repository root, double-click `UPDATE_RESEARCH_LINKS_v0_49.cmd`. It runs a local Windows PowerShell updater, with process-only execution policy setting; no administrator permission, Python, network access or manual code edits are required. Read the result. On failure do not commit until resolved.
4. GitHub Desktop should show additions and two existing modified files: `README.md` and `docs/index.html`. Review their diffs; the only intended changes to those two are marked research blocks. Commit to main and push origin.

Summary: `Expose v0.49 consolidated research on GitHub and website`

After GitHub Pages succeeds, open https://bsteele76.github.io/musical-coordinates/ and click Open research hub. Also check the root GitHub README at https://github.com/Bsteele76/musical-coordinates. Direct new page: https://bsteele76.github.io/musical-coordinates/research-v049/ (available after deployment).

The actual current homepage source could not be retrieved in the build environment; this is why a local insertion script is used rather than a replacement homepage. It verifies required files and expected anchors before writing and is idempotent. The earlier homepage content, including all labs and scripts, is retained. Older status references remain labeled historical by the new block. The research pages are rendered from the exact v0.49 Markdown snapshots; original source links are pinned to commit 432560f. No Lean, application version, old benchmarks or workflows are changed. Windows PowerShell runtime verification and deployment remain pending.
