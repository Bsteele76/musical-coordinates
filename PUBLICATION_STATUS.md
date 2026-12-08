# Publication checklist — public candidate v0.5.2

This repository was assembled from the owner's uploaded snapshot of the **private** development repository on December 8, 2026. It is not the original repository history.

**Completed in this candidate:**
- Removed 34 redundant file entries and numerous historical upload instructions and drafts; retained only one canonical module of each name.
- Included all six canonical `.lean` modules and the original project definition.
- Moved the Version 0.5 Python tests and census generator into their correct import/discovery folders.
- Included a 168-case constructed dataset and a source-generating consistency test.
- Excluded all exploratory Excel files and third-party musical score transcriptions.
- Applied the owner-selected MIT license to original software with explicit exceptions for manuscripts and datasets.
- Regenerated the historical v0.4 paper PDF from its Markdown text with corrected character encoding; no mathematical claims were modified.
- Scanned all files from the provided ZIP with common credential-pattern checks (no obvious matches); **this is not a comprehensive audit**.

**Before changing this NEW repository to Public:**
1. Upload the contents of this ZIP to `Bsteele76/musical-coordinates` (new repository). Do not import/merge the old private repository or its history.
2. Confirm the complete file list, attribution and current licensing notice (MIT copyright holder displayed as `Bsteele76`).
3. Open **Actions**, confirm the `lean` job and `python` job both pass in the *new* repository. The newly discovered v0.5 Python tests must also pass.
4. Inspect the first commit for unintended files or personal information; correct before visibility change.
5. When satisfied, change **Settings > General > Danger Zone > Change repository visibility** to Public, then create a new public release tag corresponding to this *new* verified commit. The old private `v0.5.1` tag does not automatically transfer.

The markdown working paper is from v0.4 and is not peer reviewed. It is retained as a historical reference, not misrepresented as a new v0.5.2 paper.
