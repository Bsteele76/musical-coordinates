# Musical Coordinates v0.16 — Registered Note Events and Multi-Voice Transport

## Research status and scope

This update extends the verified v0.14 **independent reference-frame inheritance** and the v0.15 **score-reduction experiment**. In v0.15, melody windows were sets of pitch classes: they deliberately discarded registers, note order, repetitions, and timing per note. v0.16 instead models individually identified, registered, timed note events.

**Important:** This is a prototype note-event language, not a complete representation of musical expression, composition, standard MIDI files, or MusicXML. The typed Lean theorems below concern exact transport of defined payloads. Only Python checks text parsing, numerical arithmetic, and the illustrative MIDI export. The new Lean module must pass GitHub before claiming machine verification.

## 1. Exactly what the new language can communicate

Each event carries these ten independently recoverable fields:

| Field | Domain | Purpose |
|---|---|---|
| `note_id` | Unique nonnegative integer within passage | Distinguishes simultaneous or repeated instances of a pitch |
| `onset_tick` | Nonnegative integer | Exact onset on the stated tick grid |
| `duration_ticks` | Positive integer | How long that particular note is held |
| `voice` | Nonnegative integer | Explicit voice/part identity; not conflated with MIDI channel |
| `channel` | 0–15 | MIDI 1.0 channel index |
| `velocity` | 1–127 | Note-On velocity, not necessarily acoustic loudness |
| `midi_pitch` | 0–127 | Exact registered twelve-tone MIDI note number |
| `collection` | Pitch class 0–11 | Ionian parent collection origin; encoded using clock positions 1=A … 4=C … 12=G♯ |
| `modal_center` | 1–7 | Fixed modal point: 1 Ionian … 6 Aeolian … 7 Locrian |
| `source_point` | 1–7 | Explicit chosen construction perspective; not inferred from a recording |

The octave/register is deliberately modeled here as the MIDI note number's **C-based register bucket** `q = midi_pitch // 12`. This is an exact computational register coordinate, **not** a claim that the user's local musical-coordinate octave dial must use C as its origin. That alternative register grammar is future research.

A frame is the pair `(collection, modal_center)` and follows the inherited v0.14 rules. The first note declares both, subsequent notes declare only changed components.

### Text grammar (one note per line)

```text
frame@onset+duration|note_id,voice,channel,velocity,source,pitch
```

Three schemes differ **only in the pitch token**, while keeping every other field and the frame information identical:

- **Coordinate** pitch: `q.r` where `q = midi_pitch // 12`, `r = (midi_pitch % 12 - collection_pc) mod 12`.
- **Modal-relative** pitch: `q.r` with `r = (midi_pitch % 12 - modal_tonic_pc) mod 12`, where the modal tonic is the selected parent's degree, with offsets `[0, 2, 4, 5, 7, 9, 11]`.
- **Absolute MIDI-number** pitch: a single decimal integer `0`–`127`.

For example, one collection-C, Aeolian-centered, MIDI 60 (C4) note, `id=0`, voice 0, channel 0, velocity 96, source 1, onset 0 and duration 24:

```text
coordinate:     4:6@0+24|0,0,0,96,1,5.0
modal-relative: 4:6@0+24|0,0,0,96,1,5.3
absolute:       4:6@0+24|0,0,0,96,1,60
```

For another event with the **same** parent collection and modal center, the frame prefix is empty:

```text
@24+24|1,0,0,96,1,5.2
```

Changing only the modal center can be written `:2@48+24|...`. Changing only the collection can be written `5:@72+24|...`. Changing both requires a full `5:2@...` prefix.

**Canonicality:** The decoder rejects redundant declarations, invalid ranges, stray whitespace, CRLF, extra delimiters, noncanonical zero padding, a missing first frame, nonchronological order, and reused note IDs. It checks that decoding and re-encoding reproduce the same text exactly.

## 2. Test material and provenance

Five small case studies totaling 78 registered note events:

| Case | Notes | Source |
|---|---:|---|
| `ode_to_joy_4_bars` | 15 | First four bars of the v0.15 Beethoven *Ode to Joy* ABC excerpt, with `K:D`. F is interpreted as F♯ per the key signature; onsets/durations use the v0.15 24-tick note unit. Registered pitches are assigned in the notated fourth octave. |
| `authored_three_voice_polyphony` | 24 | Authored 3-voice synthetic example with independent channels, overlaps and changing frames. **Not a transcription.** |
| `repeated_identical_pitch` | 4 | Authored example with simultaneous C4 in two distinct voices, separate IDs and retriggers. **Not a transcription.** |
| `registered_boundaries` | 11 | Authored edge-case passage including MIDI pitches 0 and 127. |
| `stable_frame_24` | 24 | Authored constant-frame controlled passage. |

The **score fragment** is the same explicit four-bar data used in the earlier v0.15 study, not a newly accessed audio recording. The larger v0.15 excerpt source was listed as <https://smile-pi.github.io/smilepi_music/>. We do not claim the selected source-point tags reflect Beethoven's intention. No note-level claim is made for the remainder of the score.

### Coverage

- All `12 × 7 × 128 = 10,752` combinations of 12 collection origins, 7 modal centers and 128 registered MIDI pitches round-trip through **all three** text schemes.
- All `84 × 84 = 7,056` ordered pairs of collection/modal frames round-trip through all three schemes.
- Canonical decoding and validation rejects damaged or ambiguous strings.
- Overlapping voices, separate note identities, duplicated/retriggered pitches, register boundaries, note duration and velocity are covered.
- Four selected score bars are checked against their expected registered pitch sequence and duration.

## 3. Measured characters (actual finite samples)

Totals across the 78 modeled note events, counting ASCII characters including newlines:

| Equal-information TEXT scheme | Characters |
|---|---:|
| Absolute MIDI-number text | **1,770** |
| Collection-relative coordinates | 1,854 |
| Modal-relative coordinates | 1,854 |

The two relative schemes are **84 characters / ~4.75% longer** than the absolute-note text scheme on this dataset. This is the opposite of a blanket character-compression advantage. It follows from their two-field `q.r` pitch token versus a one- to three-digit MIDI pitch integer. All three messages include the same frame and per-note semantic fields; the results should **not** be compared to conventional music notation or to optimized packed MIDI file formats as if those were equivalent languages.

The result is a deliberate negative finding: exact register adds some textual overhead. A future experiment must determine whether broader reusable distance, scale-step, voice-leading or temporal grammars can amortize that cost without losing information.

## 4. MIDI 1.0 example exporter — NOT equal-information

The optional binary `to_standard_midi_file()` writes a *format-0 Standard MIDI File* at a fixed tick resolution (96 ticks per quarter), fixed tempo 120 BPM, with paired Note-On and Note-Off messages. We independently check the SMF chunk sizes, event delta times and all Note-On and Note-Off event tuples. It carries registered pitch, channel, velocity, onset and release. The export **intentionally omits** frame, source point, note ID and the distinct `voice` field. Overlapping identical note numbers on the same MIDI channel may also be ambiguous on playback. Thus SMF byte lengths, shown as an engineering sanity check in the JSON results, are **not an equal-information efficiency comparator**.

Primary standards context:

- MIDI Association: <https://midi.org/summary-of-midi-1-0-messages> — note number, channel, velocity and message format.
- W3C MusicXML 4.0: <https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/note/> — pitch, duration and voice are representable, but full MusicXML semantics are wider than our model.

To generate an illustrative playable `.mid` file after the files have been installed in your repository:

```bash
python -m benchmark.registered_events_v0_16 --midi-demo ode_v0_16.mid
```

## 5. Formal theorem boundary

`MusicalCoordinates/RegisteredEvents.lean` imports the already verified v0.14 packet system (through the v0.15 module), defines a richer typed note-event payload, and states:

- `registered_passage_roundtrip`: for **any finite sequence** of typed events, frame-inheriting packet encoding followed by decoding restores the entire sequence, including all extra registered-note fields.
- `registered_encoding_injective`: no two distinct complete typed passages collapse to the same packet sequence.
- `registered_first_explicit`: the first event explicitly carries its frame.
- `identical_pitch_different_note_identity`: two distinct note events can share the same sounding MIDI pitch.
- `construction_perspective_is_distinguishable`: identical pitches can retain distinct source-point choices.

These are typed transport results that reuse prior verified mathematical infrastructure. They are **not** new Lean theorems about character-count optimality, the decimal-string parsers, MIDI byte generation, exact ABC transcription, audio, music cognition or human performance. The new Lean source awaits compilation in GitHub Actions.

## 6. Reproduce results

From the repository root (with previous versions present):

```bash
python -m unittest discover -s tests -p 'test_*.py'
python -m benchmark.registered_events_v0_16 > results/registered_events_v0_16.json
```

As with previous versions, GitHub should compile `MusicalCoordinates.lean` and execute the Python suite through `.github/workflows/verify.yml`. No additional external Python packages are needed for v0.16.

### GitHub Desktop upload

1. Download and extract **Musical_Coordinates_v0_16_Registered_Events_GitHub_Update.zip**.
2. In GitHub Desktop, choose the **musical-coordinates** repository and **Repository → Show in Explorer**.
3. Copy the six extracted files and their folder structure into the repository root. Replace the existing top-level `MusicalCoordinates.lean`. Leave `.git` alone.
4. Return to GitHub Desktop. Six tracked changes should appear. In the **top Summary** field enter `Add registered note event proofs and benchmarks`.
5. Choose **Commit 6 files to main**, then **Push origin**.
6. Open <https://github.com/Bsteele76/musical-coordinates/actions>. The first GitHub execution will verify the new Lean module. The Python tests have been checked locally; Lean has not been compiled in this environment.

## 7. Candidate next step (v0.17)

Benchmark **reusable voice and temporal relationships** with exact same semantic fields: e.g. delta-timed voices, octave/register inheritance, a formal distance grammar for each independent voice, and an equally optimized absolute/relative comparator. Keep construction history and user-declared coordinates distinct from what can be inferred from pitches alone. Run a larger independent corpus before drawing broad conclusions.
