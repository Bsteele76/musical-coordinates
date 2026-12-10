# Musical Coordinates — v1.0.0 User Guide

## Core mental model

A note's physical guitar position, sounding pitch, selected parent collection, chosen modal home, and displayed name are different variables. The 12 collection-clock addresses are 1=A, 2=A#, 3=B, 4=C, 5=C#, 6=D, 7=D#, 8=E, 9=F, 10=F#, 11=G, 12=G#. The seven permanent points are Do (1, Ionian), Re (2, Dorian), Mi (3, Phrygian), Fa (4, Lydian), Sol (5, Mixolydian), La (6, Aeolian), Ti (7, Locrian). The intervening five chromatic/ocean names are De, Ri, Fo, Sa, and Li. A coordinate label `4:6` means C parent collection with Aeolian as the user-chosen home.

- **Reframe** changes how a sounding pitch is described; it should not change the fret or sounding pitch.
- **Relabel** changes whether the display uses points, solfa/oceans, Greek modal-point names, or abbreviations.
- **Transpose** changes pitches and asks for playable guitar positions; it can fail if the whole voicing does not fit.

## 1. Open the notation editor

From the home page choose **Notation Editor**. The guitar strings run **Bass 1, Bass 2, Bass 3, Tenor, Alto, Soprano** (physically low E2, A2, D3, G3, B3, high E4). Heavy E appears at the top.

- Click a cell, type fret 0–24, and press Enter. Clear a cell to remove its note.
- Use Tab and arrow keys to navigate.
- Use the controls beside/above the grid to change display names and collection/modal frames.
- Change a column's collection and modal home in its **Frame** row; set **Inherit** to let the section/global setting apply.
- For advanced note duration, overrides, chord labels and construction annotations, use the inspector.
- Notes may have a local frame inherited from global → section → column → note overrides.

## 2. Spreadsheet operations

Select a chord column or Shift-click a block, copy it, select a destination and paste. The editor also supports pasted tab-separated fret grids from Excel. Internal copying can preserve modeled duration and frame annotations; pasting plain Excel frets does not. Use Undo/Redo after any mistaken paste. The editor accepts up to its defined six-string/128-column limits and rejects invalid blocks without partial application.

## 3. Import files and choose fingerings

In the editor, choose a `.mid`, `.midi`, or uncompressed `.musicxml` file. Select musical parts/voices and a short excerpt. The app maps sounding pitches and timing to proposed guitar positions. If the same pitch fits more than one string/fret, you can select a different physical realization. Notes outside the six-string 0–24-fret range or impossible simultaneous placements are reported, not silently discarded.

### Format boundaries

MIDI imports pitches, channels/tracks and timing but does not identify a single objective harmonic center. MusicXML subset import carries more notation context but not all engraving, ornaments, techniques, or compressed MXL. Neither importer guarantees a musician-approved fingering.

## 4. Step entry and recording

Use the capture panel to enter notes from the on-screen keyboard or computer keys, build step chords, or record MIDI-like note-on/note-off timings. Optional Web MIDI input in a compatible secure browser can capture a physical device. Quantization is optional. Review before appending/replacing the tablature; save raw take JSON if a six-string placement is not possible.

## 5. Play edited music

Open the synchronized-performance panel. Play, pause, stop, scrub and adjust tempo. The local 3D globe, wrapped 12×12 torus visualization, and guitar layout follow the edited score; reframing retitles locations but must not retune the notes. This player uses a simple synthesized sound and a set user tempo rather than reproducing all original MIDI tempo automation.

## 6. Translate guitar tablature and chord symbols

The Translation Lab recognizes basic six-line numeric tab and a defined list of chord symbols. It can show conventional chords alongside coordinate descriptions; unusual custom construction codes from the original spreadsheet are retained as annotations unless their grammar is explicitly defined. A conventional chord symbol may have more than one musical/voicing interpretation.

## 7. Save and verify

Save the editable JSON document and keep a backup. Reopen it and compare the tablature or use **Check score consistency** in the editor. It checks modeled events vs the local timeline, JSON round-trip, and conflicting held notes on a single string. **It does not audit the original imported score note by note.** Export to CSV/text when useful for your Excel workflow.

## Troubleshooting

- **Buttons do nothing:** use the local server launcher instead of opening `file://` pages; reload once.
- **No audio:** click a Play/keyboard control to unlock Web Audio; check browser and output device volume.
- **No MIDI device:** try current Chrome or Edge on the local HTTP URL, grant permission, and verify the controller is connected; some devices/browsers are unsupported.
- **Import rejected:** shorten the excerpt, reduce simultaneous notes, or verify guitar range and chosen voices.
- **Blank embedded planet:** check that `site/planet.html` is present and that the local HTTP server is running.
- **Score label seems wrong:** confirm the chosen collection, home, note-spelling system, and whether an individual frame override is active.

## Verification and release status

The project has separate Lean/Python formalization tests and an independent Chromium browser workflow. Those checks verify specified laws and representative interactions, not every user score or the conjecture of faster human learning. The authoritative application release and its source commit are on GitHub Releases. Historical v0.5.2 and mathematical-research v0.21 are different version tracks from application v1.0.0.
