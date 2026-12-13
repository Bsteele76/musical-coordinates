# v0.65 — Passage-based representative workloads

## Question and scope

Can the architectural advantages studied in v0.39–0.64 be observed in workflows based on actual musical pitch material, under matched information contracts? This is a small purposive sample, not a representative statistical sample of all music. It extends, rather than pools, the v0.48/v0.60 experiments. No estimates of human cognition, runtime, adoption economics, or a complete notation grammar are made.

## Corpus and provenance

Five public-domain melody or arpeggio reductions and three original constructed exercises are encoded in `results/representative_corpus_v0_65.json`, with sources, declared anchor and home, ordered registered pitch groups, duration units, and analyst-declared root indices where applicable. The source-derived sequences are short reductions, not reproductions of complete scores or modern arrangements. The initial registered octave is selected or interpreted from the cited material; subsequent octave and transposition edits are experimental. No claim of the original composer's harmonic intent is made.

| ID | Material | Scope/source |
|---|---|---|
| ode | Beethoven, Symphony 9 finale theme | Opening 4-bar melody transposed to C; [pitch sequence](https://www.playezpiano.com/songs/ode-to-joy/sheet/), [rhythmic corroboration](https://rain1024.github.io/musician/website/build/docs/pieces/ode-to-joy/) |
| frere | Traditional Frère Jacques | Eight bars, single voice; [Digital Tradition ABC](https://abcnotation.com/tunePage?a=back.numachi.com%3A8000%2Fdtrad%2Fabc_dtrad.tar.gz%2Fabc_dtrad%2FFRERJACQ%2F0000) |
| bach | Bach BWV 846 | Bars 1–4, repeated five-pitch half-bar arpeggio reductions; [bar pitch guide](https://melodymakers.ae/blog/bach-prelude-in-c-piano-notes), [corroborating guitar reduction](https://practicing-guitar.readthedocs.io/en/latest/appendices/scores/bach-prelude-in-c-major-BWV-846.html); not complete attack timing |
| greensleeves | Traditional, O'Neill 1907 no. 209 jig variant | Bars 5–8 without pickup; [ABC transcription](https://abcnotation.com/tunePage?a=trillian.mit.edu%2F~jc%2Fmusic%2Fabc%2Fmirror%2Ffolkinfo.org%2FAll%2FGreen_Sleeves_1%2F0000); G-sharp retained |
| scarborough | Traditional Scarborough Fair, Cecil Sharp collected version | First phrase in G Dorian before rest; [ABC transcription](https://abcnotation.com/tunePage?a=trillian.mit.edu%2F~jc%2Fmusic%2Fabc%2Fsong%2FScarborough_Fair_1%2F0000) |
| guitar | Original four-voicing progression | C, Am, F, G; ordered registers and doubling |
| chromatic | Original A-minor-context progression | E7, altered notes, inversion, doubling |
| riff | Original G Mixolydian-context riff | Repeated and chromatic passing notes |

## Information contract

Every session begins with the same absolute registered pitch groups, declared collection orientation (anchor) and home offset. The retained local profiles pay for initial capture. Six queries occur before and after one edit or relay: successive group-head signed distances; tonic-relative pitch classes with classroom default functional tags for declared roots (only when Ionian and all pitches are in the collection); ordered root-relative construction offsets (or first-note-relative where no root declared); candidate string/fret positions on six standard-tuned strings up to fret 24; timing/group-size metadata; collection-local pitch classes and membership. These are mathematical probes, not full listening, composition, score reading or playable chord assignment. Fret candidates are per note, not a simultaneous fingering solver. The Bach groups describe arpeggiated pitch order, not simultaneous attacks. Function tags are a restricted v0.63 default, not inferred harmonic analysis. No written spelling, dynamics, lyrics, voice-leading intent or expressive timing is claimed.

The local contract includes genuine absolute guitar outputs and exact final local pitches. The external contract also requires numeric inclusive distance messages, registered tonic-relative values, staff-view absolute values and final absolute pitches. Inclusive messages are a mathematical codec (not exact traditional diatonic interval spelling or Roman numeral syntax). All profiles preserve identical observations and final registered data, timing and declared anchor/home. Oracle checks are uncharged. Active transposition, passive reframing, rehoming and octave edits are analytic exercises, not claims about the source passage's modulations.

## Profiles and accounting

- Forced: predefined per-task resident views with inclusive distance round trips; a deliberately forced proxy, not a claim of compulsory conventional behavior.
- Forced signed: same views, direct signed arithmetic; mandatory inclusive output only.
- Absolute core: resident absolute pitch list, direct one-offset render of other views.
- Local core: resident collection-relative list, direct one-offset render of other views.
- Local/absolute cached: same respective core, with cached whole-passage views and invalidation only for affected frames after edit. Resident core reads are not charged as cache reads. Peak cached fields count integer pitch slots including the core; excludes common metadata and Python object overhead.
- Retained conventional: identical to the local core by construction. Both cached policies are also portable to conventional naming.

One origin setup per conversion (signed offset, including negation), plus a further addition when combining absolute anchor and tonic offset. One addition per converted pitch; one addition and one sign test per inclusive encoding or decoding. Active transpose changes absolute pitches; passive reframe changes local pitches; rehome changes tonic-relative pitches. Such resident updates are counted separately as edit additions. Common musical additions, descriptor visits (the `membership_tests` column counts per-pitch classification visits, including modulo/lookup as a composite probe), guitar candidate tests, and output fields remain separate. The `overhead` column is a historical label for total representation arithmetic/predicates, INCLUDING necessary requested views, not exclusively waste. Cache reads/writes and peak capacity are distinct. No direct elapsed-time inference or arbitrary equivalence between these resources. No offline optimizer cost is included; the sensitivity table evaluates a finite menu, not a globally optimal policy.

## Census

8 passages × 3 transpositions × 3 stage orderings × 5 edit/relay cases × 2 contracts × 7 profiles = 5,040 sessions; 12 stages per session = 60,480 checked task outputs. Per profile/contract there are 360 sessions (225 source-derived, 135 constructed). These repeated transformations are not independent musical works.

| Profile | Local contract representation work | External contract representation work |
|---|---:|---:|
| Forced | 120096 | 128286 |
| Forced signed | 60336 | 98406 |
| Absolute core | 43236 | 90216 |
| Local core | 42516 | 113346 |
| Local cached | 26136 | 56016 |
| Absolute cached | 26712 | 56592 |
| Retained conventional | 42516 | 113346 |

The local-only name does not mean absolute output is never required. Guitar outputs require it. The final local view is required in both contracts. Uncached absolute beats uncached local under external output (90216 vs 113346); it does not prove that absolute is always best. With equal weights on conversion arithmetic, predicates, edits, cache reads and writes, the local cached policy wins the local contract (29520), while the absolute cached policy wins the external contract (60696 vs 61200). The common music ledger per profile/contract: 109188 additions, 40680 descriptor visits, 93960 guitar candidate tests, output fields 7830 local or 61920 external. These counts are not added to the representation-only comparison. Exact counts and per-case costs are included; the same cached and direct-render strategies are available to both architectures.

The source-only local comparison is 80019 forced, 40059 forced signed, 28719 absolute core, 28269 local core and 17379 local cached. The source-only external comparison is 85464 forced, 65484 forced signed, 60039 absolute core, 75474 local core and 37359 local cached. Constructed results are separately identified in the CSV/JSON.

## Implications

The result supports choosing the relevant frame and preserving shared data. It does not establish a universal native-local optimum. A strong conventional implementation can use the same mathematical core, caches and signed internal distances. The required external view can favor absolute storage. Real scores, richer polyphony and diverse stylistic material remain necessary for broader external validity. The classroom functional and descriptive probes are not models of human learning. No previous percentages are summed.

## Reproduction

Python 3 standard library only: `python benchmark/representative_workloads_v0_65.py` regenerates four result files; `python -m unittest discover -s tests` runs the repository tests. `lake build` verifies the additive Lean module in the existing repository. Nine candidate statements concern ordered registered lists, lossless capture/render, active and passive transformations, metadata and classifier preservation, and weighted monotonicity. Lean is not locally available; GitHub verification pending. The Lean statements do not certify the Python implementation or corpus.
