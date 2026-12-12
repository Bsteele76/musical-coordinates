# v0.40 — Stage I-B: permanent point identity

## Research structure

Principles: Don't ordinalize — coordinatize. Once the landscape is known, don't triangulate. Optimize for knowledge, not nostalgia.

Proof strategy (unchanged): I. isolate the ordinal architecture within one plane; II. isolate frame coupling with signed distances on both sides; III. investigate interaction and seek an output-preserving, cost-nonincreasing translation. Dominance is the target, not an axiom. This release is Stage I-B only. Stage I-A (v0.39) was verified at commit a50f6b8 according to the supplied Actions screenshot. Stage I-C will study canonical measurement selection.

## Matched information contract

Only local planet positions are represented. No absolute pitch, collection clock, or instrument. Both representations receive exactly the same fixed registered points and home declarations, and return identical permanent geography or home-relative registered addresses on request. Home change is a change of perspective, not movement of a point or a change of collection. Permanent identity and home-relative function are distinct useful information; neither may be discarded when requested. Both profiles use direct signed arithmetic internally, so inclusive interval corrections from v0.39 are not double-counted. Fixed numerical labels are equally valid coordinates. An ordinal label is not inherently bad merely because it is a number.

## Mathematics

On a local registered integer line let p be a permanent position and h the registered home within the reference cycle. Permanent representation is p, independent of h. Relative representation is r = p - h; its inverse is p = r + h. Changing the home to k while retaining the same point gives r' = r + h - k. Rehoming composes and is reversible. If h differs from k then r differs from r'.

For continental period 7 the displayed degree is ((p-h) mod 7)+1; the home-relative register is floor((p-h)/7). For chromatic period 12 use ((p-h) mod 12) and floor((p-h)/12). The seven valid home locations in the chromatic plane are 0,2,4,5,7,9,11; the other five locations are oceans. This is a local relative chromatic address model, not a claim that traditional scale-degree accidentals are normally encoded as 0..11. The chromatic relative-address control measures dependence on home, not the cost of traditional spelling. Register is home-relative and may change even when the actual registered point does not; negative coordinates use Euclidean division. Exact registered positions are recoverable from the degree/register pair and home. One full cycle advances the register by one while leaving the cyclic label unchanged.

For any distinct homes within a cycle, every cyclic degree changes, because a nonzero translation in the cyclic group has no fixed point. There are 7*6=42 ordered distinct home transitions. For one full continental cycle, 42*7=294 changed labels; for one full chromatic cycle, 42*12=504. These are two views of the same experiment, not additive costs. For n materialized registered positions and k distinct consecutive home transitions, there are n*k changed relative slots and zero permanent slots. The Lean trace theorem applies to arbitrary-length lists including repeats and unchanged home declarations. This is a theorem of label changes, not a lower bound on physical writes if the labels are represented lazily or compressed. The home declaration itself changes in both representations.

Any permanent knowledge function K(p) can be recovered by K(r+h); the new home does not change that knowledge. A home-indexed table can precompute the same answers. Fully materializing 7 modal rows requires 49 continental or 84 chromatic indexed entries instead of 7 or 12. The values may be shared, compressed or computed; the slot counts are not a lower bound on memory bytes or human learning. A table of functions or cached addresses may be useful. These distinctions matter for the eventual Stage III shortcut comparison.

## Python experiment

96 deterministic synthetic workloads: 2 spaces (7,12), 3 registered sizes (1,3,7 octaves), 4 home traces (stable, repeated/mixed, all homes, alternating), 4 mixes (geography, function, mixed, home-only). Each is executed under four profiles:

- permanent: fixed backing positions, one permanent map, derive home-relative labels on demand.
- eager_shared: materialized relative degree/register for every occurrence, one shared permanent knowledge map; recover permanent address for geography queries.
- eager_modal_table: materialized relative labels, seven home-indexed knowledge rows. Direct relative lookups, extra indexed slots and setup.
- lazy_ordinal: identical fixed backing positions and on-demand computation as permanent, with traditional degree labels as an external view. This is an intentionally exact architectural control, not an independent competitor. The tie is expected.

All profiles must return identical answers to a directional-walk reference implementation. Every stored registered point is verified at the end. Per-profile setup charges initial relative-label derivations for eager representations and map build derivations/lookups for the modal-table profile. Shared base map build is common and excluded; the seven modal rows contain references to permanent facts, not seven independently authored fact sets. Report map index slots, not memory usage. Each actual home transition incurs one header update in all profiles. We count each executed semantic address derivation, materialized relabel write, knowledge lookup and functional output separately. A derivation is one conceptual transformation, not a machine instruction. Internal modular arithmetic, indexing, output serialization, cache comparisons and hardware costs are not counted. The fixed and lazy implementations do not cache relative outputs in this benchmark. A fixed backing architecture with a relative cache could exploit repeated queries; proving its cost bounds is future work, not a result of this release.

| Metric | Permanent | Eager shared | Eager modal table | Lazy ordinal |
|---|---:|---:|---:|---:|
| Home updates | 384 | 384 | 384 | 384 |
| Initial address derivations | 0 | 3344 | 3344 | 0 |
| Relabel writes | 0 | 13376 | 13376 | 0 |
| Relabel derivations | 0 | 13376 | 13376 | 0 |
| Knowledge address derivations | 0 | 11704 | 0 | 0 |
| Functional address derivations | 23408 | 0 | 0 | 23408 |
| Online address derivations (sum of previous 3 derivation categories) | 23408 | 25080 | 13376 | 23408 |
| Map-build derivations | 0 | 0 | 6384 | 0 |
| Map-build lookups | 0 | 0 | 6384 | 0 |
| Common knowledge lookups | 11704 | 11704 | 11704 | 11704 |
| Common functional outputs | 23408 | 23408 | 23408 | 23408 |

Online derivations exclude setup, materialized writes and common output/lookup actions. The eager modal table profile has fewer online derivations than the fixed profile, at the expense of extra setup, map slots and writes. With initial and map-build derivations included, the counts are 23408 / 28424 / 23104 / 23408; the table profile still has 304 fewer derivations, but this is not total work. Do not combine heterogeneous actions without a stated cost model. The eager shared profile wins 48, ties 6, and loses 42 of the 96 workloads on online derivations; the eager modal table wins 48, ties 12, and loses 36. The permanent and lazy profiles tie in all cases. At stable home with 100 repeated relative queries for one point, eager uses 1 initial derivation and zero online derivations versus 100 uncached derivations. This demonstrates a real trade-off, not a counterexample to the narrower fixed-identity invariant. For a geography-only or home-only workload, permanent backing avoids the eager relabeling burden; for many repeated functional questions, a relative view can be worthwhile. The same useful optimization can in principle be layered on fixed backing, with cache build and invalidation charged when implemented.

## Claims and limits

The theorem candidates (26 statements) are in MusicalCoordinates/PermanentPointIdentity.lean. Python checks 2,366 registered round trips against a directional walk, 1,358 octave examples with both directions, 6,517 home/point cases across both periods, and 384 workload/profile runs, plus additional table and chord-signature checks. All 12 new unittest methods and 48 earlier methods (v0.36–v0.39) passed. The exact finite counts describe cases, not theorem count or human experiments. Lean has not been compiled locally; GitHub Actions must verify the module. Earlier suites are not rerun here. No claim of universal runtime, educational superiority or global architectural dominance. The proof isolates permanent identity and useful functional labels. Neither context nor relative function is inherently redundant. What can be avoided is making the permanent identity depend on the home.

## Next

v0.41: finish Stage I by isolating selection among measurement labels, short/long/tritone canonical vocabulary, signed semitone control, required spelling information, rule and operation counts. Then Stage II: forward and reverse frame locality, necessary boundary conversions, changing contexts and sender/receiver information contracts. Stage III: factorial comparisons, partial remedies, adversarial shortcuts and scoped dominance. The previously verified modules remain unchanged; no website changes.
