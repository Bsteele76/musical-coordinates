# Musical Coordinates — Application v1.0.0

**Start here.** This ZIP contains a self-contained copy of the Musical Coordinates browser application, with example MIDI/MusicXML files and all local JavaScript assets. It is a *browser app*, not a compiled Windows installer.

## Windows
1. Extract the **entire** ZIP into a folder, for example `Documents\MusicalCoordinates-1.0.0`.
2. If Python 3 is installed, double-click `START_WINDOWS.cmd`.
3. The launcher opens the local website in your default browser, or prints its `http://127.0.0.1:<port>/index.html` address.
4. Stop the server with Ctrl+C in the command window.

## macOS / Linux
1. Extract all files; open a terminal in the extracted folder.
2. Run `python3 serve_local.py` (or `sh START_MAC_LINUX.sh`).
3. Open the address printed in the terminal.

**No pip install is needed to run the app.** Python 3 is used only to serve static files locally. An installed Chrome/Edge browser is recommended for Web MIDI; controller support still depends on hardware and permission. Never expose this local server on a public network.

## First five-minute test
1. Select `Notation editor` from the homepage.
2. Change Bass 2 fret 8 to fret 10; play/audition the chord.
3. Change the selected column's collection from 4 to 9; verify the fret is unchanged but its point label changes.
4. Switch between permanent numbers and Do–Re–Mi/ocean names.
5. Save editable JSON and reopen it to verify the note data persisted.

## Import an example
Examples are in `site/examples/`. Use the editor's MIDI or MusicXML import. MIDI type 0/1 and a defined subset of uncompressed MusicXML are supported; full engraving and instrument techniques are **not** faithfully imported. Guitar positions are suggested, not dictated by an imported written pitch.

## Important limitations
- Browser synthesizer audio is not a soundfont recreation of imported MIDI instruments.
- This is not microphone-audio transcription and not a native sheet-music engraver.
- The editor's saved v1 schema takes string/fret as primary note-position data; optional note provenance is retained only where modeled.
- A collection/modal-center selection is user-declared analysis, not automatic proof of the music's perceptual tonic.
- The original, externally hosted Solfa Torus Lab and Coordinate Fretboard links require internet; the internal globe, grid, and editor are bundled locally.
- Your saved scores remain local unless you deliberately upload them. You should keep your own exported JSON backups.

See `USER_GUIDE.md` for detailed controls. The latest official versions and research sources are at https://github.com/Bsteele76/musical-coordinates .
