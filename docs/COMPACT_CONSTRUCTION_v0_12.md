# Musical Coordinates v0.12 — Compact general construction with full declared meaning

**Status:** Local Python test suite passed (74 project tests and 8 original baseline tests). The new `MusicalCoordinates/CompactConstruction.lean` is a **Lean theorem candidate** until the new GitHub Actions build passes. The previously approved v0.11 list-proof repair remains unchanged. These are scoped code-length and formal-model results, **not** demonstrated learning-speed advantages.

## 1. Why this version exists

Version 0.11 could express an arbitrary 3–7-note pitch-class chord from any of seven chosen diatonic construction-source points, but it explicitly printed the regular `+2,+4,...` step and a signed chromatic alteration for **every** additional note. For example:

`4:6@120+48|6/1[2:+0,4:+0]` — C collection, La modal center, onset tick 120, 48-tick duration, A root, Ionian source, A–C♯–E.

The v0.12 compact form is:

`4:6@120+48|6/12`

This is the established project experiment's short `6/12` root/source/stack shape embedded within an explicit contextual event header. `6/42` likewise retains a distinct Lydian-source perspective even though the sounding A-major pitch classes are identical. These two encoded strings therefore preserve the **source choice**, not just the audible chord.

This version's `source` refers to the original seven-point **diatonic template**, whereas the separately declared modal center is an independent viewpoint. Neither source point nor modal center is inferred from the sounding pitch classes.

## 2. Canonical compact grammar

The complete event is:

`CLOCK:MODE@ONSET+DURATION|ROOT/SOURCEN{indexed-overrides}` **or** `CLOCK:MODE@ONSET+DURATION|ROOT/SOURCEN(positional-overrides)`.

- `CLOCK` is the 1–12 fixed-star collection declaration; `MODE` is the independent 1–7 modal center.
- `ROOT` is the chosen sounding root in the **collection-relative twelve-address vocabulary** (continents and oceans); the root is the **first sounding note**.
- `SOURCE` is a one-digit 1–7 diatonic construction-source choice; `N` is the **number of additional sounding notes**, a 0–11 decimal integer. Thus `6/12` means root `6`, source `1`, **two** additional notes. Source remains one digit so `6/111` is unambiguous: source `1`, eleven additional notes.
- Additional-note position `i` starts at 1; default authored step is `2*i` diatonic positions in the source template, and default chromatic alteration is zero. Zero alterations and default steps are recoverable, not missing information.
- Non-default authored steps are explicitly retained even when equivalent under diatonic wrap or when they produce the same sound.
- With a chosen source `s`, root `r`, authored step `d`, and alteration `a` in canonical `[-6,5]`, the extra pitch is `(r + S7[(s-1+d) mod 7] - S7[s-1] + a) mod 12`, with `S7=[0,2,4,5,7,9,11]`.
- The encoder calculates **both** indexed and positional representations and chooses the shorter by Unicode character count; ties favor positional. The decoder rejects alternative noncanonical spellings and all redundant overrides.

### Indexed overrides

`{1=-1,3@-2=+1}` means first extra note uses its default step but -1 chromatic adjustment; the third uses authored step -2 and +1 adjustment. `3@-2` on its own means non-default step -2 with **zero** adjustment.

### Positional overrides

`(-1,0,+2)` explicitly lists alterations by extra-note position; `0` is a default slot; trailing default slots are omitted. `(@-1:+1,0,-2)` means the first note has authored diatonic step -1 and chromatic +1, the second is default, the third has default step and -2 chromatic adjustment. Syntax is **experimental**, not a finalized user-ratified substitute for every short chord instruction.

For example the altered Ionian-source chord A–C–E is represented as `4:6@120+48|6/12(-1)`: the second sounding tone differs by -1 semitone while the third sounding tone stays at its inherited default. The chromatic cluster C–C♯–D can be represented from C and Ionian source as `4:1@0+48|1/12(-3,-5)`.

The strings show **pitch classes**; they do not define octave/register, repeated note voices, MIDI velocity, or per-note DAW timing.

## 3. Exhaustive and bounded comparison

The frozen evaluation corpus consists of **all 17,688 pitch-class sets of size 3–7 with a chosen sounding root**, with **all seven source points**, at fixed C parent, La modal center, onset 120, duration 48. That is **123,816** individual messages decoded in the local Python census. All 12 collection origins and 7 modal centers multiply this possible semantic domain to **10,400,544** contextual descriptions, but those 10.4 million packets were **not separately parsed**; an independent test varied all 84 frame settings on a representative family.

All compared schemes are individually decodable to the **same** selected collection, modal center, onset, duration, sounding root, construction source, each extra tone's authored step, and each extra tone's sounding pitch. No encoding is permitted to drop the source or silently choose a different step.

| Encoding in this *defined* test | Unicode characters, 123,816 events |
|---|---:|
| v0.11 coordinate **fully explicit** | 4,968,194 |
| v0.11 custom **source-annotated absolute-star**, fully explicit | 4,624,851 |
| v0.12 **compact coordinate**, indexed/positional minimum | **3,748,046** |
| v0.12 **equally optimized source-annotated absolute-star** | **3,748,046** |
| v0.12 **equally optimized source-annotated relative** | **3,748,046** |

- The compact coordinate grammar saves **1,220,148 characters, or 24.56%** versus its v0.11 coordinate predecessor.
- It also saves **876,805 characters, or 18.96%** versus the original *fully explicit* source-annotated star comparator.
- **However, it does not beat the equally optimized star comparator in aggregate:** they **tie** at 3,748,046 characters. In this balanced corpus, all 12 roots occur symmetrically; both lexicons have five two-character names. This arithmetic is a property of the tested grammars and sample, not universal code-length superiority.
- The compressed coordinate is shorter than its old v0.11 coordinate form in **all 123,816** sampled events. The sample is not a distribution of real musical compositions or author intents.

Shared metadata has the **same character cost** across the encodings. A separate `sparse_stream` / `decode_stream` operation writes the common collection/modal header once per sequence, while retaining event-specific onset, duration, root, source, authored steps, and pitches. This amortization is available to **both** optimized coordinate and star variants. Transposing the sounding notes and collection together preserves the relative chord body; its absolute-star root token changes when the root pitch changes. This does not deny that Roman/Nashville and other relative schemes also support transposition.

## 4. What the Lean proof candidate establishes

`MusicalCoordinates/CompactConstruction.lean` defines a typed **default-or-override** representation (`Option ToneInstruction`) for each authored step/alteration in the already verified v0.11 chord meaning. A `none` slot means the regular `+2*i` source step and zero adjustment. Theorems propose:

1. A default instruction can be elided.
2. `expandSlot (compressSlot tone) = tone` for **every** authored instruction.
3. The list round-trip holds for **any** list, not just major/minor triads.
4. Full contextual meaning round-trips and the encoding is injective.
5. Normalization of arbitrary redundant default overrides is idempotent.

**Important boundary:** The Lean module proves facts about the **typed** default/override model. The Python serializer implements and tests the concrete two-format punctuation/character grammar. Lean has **not** proved the character totals or that the Python parser itself is correct. No `sorry` or `admit` is used in the intended production Lean module; the GitHub Lean job must pass before these are called kernel-verified.

## 5. Reproduction

From the root of the existing repository after merging the six files:

```bash
python3 -m benchmark.compact_construction_v0_12 > results/compact_construction_v0_12.json
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 -m unittest discover -s baseline_v0_2/reference -p 'test_*.py' -v
lake build
```

The first three Python commands ran successfully in the local preparation environment. Local Lean was unavailable; **only GitHub Actions can certify the new Lean proofs in the present workflow**. Existing GitHub-hosted website files, release tags, and licensing files are not changed by this update.

## 6. Next honest experiment

The next opportunity is to compare compressed **real passages with mixed construction types**, where collection and modal settings, source choices, chromatic deviations, and step overrides vary naturally. We also need an explicit registered-pitch and note-timing tier for complete MIDI/DAW event equivalence. Comparison against real conventional staff notation, Roman/Nashville function labels, and context-rich written annotations should not be conflated with the deliberately custom annotated-star benchmark used here.
