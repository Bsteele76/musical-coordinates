# Musical Coordinates v0.20 — Published Polyphony Pilot

## Purpose and actual data source

This package tests a genuinely **independently published, four-part score**, not the
synthetic backing voices and repeated generated passages used for v0.19.

**Source:** Johann Sebastian Bach, *Aus meines Herzens Grunde*, BWV 269;
public-domain Mutopia/Laurent Ducos LilyPond engraving mirrored by Wikimedia Commons:

https://commons.wikimedia.org/wiki/File:Johann_Sebastian_Bach_-_BWV_269_-_Aus_meines_Herzens_Grunde.pdf

The Commons file description displays four **separate written voice lines**
(Soprane, Alto, Tenor, Basse) and its full LilyPond source in the file page.
These note sequences are a manually normalized transcription of that source.
The source explicitly identifies the score and its typesetter's public-domain
license. The fixture includes both written A and B sections in score order.

**Only ONE independently published composition has been incorporated in this
pilot.** Its A and B sections are separately analyzed but **are not two
independently published compositions**. The next research extension should add
at least one unrelated encoded MusicXML score and a second independent score
edition to check fidelity and generalization.

### Explicit score-to-performance normalization

- Uses LilyPond Italian pitch names: `do, re, mi, fa, fad, sol, la, si`;
  unmarked `do` = C3 (MIDI 48), `do'` = C4 (60), `sol'` = G4 (67).
- 48 ticks per quarter. Every source note in the normalized fixture has an
  explicit duration, including dots; the source's inherited durations were
  expanded in transcription.
- Each written note is a separate note-event attack except that consecutive
  identically pitched tied notes are merged into one sounding event, as expected
  when expressing performance rather than engraving.
- The source's 3/4 meter and notated G-major key are recorded. The repeated A
  section is read **once** (not played twice); A and B are concatenated.
- Does **not** encode slurs, articulations, fermata time stretch, barlines,
  lyrics, key/meter display, print formatting, full MusicXML, or tied-note
  segmentation. Therefore **losslessness refers only to the extracted
  ten-field sounding event model, not a reversible score transcription**.
- Original four voices are preserved; velocities (85), channels (0–3),
  collection-pitch-class (G=7), modal-center designation (Ionian=1),
  source-construction-point tag (1), and note IDs are *analyst-defined or
  program metadata*, not claims about Bach's compositional intentions.
- The optional `full_with_analyst_modal_pivots` case alters only context
  declarations; **these pivots are not from Bach**.
- This fixture was manually entered from the published textual score, not
  independently compared note-for-note with a downloaded MusicXML. The notes
  are clearly sourced, but **an independent transcription audit remains**.

## Measured pilot results

| Case | Events | Optimized absolute MIDI text | Optimized collection-coordinate text | Difference (coordinate minus absolute) |
|---|---:|---:|---:|---:|
| Printed A section | 77 | 1,742 | 1,747 | +5 |
| Printed B section | 146 | 3,438 | 3,442 | +4 |
| Entire written A+B | 223 | 5,352 | 5,357 | +5 |
| A+B with **artificial** modal pivots | 223 | 5,392 | 5,397 | +5 |

All lengths are ASCII characters. Seven existing v0.19 encodings were tested:
three direct schemes, three per-voice-delta schemes, and compact ten-field
absolute JSON. The optimized absolute and coordinate comparators inherit the
same frame tags and preserve exactly the same ten typed fields.

The full 223-event case has four independent written voices and 165 source
note events that overlap at least one later note in another voice under the
listed overlap test. One of the original notes is chromatic to G major
(the literal `fa'` in the alto voice); this is not silently reassigned to
another diatonic parent location.

The basic coordinate voice-delta representation saves 266 characters from
its own uncompressed 5,623-character encoding (4.73%), but the optimized
absolute-MIDI-with-voice-delta comparator is **five characters shorter**.
This does **not** demonstrate unique coordinate efficiency; it demonstrates
exact semantic preservation of measured event representations.

## Mathematical claims versus numerical checks

**Lean formal proof candidates:** `MusicalCoordinates/PublishedPolyphony.lean`
imports the previously verified `LongFormBenchmarks` module and proves general
properties of selecting one voice from a registered event stream; selecting a
voice commutes with chunk concatenation, and decoding/encoding retains the
selected voice's subsequence. It reuses the original full-passage injection
proof. The Lean proof **does not certify this transcription** or numerical
length results. These candidate proofs need to pass GitHub Actions.

**Python checks:** `tests/test_published_polyphony_v0_20.py` verifies that
source sections align in duration, all voices are independent, source-note
IDs are unique, all seven schemes roundtrip exactly, invalid fixture tokens
are rejected, and the saved numerical results match the code.

**Local dependency limitation:** The available v0.19 source workspace contains
some earlier test modules requiring v0.11 imports that were not included in the
previous update ZIPs. GitHub's full repository includes them, so complete
historical verification must occur there; do not interpret partial local tests
as a complete repository verification.

## Running the benchmark in the existing repository

```bash
python -m unittest tests.test_published_polyphony_v0_20 -v
python -m benchmark.published_polyphony_v0_20 > /tmp/v020_report.json
lake build
```

To test all repository tests according to the existing CI procedure, use the
GitHub Actions **Lean 4 proofs and Python finite cross-checks** workflow.

## Installing the package in GitHub Desktop

1. Extract the ZIP to its own folder, keeping subfolders.
2. In GitHub Desktop, select `musical-coordinates`, then **Repository → Show in Explorer**.
3. Copy the seven files into matching paths; replace the root
   `MusicalCoordinates.lean` file. Never replace/move `.git`.
4. Commit with summary `Add published polyphony score benchmarks and proofs`.
5. Push origin; check the Lean and Python jobs on GitHub Actions.

This package intentionally does **not** replace previous tests, proofs, or the
GitHub Pages website.
