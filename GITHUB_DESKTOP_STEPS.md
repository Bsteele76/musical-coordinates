# Musical Coordinates — Import Your Own MIDI (website update)

## What this updates

Three website files change or are added under `docs/`:
- `docs/index.html` — homepage's main navigation says **Import & play MIDI**.
- `docs/coordinate_bridge.html` — expands the existing Performance Studio with local MIDI file import, playback, tempo-aware seeking, part selection and a piano roll.
- `docs/midi_reader.js` — new standalone Standard MIDI File parser, loaded locally by `coordinate_bridge.html`.

The package also includes `docs/planet.html` (the unchanged original globe), an optional sample `.mid` file, README, and QA notes. The existing Lean proofs, Python benchmarks and separate hosted torus/fretboard prototypes are not changed.

## Install with GitHub Desktop

1. Download the ZIP, then use **Extract All**.
2. In GitHub Desktop, open the `musical-coordinates` repository and choose **Repository → Show in Explorer**.
3. Copy the **contents of the extracted `docs` folder** into your repository's **`docs` folder**, preserving filenames and replacing the two existing HTML files. **Do not change `.git`.**
4. In GitHub Desktop, expect approximately **3 changed files**: `docs/index.html`, `docs/coordinate_bridge.html`, and `docs/midi_reader.js`. The packaged `planet.html` is unchanged and usually will not show as a change.
5. Enter the commit summary:

   `Add local MIDI file import and piano-roll performance playback`

6. Click **Commit to main**, then **Push origin**.
7. Check the two GitHub Actions workflows and wait for **pages build and deployment** to turn green.
8. Open https://bsteele76.github.io/musical-coordinates/coordinate_bridge.html#phrase-studio and press **Ctrl+F5**.
9. Choose **Import your own MIDI phrase**, then select any standard `.mid` or `.midi` file. To try the package's provided example, use `sample_midi/two_parts_tempo_chords.mid` on your computer.

## Distinguish deployment from browser verification

A green Pages action confirms publication, not every interaction in every browser. Check that the file selection, track filter, piano roll, sound controls and returning to the original lessons function in your browser.
