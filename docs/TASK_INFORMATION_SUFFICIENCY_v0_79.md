# v0.79 — Task information sufficiency and mathematical lower bounds

## Research question
Following v0.77 and v0.78, distinguish a globally reusable pitch geography from locally sufficient views. This release does not assume that the coordinate encoding is uniquely optimal, that spatial navigation is faster than recall, or that time, dynamics and voice assignment are inferable from pitch. It tests precisely specified pitch readouts; later releases should evaluate view changes and integrated workflows. All mathematical claims are relative to the stated task and state domain.

## 1. Representation-independent criterion
For a state s, view V(s), and task answer T(s), a view is sufficient when a decoder f satisfies f(V(s)) = T(s) for every s. Necessity: V(s)=V(t) implies T(s)=T(t). Conversely, on the realized view domain the implication permits choosing one representative per observation and defining a decoder; the Lean theorem uses a surjective view. Extra view values are irrelevant to actual observations. Any collision with distinct answers rules out exact decoding. A refinement of a sufficient view remains sufficient; joint outputs are sufficient when both individual outputs are sufficient.

If N distinct task answers occur, at least N distinct observation codes are required. Thus ceil(log2(N)) bits are necessary and sufficient for a fixed-width identifier for an isolated answer, with a known codebook, no side information, and no cost assigned to acquiring or decoding the answer. This is not a lower bound on learning effort or computation. For a retained observation, let M be the maximum number of distinct possible task answers in any observation fiber. ceil(log2(M)) is the worst-case fixed-width additional answer-code requirement when the observation and its conditional codebook are known. No probability distribution is imposed. The answer itself is a sufficient view, so a specialized cached answer can be optimal for one task. A field projection, unlike arbitrary answer encoding, retains the chosen fields. Its inclusion-minimal sufficient subsets need not minimize bit width or execution time.

## 2. Finite task contracts
Standard 12-EDO; C=0 internally. Diatonic offsets (0,2,4,5,7,9,11). p,q are permanent seven-point indices, h is modal home, a,b anchor semitone offsets, k,l local octave integers, t specified signed increment. x is a local chromatic address, heard an ideal exact observed pitch class, absolute a registered pitch. Pattern 0 selects continents; pattern 1 selects complementary oceans. Pattern and fixed construction instructions are shared constants where applicable. No actual audio inference, functional-harmony judgment, rhythm, spelling, fingering optimization, voice matching, or tuning inference is modeled.

| Task | Finite states | Minimal subset of supplied primitive fields | Distinct answers | Fixed answer bits |
|---|---:|---|---:|---:|
| Ascending local interval (continental and chromatic) | 4116 | p,q | 13 | 4 |
| Ordered relative pitch-class triad | 588 | p | 7 | 3 |
| Tonic-relative degree | 588 | p,h | 7 | 3 |
| Absolute pitch class | 588 | p,a | 12 | 4 |
| Transposed absolute pitch class | 2940 | p,a,t | 12 | 4 |
| Same-frame signed voice movement | 5292 | p,q,k,l | 67 | 7 |
| Cross-frame signed voice movement | 3969 | p,q,k,l,a,b | 81 | 7 |
| Ideal relative pitch input | 1008 | heard,a | 12 | 4 |
| Foreground membership | 2016 | x,pattern | 2 | 1 |
| Absolute chromatic step | 5040 | absolute,t | 16 | 4 |
| Guitar positions | 1764 | p,a,k | 38 | 6 |
| Registered relative root-position triad | 1764 | p,k | 21 | 5 |

Ranges: p,q,h=0..6, a=0..11 except cross-frame a,b in {0,2,7}; k,l in {-1,0,1}; t in {-2,-1,0,1,2}; x,heard=0..11; absolute=48..59. Fixed guitar open MIDI pitches 40,45,50,55,59,64; frets 0–12; guitar output includes empty tuple for unplayable notes and all matching indexed strings/frets otherwise. The chord task fixes stack increments +2,+2 diatonic steps; the registered task lifts wraps. Voice movement is for one already matched voice; absolute anchor cancels in same frame. The derived difference l-k replaces k,l if supplied, and b-a replaces a,b if supplied for cross-frame movement. The work of acquiring those derived fields is not free or measured here.

## 3. Fair matched controls
All four complete layouts encode the same 4,116 pair states (p,q,h,a) injectively. A/B store two absolute pitch classes, with a shared anchor constraint; C/D store the common anchor explicitly. A uses ordinal p/q labels, B permanent p/q, C ordinal p/q, D permanent p/q. All store h. A/B have five stored fields; C/D four. These fields have different information capacities and dependencies. For four exact readouts, every field subset is tested. Smallest subset cardinalities:

| Readout | A ordinal/star | B point/star | C ordinal/anchor | D point/anchor |
|---|---:|---:|---:|---:|
| Ascending relative interval | 3 | 2 | 3 | 2 |
| Relative triad | 2 | 1 | 2 | 1 |
| Tonic-relative degree | 1 | 2 | 1 | 2 |
| Absolute pitch class | 1 | 1 | 3 | 2 |

Both direct conventional readouts are genuine local advantages. Alternative minimal subsets are in JSON; some use relational constraints among the two stored pitch classes and ordinal fields. Field counts are neither computational cost nor entropy. No overall efficiency percentage is justified by this table. An equivalent shared coordinate core may match D while displaying conventional labels; direct output caches may be cheaper for particular tasks.

## 4. Scope switching
Local interval and chord construction need neither home nor anchor for the specified outputs; registered local voice movement needs register difference but not absolute orientation. A cross-frame movement needs anchor difference. Absolute-only operations need neither relative foreground nor home. Thus different sufficient projections can be generated from one retained state; hiding must not destroy the hidden fields. The next stage is to define panning, zooming, frame and register projection and prove view changes preserve appropriate readouts. Later compare repeated reconstruction, cached answers, and navigation using identical task/output contracts, charging acquisition, derivation, retrieval, storage and required output separately.

## 5. Reproduction and limitations
Run from repository root `python benchmark/task_information_v0_79.py` and `python -m unittest discover -s tests -p 'test_task_information_v0_79.py'`. JSON stores every profile, worst-case ambiguity and a witness for each insufficient projection. 12 primary task domains total 29,673 rows (overlapping populations); 16 matched audits and two derived-view audits produce 640 profiles, 2,456,496 field-subset observations and 461 collision witnesses overall. Counts are not independent samples or human observations. Reconstructed regression 584/584 passed. Lean compilation requires GitHub; this release introduces 20 theorem declarations, including general fiber/cardinality results and explicit registered/relative collisions; it reuses prior frame lemmas rather than claiming rediscovery. No cognitive-performance or universal geometric optimality theorem is claimed. Public v0.76 publication unchanged.
