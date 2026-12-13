# v0.66 — Knowledge acquisition and curriculum dependencies

**Question.** For a beginner who has no prior investment in either nomenclature, what declared prerequisites are needed to accomplish the same musical tasks? This is a finite, auditable prerequisite inventory and an acquisition model, not a measurement of students, a complete curriculum, a cognitive-load estimate, or a proof of minimum learning cost. It separates intrinsic education from migration economics. Verified previous checkpoint: v0.65 commit `60b89bf`, as reported by GitHub Actions screenshot.

## 1. Equal outcomes, separate knowledge layers

The eight goals are derived from the existing v0.65 passage-query implementation (melodic head distances; declared harmonic roles and tonic-relative pitch classes; ordered offsets from annotated roots; individual guitar pitch candidates; timing and group sizes; collection membership; four edits) and v0.64 numerical descriptor probes (including independent author annotations). The local contract needs semantic outputs, including absolute guitar information when physical placement is requested. The external contract additionally requests the defined absolute, tonic and inclusive numeric views. Neither is a complete staff-reading, performance or listening curriculum. The term 'staff' labels a timing/group-size probe and, in the external contract, registered absolute pitch output. It does not mean full staff notation. The harmonic rules are bounded classroom examples, not a general tonal interpretation engine.

- `math:` a shared prerequisite such as registered coordinates, signed distances, anchors, independent homes, ordering, timing, collection membership, and forward/inverse reference transformations.
- `domain:` necessary musical task knowledge (17 entries in the full model); the same in all profiles.
- `codec:` signed inclusive measurement conversion, separate from direct signed distances.
- `practice:` separately taught application associations for a forced relay. These are NOT additional distinct mathematical laws; they are a deliberately siloed instructional policy.
- `route:` task-to-interface selection associations. Supplied routing is free to the learner under preselected controls on both sides, not necessarily free to a teacher or tool.

Every goal is specified by root prerequisites in `GOALS`, `FORCED`, and `EXTERNAL` in the executable. The recursively expanded dependency DAG is available as a CSV; every declared prerequisite is counted only once per curriculum. A learner begins with an empty set; after accomplishing a task its prerequisite closure is added to the known set. This is an idealized perfect acquisition/no forgetting model. No claim is made that the learner actually acquires a rule by doing one task.

## 2. Profiles

Siloed: shared mathematical primitives plus separate taught applications of relay transformations and explicit routing. Shared: no duplicated practice associations; reuse the primitive rules. Preselected: shared with forced routing supplied. Native: retain local coordinates, require only transformations relevant to the task, including routing of explicitly requested external views. Retained conventional: same dependency graph as native, deliberately a tie control. Native preselected: supply external routes as well. All profiles are hypothetical instructional policies, not empirical descriptions of all traditional teaching. There is no claim that every conventional course must teach all remedies.

A necessary physical rendering or home-relative description is still included in the common mathematics. `math:home_in` is only forced by the stipulated relay for this full goal set. `codec:inclusive_out` and `codec:inclusive_in` are separate fine-grained rule entries; output encoding is legitimately necessary if the external contract requests it. Input reading of arbitrary legacy scores is not part of that contract. The model excludes complete vocabulary, notation fluency, time signatures, listening and motor skill, psychological difficulty, practice repetitions, artistic judgment, actual human transfer, and migration costs. The absence of these resources is not proof of zero cost.

## 3. Reconciliation

| Profile | Local fine | Local coarse | External fine | External coarse |
|---|---:|---:|---:|---:|
| Siloed | 62 | 48 | 62 | 48 |
| Shared | 40 | 37 | 40 | 37 |
| Preselected | 33 | 30 | 33 | 30 |
| Native | 30 | 29 | 37 | 36 |
| Retained conventional | 30 | 29 | 37 | 36 |
| Native preselected | 30 | 29 | 31 | 30 |

Fine local reconciliation: 62 = 14 math + 17 domain + 2 codec + 22 practice + 7 route. Sharing removes 22 practice associations, supplying route choices removes 7 associations, and dropping unnecessary relay requirements removes 1 math rule and 2 codec rules. Result 30 = 13 math + 17 domain. The domain count is unchanged. The 62→30 difference is 51.61% of these declared entry counts, not learning time. Stronger shared/preselected comparisons are 40→30 (25%) and 33→30 (9.09%).

Granularity matters: merge inverse pairs into single lessons (including practice associations when they share the same task and inverse pair). Coarse local comparison: 48→29, shared 37→29, preselected 30→29. Under external preselection the coarse specialized and native curricula tie at 30. Under fine external preselection 33 versus 31. Comparing preselected specialized 33 to native with selection 37 is deliberately unmatched: the former is given an advantage. If the only interest is the exact external encoding, the additional encoder is necessary, not waste. These counterexamples preclude a universal percentage or an inference of superiority based solely on nomenclature.

## 4. Knowledge accumulation

For prior knowledge K and goal prerequisite set Q, newly required entries = Q \\ K, accumulated = K union Q. The sum of newly acquired entries over a sequence starting empty equals the cardinality of the union. Final union is independent of order in this model; the timing of novelty is not. Exhaustively evaluate all 256 task subsets and all 8! = 40,320 task orders per profile/contract/granularity. Also test every ordered distinct task pair. The CSV records both standalone and incremental entry counts. Do not interpret higher reuse of extra corrective rules as necessarily greater musical transfer.

Example sequence melody, construction, harmony, guitar, staff, modal, description, editing:

| Stage | Siloed cumulative | Shared cumulative | Preselected cumulative | Native cumulative |
|---|---:|---:|---:|---:|
| Melody |17|13|12|6|
| Construction |27|19|17|8|
| Harmony |34|24|21|15|
| Guitar |40|28|24|20|
| Staff |45|31|26|22|
| Modal |46|32|27|23|
| Description |53|35|29|25|
| Editing |62|40|33|30|

Counterexample: after melody alone, harmony adds 8 entries in native but 7 in shared (6 in preselected), because specialized melody already taught extra prerequisites. A smaller marginal increment does not imply lower total curriculum cost. After melody and construction, harmony adds 7 in native versus 5 in shared. The complete common goal set is the comparison contract; cumulative totals avoid the misleading interpretation.

Order census records the minimum and maximum sum of cumulative known entries over the eight stages, the mean number known after four, and mean maximum stage novelty. Sum-of-cumulative exposure is an arbitrary ordering proxy (not learner time, difficulty or recommended teaching sequence). Local fine native: 128–203, mean first-four 20.757; shared 197–262, 28.229; siloed 275–378, 39.229. The ranges can overlap. No claim that the minimum score is pedagogically optimal.

## 5. Alternative weighting

Six explicit models assign nonnegative hypothetical weights to math, domain, codec, practice and routing. Example local fine shared/native: equal 40/30; math expensive 88/69; domain expensive 108/98; route expensive 68/30; zero practice 40/30; codec/practice/route free 31/30. We charge full common domain knowledge. More expensive common necessary knowledge narrows the percentage benefit. At coarse grain with all administration free, local shared/native tie at 29. The numbers depend on granularity and the assumed cost vector; none are calibrated cognitive weights. Nonnegative weights preserve componentwise dominance only when each resource is no greater under the matched profile. Exclusive benefits, different curriculum contents, forgetting, or different cost weights by learner can change the comparison.

## 6. Existing output implementations rechecked

The audit reruns v0.65 task outputs for the eight pieces, five edits, two contracts, five existing implementations, fixed starting shift and mixed order: 4,800 checked stages. It also reruns v0.64 descriptor sessions across three anchors, seven roots, seven homes, three signed distances, two inversion and two successor contexts, two contracts and four profiles: 56,448 checked stages. Total 61,248 semantic stage comparisons (including the reference policy where listed). This tests equivalent target observations in existing implementations; it does not verify that the declared lesson graph is necessary or sufficient to train humans or that the graph profiles are themselves executable musicians. Routing, practice and granularity are declared instructional policies, not empirical findings.

## 7. Formal results and next steps

`MusicalCoordinates/CurriculumEfficiency.lean` contains theorem candidates for finite-set acquisition properties: union closure of known entries, idempotence, order invariance of two acquisitions, monotone novelty with more prior knowledge, no reacquisition, cost monotonicity, and portable classifier parity. These results apply to already-expanded finite prerequisite sets. They do not establish the minimality of the Python graph or human learning time. Lean compilation must pass GitHub Actions.

Next: define precise equivalent learning objectives including notation, rhythm and instrument use; invite independent educators to review the rule inventory and granularity; design randomized novice comparison with blinded scoring, equal practice opportunities and retention/transfer tests. Avoid translating graph counts into student hours until empirical measurements are available. Keep any future adoption/retraining ledger separate. No website update in this release.

## Reproduce

From the repository root: `python benchmark/curriculum_efficiency_v0_66.py`, then `python -m unittest discover -s tests`. Uses earlier v0.57/v0.63/v0.64/v0.65 benchmark dependencies and standard Python. Results are in `results/curriculum_*_v0_66.*`. The 24 inventory/order rows correspond to six profiles × two contracts × two granularities; 6,144 subsets, 1,344 ordered pair-transfer rows, 967,680 evaluated curriculum orders, 144 sensitivity rows, 465 fine-grained active rule rows. The generic Lean theorem candidates are independent of the census.
