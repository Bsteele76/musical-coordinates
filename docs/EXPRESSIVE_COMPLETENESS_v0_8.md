# Musical Coordinates — Expressive Coverage v0.8 (Lean proof candidate)

**Current status:** All **34** inherited and new Python unit tests passed locally on December 9, 2026. The **new Lean module has not yet been compiled** here; its universal statements become *machine-checked* only when the latest GitHub Actions `lean` job passes after upload. Earlier Lean results passed on v0.7. Do not claim this is a measured improvement in human learning or a proof that the unfinished chord grammar is universally superior.

## 1. Change of research universe

The original **168** cases were exactly 12 parent-collection origins × 7 diatonic roots × 2 regular S7 stack sizes. They were a useful equal-pitch-content *baseline*, not an assertion that conventional harmony recognizes only 168 chords or that the proposed language covers only 168.

In v0.8, an independently specified **pitch-class event** has:

* a twelve-bit sounding pitch-class set (including chromatic pitches outside the chosen parent collection);
* a declared one-of-12 parent collection;
* an **independently selected** one-of-7 modal center;
* a designated sounding root when the event satisfies the `root ∈ set` predicate;
* a nonnegative integer **onset tick**;
* an *explicitly tagged* construction-instruction field.

The pitch mask is **not** a registered voicing: it does not distinguish octaves, duplicates or note order. An independent registered-pitch model uses a root anchor and **signed integer offsets**, preserves a finite ordered list of pitches with duplicate notes, and records onset and duration ticks.

**Important boundary:** A data field labeled `construction` is not itself a proof that every conceivable musical *generative method* has a formal grammar, or that the declared method agrees with the separately transmitted sounding notes. The typed instruction set here contains regular stacking, template transplantation and explicit signed intervals; the *semantic consistency* of all these methods and their octave policies is future work. Every finite pitch-class set can nevertheless be **specified** precisely by a full twelve-bit mask or an explicit list of root-relative offsets.

## 2. Correct combinatorial scope

For 12 pitch classes, order-free subsets of cardinality `n` number `C(12,n)`. The following are *contextual records*, not different acoustic sounds.

| Domain (pitch classes, no octave) | Count |
|---|---:|
| Nonempty subsets of 12 notes | 4,095 |
| Subsets with 3–7 notes | 3,223 |
| Contexts: 12 parent origins × 7 modal centers | 84 |
| 3–7-note subsets × contexts | **270,732** |
| All nonempty subsets × contexts | **343,980** |
| Strictly within each declared 7-note parent, 3–7-note subsets × contexts | **8,316** |
| 3–7-note sets with chosen **sounding root** × contexts | **1,485,792** |
| All subsets including empty × contexts (used in exhaustive round-trip test) | **344,064** |

Rooted count is `84 × Σ[n C(12,n)]` for `n=3,4,5,6,7`. For a nonempty set of size `n`, there are `n` possible choices of a sounding root. No construction-instruction variations, voicings or timestamps have been multiplied into these counts (their domains are much larger and/or currently unbounded).

A chord does not necessarily require three pitches. This is a **combinatorial event vocabulary**, not a normative definition of a chord.

## 3. Exact mathematical coverage statement

Let `M : ZMod 12 → Bool` be an arbitrary pitch-class membership function, `k : ZMod 12` a collection origin, and `d` a **relative displacement**. Define:

`R(k,M)(d) = M(k+d)`.

The inverse is `A(k,R)(p) = R(p-k)`.

Then `A(k,R(k,M))=M` for **every** Boolean mask. Conversely, `R(k,A(k,R))=R` for every relative mask. Neither result assumes that the pitch set belongs to the seven parent notes.

We encode a full pitch-class event by retaining the collection and modal-center fields while translating both the set and the designated root into collection-relative coordinates. Two theorems express `decode(encode(event)) = event` and `encode(decode(relativeMessage)) = relativeMessage` for the entire defined domain; the encoding is consequently bijective. They preserve the instruction **tag** and onset tick as explicitly transmitted fields, not inferred from pitch content. A theorem shows that root membership is preserved if it is present initially.

A **constructive direct-offset fallback** encodes an arbitrary finite pitch-class list `[p1,...,pn]` from root `r` as `[p1-r,...,pn-r] mod 12` and reconstructs it by addition. It preserves list order and duplicates; it needs no conventional chord-quality dictionary.

An analogous exact-register theorem uses integer pitches `[q1,...,qn]` and integer anchor `a`; the signed offsets `[qi-a]` reconstruct exactly, preserving duplicate pitches and order. The accompanying event record preserves onset and duration **integer ticks**. Converting these records to a MIDI file with variable velocity, note-off policy, tempo map and channel assignment requires additional definitions and proofs.

## 4. Independent verification performed locally

`benchmark/expressive_completeness_v0_8.py` exhaustively checks `4096 masks × 12 origins × 7 centers = 344,064` pitch-event round trips, including the empty mask. The **343,980** nonempty configurations are its meaningful subset. An independent enumeration counts **1,485,792** rooted 3–7-note contextual possibilities. It also checks a collision in which different declared instructions produce identical sounding pitch sets but remain distinct encoded full events.

`tests/test_expressive_completeness_v0_8.py` checks all 4,096 mask inversions across 12 origins, transposition invariance, every finite pitch set's list-of-offset reconstruction for each sounding root, modal independence, exact registered note repetitions/time examples, and regression against the earlier 168-case parity.

These tests were run with the **v0.5.2 full repository and v0.7 update staged locally**; 34 Python unit tests passed, including inherited tests. Exact output and counts are included in `results/expressive_completeness_v0_8.json`. CI on the newly updated GitHub repository is still required for the new Lean source.

## 5. Why this is not yet an efficiency-superiority result

The direct-offset fallback is **expressively complete for finite pitch content** but not necessarily the shortest possible language. The Roman numeral and quality-label systems are not the only conventional comparators; conventional staff notation, MIDI, and augmented chord syntax can also specify arbitrary sounding notes. A fixed prefix/header can be amortized across a song; conventional relative notation can also be invariant under transposition.

A fair v0.9 efficiency study should choose the *same information tier* for each comparator:

* **P — Sound:** all required sounding pitches, optionally with exact register and time when the task requires them.
* **C — Context:** parent origin, independent modal center, root and any required reference-frame transitions.
* **I — Intent:** author's specified construction algorithm / declared perspective (not inferable merely from sound).
* **M — Performance:** register, duplicates, onset/duration, and eventually velocity, channel and exact timing semantics.

Only compare costs between encodings that can **decode all fields required by the chosen tier**, or explicitly mark an encoding **inadmissible** for that tier. Define parser, rendering grammar, separators, headers, expansion, optional aliases and operations before measuring characters and operation counts. Do not confuse a language that says less with one that efficiently expresses the same thing.

**Next open issue:** Specify and prove full **construction-instruction semantics** for direct, transplanted-template, ocean-root and explicit collection-change constructions, including octave and alteration policies, then compare equal-information character and conversion costs. The sound-content completeness theorem alone does not solve that more demanding problem.

## 6. How to reproduce

From the repository root:

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 -m benchmark.expressive_completeness_v0_8
lake build
python3 tests/check_proof_holes.py
```

`lake build` needs the pinned Lean toolchain and Mathlib cache (`lake update`, `lake exe cache get`) as configured in `.github/workflows/verify.yml`. Local Python results do not substitute for successful Lean compilation.

**Source provenance:** New definitions and finite enumerations of an abstract twelve-pitch-class model. No real-world student-performance data, empirical cognitive study, external musical corpus, or undisclosed convention is used to claim universality.
