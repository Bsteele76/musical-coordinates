# v0.55 — Generalized collection and contextual chord audit

## Status and relationship to v0.54

This is an additive extension, not a replacement of the registered written-voice census in v0.54. That census measured representation slots, and required both sounding and written voice coordinates. Here we isolate contextual query costs and generality with ordered registered integer sounding coordinates. We do **not** claim the same spelling/provenance contract as v0.54 or subtract the two census totals. All source spellings, authorial construction history and harmonic function require separate declarations where relevant. The existing grammar is not replaced: the slash examples here are semantic sketches, not a finalized parser or a claim about standard slash chords.

## 1. One construction language, many landscapes

Let M be a positive ambient period (12 semitones, 31 equal-tempered steps, etc.) and let L be an increasing nonempty list of n distinct integer positions in [0,M). For an arbitrary signed index j, write j = qn + t with 0 <= t < n. Its registered position is

    lift_L(j) = q M + L[t].

With root index r, jump count k >= 0 and signed stride s, construct the ordered list of positions lift_L(r + js), j=0,...,k. The default stride of two means every other collection point, not an inclusive ordinal third. Negative strides, zero stride, register crossings and repeated voices are allowed. For a chromatic collection, the lift is the identity; thus the same operation becomes direct half-step movement. Any other offset vector can be supplied explicitly, without using a diatonic interval label. Examples with starting C, k=2, s=2:

| Landscape | Registered offsets | Sounding example (12 EDO) |
|---|---|---|
| Major pentatonic | 0,4,9 | C E A |
| Diatonic | 0,4,7 | C E G |
| Whole tone | 0,4,8 | C E G# |
| Chromatic | 0,2,4 | C D E |
| Full 31 EDO | 0,2,4 | steps of 31 EDO, not semitones |

The number of distinct point identities visited by the stride is n/gcd(n,s). Proof: a positive return time t satisfies n divides ts. Write n=g n', s=g s', where g=gcd(n,s) and n',s' are coprime. This is equivalent to n' dividing t, so the least positive return is n'. For s=0, g=n and the period is one. No repeated identity can occur earlier, since any repeated pair would give a smaller positive return. This elementary proof applies to arbitrary signed strides. The Python census checks 4,921 cases across the five example landscapes; Lean verifies three concrete orbits and the general point-walk/parallel identities, **not** the general gcd proof.

## 2. Context is optional, not manufactured

Keep ambient tuning, coordinate reference, active collection and modal home separate. The primary unrestricted mode is the full chromatic space, with a registered star coordinate as root and signed semitone offsets (or tuning steps). Four-o'clock may optionally provide familiar names, but must not be treated as a declaration of C tonality. No context means ocean membership and natural deviations are undefined, not zero. In contextual mode the five oceans are genuine addresses, not forbidden pitches. The reference anchor and home travel in a common header in the comparison; the chromatic case requires neither a diatonic collection nor a modal home. Every ordered registered integer list can be reconstructed by subtracting a declared root from each voice and adding it back. In 12-EDO this covers all 4,095 nonempty pitch-class sets, verified exhaustively; register and duplication are retained before any modulo operation. No claim about all possible notated spellings follows from this.

## 3. Parallel construction and direct modification

A parallel operator takes a source collection point q, stride s and count k, forms its relative offset list lift(q+js)-lift(q), then adds each offset to a target root r. This is available at **all** chromatic roots. Natural continental stacks are the special case r=lift(q). In collection 4:

* La + Ionian triad -> A C# E, with C# as an ocean point. The direct natural-stack edit raises voice index 1 by one semitone.
* Do / Mixolydian seventh -> C E G Bb; Fa / Mixolydian seventh -> F A C Eb; Sol natural Mixolydian seventh -> G B D F. The first two have one ocean voice, the third none.
* La / Dorian triad and natural La triad yield the same minor quality and no ocean note. Slash identifies a source construction, not a guarantee of chromatic membership.

A quality template and a parallel template with equal registered offsets are mathematically identical for the pitch output. If authorial source selection is required, both must explicitly record it. Distinct source templates can collide in sounding output; Lean provides a two-source witness and proves no universal decoder of that source from the realized list alone. The finite benchmark selects a canonical matching parallel template, not the composer's history. A source-and-count pair is allowed one template identifier just as a quality label is; no claim that the printed character lengths match.

## 4. Revisit the two independent problems

For local-to-local communication with an agreed anchor, absolute-root encoding performs a translation out of the relative plane and back. Tonic-relative encoding performs a distinct shift from permanent point to a selected home and back. Direct fixed points do neither. Across 10,080 tasks these modeled uncached round trips require 20,160 additions/subtractions each for the absolute and home-relative controls, versus zero for the fixed address. The home-relative control is a signed chromatic root displacement, not the full grammar of Roman numerals or Nashville notation. A cache, precomputed native root or required absolute output changes the relevant costs. No penalty is imposed on absolute input/output when context-free or when absolute pitches are actually requested.

Distance encoding is independently selectable: signed displacement, or an inclusive signed-label control E(d)=d+1 for d>=0, d-1 otherwise. All 38,304 explicit signed distance fields round-trip; the inclusive control would perform 76,608 encode/decode conversions under the unoptimized model. This is the v0.39 abstract inclusive-label algebra applied to step counts, **not** a claim that conventional interval quality/spelling is a simple semitone-plus-one code. Template names do not automatically incur this fieldwise cost, and no such charge is added to their totals. Fixed numeric coordinates are not ordinal merely because they use numbers. These axes must not be conflated.

## 5. Matched contextual census and costs

12 anchor choices x 7 home choices x 12 root locations x 10 exact templates = 10,080 configurations. Templates include chromatic chords, a custom pattern, and a registered ordered pattern with a negative offset and doubling. There are 53,256 profile records. The local data repeat across anchors/homes deliberately to test reference transformations, not as independent musical compositions. A separate 120-template context-free control produces no ocean assertion. Every row checks equality of the ordered local voices and recovered ocean list. Natural deviation is a positional difference from the ascending regular stack of the same length; it is defined only for continental roots. It is not a claim of intended alteration, inversion analysis or harmonic function.

Counters measure separate logical events: serialized abstract fields, nonzero offset additions, tag creation checks, decoder residues, membership checks, tag reads and table lookups; a separate query records natural-stack comparisons, nonzero subtractions, baseline lookups and explicit edit reads. A tagged voice is one structured field containing a registered address and a tag; it is **not** one character or bit. The template identifier, root and discriminator cost three fields. Common context headers and dictionaries are excluded equally. Template identification is supplied; searching for an optimal template, authorial provenance and full encoder computational cost are not measured. Natural edit payload has three fields plus two per edit (index, displacement); the baseline is precomputed. Exact membership tags generated by the encoder are trusted for the query; validating untrusted tags costs membership tests (validation routine is tested separately). Modulo and membership are counted independently. Logical counts are not processor timings.

| Matched full-domain profile | Fields | Offset additions | Receiver membership checks | Receiver tag reads | Template/cache lookups |
|---|---:|---:|---:|---:|---:|
| Quality | 30240 | 28224 | 38304 | 0 | 10080 |
| Direct offsets | 58464 | 28224 | 38304 | 0 | 0 |
| Marked geography | 58464 | 0 | 0 | 38304 | 0 |
| Cached quality | 30240 | 28224 | 0 | 0 | 20160 |

The marked profile shifts geographic classification to the sender (38,304 tag creation checks, each requiring a residue in this implementation) and uses explicit tag reads. A genuine alternative is caching the ocean list by local root and template. The cache requires 120 entries, 190 stored ocean-voice slots plus keys/list metadata, and 456 membership checks and residues at build time. Cache lookup returns the vector, not zero-cost output enumeration. Either surface notation can use the cache; equivalent natural-deviation caches could also be added and are not benchmarked here.

### Matched natural edit subset (5,880 tasks)

| Metric | Quality template | Natural edit |
|---|---:|---:|
| Fields | 17640 | 38640 |
| Construction additions | 16464 | 10500 |
| Ocean membership checks | 22344 | 22344 |
| Extra natural-baseline comparisons | 22344 | 0 |
| Extra natural-deviation subtractions | 10500 | 0 |
| Extra baseline lookups | 5880 | 0 |
| Explicit edit reads for query | 0 | 10500 |

Baseline table has 21 entries, 91 registered voice slots, excluding keys and metadata. Direct edit saves reconstruction of the specified deviation; it does not automatically guarantee that the replacement is an ocean note. For La major specifically, the direct edit costs 5 fields vs 3 for the quality profile, not v0.54's seven-field fallback. No overall cost dominance claimed: a shorter label, an explicit modification and a cache optimize different things.

### Matched parallel subset (7,056 tasks)

Quality and parallel are identical on all recorded costs (21,168 fields, 18,144 construction additions, 25,200 membership checks each). Both may cache the same geography. A parallel label explicitly conveys the chosen pattern identifier, but if original source identity matters the matched conventional representation needs the same explicit declaration; no inference from a quality alone is valid. The subset is smaller because only templates matching a natural triad/seventh at some source point can be expressed by the limited parallel palette. Arbitrary direct offsets remain available on the whole domain.

## 6. What is and is not established

Reusable construction is independent of the two fundamental architectural problems. The same general walk works in any supported ordered cyclic collection; direct registered offsets require no diatonic frame at all. Permanent addresses avoid unnecessary conversions for native local tasks. Explicit geographic facts make certain queries direct, but may cost more to transmit or create; cached conventional controls may tie. A genuine comparison must charge all necessary knowledge/encoding/decoding operations and preserve requested information. No measured human cognition, universal superiority, actual compression in bytes, or complete conventional nomenclature comparison is claimed. No inference about institutional motives is necessary.

The 19 Lean statements are in GeneralizedCollectionConstruction.lean, pending GitHub compilation. The executable audit and tests are Python, independently cross-checked. The prior v0.54 verification status has not been independently established in this session; all prior root imports are preserved, including v0.54. The next research direction is instrument geometry and shared contextual mechanisms after formal verification.
