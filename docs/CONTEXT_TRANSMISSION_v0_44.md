# v0.44 — Stage II-C: Information preservation, encoding and decoding

## Master thesis
1. Isolate ordinalization: compare signed distances, permanent identities and canonical measurements within a single plane (v0.39–41).
2. Isolate frame coupling: both sides use signed coordinates, then compare locality, transitions and communication (v0.42–44).
3. Test compensating synergy: compare the four architectures, partial remedies and optimized shortcuts under matched information contracts. A general no-compensation/dominance theorem remains to be established, not assumed.

Design principles: don't ordinalize — coordinatize; once the landscape is known, don't triangulate; optimize for knowledge, not nostalgia. The third is a design objective, not a mathematical theorem.

## Semantic contract
An ordered passage comprises ordered sections, each containing a registered anchor A (integer), a declared modal home (zero-based index 0–6, or unspecified), and an ordered list of events, each an ordered list of registered integer pitches. Duplicates, empty events and empty sections are preserved. Coordinates are signed semitones, not scale degrees; collection clock is an orientation (pitch class), not a registered anchor. Example anchor 60 is C4 in MIDI-style numbering, 55 is G3 and 62 is D4. Both full profiles transmit the exact same anchor/home header, section boundaries, event boundaries, order and registered pitches. Relative payload = pitch − anchor. In this restricted model the relative coordinate is uniquely determined by registered pitch and anchor, not an independent source of entropy. The home is independent. Context is supplied by the author, not inferred. Unspecified home is not guessed. The Lean model allows any optional natural home index (the Python wire grammar restricts it to 0–6); the roundtrip result holds even for that larger domain.

This contract excludes rhythm/durations, voice identifiers, enharmonic spelling, dynamics, authorial construction history, and ambiguous simultaneous collections. Earlier v0.33/v0.37 models handle other aspects; no claim to reproduce a complete musical score. When no collection is declared or required, direct pitch-only transmission can be appropriate. The benchmark here studies declared anchors, not a fully context-optional language.

## Formal result: information loss versus computational cost
The pitch-only projection retains all section and event boundaries and ordered registered pitches, but removes anchor and modal home. Two different authored passages with identical projections give a collision. If a decoder were a left inverse on every allowed passage, applying it to the shared projection would give two different answers, a contradiction. Lean candidates prove the concrete collision and impossibility, plus a general requirement that any repairing metadata distinguish each collision. A list-level inverse proof shows that the two full representations recover identical semantics for arbitrary length and arbitrary integer coordinates. Absolute-plus-context can preserve the same information as relative-plus-context. The proof is not a claim that conventional scores cannot express context.

E4–G4–B4 = [64,67,71]. Under C (collection clock 4), G (11), D (6), its diatonic root occupies Mi, La, Re respectively. Using registered anchors 60,55,62 the relative arrays are [4,7,11], [9,12,16], [2,5,9]. The G interpretation uses compound offsets for the last two notes; do not reduce modulo 12 if register is needed. The same audible chord can be assigned each of seven modal homes by an author (not a claim that all are equally plausible in context). Under the restricted all-notes-diatonic assumption, three compatible collections × seven declared homes = 21 states for this chord, choosing one registered anchor per collection. Three independently declared sections yield 21^3 = 9,261 schedules (including unchanged contexts); all share one pitch-only message. Python exhaustively verifies distinct full messages for both encodings. Uniform ideal information bound log2(21) ≈ 4.392 bits per independent section (log2(9261) ≈ 13.177 bits for three); fixed-length binary labels need at least 5 bits per section or 14 bits for joint block. These bounds depend on the finite model and do not measure natural musical probability. Chromatic allowances may expand candidate sets. A passage can sometimes uniquely imply a collection under strict assumptions, without implying modal home or the author's intentions.

## Pitch-set census
For each of 84 transposition/root pairs (12 collection offsets × 7 roots), form the regular stack of the specified length. Count all twelve standard diatonic collections containing its pitch-class set. This counts rooted instances, not distinct pitch sets or probabilities.

| Voices | 1 compatible | 2 | 3 | 4 | 7 |
|---|---:|---:|---:|---:|---:|
|1|0|0|0|0|84|
|2|0|0|36|48|0|
|3|12|0|72|0|0|
|4|24|24|36|0|0|
|7|84|0|0|0|0|

## Reproducible benchmark
336 synthetic workloads = 12 starting anchors × 7 homes × 4 patterns (stable, active transposition, passive reframing, chromatic with unspecified home; chromatic case intentionally repeats across the home dimension to balance the experiment). Each contains exact registered notes. 756 sections and 7,392 pitch occurrences total per profile. Two source frames × two transmission frames × six receiver request patterns × two cache policies = 48 profiles, 16,128 workload comparisons. Independent expected registered payload and query traces are matched in every comparison. Source normalization is outside timed/ counted region because the starting frame is stipulated explicitly and held equal within each comparison.

Wire grammar (experimental numeric serialization, not the final chord syntax): `{60:1|[64,67,71]}` in star wire, `{60:1|[4,7,11]}` in planet wire. Sections separated by `/`, events by `;`, voices by `,`; home 1–7 or `?`. The wire frame is known externally and identical for all sections; no claim this is a self-identifying wire format. Identical formatting except payload. Count all message ASCII characters; headers and separators included. Absolute wire 32,340 characters, planet wire 27,720 (4,620 fewer, 14.2857%). This is a numeric payload benchmark, not a conventional staff/letter notation comparison or a universal compression bound. Shorter relative numbers depend on anchor choice, source values and serialization. Equivalent binary compression could give a different result.

Conversion counts: one explicit signed addition/subtraction per pitch occurrence when deriving the opposite frame. Excludes common parsing, printing, headers, output materialization, input inference and ordinary musical operations. Cache hits and writes are counted per section view, not per pitch; memory is up to two section views. Cache is reset at each section, so no stale anchor reuse. Same source frame and same query list in a comparison. Examples across all 336 workloads, source star:

| Receiver requests | Wire | Encode conversions | Decode uncached | Decode cached |
|---|---|---:|---:|---:|
|star once|star|0|0|0|
|star once|planet|7392|7392|7392|
|planet once|star|0|7392|7392|
|planet once|planet|7392|0|0|
|planet eight times|star|0|59136|7392|
|planet eight times|planet|7392|0|0|
|both once|star|0|7392|7392|
|both once|planet|7392|7392|7392|

For planet-source workloads the encoding conversions reverse: planet wire costs 0 and star wire costs 7392. Decoding costs remain the same. For repeated opposite-view queries, cache removes 51,744 conversions (87.5%) with 756 cache writes and 5,292 cache reads. It shifts resource usage and does not establish a universal total-cost advantage. With a star source and one planet request the two wires tie in total counted conversions; one does the work at the sender and one at the recipient. With a star source and one star request the star wire wins. If source and requested frame coincide, direct transmission avoids conversion in both directions. This is the principle of locality, not a claim of universal planet superiority.

## Scope of verification
Lean candidates prove semantic inverse maps, concrete collisions, nonexistence of a universal pitch-only decoder, metadata distinction and a fixed-list repeated-query conversion bound. They do not certify the Python serializer/cache or quantify human cognition. The Python suite checks the exact wire grammar, empty structures, ordered voices, signed registers, collision enumeration, cache scopes, matched outputs and counts. All counts are reproducible from the CSV and scripts. No claim about learning time or historical intentions of music systems.

## Next: Stage III
Use equivalent information contracts as a prerequisite, not a cost metric. Compare four architectures (ordinal/coupled, signed/coupled, ordinal/independent, signed/independent) across common workloads. Distinguish pure interaction from remedies that eliminate one source of overhead. Seek a semantics-preserving transformation with no greater specified cost, and actively test counterexamples. Allow both sides identical cache and shorthand privileges; a compact spelling that carries additional required information remains legitimate. Do not assume additive savings or universal dominance.
