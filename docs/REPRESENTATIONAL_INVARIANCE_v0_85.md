# Musical Coordinates v0.85 — Architectural invariance, information displacement and global knowledge efficiency

Robert Steele (Bob Steele) · December 14, 2026 · Preliminary research, not peer reviewed. Baseline v0.84 commit `96b1879`, verification reported by its author. New Lean declarations await CI.

## 1. The missing intermediate argument

Our earlier work corrected two architectural problems: context-dependent foundational point identities (ordinalization), and unnecessary coupling of relative relationships to absolute pitch alignment (triangulation). Conventional compensatory interfaces may be excellent local solutions. For this investigation we deliberately grant equal isolated-task cost to every architecture, without claiming that earlier measured differences actually vanish. We ask whether the information can be organized as one invariant geography before asking whether it is easier for people to learn.

The two congruent repeating pitch lattices from v0.84 are the fixed star frame and the relatively movable planet frame. The planet has twelve permanent relative addresses, including seven continents and five oceans; independent collection alignment, modal home and octave registration do not replace these addresses. A chord root is an additional local measurement origin. A circle of fourths/fifths is a selected column with registration suppressed; a chromatic circle is a selected row. These are projections of the same retained geography. The Musical Mansion is a mathematical representation of pitch relationships themselves, not an arbitrary mnemonic for separately acquired facts. Physical instruments are mappings into the registered geography. No claim is made that pitch space alone represents rhythm, timbre, expression or all music.

### A precise difference: perspective vs. reconstruction

Changing a view does not logically require changing the identity of a retained landmark. Changing the modal home or construction root legitimately changes its distance from the selected origin. If that distance is also used as its only identifier, however, the landmark must be recovered from context to compare it across different homes. Likewise, a relative landmark's absolute realization changes under transposition; if the absolute realization is its only identifier, recovery requires alignment. The raw labels may be perfectly useful for their intended readouts. The limitation arises when we require them to act as invariant keys for another readout.

## 2. Mathematical incompatibility and convergence

Let p be a permanent diatonic index (0..6), h the selected home, r a permanent chromatic offset (0..11), and a an absolute collection anchor. Write d=(p-h) mod 7 and s=(a+r) mod 12. The same ordinal d=0 occurs for p=h=0 and p=h=1. The same star s=0 occurs for (r,a)=(0,0) and (1,11). No function of the raw label alone can be an injective key of the permanent point in both cases. The obstruction remains under arbitrary recoding of that label. With context, recovery is exact: p=(d+h) mod 7 and r=(s-a) mod 12. In a stable-key architecture the ordinal and absolute labels can still be useful derived overlays.

The new Lean file proves both incompatibilities, both recoveries, shared-key invariance with arbitrary extra payload, independence of local registered distances from the selected origin, two concrete collisions, cancellation of equal local work, a recovery-account partition and a more general break-even inequality. It builds on v0.78's more general invariant-key factorization, collision, complete-encoding and transport results; it does not replace or claim priority over them. In particular, a lossless change of coordinates can transport all updates, and a conventional map with permanent identities and independent context can satisfy the same invariants. The results constrain the semantics of an equivalent geography, not the names, colors, axes, fields or implementation of its storage. They do not prove that everyone must explicitly store two separate arrays or visualize a rectangular lattice.

An invariant map is compatible with ordinary chord symbols and Roman numerals as outputs. Conventional practice is not a single mandatory algorithm. A musician may use multiple overlays, a fixed reference chart, a shared latent structure, a cache, or another strategy. We test those alternatives instead of assuming musicians must reconstruct their maps. Invariance is an existence/compatibility issue; universal efficiency does not follow solely from it.

## 3. Quantifying displaced information

Information can be lost by a restricted readout, hidden but recoverable, duplicated, or displaced into a contextual association. We distinguish these. Exhaustively enumerate 7 homes and 12 absolute alignments for every point in the appropriate domain. Group states by the raw label or label pair. The point ambiguity is the number of distinct permanent points in a fiber. The conditional entropy H(point | raw label) is computed under a uniform distribution on the enumerated states; it is not measured mental work, extra physical storage, or an unconditional information advantage.

| Raw key, without context | States | Candidate permanent points per key | Uniform conditional bits |
|---|---:|---:|---:|
| Diatonic ordinal | 588 | 7 | 2.807355 |
| Absolute chromatic pitch class | 1,008 | 12 | 3.584963 |
| Tonic-relative chromatic offset | 1,008 | 7 | 2.807355 |
| Diatonic ordinal + absolute class | 588 | 7 | 2.807355 |
| Tonic chromatic offset + absolute class | 1,008 | 7 | 2.807355 |
| Permanent twelve-point identity | 1,008 | 1 | 0 |

Example: in C Ionian, Do (C) is degree 1. In a collection anchored on B-flat with Dorian home, Re (also C) is degree 1. Both raw ordinal and absolute class coincide; the planet identities differ. This is an explicit collision, not a claim that key signatures or modal context never exist. All codecs with their descriptor are exactly recoverable. A permanent point alone cannot supply absolute realization or tonic distance either. Those readouts still need context. Full lossless encodings can have the same cardinality and information content; the distinction is where information is accessible.

## 4. Representational churn

Count changed labels on fixed relative points for every ordered pair of the 84 contexts with a changed home only, changed alignment only, or both. A diatonic ordinal labels seven points; a tonic-chromatic or star view labels twelve. Permanent addresses never change. Scope and counts differ by foreground size, so comparisons are also given per transition.

| Context changes | Transitions | Degree-7 labels changed | Tonic-12 labels changed | Star labels changed | Permanent labels changed |
|---|---:|---:|---:|---:|---:|
| Home only | 504 | 3,528 | 6,048 | 0 | 0 |
| Alignment only | 924 | 0 | 0 | 11,088 | 0 |
| Both | 5,544 | 38,808 | 66,528 | 66,528 | 0 |

For example, seven ordinal labels change per nontrivial home change; twelve absolute labels on the *same relative points* change per nontrivial alignment change. The fixed star lattice's own absolute identities do not change. These are changes to a view's labels, not seven or twelve required arithmetic operations. A lazy overlay can update one context parameter, a batch permutation can refresh the view, and a fixed absolute chart is fully stable within its own frame. The home/alignment selectors themselves change in the coordinate representation; their updates are not counted as landmark churn in any architecture.

## 5. A matched overlap experiment under equal local task costs

This release isolates a narrower problem than all musical work: retaining identity of relative pitch classes and binding shared interval endpoints when moving between task views. Eight task proxies have explicitly declared scopes and codecs: two chord constructions (root-relative degree 7), harmony (home-relative degree 7), melody and ear (home-relative chromatic offset), chord chart, voice and instrument (absolute chromatic pitch). Each scope is made of pitch classes, not distinct note events, registers, rhythms, full chord names or voice assignments. Chords are diatonic triads on roots r and r+3 modulo 7; harmony/chart/voice/instrument use their union, melody/ear also expose one ocean. No claim is made that real musicians must use these codecs; relative melodic notation, relative tablature and shared native vocabularies are possible. We give them separate controls.

A session visits the eight tasks twice. Test three orders, all seven roots, all 84 initial contexts and four regimes (static, home changes each step, anchor changes each step, both). This is 1,764 sessions per regime, 7,056 total, 112,896 task visits and 105,840 adjacent transitions per policy. Context changes are exogenous; overlapping items are defined as the same planet identity, even if their absolute realization changes. Each policy sees identical mathematical scopes and equal local task costs by assumption. The overlap oracle gives every policy the shared points, so no search penalty is assigned to conventional views. New-to-view and outside-view counts are retained separately; they do not imply lost or newly learned facts.

A typed key is directly reusable if its codec AND effective origin are identical in both views. Coincidental equality of a number in different coordinate frames is not sufficient. Otherwise a bridge rebinds the point via the two codecs. This is a declared representation-level contract for cross-view correspondence, not a lower bound on all algorithms or human strategies. Shared pair bindings count unordered pairs of shared endpoints, not independent information bits or independently learned intervals. A relative distance can remain known even if endpoints must be rebound. We do not count pair bindings as extra work in addition to the endpoint work.

### Controls

- Patchwork: native key per task; recover via composite decode/encode for each shared point when descriptors differ.
- Cold cached patchwork: same native keys, unlimited reversible bridge cache, reset per session, insert reverse mappings for free; count hits separately from evaluations. No key acquisition or runtime penalty assigned.
- Warm patchwork: precompute all 6,260 valid directed point bridges across the 26 native descriptors. Zero online codec evaluations; lookups still occur at the declared bridge opportunities. This is a shared table, not 6,260 entries per session.
- Common tonic chart: use one twelve-point tonic-relative vocabulary across all activities, with changing home when specified.
- Common star chart: use one absolute vocabulary across activities, with changing collection when specified.
- Convergent conventional: retain a stable point key alongside all native output labels, supplied without charge. Count exposed sidecar keys separately, without claiming actual memory requirements. This model represents an architecture with equivalent semantics, not a forced adoption of particular labels.
- Musical Coordinates: use the stable planet key directly. Navigation, recognition, output rendering, setup and physical execution costs are not priced; zero rebindings is not zero task or switching cost.

### Results: point overlap by regime

Each row has 107,604 shared point occurrences and 187,572 shared unordered endpoint-pair occurrences across the same 26,460 adjacent transitions. Counts are opportunities for rebinding under the contract, not milliseconds, cognitive steps or independent facts.

| Regime | Patchwork direct | Patchwork rebind | Cold-cache hits | Cold-cache evaluations | Warm-cache hits | Stable key direct (both) |
|---|---:|---:|---:|---:|---:|---:|
| Static | 19,152 | 88,452 | 58,464 | 29,988 | 88,452 | 107,604 |
| Home | 19,152 | 88,452 | 13,776 | 74,676 | 88,452 | 107,604 |
| Anchor | 1,512 | 106,092 | 19,992 | 86,100 | 106,092 | 107,604 |
| Mixed | 1,512 | 106,092 | 1,512 | 104,580 | 106,092 | 107,604 |

Direct overlap ratio = directly reusable shared point occurrences / total shared point occurrences. Patchwork preserves 17.80% directly in static and home regimes, 1.41% in anchor and mixed regimes. Both stable-key controls preserve 100% by construction. That is a measured consequence of these scopes and identity contracts, not an estimate of total information lost by music theory. The cold and warm caches restore all correspondences exactly; the mathematical overlap is never lost. A cache can be fast, compact, learned or even replaced by a simple formula. The warm cache demonstrates that all online codec evaluations can be avoided without changing the native display descriptors. A batch transformation can handle all shared points at once: the patchwork has 22,428 changed-descriptor transitions in static/home and 25,956 in anchor/mixed, rather than requiring one independently paid computation per point. With no cross-view matching requirement at all, recovery need not be executed. These are essential competing cases.

### Convergence and restricted-context counterexamples

| Regime | Common tonic chart: direct | Common star chart: direct | Convergent / coordinates: direct |
|---|---:|---:|---:|
| Static | 100% | 100% | 100% |
| Home | 0% | 100% | 100% |
| Anchor | 100% | 0% | 100% |
| Mixed | 0% | 0% | 100% |

The fixed-context controls tie: when one origin remains fixed, it can serve as a stable chart. This does not require a second named vocabulary. When both origins vary, neither restricted key remains invariant in this contract. A reference kept fixed independently of current home/alignment can also tie: functionally it is an invariant key. In the convergent control, 134,064 sidecar key occurrences are exposed per regime; these are not additional independent information and need not be materialized (e.g. keys may be implicit in object identity). They demonstrate the architectural distinction, not a measured extra storage bill. This is evidence for the sufficiency and necessity of semantic distinctions under the specified requirements, not for exclusive superiority of our labels.

## 6. A concrete musical example: Phrygian to Aeolian

Within one fixed collection, Phrygian's triad uses permanent points 3–5–7 (Mi–Sol–Ti); Aeolian's uses 6–1–3 (La–Do–Mi). The shared point is Mi, number 3. In root-relative diatonic ordinal form Mi is degree 1 in the first chord and degree 5 in the second. The old descriptor plus degree identifies it and the new descriptor allows re-encoding it. The mathematics is preserved; the shared point's address is displaced. If both chords are instead named by the same tonic-relative coordinate with a fixed tonic, no such rebind is necessary. This is a valid conventional shortcut. Under changing home and collection, permanent planet addresses support the wider invariance objective.

The geometry exposes both chords without making one of their roots the new identity of the other. A narrower view can hide a chord, but panning can expose the same identities again. This is the difference between a change of attention and a change of identification structure. The model does not assume perfect memory of the previous chord, nor that one actually visualizes all 144 grid cells.

## 7. Equal local costs and global cost boundaries

Let L denote the shared isolated-task cost. A transition ledger may include navigation, descriptor updates, lookup, reconstruction, storage and setup. Then C_A-C_B=(L+S_A)-(L+S_B)=S_A-S_B. If local costs differ, B wins only if L_B-L_A < S_A-S_B. There is no unconditional inequality between the S values. Model differences are a candidate source of cost, not proof of its magnitude.

Our experiment shows exactly where semantic bridge operations appear in a specified patchwork, why a permanent identity removes those particular operations, and how caching and batch algorithms can compensate. It cannot show that all conventional musicians must use the patchwork, that each rebinding incurs separate effort, or that navigation is free. A fully shared core can tie. A task-specific view can be better for a specific output. Human acquisition of a shared geography versus multiple associations remains an empirical question. No human participants have been studied.

## 8. The causal argument and next experiment

1. Correct foundational identity and reference-frame semantics.
2. Establish existence of an invariant dual-lattice geography and derived views (v0.77–84).
3. Establish incompatibility of raw context-dependent identifiers with that specific invariance requirement, and quantify displacement and churn (v0.78, v0.85).
4. Separate mathematical overlap from directly reusable representation; grant equal local task cost; test recovery controls (v0.85).
5. Only then consider spatial cognition, learning, transfer and acquisition of lookup structures (v0.83 and future empirical tests).

Future v0.86 should build matched learning exercises comparing native geography, conventional labels on a shared geography, common tonic/absolute views, and optimized native mixed interfaces. Include both changing-context and fixed-context trials, twelve-point/ocean access, registered events and physical instrument transfer; test novel and repeated cases, accuracy, latency and delayed recall. Equal local skill should be measured rather than merely assumed in a human study. Include spatial and nonspatial learning approaches, and do not infer cognitive superiority from current operation counts. The cognitive rationale remains the v0.83 literature register and protocol, not new human evidence.

## Reproduction

From repository root: `python -m benchmark.representational_invariance_v0_85` emits exact JSON; `python -m unittest discover -s tests -p 'test_representational_invariance_v0_85.py' -v` runs the thirteen new tests. `python tests/check_proof_holes.py` checks formal-source placeholders. `lake build` verifies the pinned Lean library in CI. Files: `MusicalCoordinates/RepresentationalInvariance.lean`, `benchmark/representational_invariance_v0_85.py`, `results/representational_invariance_v0_85.json`. Earlier v0.84 thesis and v0.83 evidence/protocol remain intact. The newly proposed results are preliminary and not peer reviewed.
