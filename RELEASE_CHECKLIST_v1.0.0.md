# Musical Coordinates v1.0.0 — Publishing checklist

## Before tagging

- [ ] Copy `repo_update` files into the **root** of the `musical-coordinates` GitHub Desktop repository. Preserve folders; do **not** delete `.git` or overwrite existing research files.
- [ ] Commit with summary `Prepare Musical Coordinates v1.0.0 release and user guide`; push `main`.
- [ ] Check **Lean 4/Python**, **browser integration**, and **GitHub Pages** workflows are green at the new commit.
- [ ] Open the live `release.html` and `notation_editor.html` on desktop; verify note edit, reframe, playback, JSON save and reopen.
- [ ] Download `Musical_Coordinates_Application_v1.0.0.zip`; extract and launch with Python 3 using the included startup script; verify note editing and a sample import.
- [ ] Check copyright/license ownership for all included code and source fixtures. No license has been invented or added by this package.
- [ ] Record the exact final GitHub commit hash in the release description.

## Publish GitHub release

1. On GitHub visit `https://github.com/Bsteele76/musical-coordinates/releases`.
2. Choose **Draft a new release**.
3. **Choose a tag → Create new tag** `v1.0.0` **from main**. Check the target is the successful audited commit.
4. Title: `Musical Coordinates 1.0 — Integrated Editor, Translator, and Performance Studio`.
5. Paste `RELEASE_NOTES_v1.0.0.md` into the release description and replace any candidate wording with the verified final commit.
6. Attach `Musical_Coordinates_Application_v1.0.0.zip`. This is a downloadable browser application, not a `.exe` installer and not a complete reproduction of the research repository.
7. Mark **Set as latest release** if appropriate. Leave *pre-release* unchecked only after all checklist items pass.
8. Publish. Verify the release page shows the asset, correct tag, and correct commit.
9. Leave historical `v0.5.2` untouched. It remains a prior research snapshot.

## If any check fails

Do **not** tag a release as stable. Fix the issue on `main`, rerun, rebuild the artifact from that corrected commit, and repeat the checklist.
