# v0.48 — Adversarial audit of architectural dominance

Baseline: v0.47, commit 6aeec79, verified according to the user's GitHub Actions screenshot. Additive update; no previous proof statements are changed. The goal is to challenge the scope of the theorem, not to treat an implementation win as universal superiority.

## 1. Stronger competing policies

**Intrinsic efficiency only.** Both systems begin with equivalent musical information in native representations and equal optimization opportunities. Historical knowledge, compatibility advantages, retraining and legacy conversion fees are excluded. Intrinsic setup, cache and storage costs remain subject to the specified model.

A_fixed and D_fixed are the actual v0.47 interpreters. A_best and D_best are the minimum-cost candidates within the new finite policy family (the names do not imply optimality among all possible algorithms). Both are allowed the same flexible single-view frame scheduler, direct chromatic fusion, and memoization of repeated displacement groups. A_best also gets direct ordinal arithmetic, normalization, or a fused raw sum with sign-bias correction. D_best has native signed inputs. Both must provide the full registered anchor, star and planet coordinate and opaque payload at every event, and return to the same starting storage frame. Every result is checked against the v0.47 semantic oracle. A_best is an optimized ordinal-source procedure which may bypass frame coupling; it is not constrained to return to a fixed frame after each event.

The dynamic program keeps two storage states (star and planet). A chromatic shift or local addition can run in either frame; reflection and landscape snapping stay in the declared frame. Active transposition and passive reframing can run in either frame, with an extra coordinate adjustment in the non-invariant frame. Every state transition charges one conversion; every event charges one output conversion and an observation. The optimum is computed over the full known sequence, not an online algorithm without foresight. Python tests independently enumerate all allowed paths of length up to four over a five-operation alphabet, for both start frames. No formal proof of the full scheduler is claimed in this release.

Group arithmetic chooses one method and memoization policy for the whole program. Each memoized use charges one lookup; each distinct group charges its calculation, one write and one retained entry. The cache key is the actual label tuple for ordinal input and the signed tuple for signed input. As in v0.47, direct pairwise ordinal sign-selection predicates are excluded from the direct count; explicit sign scanning for the new bias method is charged. Costs are logical units, not CPU instructions. Cache-key hashing/comparison, byte storage, offline policy search, general parsing, input preparation and instruction dispatch are not modeled. Cache entries are counted as an additional unit in the illustrative sum, not as bytes or time. The finite search is an offline oracle that selects a policy on both sides, not a measured execution-time benchmark. Dual-coordinate storage and arbitrary specialized lookup tables are not included in this search. Shared weights are nonnegative; additional test cases vary weights, but the full census uses unit weights.

## 2. Counterexamples and repaired comparisons

A four-semitone shift scheduled in the planet with star storage costs five units for fixed D (two storage switches, one operation, one output conversion, one observation). A source with frame fusion costs three, and D with the same fusion also costs three. This is a genuine counterexample to extending v0.47 to arbitrary optimized source implementations while freezing the target, NOT a contradiction of its stated theorem. The identity a+(s-a+d)=s+d proves the fusion. Raw ordinal label addition can be fused as sum(labels)-sum(sign biases), another shared semantic operation; the sign information must still be accounted for. The new Lean module proves these identities for arbitrary integer lists and concrete fixed-policy counterexamples. It also proves the min-of-two shared-strategy inequality under pointwise cost assumptions. This is not a formal proof of universal optimizer dominance.

## 3. Passage evidence and provenance

Two short pitch reductions are taken from public-domain musical compositions. They are deliberately not full scores. The Beethoven opening melody is represented by 15 pitches in C, checked against the C-major note sequence at https://www.playezpiano.com/songs/ode-to-joy/sheet/ and https://piano.rc-digital.it/en/ode-to-joy.html . The original melody is from Beethoven's Ninth Symphony; the study uses a transposed simplified melody, not a specific historical edition. The Bach BWV 846 first four measures are represented by four five-note harmonic/arpeggio templates (20 voice occurrences), checked against the five-note reduction at https://melodymakers.ae/blog/bach-prelude-in-c-piano-notes and https://practicing-guitar.readthedocs.io/en/latest/appendices/scores/bach-prelude-in-c-major-BWV-846.html ; upper registered notes checked against https://piano.org/songs/bach-prelude-c-major-bwv846/ . The study does not reproduce the full arpeggio rhythm or simultaneous polyphony; templates are processed in ordered voice sequence and section/voice identifiers are retained. Register choices, modal declarations, and analysis are researcher-selected, not claims about authorial intent. No contemporary arrangement is reproduced as a score.

A third original stress case deliberately retains the E-minor chord pitch content while reframing the collection C→G→D→C; it is an invented example, not a historical composition. Each of the three passages is evaluated under four active pitch offsets (0, +2, +7, -12), two initial storage frames, and explicit section/voice metadata. The resulting 24 workloads comprise 16 real-source-derived reductions and eight original reframing cases. The workload is processing the registered pitch sequence as prepared singleton displacement groups, not estimating all the work of composing, reading, performing, or analyzing the original score. Because all pitch increments are chromatic translations, fusion is available in either frame. Rhythms, dynamics, enharmonic spelling, full chord simultaneity and inferred intent are outside the contract.

## 4. Results

| Cost profile | Total logical units, 2,914 workloads |
|---|---:|
| A_fixed | 173813 |
| D_fixed | 117140 |
| A_best | 135195 |
| D_best | 112986 |

2,880 previous synthetic workloads + 24 passage cases + 10 explicit stress cases = 2,914. Four executed profiles per case give 11,656 semantic comparisons and 11,656 intrinsic CSV rows. Optimized source beats fixed D in 296, ties 1,080, loses 1,538. With matched optimization privileges D_best wins 1,613, ties 1,301, loses zero; saves 22,209 units (16.43%) versus A_best.

| Passage, eight variants each | A_best | D_best |
|---|---:|---:|
| Ode to Joy melody reduction | 480 | 360 |
| Bach BWV 846 harmonic reduction | 640 | 480 |
| Original Em reframing | 464 | 368 |

The reductions are small illustrative workloads, not a representative musical corpus. No inference about average musician effort or cognitive burden follows.

## 5. What this means for the three-stage argument

The verified v0.47 theorem remains unchanged. v0.48 establishes additional algebraic identities and illustrates that comparison against a frozen implementation is not an architectural proof. Matched optimization retains dominance in the tested family. The next general theorem would need to quantify over a genuinely specified optimizer class, include relevant costs of selecting/compiling a policy, and prove transferability rather than assume it. Historical migration and network effects are deferred until after the intrinsic efficiency and magnitude assessment. See ADOPTION_APPENDIX_v0_48.md for the separate illustrative legacy-input scenario. Do not use the result to claim traditional systems never have a useful compensating advantage or that cognitive load has been measured.

## 6. Reproduce

From repository root: `python benchmark/adversarial_audit_v0_48.py` and `python -m unittest discover -s tests -v`. The benchmark imports the previous v0.47 module. CSV/JSON include the complete finite census and aggregate outcomes. Local regression using recovered v0.36–v0.47 packages plus v0.48 passed 156 test methods. Older suites were not rerun. Lean and Lake were unavailable locally; all new Lean statements are proof candidates pending GitHub CI.
