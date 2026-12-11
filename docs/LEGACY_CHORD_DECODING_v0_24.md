# Musical Coordinates research v0.24 — Evidence-gated chord-code decoding

**Status:** Python examples and tests have been run locally. `LegacyCodeReview.lean` is a **Lean proof candidate** until the GitHub Actions Lean workflow passes. No software application or public website files are changed.

## 1. What this actually accomplishes

v0.23 supplied a **lossless typed chord-construction model**, including optional sounding performance and an opaque original label. v0.24 takes a step toward **understanding the author's historical compact notation**. It creates two deliberately different channels:

1. **Confirmed meanings:** decode only compact codes for which an explicit rule is documented. Currently the one confirmed example is `62`.
2. **Unconfirmed meanings:** preserve the literal string and optional lexical separators exactly, while *refusing to infer construction, bass, or performed notes*.

The second channel is an important feature, not a decoding failure: it prevents irreproducible guesswork while preserving material for a later rule approval.

## 2. What `62` means (documented prior example)

`62` was explicitly explained in the project as **root location 6 (La), with 2 regular repeated +2-point jumps**. This is not the `6:2` collection/modal code and not the decimal `6.2`.

| Jump | Fixed one-based point | Permanent name | C collection pitch class (C=0) |
|---:|---:|---|---:|
| 0 | 6 | La | 9 (A) |
| 1 | 1 | Do | 0 (C) |
| 2 | 3 | Mi | 4 (E) |

Thus in **collection 4** (C reference) the constructed pitch-class sequence is `[9,0,4]`, which a constrained triad namer can call *Am*. In **collection 6** (D reference) the identical fixed-point instruction yields `[11,2,6]` (*Bm*). Moving only the **modal home** from `4:6` to `4:1` does not alter any sounding note.

The corresponding v0.23 typed message, before any MIDI performance is supplied, uses:

- `clock=4` or another selected collection;
- `home=6` or any independent modal home;
- **`root=9`** (collection-relative semitone offset for point 6 / La);
- **`source=6`** (construction template anchored at the fixed La point, not necessarily equal to modal home);
- `tones=(step=2, alteration=0), (step=4, alteration=0)`;
- `bass=None`, `notes=()`, and `legacy='62'`.

The v0.23 test corpus also contains a **different** authored representation of A minor: Ionian source with a lowered third. Both sound A–C–E, but they are **not identical construction instructions**. The model deliberately keeps these meanings distinguishable.

## 3. Original codes that are NOT yet decoded

The following spellings appear in the user's spreadsheet examples and earlier materials. Exact semantics were **not** established in the available source evidence:

| Original text | Status | Structural observation (not interpretation) |
|---|---|---|
| `y034` | Undecoded | one surface token |
| `a#/y034` | Undecoded | text `a#`, slash, text `y034` |
| `v034` | Undecoded | one surface token |
| `i/v034` | Undecoded | text `i`, slash, text `v034` |
| `i/y034` | Undecoded | text `i`, slash, text `y034` |
| `4:4034` | Undecoded | contains a colon; not assumed to be a frame declaration |

**Do not assume:** that `y` or `v` names a modal source; that `034` encodes degrees, alterations, or drop numbers; that `a#` is an absolute pitch or an alteration; that `/` means slash bass, chord nesting, or division; or that the spelling `4:4034` has the semantics of the independent `collection:home` identifier.

Importantly, the **illustrative** v0.23 example with sounding Am and attached label `y034` is not proof that `y034` *means* Am. A label paired with a separately constructed chord is an annotation, not a validated decoder.

## 4. Two separate round-trip levels

### A. Lexical (all bounded legacy spellings)

A canonical text transport is introduced:

```
MC24L:<lowercase-hex-of-UTF8-label>
```

For example, `62` becomes `MC24L:3632`. Empty text is representable as `MC24L:`; absence of an annotation is represented separately as `None` in the v0.23 type, not confused with the empty string. Arbitrary punctuation, spaces, repeated slashes, and Unicode survive an encode/decode round trip. The parser rejects invalid UTF-8 and noncanonical casing and limits the original label to 200 Unicode code points.

A secondary **lexical-only** view can divide `a#/y034` into `['a#', 'y034']`, but the slash is not assigned a musical meaning.

### B. Semantic (only `62` at this stage)

`decode_confirmed('62', collection, home)` constructs the precise typed v0.23 chord described above. The resulting **MC23C** or **MC23A** packet reconstructs exactly. If the code is not confirmed, `decode_confirmed(...)` returns `None` rather than an invented chord.

A separately established chord may still carry `legacy='y034'`, and the existing v0.23 codec preserves it. This is a lossless *annotation* operation, not evidence that the code is understood.

## 5. Results and scope

The included fixture contains **7 distinct user-sourced code spellings**: 1 confirmed, 6 undecoded. There are `12 collections × 7 modal homes = 84` frame contexts, giving **588 code/context checks**. The confirmed `62` code produces **168 typed MC23 packet round-trips** (84 frames × 2 equal-information root encodings). The lexical preservation checks also include 2,000 deterministic generated strings in the v0.24 tests.

These are **unit and finite property checks**, not a statistical study of composer chord choices. Do not call their counts evidence of faster reading or greater compression. No recorded MIDI note identities, octave voicing, timing, or guitar fingering is inferred from `62`.

## 6. Lean proof candidates

`MusicalCoordinates/LegacyCodeReview.lean` provides typed theorems for:

- rendering a classified code reproduces its original string;
- that classifier is injective, so two distinct user spellings cannot collide;
- unconfirmed codes remain opaque;
- missing versus present-but-empty labels remain separate;
- parsing and restoring the code annotation leaves the existing v0.23 full chord record, construction, and registered notes unchanged;
- the documented `62` example takes the point path `[6,1,3]`, offsets `[9,0,4]`, and concrete C/D collection pitch classes;
- changing the declared modal home leaves that documented chord's pitch classes unchanged.

**Proof boundary:** These Lean theorems do not certify the Python UTF-8 parser, any undisclosed meaning of the author's historic symbols, arbitrary chords, recording accuracy, or chord-reading efficiency.

## 7. What is needed to interpret the other codes

The included `docs/LEGACY_CODE_REVIEW_v0_24.csv` is an audit worksheet with no guessed meanings. For each distinct historic token, we still need a source-approved explanation of:

- how the root and construction source are encoded;
- how `034`, the letters `y/v/i`, and `a#` are formed;
- the intended operation and precedence of `/`;
- what drops/alterations mean and whether counts are zero-based;
- which exact pitches each representative chord should produce in a declared frame;
- whether a bass instruction, full voicing, or duration is truly part of the compact expression.

Once those rules are explicitly confirmed, we can promote individual tokens from `undecoded` to a typed semantic parser and prove reconstruction/uniqueness instead of guessing. **The v0.24 source code does not silently promote any such rule.**

## 8. Reproduce

From the repository root after installing the update:

```bash
python3 -m benchmark.legacy_chord_decoding_v0_24 > results/legacy_chord_decoding_v0_24.json
python3 -m unittest discover -s tests -p 'test_legacy_chord_decoding_v0_24.py' -v
python3 -m unittest discover -s tests -p 'test_*.py' -v
lake build
```

The first three commands provide finite Python checks. `lake build` is what will validate the new Lean proof candidate on GitHub. This release is **research v0.24**, separate from the published browser application v1.0.0.
