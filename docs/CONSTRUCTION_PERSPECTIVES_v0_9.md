# Musical Coordinates v0.9 — Construction perspectives and information-preserving encodings

**Status:** Python results locally reproduced; new Lean module remains a **proof candidate** until the GitHub Actions Lean build succeeds. Do not use “Lean verified v0.9” until the new `main` build is green.

## 1. What this version actually tests

The question is **not** whether conventional staff notation or MIDI can encode all sounding pitch combinations; those systems can represent notes and timing. The question is whether the **selected construction perspective** survives when a musical description is reduced to only a chord’s resulting notes.

We formalize one concrete instruction family:

* Select an original triad **source point** in a declared parent seven-point landscape (`Do=0, Re=1, Mi=2, Fa=3, Sol=4, La=5, Ti=6` for code indexes).
* Take a regular +2-point triad in that source location. Convert its three pitches to chromatic offsets relative to its original root.
* **Transplant** the resulting shape onto an independently chosen sounding root. Keep the original source point as part of the author’s declared construction instruction.
* Declare an independently chosen parent collection and modal center; carry an onset tick, too.

This is an explicit, operational meaning for the transplanted-shape family. Other previously discussed construction features—ocean-root stack defaults, alterations, deletions, per-tone octaves, nested transformations—remain to be specified fully.

## 2. A concrete collision: two instructions, the same sounding chord

Within the C parent collection, let the sounding root be A (`pitch class 9`):

* Source **Do/Ionian**: `6/12`, with the `/12` notation interpreted here as the major triad shape from Do. Produces **A–C#–E**.
* Source **Fa/Lydian**: `6/42`, with `/42` interpreted here as the major triad shape from Fa. Produces **A–C#–E**.

These are distinct construction intentions with the same root-ordered pitch classes. The underlying bare note representation (`A major`, as a root and quality) cannot select one source intention without an additional statement. The same applies if the bare label is augmented with parent, modal center and onset but **still omits the source instruction**.

This does **not** establish that conventional music languages are incapable of expressing construction intentions. A fully annotated conventional system can retain the source, just as a tagged coordinate system does. The fair question is their relative cost *when both do*.

## 3. Complete census for this precisely defined family

Seven source points have **three distinct chromatic triad templates**:

| Sounding interval template | Source points (zero-based) | Count of source choices |
|---|---|---:|
| `[0,4,7]` major | Do (0), Fa (3), Sol (4) | 3 |
| `[0,3,7]` minor | Re (1), Mi (2), La (5) | 3 |
| `[0,3,6]` diminished | Ti (6) | 1 |

For each of 12 parent collection origins × 7 independent modal centers × 12 sounding roots, there are 7 source perspectives, giving **7,056 distinct full event descriptions** at the selected fixed onset tick.

The partial output retaining collection, modal center, root, onset, and sounding triad—but *not* source point—has only **3,024 distinct values**. Every root/context has two 3-to-1 collisions (major and minor) and one unique diminished source, giving **4,032 more full meanings than partial labels**. More precisely, **2,016 ambiguous partial labels** each correspond to three distinct source-point intentions (**6,048 ambiguous full meanings**); the remaining 1,008 partial labels are unique. The still poorer root-plus-notes projection has only **36** values across this same bounded universe, because it drops the parent and modal context as well.

These are ***contextual meanings***, not numbers of physically distinct sounds. They do not prove universal inefficiency of Roman, Nashville, standard chord notation, or staff notation.

For a specified **major** or **minor** triad template, one of three source perspectives requires at least `ceil(log2(3)) = 2` fixed binary bits to distinguish in a fully specified scheme, if no other shared context has already selected the source. This is a conditional counting bound, **not** an observed average code length or a measured psychological cost. Distinguishing the illustrated pair alone needs one bit.

## 4. What is machine-checkable in the Lean candidate

`MusicalCoordinates/ConstructionPerspectives.lean` adds:

1. An actual, finite `borrowedTriad` decoder from source point, independent of a conventional root-quality decoder.
2. The claim that both Ionian and Lydian source triads, transplanted to any root, produce a conventional major triad.
3. A seven-source classification into exactly three distinct interval templates.
4. A typed full-message conversion of root from absolute star pitch to collection-relative coordinate and back, preserving collection, mode, source point and onset; proofs of its round-trip and injectivity.
5. A concrete pair of distinct author intentions that collapse under the root-plus-sounding-note projection, and a constructive proof that no single decoding function can recover both intentions from that projection.

The source definitions and claims—not a human judgment about ergonomics—are what the compiler will validate. The new Lean code has **not been locally compiled** in this session. The Python results are independently runnable, but passing Python tests is not a substitute for the Lean kernel check.

## 5. Consequence for fair efficiency research

A low-character expression is not an eligible full-meaning encoding if it merges author-selected construction instructions that the experiment declares relevant. This restriction applies equally to proposed shorthand and conventional symbols.

Next milestone **v0.10**: freeze a genuinely parseable serialization grammar for *both* representations, define fidelity requirements (pitch classes vs context vs explicit construction vs register/timing), and prove/measure symbol costs **only for decoders that satisfy the required meaning tier**. Provide optimized conventional alternatives and counterexamples, and distinguish design-dependent code lengths from format-independent information lower bounds.

## Run locally

From the repository root:

```sh
python3 benchmark/construction_perspectives_v0_9.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

After upload, GitHub Actions must run `lake build` and the Python tests successfully before this new module is described as kernel verified.
