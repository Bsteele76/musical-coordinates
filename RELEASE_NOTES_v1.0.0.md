# Musical Coordinates — Application v1.0.0

**Release status:** package prepared for GitHub publication; the official release is not created by this ZIP. Publish the GitHub `v1.0.0` release only after uploading the update, checking all workflows, and smoke-testing the installed application.

## Highlights

- One browser app connecting editable bass-first guitar tablature with independent 12-collection and seven-modal-home settings.
- Permanent seven-point Do/Re/Mi/Fa/Sol/La/Ti names and five chromatic-ocean names De/Ri/Fo/Sa/Li, plus numbered and short-code views.
- Direct fret editing, spreadsheet-style block copy/paste, chord columns, measure/section/note-specific frames, and undo/redo.
- Distinct **Reframe** (preserve sounding pitches) and **Transpose** (change sounding pitches and propose playable voicings).
- Limited MIDI and uncompressed MusicXML import with edit-ready six-string guitar realization; editable JSON/CSV/text export.
- Optional live MIDI-style capture and step entry; synchronized browser playback and note-highlighting on globe, torus grid, and fretboard.
- Score-consistency check and independent automated Chromium browser user journeys.

## Tested milestone

The project owner supplied GitHub Actions screenshots showing successful Lean/Python cross-checks and the dedicated Chromium browser integration workflow after an Ubuntu 24.04 runner repair at commit `ad1c16d`. This is evidence for those configured workflows at that commit, **not** verification of a new release tag or every hardware/browser environment. The v1.0.0 release candidate packaging and the release-page update must be checked separately.

## Scope boundaries

- The current saved document schema `musical-coordinates.notation-editor.v1` stores guitar string/fret as primary physical placement; it is not yet a general pitch-authoritative optional-fingering composition format.
- MusicXML features such as full engraving and compressed `.mxl` are not included. MIDI device capture is browser/hardware dependent. No microphone audio recognition.
- The browser synth is illustrative and does not reproduce original instrumental timbres, all MIDI controllers, or every expressive timing instruction.
- Chord interpretations can be ambiguous; custom construction tokens are preserved without assuming an unverified grammar.
- The external original Solfa Torus Lab and separately hosted fretboard are links, not bundled editable source.
- Automated mathematical and application tests establish defined properties and workflows; they do not prove the system is better for human learning.

## Files to attach as GitHub Release assets

- `Musical_Coordinates_Application_v1.0.0.zip` — full downloadable browser application, local launch scripts, quick start, user guide, examples, and manifest.
- GitHub automatically provides source archives from the tagged repository; **do not label the application-only ZIP as the complete Lean research source**.

## Suggested tag/title

Tag: `v1.0.0`  
Title: `Musical Coordinates 1.0 — Integrated Editor, Translator, and Performance Studio`

After publishing, confirm the tag points to the intended green commit and that the attached ZIP launches successfully on a clean extraction.
