# v0.43 — Stage II-B: collection transitions and mixed-frame locality

## Research question

Stage I isolates ordinal arithmetic, movable identity, and measurement selection
(v0.39–0.41). Stage II gives both architectures signed point-and-distance
arithmetic and isolates reference-frame coupling. v0.42 treats a fixed anchor.
This release treats changing anchors, queries, mixed operations and retained
views. Stage III will investigate whether the two original architectural
choices offer a necessary compensating advantage. Neither universal dominance
nor human cognitive-load reduction has yet been established.

## Information contract and semantics

The registered state is (A,S), where A is the registered Do anchor and S is
registered sounding pitch; P=S−A is the planet address. A modulo 12 identifies
orientation; the octave anchor is independent. In the established clock,
collection number = (A mod 12)+1 when A=0 corresponds to A pitch class.
The registered coordinates are integers; their period is 12, and the fixed
foregrounded continent residues are 0,2,4,5,7,9,11. The other five are oceans.
No modal-home changes or authored spelling metadata are inferred here.

- Active shift d: (A,S,P) becomes (A+d,S+d,P).
- Passive shift d: (A,S,P) becomes (A+d,S,P−d).
- Chromatic shift d: (A,S,P) becomes (A,S+d,P+d).
- Star-local operation f: S becomes f(S), with A unchanged.
- Planet-local operation f: P becomes f(P), with A unchanged.
- Queries: explicitly request star, planet, anchor, or all three.

Both output contracts require final anchor, final registered star and ordered
query answers. The all_states contract additionally queries (A,S,P) after every
base instruction, even when that instruction was itself a query. Every
architecture receives the same authored instructions and initial star/anchor.
No key inference, score transcription, or timing claims are made.

## Formal results proposed in Lean

The additive module CollectionTransitions imports the verified v0.42 module.
It defines a tagged registered state, explicit frame conversion, and a mixed
operation interpreter. It proves both readings agree with the semantic state,
active/passive invariants, direct chromatic translation in either frame,
step correctness, arbitrary-list endpoint correctness, and equality of the
full intermediate semantic trace. Arbitrary functions Int → Int are permitted
for local operations, not only a finite catalog of musical intervals.

The visit-cost theorem is separate from that semantic interpreter: for any
prescribed sequence of required frame visits, with the same start/end frame,
count a change of frame as one. Visiting the frames in sequence and returning
once at the end costs no more than returning to the pinned frame after each
visit. The proof uses the triangle inequality on the two-element frame set.
Strict inequality holds for two successive opposite-frame visits (2 vs 4).
This is a general theorem about the defined visit model, not a global lower
bound over all possible musical algorithms. It does not count optional query
caching, direct algebraic shortcuts, anchor updates, or storage. The Python
experiments handle those separately; Lean does not yet certify the Python
cache implementation.

## Benchmark method

Four explicit policies:

- fixed_star: retain only star state after each instruction; materialize planet
  when needed and restore star after planet-local mutations.
- fixed_planet: retain only planet state after each instruction; pay initial
  conversion from star and final conversion to star if necessary.
- switching: retain the latest operation/read frame; a both-frames read ends in
  planet storage. This is one policy, not an optimal offline scheduler.
- dual_cache: retain both valid views when a read creates the second; invalidate
  the other after a general local mutation; maintain any already-valid views
  through active/passive/chromatic shifts. The cache may trade arithmetic and
  storage for fewer explicit conversions. A lazy invalidating cache or a
  transient-read policy could behave differently; neither is claimed dominated.

Count explicit frame conversions; nonzero coordinate adjustments to existing
views during shifts; anchor update operations (even zero shift); local operation
calls; query calls; and peak retained views after instructions (not temporary
output values or peak process memory). A local operation can involve multiple
internal arithmetic steps, identically implemented on each profile. Do not
combine these categories without a specified cost model. Setup for fixed_planet
and final star materialization are included. All start with one given star
address and one anchor; stored relative views are derived, not free inputs.

The census covers 12 orientations, 2 registered starts, 8 workload patterns,
4 lengths (1,6,24,96), 2 output contracts: 1,536 workloads; 4 profiles each:
6,144 comparisons. The independent reference uses star/anchor semantics and
an explicit registered continental lattice for rank walks. Every result,
including the entire query trace, is asserted equal to that reference.

## Results

| Contract | Profile | Conversions | Coordinate adjustments | Anchor updates | Local calls | Queries |
|---|---|---:|---:|---:|---:|---:|
| Declared queries | fixed star | 11,784 | 7,440 | 5,952 | 6,144 | 7,776 |
| Declared queries | fixed planet | 11,352 | 7,536 | 5,952 | 6,144 | 7,776 |
| Declared queries | switching | 8,112 | 7,056 | 5,952 | 6,144 | 7,776 |
| Declared queries | dual cache | 3,384 | 9,360 | 5,952 | 6,144 | 7,776 |
| All states | fixed star | 36,168 | 7,440 | 5,952 | 6,144 | 32,160 |
| All states | fixed planet | 35,736 | 7,536 | 5,952 | 6,144 | 32,160 |
| All states | switching | 32,592 | 7,536 | 5,952 | 6,144 | 32,160 |
| All states | dual cache | 6,816 | 14,784 | 5,952 | 6,144 | 32,160 |

Compared with fixed-star, dual_cache eliminates 8,400 explicit conversions
(71.28%) in declared-query workloads and 29,352 (81.16%) in all-state workloads.
It requires more coordinate adjustments (1,920 and 7,344 respectively), and
retains up to two views instead of one. These are not percentages of total
work, notation length, or cognitive load.

Examples within the declared-query contract (aggregate over matching workloads):

- Planet blocks: fixed star 4,584 conversions; fixed planet, switching, dual
  cache each 192. The appropriate frame matters, not the superiority of one
  permanent choice of frame.
- Star blocks: fixed star, switching, dual cache 0; fixed planet 3,312.
- Chromatic only: fixed star, switching, dual cache 0; fixed planet 192 (boundary
  conversions). No diatonic perspective needs to be introduced.
- Rapid reframes: fixed star 1,008; fixed planet 1,200; switching 1,152; dual
  cache 72. This workload explicitly asks for both interpretations.
- Alternating mutations: fixed star, switching and dual cache 2,064; fixed
  planet 2,208. Dual cache has no conversion advantage over fixed star here,
  and needs 1,008 coordinate adjustments rather than 504.
- Read reuse: fixed star 1,536; switching 2,208; dual cache 96. Switching on every
  read can actually be worse than staying pinned; retaining a second valid view
  avoids repeated recovery.

## Interpretation and limits

A frequent change of collection does not inherently imply that contextual
information should be omitted. Passive reframing has legitimate update costs
when retaining planet coordinates; active transposition has legitimate update
costs when retaining star coordinates. Purely chromatic tasks can remain in
one signed chromatic frame. Required contextual outputs must be communicated
rather than guessed; v0.44 will address that information contract explicitly.

There is no universal tipping point in collection-change frequency. It depends
on task type, output requirements, number of reused coordinates, cache costs,
and the representation's permitted shortcuts. The benchmark is synthetic and
its frequencies are not estimates of real music. It exposes trade-offs and
provides controls for the eventual Stage III proof. A proof of dominance must
cover the cost of caching and all admissible competing shortcuts, not merely
compare against an artificially forced round trip.

## Reproduction

From repository root:
`python benchmark/collection_transitions_v0_43.py`
`python -m unittest discover -s tests -p 'test_collection_transitions_v0_43.py' -v`
The CSV and JSON results are included. No web application files are changed.
