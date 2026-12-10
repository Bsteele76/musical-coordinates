# Musical Coordinates v1.0.0 — Release Preparation QA

**Stage:** Local release package and GitHub upload candidate; **not yet** a published GitHub tag/release.

## Verified locally on the candidate source snapshot

- Zero-dependency Node model plus three new release-asset checks: **19 passed, 1 intentionally skipped**, no failures. MusicXML's DOMParser-dependent model case is covered in the browser suite.
- Seven Chromium browser user journeys: **7 passed** using the suite's static-page fallback (local HTTP navigation is blocked by this execution environment). These cover reframing, direct editing, undo/redo, chord blocks, MusicXML and MIDI import, step entry, JSON reopen, playback controls, and the embedded homepage.
- JavaScript syntax checks: all distributable `site/*.js` passed Node's syntax checker.
- Static site references: **58 internal HTML href/src paths resolve** within the packaged site.
- Offline ZIP SHA-256 manifest: each listed file digest checked against its ZIP member.
- Release packaging: built from the website snapshot used for the prior successful browser integration workflow, plus a new release page, application-version metadata, and guide links. The newly provided release checks passed on this snapshot.

## Remaining checks after copying the GitHub update

- [ ] Confirm the repository's existing browser integration workflow is still pinned to Ubuntu **24.04**. The release update intentionally leaves it untouched.
- [ ] Confirm **Lean/Python**, **Browser integration**, and **GitHub Pages** pass on the final release-preparation commit.
- [ ] Confirm the site's new `release.html` link and existing editor work on the **published** GitHub Pages URL; locally observed browser HTTP navigation was blocked by container policy.
- [ ] Run the downloadable archive on the user's Windows machine and verify browser audio and optional hardware MIDI as available.
- [ ] Confirm license and provenance of all code/examples and choose the exact target Git commit before creating the v1.0.0 release tag.

**Interpretation:** Model and integration tests are scoped tests; they do not establish musical correctness for all possible imported scores, performance accuracy for all MIDI controllers, or superiority in human learning outcomes.
