# Connected Musical Coordinates — Voice-Leading Performance Studio

## New in this website-only increment

An eight-beat phrase sequencer now sits near the top of `docs/coordinate_bridge.html`, with four original (not transcribed) patterns:

| Preset | Voices | Teaching idea |
| --- | --- | --- |
| Contrary motion | 2 | Independent directed motion with opposite signed intervals |
| Changing modal home | 2 | Constant MIDI bass pitch while the modal center changes 6 → 1 → 2 → 6 |
| Three independent voices | 3 | Simultaneous registered parts and multiple signed deltas |
| Chromatic oceans | 2 | Sounding notes that do not coincide with the seven collection points |

## Shared musical data

The **clock** indexes collections as 1 = A through 12 = G-sharp.
The **home** indexes fixed points 1 Do / Ionian through 7 Ti / Locrian.
The seven local semitone offsets from an Ionian origin are [0, 2, 4, 5, 7, 9, 11].
Every note event carries an actual sounding MIDI number, including its register.
The torus cell at (x,y) uses `p = (collectionOrigin + x + 5*y) mod 12`.
Every equivalent torus cell for the sounding pitch class lights up; repeated torus cells are not distinct pitch classes.
The fretboard shows open string through fret 12 in standard tuning; each matching physical MIDI position is indicated.
The belt and torus are pitch-class views. The fretboard and octave star rings preserve exact registered pitch.

## 3D globe synchronization

- `docs/planet.html` accepts same-origin `postMessage` events of type `mc:performance-frame`, sent by the parent workbench.
- The message carries `collection`, `home`, `register`, and up to three exact voice pitches and from/to positions. The receiving page validates the frame and voices.
- The original globe's orbit, camera, mode choices, octave rings, rotation buttons, and standalone Web Audio interaction remain intact.
- `?embed=1` displays the globe visualization without standalone site controls, for use inside the Performance Studio.
- The original `planet.html?collection=4&home=6` link still opens the full page.

## Interpretation boundaries

Collection and home changes relabel analytical context; they do **not** silently change the sounding MIDI event sequence. The register control deliberately moves notes in whole octaves. Animated connecting lines are for visually tracking changes between discrete events only, not continuous pitch glides. Sounds are browser-generated oscillator demonstrations; they are not recordings or historical score performances. This UI does not establish an educational speed advantage or a unique code-length advantage. It adds no new mathematical proofs.
