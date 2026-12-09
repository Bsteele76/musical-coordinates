# Musical Coordinates v0.13 — Context-Changing Chord Passages

**Scope:** A reversible stream of ordered *pitch-class chord-construction events* with independently declared parent collection and modal center, construction source, sounding root, authored steps, sounding pitches, onset ticks, and duration ticks. This is not yet a complete representation of registered DAW notes, articulation, channel, dynamics, sustain, or tempo maps.

## 1. Problem and innovation

v0.12 supports reversible **individual** chord events. It also has a `sparse_stream` that factors out a shared collection/modal header **only when every event shares the same frame**. v0.13 defines one canonical stream across changing frames:

- The **first** event always declares the collection and modal center.
- When both fields agree with the immediately preceding event, the next event inherits that frame and omits its declaration.
- When either field changes, a full frame is sent again.
- Every event still transmits (or reversibly reconstructs) its onset, duration, root, source point, ordered authored steps, and sounding pitches.
- No modulation, tonal center, or composer's intended construction is inferred from audio; all contextual declarations are supplied by the author/test data.

This is a *temporal-context* compression rule, separate from v0.12's *within-chord* default-step compression. All three experimentally defined notations can use it.

## 2. Example: first frame, reuses, changed modal center

A five-event example from the constructed `modal_changes_16` test:

**v0.12 repeated full packets**

```text
4:6@0+48|1/12
4:6@24+24|4/42
4:6@48+24|5/73(@-1:-6,+1)
4:6@72+24|6/32
4:2@96+48|2/62
```

**v0.13 inherited-frame stream**

```text
4:6@0+48|1/12
@24+24|4/42
@48+24|5/73(@-1:-6,+1)
@72+24|6/32
4:2@96+48|2/62
```

`4:6` denotes collection number 4 (C) and modal center 6. `4:2` changes **only** the modal center, while retaining the collection. The root/source/body and timestamps are left intact; the unusual `@-1` authored step remains explicitly present. All strings here use the **experimental** coordinate grammar, not conventional note/chord-name typography.

## 3. Formal theorem scope (Lean 4 candidate)

`MusicalCoordinates/PassageFrames.lean` defines a typed `Frame = Nat × Nat`, an `Event α` carrying a frame and an arbitrary payload, and `Packet α` constructors `declared` / `reused`.

Key statements:

- `decode_encode_one`: decoding any individually encoded framed event returns the original event.
- `first_packet_declared`: the first event requires an explicit frame.
- `same_frame_reuses` and `changed_frame_declared`: exactly when the header can be omitted.
- `passage_roundtrip`: **all typed event lists** round-trip under the frame-inheritance rule.
- `passage_encoding_injective`: distinct typed event lists cannot collapse to the same typed packet list.
- `compact_chord_passage_roundtrip`: v0.12's typed per-chord construction meaning survives listwise encode/decode.

These results *do not by themselves verify the concrete textual parser or numerical character counts*. The Python suite tests concrete strings. Lean source is included as **candidate** until the GitHub Lean 4 workflow compiles it; there is no local Lean compiler in the preparation environment.

## 4. Test and comparator definitions

**Canonical encodings:** `coordinate_sparse`, `relative_sparse` and `star_sparse` retain identical semantic fields. The `star_sparse` comparator is a **custom source-annotated absolute-root representation**, not a conventional chord-symbol vocabulary. A decoder rejects malformed or noncanonical input (e.g., implicit first frame, unnecessary repeated header, missing event, invalid altered step, malformed time, or CRLF).

**The three v0.12/13 costs compared**

1. v0.12 **full packets**: repeat the full header for every event.
2. v0.12 **segmented shared-frame streams**: split a passage into contiguous equal-frame runs; serialize each run with the existing v0.12 `sparse_stream`, joining blocks with a blank line. This combined-format comparison is defined for this benchmark.
3. v0.13 **single context-changing stream**: automatically inherit the previous frame where possible.

We report savings against **both** the repeated-packet baseline and the **better** of the two v0.12 serializations. The latter is the fairer incremental comparison. Character length is Python `len(text)` (Unicode code points), including separators, frame declarations, timing and construction instructions. No claims about byte length or cognitive workload.

## 5. Local finite measurements

| Constructed passage | Events | v0.12 full | v0.12 segmented | v0.13 | Savings vs full | Savings vs best v0.12 |
|---|---:|---:|---:|---:|---:|---:|
| Same frame throughout | 16 | 314 | 270 | 269 | 14.33% | **0.37%** |
| Only modal center changes | 16 | 314 | 285 | 278 | 11.47% | **2.46%** |
| Mixed collections / centers | 24 | 496 | 438 | 431 | 13.10% | **1.60%** |
| Frame changes every event | 12 | 230 | 253 | 230 | 0.00% | **0.00%** |
| Two frames alternate in runs | 18 | 361 | 336 | 325 | 9.97% | **3.27%** |

All 86 events in the five **constructed** passages round-trip in all three notations. A systematic test covers all **84 × 84 = 7,056** ordered pairs of frames, each under three encodings (**21,168** two-event encode/decode checks). Also included: 60 seeded randomly generated passages, explicit authored-step overrides, invalid-string rejection, and passage transposition tests. The 11 new v0.13 unit tests passed in the local compatibility harness, along with the 12 attached v0.12 tests (23 in that subset). This is not a claim that the **full official repository** or Lean 4 already passed; GitHub Actions is the authoritative check after upload.

**Interpretation:** This version contributes a new *single-stream* way to handle context changes without discarding musical meaning. Most of the 10–14% repeated-header savings were **already achievable** in v0.12 on static-frame material; the true incremental benefit over its strongest practical local baseline is much smaller (0–3.27% on these examples). All three optimized schemes share the header-elision gain.

## 6. Transposition

On the 24-event mixed-frame passage transposed by +1 semitone, the coordinate **chord bodies** need 0 rewrites because the collection translates together with the sounding pitches; the custom absolute-root star bodies need 24 rewrites. The *collection declarations* still change, so **the coordinate stream is not wholly unchanged**. Relative-root comparison labels share that same transposition-invariant property. This isolates one defined rewriting workflow, not overall human performance.

## 7. Reproduce and publish

Requires the already installed Version 0.12 source and earlier versioned modules in the `musical-coordinates` repository. This ZIP includes **six changed/new files**, not a replacement for the entire repository.

1. Download the ZIP, right-click and choose **Extract All**.
2. Open **GitHub Desktop**, select **`musical-coordinates`**, then **Repository → Show in Explorer**.
3. Copy the **contents** of the extracted package (not its outer folder) into the repository, preserving `MusicalCoordinates`, `benchmark`, `tests`, `docs`, `results`. Allow the **root** `MusicalCoordinates.lean` to be replaced. Do **not** touch `.git` or overwrite the live website.
4. In GitHub Desktop you should see **six changed/new files**. Put `Add passage frame compression proofs and tests` in the top **Summary** box; leave Description blank. Click **Commit to main**, then **Push origin**.
5. Open https://github.com/Bsteele76/musical-coordinates/actions and check the latest **Lean 4 proofs and Python finite cross-checks** job. Both Lean and Python must turn green before describing this as machine-verified.

To rerun just v0.13 in a complete working repository:

```bash
python -m unittest discover -s tests -p 'test_passage_stream_v0_13.py' -v
python -m benchmark.passage_stream_v0_13
lake build
```

The project GitHub Actions configuration already runs the full test discovery and Lean modules; the root import added here makes the new formal module part of the Lean build graph.

## 8. Open work

- Compile and, if needed, repair Lean proof scripts in the official pinned toolchain.
- Verify integration with the actual current v0.11/v0.12 repository modules, not only the local interface-compatible test harness.
- Test authentic transcribed passages and report savings by modulation frequency, chord density and reference-frame workflow.
- Explore more granular independently inherited collection vs modal-center tokens, amortization of root/source repetition, and whether additional metadata required by conventional alternatives changes rankings.
- Extend beyond pitch classes to exact registered voicing, overlapping per-note events, ties, velocities, tempo, articulation, and DAW-ready timing.

No universal compression superiority, automatic harmonic analysis, or improved human learning is claimed.
