# Research v0.31 — Point defaults and modal-range construction

**Status:** Python regression tested; Lean source contains proof candidates for GitHub CI. This corrects interpretation of the experimental v0.30 results; it does **not** retroactively rewrite v0.30 results or assert that v0.30's proposed Lean module has passed CI.

## What we corrected

Earlier matched-context character counts allowed Roman numerals to omit an assumed regular triad but represented Musical Coordinates with an explicit `2` (`p2`, `i2`, etc.). That was an unfair mismatch. In this version, **every comparison system is permitted the same ordinary diatonic-triad default**. All share exactly one `collection:home;` declaration per passage section. No system is charged for an implicit assumption denied to another.

The seven source-confirmed permanent point letters are **i d p y x a n**: Ionian/Do, Dorian/Re, Phrygian/Mi, Lydian/Fa, Mixolydian/Sol, Aeolian/La, Locrian/Ti. **`v` is not a confirmed mode letter**. None of the user's historical `034` or slash codes is assigned a meaning.

## Equal-information comparators

All five decoders must recover precisely the same **ordered sounding pitch classes, collection, modal home, and seven-point chord root**. Every unannotated label assumes the SAME regular two-jump triad: root, root+2, root+4 (modulo seven).

| System | Example in C collection (4:1) | Construction / assumption |
|---|---|---|
| Absolute root + quality | `Em` | Root E, minor triad; context from shared header; decode its root to Mi |
| Home-relative Roman | `iii` | Degree III relative to home Do, minor; in Mi-centered Phrygian home it is `i` |
| Fixed-collection Roman control | `III` | Degree III permanently referenced to collection, default triad derived from the map |
| Musical Coordinates | `p` | Permanent Mi point, default two jumps; `p2` is the explicit non-defaulted equivalent |
| Fixed numeric relative control | `3` | Same underlying semantics as `p`, using an ordinary digit |

In this synthetic grammar **uppercase `III` for the fixed Roman control does not claim major quality**. That is a declared experimental convention; it is included to avoid giving the proposed system an unfair monopoly on a fixed-degree default. The home-relative Roman control uses conventional-style cases and `°` for diminished. These are restricted comparison formats, not a model of all Roman-numeral practice or historical Roman notation.

The seven-point census includes the **diminished Ti triad** (B–D–F in the C collection), represented as `n`, `7`, `VII`, `vii°`, or `Bdim`, under the respective specified decoders.

## Newly formalized: modal-range chords

There are two equally valid construction descriptions:

- **Point plus jump count:** `a2` means La plus two repeated +2 continent jumps, hence La–Do–Mi.
- **Point plus final endpoint:** `a>p` is a **new experimental benchmark spelling** of the user's proposed modal-range idea, La to Mi inclusive, selecting every other continent. This is **not a historical code** and is not yet a user-approved punctuation format.

The point-only `a` is also permitted as a default regular triad. The three descriptions coincide in pitches in this example, but the explicit *way the construction was declared* may be retained as a separate semantic tag if that information is required.

For zero-based point indices `r,e` and forward regular jumps `j`, all arithmetic modulo seven:

`e = (r + 2*j) mod 7`

`j = (4*(e-r)) mod 7`

The number 4 is the multiplicative inverse of 2 modulo 7, so **each ordered start/end pair determines exactly one canonical forward regular jump count 0..6**. There are 7 × 7 = 49 such pairs. The corresponding selected points are `r, r+2, ... r+2j`. This includes triads, seventh chords, and longer stacks (but not rhythmic/register/voicing information).

**Crucial boundary:** 0 and 7 jumps have the same endpoint modulo seven, while their ordered stacks are different. For seven or more jumps, backward movement, explicitly chromatic tones, or nonstandard ordering, the endpoint alone is insufficient without a direction/span/register declaration.

### La examples

| Canonical +2 jumps | Starting point → endpoint | Selected points | C collection notes |
|---|---|---|---|
| 1 | La → Do (`a>i`) | 6,1 | A,C |
| 2 | La → Mi (`a>p`) | 6,1,3 | A,C,E |
| 3 | La → Sol (`a>x`) | 6,1,3,5 | A,C,E,G |
| 4 | La → Ti (`a>n`) | 6,1,3,5,7 | A,C,E,G,B |

## The data and what they do (and don't) establish

The report covers three synthetic passage shapes, each across **12 collection rotations × 7 independent modal-home settings**, in **five** precisely defined encodings. All **1,260 complete passage encodings** are independently decoded and checked for equality of pitches, collection, home and point roots. There is one shared frame declaration per section for every system.

The aggregate character counts are **sums over 84 different framed variants of each passage**, not the length of a typical single chart and not evidence of actual frequency in repertoire.

### Eight-chord progression (all 12 clocks × 7 homes)

| Compared representation | Total characters |
|---|---:|
| Absolute | 2,065 |
| Home-relative Roman | 2,289 |
| Fixed-collection Roman | 2,037 |
| Musical Coordinates (default point) | **1,617** |
| Fixed numeric control | **1,617** |

For the original **single C-collection, Do-home** passage, the encodings are:

- Absolute: `4:1;C Am F G C Em F G`
- Home-relative Roman: `4:1;I vi IV V I iii IV V`
- Fixed-collection Roman: `4:1;I VI IV V I III IV V`
- Coordinates: `4:1;i a y x i p y x`
- Numeric: `4:1;1 6 4 5 1 3 4 5`

**Modal-home rewrite workload** for the same eight chords in C collection, versus Do-home: change home to each of the other six positions. In the defined home-relative Roman control 48 stored chord labels change; in the absolute, fixed-collection Roman, point and numeric controls **zero** labels change. All five must update the shared home declaration once per variant. This is a **specific materialized-label comparison**, not evidence that conventional music theory cannot maintain fixed degrees.

**Collection transposition workload** for the same eight relative chord roots, versus C collection: 11 × 8 = 88 absolute labels change in this defined materialization; all four relative controls keep their chord-label strings. A conventional notation program can also retain a reusable relative template and transpose instructions.

The alternative modal-range method is a **construction theorem and conformance test** in this release, not an engineered claim that `a>p` is always shorter than `a2` or `a`. It is generally longer but expresses the declared stop location directly.

## Verification and formal scope

- `benchmark/point_and_range_v0_31.py` is a separately decoding finite benchmark.
- `tests/test_point_and_range_v0_31.py` tests all 49 start/end pairs, all 12 rotations, modal-home independence, 7-point census with diminished triad, and all 1,260 string round-trips.
- `MusicalCoordinates/ModalRangeAndDefaults.lean` has general proof **candidates** for modular inverse, equivalence of jump-count and bounded endpoint construction, their identical sounded notes in any collection, active transposition, independent modal home, and preservation of distinct instruction tags.
- Formal Lean compilation **must be checked by GitHub Actions**. The mathematical model does not prove that musicians learn faster or that alternative optimized conventional encoders cannot tie it.
- Relative point locations are not automatically the perceived tonic. Collection, independently selected home, chord measurement origin, and sound are distinct fields.

## Reproduction

`python benchmark/point_and_range_v0_31.py`

`python -m unittest discover -s tests -p "test_*.py"`

`results/point_range_v0_31.csv` lists all 1,260 fully decoded encodings; `results/modal_ranges_v0_31.csv` lists 49 distinct root/jump pair constructions. `results/point_range_v0_31.json` holds totals and modal-home/collection rewrite counts.
