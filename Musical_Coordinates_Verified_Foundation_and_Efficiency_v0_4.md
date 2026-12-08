# Musical Coordinates: Verified Foundations and Task-Based Efficiency Comparisons

**Research note v0.4 - December 8, 2026**  
**Status:** Established mathematical foundations formalized in Lean; conditional efficiency results computed in Python. Not peer reviewed.

## Abstract

Musical Coordinates represents musical locations as explicitly typed points, and movement as signed distances, within a collection-dependent reference frame. Earlier work defined an absolute twelve-pitch-class star frame, seven-point solfa frame with five auxiliary oceans, and five-point pentatonic frame with seven auxiliary sand positions. On December 8, 2026, the researcher's private GitHub Actions workflow successfully built the Lean 4 formal modules and ran Python cross-checks (workflow run **48042248652**, commit **fe0c00e**; status supported by supplied screenshots). This note separates those verified mathematical identities from the next question: whether particular tasks cost less under the proposed representation than under fair alternative implementations. A new standard-library Python comparison rechecks 168 specified diatonic chord/root cases, four pentatonic set-generation procedures across twelve origins, 32 inclusive-ordinal interval joins, and a controlled 24-event/12-key transposition workflow. We observe some specific label-size and literal-operation reductions, but no uniform computational advantage over optimized conventional representations and no measured human-learning effect.

## 1. What was actually machine checked

The successful Lean job built the following four files in `MusicalCoordinates/` using `lake build` and a project workflow that also scans production modules for proof placeholders:

- `PointsAndDistances.lean`: registered integer displacement `delta(a,b)=b-a` composes, reverses, and is invariant under common transposition; typed distance addition is associative within a chosen frame.
- `PentatonicRotation.lean`: relative pitch invariance; the six-semitone ocean/pentatonic set identity, uniqueness of the six-tick pivot, its validity for all twelve origins, and the double-pivot involution.
- `Addresses.lean`: canonical enumerations of twelve valid solfa and twelve valid pentatonic symbolic addresses are injective and surjective in the twelve-pitch-class frame, including at every translated origin.
- `ReferenceFrames.lean`: changing modal-center metadata leaves fixed point decoding unchanged when the collection origin stays the same.

The central finite identity, with pitch classes expressed modulo 12 and C = 0, is:

`S7 = {0,2,4,5,7,9,11}`; `O7 = Z12 \\ S7 = {1,3,6,8,10}`; `P5 = {0,2,4,7,9}`.

**`O7 + 6 = P5`**, uniquely for the six-semitone translation in the chosen reference alignment. The result is an identity of *sets*. To give C the pentatonic primary label 1, the resulting ocean positions still require a declared reindexing. The Lean theorem does not by itself verify a complete user-entered text parser, arbitrary voicing, sand-root movement, an aesthetic judgment, human cognition, or notation optimality.

**Certification provenance:** GitHub Actions run `48042248652`, commit `fe0c00e`, screenshot supplied in conversation. This paper was prepared from the local v0.3.1 source tree. A passing build verifies the theorem propositions at that commit, not claims made elsewhere in prose.

## 2. Information parity before efficiency

To compare representations, choose the **task and minimum information output** first:

- **P - pitch content:** identify pitch classes. Two notations can be equivalent even if they do not preserve why a composer chose the pitches.
- **S - interpreted construction:** include the collection, independent modal center, and *declared construction operation* (regular stack, parallel template, explicit alteration, etc.). Pitch-identical encodings can intentionally be different at this tier.
- **M - full performance detail:** exact registered pitches, voicings, timing, and repeated-note identity.

The old 168-chord corpus is a small special case: given the collection, diatonic root, and standard stack size, both representations reconstruct the same chord note list. It is not evidence of equivalence at unrestricted tier S or M. For the new pentatonic comparison the common output is the **unordered five-pitch-class set** (tier P), with collection origin known to the caller. The set-only bit-mask alternative does not automatically tell a reader which five-point labels or arrows were chosen.

## 3. Result A: 168 chord labels, balanced in the declared domain

The frozen Version 5 census has 7 diatonic roots x 2 stack sizes x 12 collection alignments = **168** cases. Our v0.4 script independently reconstructed the resulting pitch classes from regular two-solfa-step stacks and conventional root-plus-quality templates in all 168 cases, and audited the frozen label lengths. The four factorial cells are:

| Encoding | Meaning | Total printed characters |
|---|---|---:|
| AQ | Absolute root + conventional chord quality | **540** |
| RQ | Relative root + conventional chord quality (experimental control) | **468** |
| AS | Absolute root + regular-stack count (experimental control) | **408** |
| RS | Relative root + regular-stack count (proposed shorthand) | **336** |
| Roman | Separately defined diatonic Roman-numeral baseline | **444** |

Thus **RS uses 204/540 = 37.78% fewer label characters than AQ** and **108/444 = 24.32% fewer than the defined Roman baseline** *on this corpus and under its printing rules*. The AQ-versus-RS change decomposes without double counting into **72** characters from root frame and **132** from stack suffix, because this is a concatenative two-factor grammar. RS beats AQ on 104 cases, ties 44, and loses 20; it beats the particular Roman baseline on 84, ties 60, and loses 24. One counterexample is tonic `C` (one character) versus proposed `12` (two characters).

These figures are **not estimates of real-world chord frequencies**. Nor do characters translate directly into mental processing or runtime cost. A quality-template lookup and a solfa jump have different primitive types.

## 4. Result B: six-tick pentatonic pivot versus efficient alternatives

We implemented four explicitly specified procedures. For each C=0 origin `k` from 0 through 11, all four returned the **same** set `{k,k+2,k+4,k+7,k+9} mod 12`. The 48 procedure/origin combinations passed parity checks.

| Procedure | Native work counted, across all 12 origins | Extra work counted |
|---|---|---|
| S7 parent subset, scanning seven parent positions | 60 template reads, 60 pitch additions, 60 modular reductions | **84 membership checks** |
| Native P5 five-point template | 60 template reads, 60 pitch additions, 60 modular reductions | **None in this procedure** |
| Rotate S7 oceans six ticks and explicitly reindex | 60 template reads, 60 pitch additions, 60 modular reductions | **12 pivot additions + 12 pivot modular reductions + 60 reindex lookups** |
| Precomputed conventional 12-bit pitch-class mask | 12 bit-mask rotations, 60 set-bit extractions | Requires separate degree/order/intent metadata if that output is requested |

These are counts of **different primitives**, not a comparable sum of weighted runtime costs. An already indexed S7 subset can avoid seven-step scanning; a precomputed ocean-to-P5 table can eliminate repeated reindexing; a compiler can precompute the pivoted template to achieve the same runtime operations as direct P5. The particular ocean-pivot algorithm has *more* explicit setup operations than direct P5 at tier P. That is an important negative result: the elegance of the pivot theorem does **not**, by itself, make this the fastest way to enumerate pentatonic pitches.

The proposed instructional benefit lies elsewhere: when a task is genuinely framed in P5 steps, the chosen five-point landscape may let an author or learner work directly in those coordinates rather than carrying seven-point labels and translating on every occasion. That claim now has a precise task definition but remains a **learning hypothesis**, not a Lean theorem.

## 5. Result C: joining inclusive ordinals versus signed distances

Take **32** ascending diatonic intervals whose printed names use inclusive endpoint counting. Literal composition of ordinal sizes needs **31 additions and 31 endpoint subtractions** (`u+v-1`). Direct signed displacement composition needs **31 additions and zero per-join endpoint corrections**. An optimized conventional system can also convert its 32 inputs to signed steps, use the same 31 additions, and convert its final answer if ordinal output is required. In our explicit comparison, that is **32 input conversions and 1 output conversion**, not 31 join corrections. If the requested final output is ordinal, the direct signed system also needs one output conversion. This measures a concrete *symbol-manipulation workflow*, not a universal mathematical or cognitive inefficiency of all conventional software.

## 6. Result D: key transposition of authored source labels

For **24 source events** explicitly rewritten into **11 additional keys**, a naive fully materialized absolute-label workflow produces **264 new event-label occurrences**. Keeping a collection-relative event representation requires **zero event-label rewrites**; only the collection metadata changes. **Conventional relative-quality or Roman notation also has zero event-label rewrites**, and an absolute encoding with deferred transposition metadata can likewise keep all original event labels. Every method still has to produce **288 event outputs** if all twelve rendered arrangements are requested. The transposition invariance is a property of relative coordinates broadly, not uniquely of Musical Coordinates.

## 7. Result E: twelve absolute names, numbers versus letters

For the twelve canonical sharp-name pitch classes `A,A#,B,C,C#,D,D#,E,F,F#,G,G#`, printed one time each, the letter-name strings total **17 characters**. The author's one-based clock strings `1,...,12` total **15 characters**. Both support pitch-class identity, but the numeric clock does not preserve alternative enharmonic spellings (for example D-flat versus C-sharp), which conventional harmonic spelling can encode. This tiny enumeration is **not** proof that all numeric musical notation is more concise or pedagogically superior.

## 8. Research contribution, counterexamples, and next formal milestones

The original integrated proposal is not that signed integer subtraction, modular arithmetic, pitch-class sets, or numbered notation were invented here. It is a specified **multi-landscape representational language** that separates sounding point, typed distance, parent collection, modal center, and chosen construction instruction, with an executable decoder and a teaching-oriented interface. The current evidence supports rigorously stated identities and conditional symbolic cost comparisons.

The next theorems to encode and independently compile are: (i) cost additivity / zero factorial interaction for concatenative chord grammars; (ii) a conditional theorem about materialized label rewrites under simultaneous transposition; (iii) the explicit ordered permutation from P5 points to pivoted S7 ocean addresses; (iv) registered primary-point octave-cycle identities; and (v) decoder soundness for a frozen, author-approved chord/string grammar. No uncompiled Lean candidate is claimed proved by the v0.3.1 passing run.

Before moving to human learning experiments, a further benchmark should use a fully published, legally reusable music corpus and compare all representations at the same P/S/M information tier. It should test caching, zero-conversion conventional baselines, variable chord vocabularies, non-diatonic notes, and exact voicings. Any future claims about the efficacy of fixed colors, shapes, or fretboard learning require different evidence.

## Reproduce and audit

Run from repository root:

```text
python3 benchmark/measure.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

Files: `benchmark/measure.py`, frozen `benchmark/v5_factorial_all_168_chords.csv`, `results/efficiency_v0_4.json`, and `results/pentatonic_operations_by_origin.csv`. The old source corpus and notation conventions are preserved, not silently generalized. The v0.3.1 source is in the existing GitHub repository; the v0.4 additions require a **new successful CI run** after they are uploaded before they can be described as CI-verified.
