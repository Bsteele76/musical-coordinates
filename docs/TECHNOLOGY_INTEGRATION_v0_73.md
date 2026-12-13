# v0.73 — Human–computer integration and technological innovation

## Research question

Can a mathematical language taught to a musician also serve as the semantics of a software command? This extends the two primary architectural corrections (permanent identities and signed distances; independently maintained reference frames). It does not introduce a third fundamental mathematical defect. The proposed human benefit is transparent transfer of knowledge from musical instruction to computational operation. The proposed economic benefit is less representation-specific integration work, not the elimination of software interfaces.

## Scope and matched implementation

`benchmark/technology_integration_v0_73.py` implements one parameterized core, not competing musical algorithms. It defines a collection of ordered pitch offsets `land`, an integer period, registered collection origin, independently declared home index, registered root index and instrument tuning. The registered point is `anchor + (k // n)*period + land[k % n]`, with Euclidean indexing for negative registers. Each fret is one EDO step; the abstract instrument has a two-period fret range. The 31-EDO example uses a stipulated seven-point collection and illustrative integer open-string positions, not MIDI notes or a claim about a physical guitar. The chromatic grid uses direct signed chromatic steps, not a seven-note naming frame. The 12-EDO absolute integer examples use MIDI-like pitch numbers. No rhythm, notation grammar, polyphonic fingering or perceived function is modeled here.

Three interface policies receive identical core operations and complete outputs:

- **Native:** supplied command fields are permanent registered collection indices and signed displacement counts. Human instruction can describe precisely these operations, e.g. So (index 4), offsets `(0,2,4)`, alterations `(0,0,0)`.
- **Shared ordinal proxy:** input root/target indices are signed inclusive counts from the currently declared home. Distance lists use signed inclusive counts. A single shared decoder converts the selected fields into the same core semantics. The positive zero-distance code is +1; 0 and -1 are invalid. This is a numerical proxy for inclusive and tonic-relative conventions, not literal Roman numeral, chord-symbol or staff-notation grammar. Transposition, register and alteration arguments are already signed physical quantities; they are not forced into an ordinal convention.
- **Conventional direct:** conventional terminology may be attached to the same direct command semantics. This is a matched architecture control, with the same mathematics and output as the native implementation. It deliberately ties.

Local output contract returns the new state and task result. External output additionally requires identical inclusive root-from-home, home-position and melodic distance fields. Each profile pays to produce those requested fields. This is not a claim that all conventional workflows require these extra fields. The supplied command fixtures are generated outside the measured execution; parsing, validation comparisons, output serialization, display, physical calculations, task selection and human effort are excluded. A codec invocation counts one unit arithmetic and one sign-choice predicate; each root/home frame shift counts one arithmetic unit. No CPU timings or minimum operation bounds are claimed. Common music work is held identical by sharing the engine; it is not counted as savings.

## Actual stateful workload

Each configuration runs seven commands, in order: melodic distance, construction, active transposition, modal-home change, octave/register movement, candidate string/fret locations and collection membership. The last stages observe the changed state. Initial collection homes and transitions respect the feature's allowed homes. Both positive and negative movement variants, two initial anchors, three registers' worth of root indices and all allowed homes are exercised.

Feature variants: base diatonic 12-EDO with Ionian/Aeolian; all seven homes; pentatonic; whole-tone; illustrative 31-EDO seven-point collection; full chromatic grid; five-voice reversed/extended/altered construction; drop-D tuning. These are separate configurations, not a chronological source-code revision history. Both generic interfaces accept all eight data configurations **without a feature-specific change to their implementation**. This is a substantive counterexample to any claim that generalized collections or tunings necessarily require changes to conventional software. Shared generic design is portable.

The independent reference calculates registered pitches by walking adjacent interval gaps rather than quotient/remainder; string/fret candidates are enumerated rather than directly computed. Every state and task output is compared to that reference, including requested external fields. 4,980 configurations × 3 profiles × 2 contracts = 29,880 workflows, each with seven stages = 209,160 output comparisons. This finite census is not a statistical sample of musicians.

| Profile | Local ordinal arithmetic | Local sign predicates | Local frame arithmetic | Local total | External total |
|---|---:|---:|---:|---:|---:|
| Native | 0 | 0 | 0 | 0 | 184,260 |
| Shared ordinal proxy | 41,016 | 41,016 | 19,920 | 101,952 | 286,212 |
| Conventional direct | 0 | 0 | 0 | 0 | 184,260 |

External required rendering alone: 74,700 ordinal arithmetic + 74,700 predicates + 34,860 frame arithmetic = 184,260. Under equal illustrative weights, direct input avoids 101,952 of 286,212 external-contract adapter operations (35.62%). This is not a reduction in complete application cost. The shared proxy is deliberately constrained to its supplied input contract; a conventional front end can also use direct typed coordinates, as the control demonstrates.

## Example: one construction rule

C collection anchor 60, Aeolian home index 5. So is registered index 4. Native command: `construct(root=4, offsets=(0,2,4), alterations=(0,0,0))`. Conventional numeric proxy: `construct(root=-2, offsets=(1,3,5), alterations=(0,0,0))` (root one signed collection step below home). Both produce registered pitches `(67,71,74)` (G4, B4, D5). On changing home to Do, So retains its permanent index and sounding pitch, whereas its tonic-relative proxy root code becomes +5. The instruction "start at So; advance two collection steps twice" describes the same mathematical procedure as the core. This is semantic correspondence, not evidence that any particular student finds the instruction easier.

## Dependency inventory and actual extension probe

The AST census counts reachable named top-level Python functions and distinct direct call edges (not LOC, all dependencies, or learning units). Builtins, dataclass methods, dynamic dispatch, dictionaries, interpreter and libraries are excluded. The entry wrappers are included; common core functions are included. Local direct: 5 functions/5 edges; shared ordinal: 7/7. External direct: 8/8; shared ordinal: 10/10. Both conventional-direct and native tie. The two additional functions are `decode_request` and `from_ordinal`.

A separate executed extension adds `interval_chain`: accumulate successive signed collection steps starting from the retained root. Four steps include zero, reverse motion and one complete collection. In 4,980 configurations, the unmodified operation-name adapter does not translate the new field and produces a different result every time. Adding one mapping entry (`interval_chain: (0,)`) restores exact outputs in every case. A generic typed distance-list decoder also restores every output with no per-operation mapping entry, provided the field type is supplied by the schema. Both translated implementations execute 19,920 ordinal arithmetic operations and 19,920 sign predicates. A direct signed command needs no such translation. The reference uses independent interval-gap walking. All implementations need the new musical operation and its interface contract; the typed control must know the field type. This is a bounded example of representation-specific change propagation, not a claim that existing production applications have the same structure or that typed schemas have no development cost. Extension cases are separate from the 209,160 main task checks.

## Conditional engineering economics

Let `n` be the number of applications, `r` a shared implementation reuse fraction, `c_s,c_a` hypothetical representation-specific implementation cost units, and `m` additional setup. Common necessary functionality and per-application binding work cancel only when equal. A stipulated model is

`benefit = (c_s-c_a) * (1+(n-1)*(1-r)) - m`.

Full reuse (`r=1`) prevents repeated implementation cost from scaling with application count. Equal representation-specific costs with nonnegative extra setup yield no benefit from adopting. 324 exact-rational combinations vary applications (1,5,20,100), reuse (0,1/2,1), both cost parameters (0,4,12), and setup (0,10,40). Adoption lower cost: 73; remaining lower cost: 214; ties: 37. Counts are design-grid outcomes, not probabilities. Example: n=20, r=1/2, c_s=12, c_a=4, m=10 gives benefit 74; full reuse gives -2. Thus reusable libraries can erase a speculative scaling advantage, even while a semantic difference persists. No engineering cost is inferred from the code graph or runtime operation counts. In v0.69–72 economic ledgers, count this differential only once, excluding any duplicate adapter/maintenance/compatibility or intrinsic cost benefits. Distinguish private musician benefit from ecosystem engineering benefit.

## Formal scope and next research

`MusicalCoordinates/TechnologyIntegration.lean` gives candidate general algebraic statements on registered point shifts, invariance, the existing v0.39 codec, classifier/command parity, and stipulated innovation cost. It does not formally verify Python code, the AST inventory or cognitive claims. No Lean executable is available locally; GitHub compilation is required. No LLM was used to execute commands or evaluate developer understanding. Future work: independently reviewed production interfaces, an engineering change-task experiment, musician comprehension/transfer testing, and comparisons with real MusicXML/MIDI/notation libraries. v0.74 should address partial adoption and coexistence.
