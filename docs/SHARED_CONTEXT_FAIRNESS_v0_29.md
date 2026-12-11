# v0.29 — Equal-information and shared-frame cost protocol

## Fix the required output before counting symbols

All compared passage encodings declare one collection clock **once per passage**, and all are decoded and checked before character counts are recorded. A second shared field for the optional independently selected modal home is charged once to every scheme when requested.

Three tasks are distinguished:

- `C`: Recover the ordered pitch-class sequence of every chord and the passage's collection. The selected measurement origin / author construction is **not** a required output.
- `V`: Recover all of C **and** a specifically declared current measurement origin, construction method (`solfa_stack` or `chromatic_offsets`) and its offsets. A bare conventional chord symbol is not a valid V encoding. Absolute and Roman baselines are allowed explicit chord-level annotations, while `p2`/`d2` etc encode the construction itself.
- `S`: Exactly the same required information as V, except repeated identical view metadata may be declared in the passage header once for absolute and Roman comparators. This specifically tests amortization of rule declarations. It does not assert other notation types cannot use generic repetition/caching.

The benchmark tests one and 4 and 16 repetitions of the same chord in each of the 12 frame segments. This is artificial, chosen to reveal amortization, not a claim about musical practice.

## Read the numbers by task, not as one universal victory

### All 12 frames, 1 chord per frame — total characters

| Transformation | Task | Absolute | Roman-like | Musical Coordinates | Numeric relative |
|---|---|---:|---:|---:|---:|
| Hold E–G–B fixed | C | 51 | 54 | 74 | 80 |
| Hold E–G–B fixed | V | 122 | 125 | 74 | 80 |
| Hold p2 fixed | C | 56 | 63 | 51 | 51 |
| Hold p2 fixed | V | 104 | 111 | 51 | 51 |

### All 12 frames, 16 chord events per frame — total characters

| Transformation | Task | Absolute | Roman-like | Musical Coordinates | Numeric relative |
|---|---|---:|---:|---:|---:|
| Hold E–G–B fixed | C | 591 | 639 | 959 | 1055 |
| Hold E–G–B fixed | V | 1727 | 1775 | 959 | 1055 |
| Hold E–G–B fixed | S | **662** | 710 | 959 | 1055 |
| Hold p2 fixed | C | 671 | 783 | **591** | **591** |
| Hold p2 fixed | V | 1439 | 1551 | **591** | **591** |
| Hold p2 fixed | S | 719 | 831 | **591** | **591** |

Key caveat: the last rows are **NOT** saying that one format has a universal advantage. They reveal that the cost depends on whether pitches, perspective instructions, or shared view metadata are required, and how frequently the same instruction is reused. The numerical relative control ties Musical Coordinates in the fixed-construction task. A compressed `Em` sequence or a more optimized Roman grammar may alter these totals.

## Format details

- `4;p2 p2`: C collection declared once; two identical regular Phrygian-root triads.
- `4;Em Em`: Same pitches with the same shared frame, no construction provenance requirement (`C`).
- `4;Em{p2} Em{p2}`: Same pitches and explicit per-chord viewpoint (`V`).
- `4[p2];Em Em`: Same pitches and **shared** viewpoint for the two chords (`S`).
- `4;iii iii`: Roman-style rooted minor triads in the C-collection frame.
- `4;32 32`: Numeric relative counterpart (point 3, two regular stack jumps).
- `10;a.~37`: F♯ collection, fixed E–G–B viewed from the ocean after La (root E), with chromatic +3,+7 offsets. This grammar is provisional.

The `;` indicates a frame header boundary, and spaces separate chord events. These punctuation costs are counted. Chord note names in a header are *not* charged per event; no scheme gets free private knowledge. The benchmark's chosen analysis perspective is not asserted to be the composer's intention.

## Limitations / next steps

1. Only one specific minor-triad shape and one fixed chord are exercised, with simple repeats. This is not a distribution of real music.
2. The roman grammar is intentionally a restricted construction; it is not a full conventional notation encoder or a proof traditional context is inferior.
3. Ocean addresses use a transparent new fallback. The original user's `034` and slash meanings remain undefined, and we must not confuse them with new test syntax.
4. All physical pitches are pitch classes without octave, voice leading, exact timing, enharmonic spelling or ear perception.
5. A comparable conventional system with predeclared default construction rules can skip some explicit annotations; tier S begins to probe this but is not a global compression optimum.
6. For nontriadic chords and genuine compositions, construction intent cannot safely be inferred from pitch content. We need authored ground truth or explicitly declared analytic interpretations.
7. A full passage may change collection or modal home at arbitrary moments; the study allocates a new shared frame declaration at each such change for all systems.
