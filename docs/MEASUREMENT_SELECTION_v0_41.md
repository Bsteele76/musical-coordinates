# v0.41 — Stage I-C: measurement-selection complexity

## Master argument (unchanged)

1. **Isolate ordinalization.** Compare point identity and signed-distance arithmetic to inclusive ordinal conventions in one plane. v0.39 distance algebra; v0.40 identity and modal relabeling; v0.41 measurement vocabulary and selection.
2. **Isolate unnecessary frame coupling.** Give both approaches signed coordinates; compare planet locality, star locality, transitions, and preservation of explicitly intended context. No need to introduce stars here.
3. **Investigate compensation.** Compare the four architectures, then attempt an output-preserving, cost-nonincreasing translation for the defined class of procedures. The first two results do not logically prove the third. Genuine counterexamples and efficient controls must remain eligible.

Optimize for knowledge, not nostalgia is the design objective, not an additional mathematical theorem.

## 1. Scope and information contract

All quantities are local chromatic displacements within a single landscape. No pitch letters, absolute origin, collection rotation, or modal-home declaration is needed. Seven continental points and five oceans remain accessible; the displacement vocabulary describes a magnitude from *any* starting point, not a permanent geographical address. For example, Long 2 always represents four semitones but does not necessarily identify Mi.

The conventional vocabulary is deliberately bounded: degree numbers 1 through 8, perfect/major/minor/singly augmented/singly diminished qualities, appropriate quality family, and nonnegative sounding magnitudes 0 through 12. Doubly altered, compound and directed conventional spellings are not included in this census. The canonical vocabulary covers 12 chromatic residues (0–11); 12 is a registered octave, not a thirteenth pitch class. Including zero and octave separately yields 13 registered magnitudes. The rules are stated as a formal model rather than a claim that every possible spelling is common in musical practice.

Two matched tasks are deliberately separated:

* **Distance only:** input and required output are a chromatic magnitude. A spelling choice is not requested. Preferred conventional labels are permitted; numerical semitone distances are an optimized common control.
* **Spelling required:** input and required output are a chromatic magnitude plus an intended zero-based diatonic span (conventional inclusive interval number minus one). This preserves the conventional quality within this bounded grammar. No authorial context is inferred from sound alone. The coordinate alternative must retain the span explicitly, and its transmission cost is counted.

## 2. Canonical code

0, s1, l1, s2, l2, l3, T, l4, s5, l5, s6, l6 are the designated names for magnitudes 0 through 11. Here s=short, l=long, T=tritone. Perfect fourth/fifth are absorbed into long; zero and tritone are special designated tokens. An octave is encoded by the whole-octave component, not by wrapping to zero. For the bounded single-octave display we provisionally abbreviate 12 as `o`. The general registered grammar is a signed tuple (negative?, whole octaves, canonical remainder). Example: -19 = (true,1,l4), display `-1o:l4`. This is experimental serialization, not a change to the existing chord grammar. Lean proves decoding the encoded integer returns that integer; Python additionally rejects noncanonical negative zero and negative octave counts. The Lean raw structure is not restricted to canonical inputs; its encoder produces canonical outputs.

For magnitude d ≥ 0, d = 12q+r, 0 ≤ r < 12. Negative movement uses the same magnitude vocabulary with negative direction. Short/long names are categorical aliases of semitone distances; do arithmetic on the decoded signed distance, not on the short/long token itself. Continental signed-step arithmetic from v0.39 is distinct from chromatic distance arithmetic.

## 3. Finite spelling census

Traditional major/perfect baselines: 0,2,4,5,7,9,11,12. Perfect-family degree numbers 1,4,5,8 allow P/A/d with offsets 0,+1,-1; major-family degree numbers 2,3,6,7 allow M/m/A/d with offsets 0,-1,+1,-2. This yields 28 family-valid simple names before bounding their sound. Two names fall outside 0–12 (d1 and A8). The remaining 26 names cover 13 magnitudes, exactly two each. Excluding the octave magnitude yields 24 names across 12 residues. The alias census CSV contains the complete table; an independent explicit spelling table is checked in Python.

The result is surprising but bounded. It is not a census of all traditional intervals, and it is not proof that a musician must evaluate two names every time. More names mean nonunique inverse labels if distance alone is known. If the author intends a specific spelling, it cannot generally be recovered from displacement alone. For example, M3 and d4 are distinct but both sound four semitones. A4 and d5 both sound six. With two equiprobable intended spellings per magnitude, conditional uncertainty is exactly one bit. That distribution is illustrative, not empirical. A canonical default supplies a chosen name, not the missing intended spelling.

## 4. Actual encoder and decoder procedures

The CSV records each matched case and separate encode/decode costs. Counts are semantic primitive actions of the defined procedures: lookup, subtraction/addition, family/equality tests, fields transferred, and characters. Parsing/formatting, machine instructions, input discovery, and human cognitive costs are excluded. The quality rule selector tests membership in a perfect-family set once and then checks the applicable offsets in the stated order. Decode uses one family test, baseline and adjustment lookups, and addition. Optimized tables use one indexed lookup. The two table directions have separate maps (13 entries each for the distance-only controls; 26 entries each for the traditional spelling-pair control; canonical plus span uses 13 entries each plus passthrough). Table construction and storage byte costs are not included in online counts. Numeric control assumes magnitude already supplied as a number; the parsing/formatting exclusions apply to every profile. No aggregation across unlike cost units is assumed.

Distance-only census (13 cases each):

| Profile | Encode lookups | Decode lookups | Arithmetic / tests | Characters |
|---|---:|---:|---:|---:|
| Numeric | 0 | 0 | 0 | 16 |
| Canonical short/long | 13 | 13 | 0 | 23 |
| Preferred traditional | 13 | 13 | 0 | 26 |

The optimized preferred traditional vocabulary ties canonical short/long on these online operation counts. The three-character difference is grammar-dependent (zero, tritone, octave are abbreviated). Direct semitone numerals are shortest here.

Spelling-required census (26 cases each):

| Profile | Encode lookups / arithmetic / tests | Decode lookups / arithmetic / tests | Characters |
|---|---|---|---:|
| Traditional rules | 26 / 26 / 85 | 52 / 26 / 26 | 52 |
| Traditional pair table | 26 / 0 / 0 | 26 / 0 / 0 | 52 |
| Canonical plus span | 26 / 0 / 0 | 26 / 0 / 0 | 98 |

Traditional rule selection incurs explicit overhead under this algorithm. It is **not** fair to compare these costs with the distance-only task and call the difference a system-wide efficiency improvement. Both spelling-required table alternatives tie on online lookups; conventional compact spelling wins on characters in this particular grammar. The canonical plus span uses two separate fields and carries the same data. A different lossless compact grammar might change the outcome and would require a new comparison. Costs of required information are not inherently waste.

## 5. Lean proof targets and limits

`MusicalCoordinates/MeasurementSelection.lean` establishes candidates for canonical uniqueness/completeness, exact signed registered round trips, octave extension, the bounded alias census, explicit noninjectivity of sound-only spelling projection, impossibility of a sound-only decoder recovering both authored spellings, recovery of quality given span and sound, the correctness of the concrete finite selector and its 85 test count. A small trace-cost lemma establishes the conditional inequality when there is explicit extra work. It is not a lower bound on arbitrary implementations.

The finite census and selection benchmark can be verified without human experiments. Cognitive load, rule memorization speed, actual execution speed, and musical usefulness require separate study. No universal dominance claim is established here. The strongest optimized conventional distance-only control obtains its tie by selecting one canonical name per distance; this is compatible with the architectural principle but is not exclusive to our terminology.

## 6. Stage I consolidation

- v0.39: literal inclusive addition is not displacement composition; optimized batch shortcuts may reduce overhead.
- v0.40: permanent points do not relabel with modal home; materialized movable views do; lazy/cached views can eliminate writes or improve repeated functional queries.
- v0.41: sound-only aliases are not uniquely invertible as intended spellings; canonical vocabulary avoids a required spelling-selection problem for distance-only tasks; a preferred conventional lookup ties; preserving extra semantics may favor a compact conventional encoding.

Together these isolate specific consequences in one plane, not a universal human or algorithmic superiority theorem. Upon GitHub verification, consolidate Stage I and move to Stage II. No website changes. Stage III remains a separate proof obligation, not inferred from Stages I and II.
