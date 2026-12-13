# v0.60 — Uniform correction, code switching and workflow integration

## Research question and scope

A local remedy may remove all targeted overhead within its domain without eliminating the cost of changing codes at the boundary between domains. This is a secondary consequence of ordinalization and unnecessary reference-frame coupling, not a third fundamental problem. Test persistent state and shared rule reuse, not migration or installed-base economics. A coherent architecture can retain useful specialization in rhythm, physical geometry, harmony and notation without requiring distinct foundational codes. This is a conditional hypothesis, not a finding about every actual musician or notation.

## Mathematical model

An ordered registered object is `(a,h,p,ds)`: orientation, modal home (local semitone position in the diatonic ring), registered local root, ordered signed registered displacements. Sounding registered pitches are `a+p+d`. No deduplication or octave reduction is performed on the object. Six numerical code combinations consist of collection/absolute/tonic root view times signed/inclusive distances. A conversion changes only affected fields. The codecs are the exact v0.57 implementations; starting objects are drawn from the actual v0.58 chord, melody and physical-voicing census. The labels staff, chords, Roman, Nashville, solfege, fretboard, figures and modal map are numerical interface proxies. This is not a rendering of full staff, chord, rhythm, fingering or harmonic-function syntax. Different actual conventions may share codes. No assertion is made that every practitioner uses the specified proxies.

Task menus allow the following choices (C = collection-relative, A = absolute, T = tonic-relative; S = signed, I = inclusive):

| Task | Fixed code | Alternative menu | Edit (in edited experiment) |
|---|---|---|---|
| staff | AS | AS | relay |
| chords | AI | AI, AS | raise final voice one step |
| roman | TI | TI, TS | advance modal home |
| nashville | CS | CS, TS | transpose orientation one step |
| solfege | TS | TS, CS | move root two steps |
| fretboard | AS | AS | relay |
| figures | CI | CI, CS | raise final voice one step |
| modal map | CS | CS | advance modal home |

Menus are research assumptions, not historical claims. Each menu is nonempty but their intersection is empty (staff requires AS, modal map CS). In the local-only contract these requirements model forced specialized interfaces, not legitimate output demands. A uniform core is permitted to both architectures. The edit task assignments are deliberately synthetic and do not imply that Roman numerals are necessary for modal changes or that staff notation is purely absolute. Every mutation changes the same object and propagates to later activities. Modal changes stay within the seven permanent points. Transposition changes the orientation and preserves local pitches. No edits in relay controls. Relay isolates boundary conversion from within-task calculation; it does not model the full work of each discipline.

96 seeds: 4 orientations, 2 homes, 3 roots, 4 object families. Four 16-stage orders: blocked pairs, interleaved cycle twice, reverse cycle twice, harmony-only control. First three have exactly the same task multiset and edited final states. Two edit modes and two contracts (local only, or exact fixed numerical view after each task). Initial and final local state are common. Required views are generated after edits, not assumed away. A separate oracle validates the registered object after every edit and required message; oracle work is not included in measured execution. This is not an empirical study of listening, playing or learning.

## Policies

- Forced: retain task-specific code; convert only when needed; operations implemented directly on resident code when possible (e.g. root motion).
- Whole-object cache: store complete converted payloads within a snapshot, invalidate after edits.
- Component cache: cache point and distance representations separately, invalidate only affected fields (tonic on rehome, absolute on transpose, all point views on root movement, distances on alteration).
- Optimized menu: dynamic program chooses a sequence minimizing measured arithmetic among declared menus including entry/exit and requested outputs. It explores candidate edges offline, counted separately; this is not an all-possible optimizer. Cache and DP are separate controls, not an exhaustive joint search. No separate switching penalty is assumed.
- Native: retain collection root and signed offsets, render required outputs on demand.
- Native component cache: same but retain output components across compatible edits.
- Optimized conventional retained-local: identical core policy to native; demonstrates architectural rather than terminological claim. It can also use the component-cache policy.

## Cost ledger and boundaries

Count only executed codec additions and sign predicates, by entry, between-task handoff, within-task editing, requested-output rendering and final exit. These categories partition measured arithmetic; no additional charge is added per switch. Resident changes count distinct code changes even when cached; point/distance changes in arithmetic ledger count actual changed-field conversions on misses, including output rendering. Cache lookups, writes, invalidation counts and peak stored payload fields are separate resources (metadata and dictionary implementation costs excluded). Peak fields in aggregate rows are **sums of per-session peaks**, not simultaneous global memory use. A `common_edit_operations` unit is a semantic edit macro, not an elementary CPU instruction. The arithmetic total excludes the common macro edits, storage and cache management, offline optimization, membership queries not requested by this task, and oracle checks. Required-output conversion costs may be incurred at handoff rather than rendering, so stage attribution is not a classification of necessary vs unnecessary work in that contract. Code switching counts are not psychological time. Native local-only work has zero measured codec arithmetic, not zero musical work.

## Results: 96 interleaved relay sessions, local-only contract

| Policy | Entry | Between | Within | Exit | Codec arithmetic | Resident changes | Cache lookups |
|---|---:|---:|---:|---:|---:|---:|---:|
| Forced | 96 | 8608 | 0 | 0 | 8704 | 1536 | 0 |
| Whole-object cache | 96 | 2176 | 0 | 0 | 2272 | 1536 | 1536 |
| Component cache | 96 | 1088 | 0 | 0 | 1184 | 1536 | 1920 |
| Optimized menu | 96 | 1056 | 0 | 0 | 1152 | 960 | 0 |
| Native / retained-local | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

All have zero corrective arithmetic **inside** tasks in this relay-only control. Of forced changes, 96 are entry and 1440 between tasks (15 per session); final task is already native, so exit is zero. Blocked order halves the forced count (4352 arithmetic; 768 changes) with the same 1536 stage visits. Caches eliminate arithmetic on hits, not necessarily the change of resident code. Component cache stores a summed 1184 peak fields, 288 writes, 1632 hits. Optimized menu evaluates 4128 candidate edges offline. Harmony-only forced has 1984 arithmetic, all at entry/exit and zero between. This is not evidence of a recurring cost when a musician remains in a single representation.

## Results: interleaved edited sessions, local-only

| Policy | Entry | Between | Within | Total | Cache lookups |
|---|---:|---:|---:|---:|---:|
| Forced | 96 | 8608 | 1920 | 10624 | 0 |
| Whole-object cache | 96 | 8608 | 1920 | 10624 | 1536 |
| Component cache | 96 | 5440 | 1920 | 7456 | 1920 |
| Optimized menu | 96 | 1056 | 384 | 1536 | 0 |
| Native / retained-local | 0 | 0 | 0 | 0 | 0 |

All execute 1152 common edit macros. Whole-object caching gets no hits in this specific edited interleaving; component caching gets 768 hits because some fields remain valid. More sophisticated caching, fused arithmetic, template conversion and scheduling may improve on these policies. The result isolates where the work occurs, not a universal lower bound.

## Required views: important counterexamples

Interleaved relay: forced 8704; whole-object cache 2272; component cache 1184; optimized menu 6720; native uncached 6336; native component cache 1088 codec operations. Thus specialized caching can beat an uncached native renderer. In blocked relay, forced 4352 < native uncached 6336 because an already-rendered resident representation can be reused; genuine requested output is not unnecessary switching. Interleaved edited: forced 10624, component cache 7456, menu 7104, native uncached 6336, native component cache 4256. Native component cache also uses 1536 cache lookups and 1632 writes in this group. Different resources remain separate; no arbitrary weighting of these counts. A fully optimized competitor can use the same retained core and caching strategies. A cache could preserve authored metadata as well; no decoder can recover information genuinely omitted from the source.

## Knowledge integration

Eight task families use six distinct numerical codes in this model. A separately maintained complete directed route table has 6*5 = 30 potential routes; a hub among the existing codes needs at most 2*(6-1) = 10 directed adapters. Factoring by axes gives six nonidentity primitive codec rules (absolute encode/decode, tonic encode/decode, inclusive encode/decode). These are alternative inventory granularity choices, not additive savings or a universal minimum. In a local-only native model the corresponding six *adapters* need not be invoked; domain-specific construction, physical, perceptual, staff and functional knowledge remain required. If multiple external views are requested, the adapter knowledge remains necessary. Common conceptual foundations facilitate transfer; the size of any human transfer benefit is unmeasured. Do not count these route possibilities as independent facts that every learner memorizes.

## Lean scope

`MusicalCoordinates.WorkflowIntegration` defines a fixed-anchor/home point-plus-ordered-distance codec, translation composition, arbitrary finite semantic edit sequences and their exact decoded parity. It proves that local code availability need not imply a uniform code exists, that constant code sequences have zero switches, and that a noninjective projection cannot have a universal exact decoder. The cost threshold assumes common weights; it does not prove all transitions have positive cost. The Python experiment additionally handles changing frames and component caches and tests the dynamic program against brute force on short schedules; Lean does not certify the Python optimizer or its complete cost instrumentation. 16 theorem candidates, pending compilation.

## Conclusion

Zero local residual and zero global integration cost are distinct. A common retained code eliminates forced numerical handoffs in the supported local-only contract, including across ordered edits. Optimized conventional systems that retain that same code tie. Genuine output requirements, independent innovations, alternative cost weights and cache designs can change comparisons. This is not a claim that a unified system eliminates all communication, all spelling distinctions, all cognitive switching, or all specialized musical knowledge. Nor is this a migration-cost study. Preserve the future adoption distinction between recurring internal integration work and initial/external interoperability, without combining them here.
