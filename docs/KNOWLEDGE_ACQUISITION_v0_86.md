# Musical Coordinates v0.86 — The economics of musical knowledge acquisition

Robert Steele (Bob Steele) · December 14, 2026 · Preliminary research, not peer reviewed. Baseline v0.85 `32fbb2f`, verified according to the author's GitHub Actions screenshot. New Lean compilation awaits CI.

## 1. The question after local reconciliation

The v0.84 dual-lattice thesis and v0.85 invariance audit distinguish permanent relative identities from modal and construction origins, and independent absolute alignment from relative relationships. This release retains equal isolated-task costs as an explicit concession, not a conclusion about actual performance. We now ask what must be acquired or retained to support many tasks, even if retrieval from a populated cache is instantaneous. We separate materialized answers, reusable generators, contextual input, and retrieval mechanisms. The mathematical landscape itself encodes relationships; it is not an arbitrary mnemonic. Its selective views and instrument mappings remain derived from the common registered star and planet lattices. This benchmark probes only a finite pitch-class subset of that architecture; octave, rhythm, physical execution and human learning are not measured.

## 2. Matched knowledge contracts

Use the same eight task views from v0.85 across 7 roots, 7 homes and 12 alignments (588 states). For each view request the identities of its points and all directed intervals between distinct points in its scope. For harmony, melody and ear training also request distances from the actual modal home; for chord chart, voice and instrument views request absolute realization. For both chord constructions query membership (including negative answers) of all seven diatonic points in the rooted triad. These are explicit finite proxies, not an assertion that students learn all pairs independently or that actual disciplines consist only of these requests. Each record has a query key and deterministic value. Relevant context is part of a semantic key only where the answer depends on it. All 138,768 query occurrences agree with independent enumeration, and native encoding/decoding and native generation are checked against those answers.

| Family | Distinct canonical query keys |
|---|---:|
| Permanent point identity | 12 |
| Directed pitch-class interval | 96 |
| Modal-home distance | 84 |
| Absolute realization | 84 |
| Diatonic triad membership | 49 |
| Total | 325 |

Not all 132 possible non-self directed intervals are requested by these particular scopes. These 325 records are neither independent facts nor a minimum description length: many answers follow from a few shared rules.

## 3. Materialization controls

- Task-private tables: retain distinct keys per task, including its native codec and origin.
- Native-pooled tables: retain across tasks whenever the native key (including descriptor and relevant context) is identical. No gratuitous task namespace.
- Canonical-pooled tables: retain query records by invariant semantic keys, with actual home/anchor/root context where needed. This is equally available to a conventional shared-core implementation.
- Canonical generator: derive answers from arithmetic, the seven diatonic offsets and triad membership rule; precompute no answer tables.
- Native generator: accept the conventional typed inputs, take direct differences for chromatic interval queries when possible, otherwise recover the endpoints and apply the same rules. No precomputed answer tables. A hybrid can retain selected answers in either backend.

No table is required by a conventional musical tradition; the table policies are controlled alternatives, not claims about actual musicians. All materialization policies retain their records perfectly. The native pooled key includes explicit context even when inferable from the descriptor; redundancy within a key is not charged separately. Canonical policies retain the same mathematical answers. Native display, translation knowledge, formula acquisition and initial setup are not silently equated with zero cost; they remain separate unpriced categories.

| Policy | Total materialized query records |
|---|---:|
| Task-private | 4,312 |
| Native-pooled | 1,953 |
| Canonical-pooled (including convergent conventional) | 325 |
| Either formula backend | 0 precomputed answers |

Canonical pooling uses 83.36% fewer records than native pooling and 92.46% fewer than private tables under this contract. These are counts of keyed answer entries, not bytes, entropy, learning hours, or minimum required knowledge. Formula backends can tie at zero precomputed records. This is an important counterexample to an unconditional claim that conventional storage must be larger. A conventional expert who knows a common generative structure can exploit the same mathematical compression; explicit permanent keys and independently usable context are architectural convergence when they meet the v0.85 invariance requirements. Merely sharing an arithmetic formula need not establish convergence on every requirement.

## 4. Acquisition as a cumulative ledger

For a previously acquired key set K and a requested set Q, marginal materialization is |Q \\ K|; directly retained materialization is |Q intersect K|. Their sum is |Q|. After acquisition the retained set is K union Q. Pooling keys never exceeds the sum of separate key counts. The new Lean file formalizes these finite set facts, conditional setup break-even, equal local cost cancellation, shared readouts, interval invariance and alignment change. These are accounting and algebra theorems, not proofs of cognition.

| Added task (fixed illustrative order) | Private cumulative | Native pooled cumulative | Canonical pooled cumulative | New canonical records |
|---|---:|---:|---:|---:|
| Chord A | 112 | 112 | 84 | 84 |
| Chord B | 224 | 112 | 84 | 0 |
| Harmony | 616 | 441 | 147 | 63 |
| Melody | 1,456 | 1,281 | 241 | 94 |
| Chart | 2,128 | 1,953 | 325 | 84 |
| Voice | 2,800 | 1,953 | 325 | 0 |
| Ear | 3,640 | 1,953 | 325 | 0 |
| Instrument | 4,312 | 1,953 | 325 | 0 |

Zero new records for later scopes means their requested keys are already in the pool; it does not mean zero new musical skills, motor practice or retrieval cost. Native pooling already obtains substantial reuse. A full exact subset audit covers all 255 nonempty subsets of eight tasks, thus every possible prefix set of all 8! course orders. For four tasks, canonical pool size ranges from 182 to 325 (mean 284.857); native pooling from 784 to 1,953 (mean 1,545.5); private tables from 1,288 to 3,024 (mean 2,156). Final unions are order-independent; marginal acquisitions are not. The JSON includes every stage's minimum, maximum and mean, weighted equally over subsets of that size.

## 5. Generalization rather than cache retrieval

Supply the table strategies only with the 72 states with root index below 4, home index below 3 and alignment below 6 (zero-based); reserve the other 516 states. These are deterministic context/roots splits, not disjoint query sets: generalization is evaluated by distinct keys requested in the withheld states, not by pretending all keys are novel. Of 325 semantic keys requested in the withheld states, 215 occurred in training and 110 did not.

| Policy | Training keys | Withheld distinct keys | Direct hits | Misses |
|---|---:|---:|---:|---:|
| Task-private | 1,874 | 4,312 | 1,874 | 2,438 |
| Native-pooled | 877 | 1,953 | 877 | 1,076 |
| Canonical-pooled | 215 | 325 | 215 | 110 |

Hit rates are 43.46%, 44.91%, and 66.15%, respectively; denominators are representation-specific, not identical numbers of musical requests. A miss is a missing materialized entry, not an incorrect musical answer. A fully populated cache has no misses. Both formula controls compute every withheld answer, including all 110 previously unmaterialized semantic keys, with zero precomputed answer records. The native formula was checked on all original query occurrences, including all 1,953 distinct native withheld keys. The generator is supplied rather than learned from examples; this is rule-based extrapolation, not a human training result. Both systems can use the generator and cache selectively.

## 6. Economic interpretation and break-even

Separate setup (foundational rules, geometry, labels and native codecs), record acquisition, ongoing retrieval/navigation, conversion, and genuine task-specific skills. Equal local task costs cancel by assumption; they do not make the other terms equal. If each materialized entry has hypothetical cost c and all remaining costs are equal, the canonical pool can justify extra setup smaller than 1,628c relative to the native pool, or 3,987c relative to private tables. Against a zero-table formula backend there is no such automatic record advantage. Formula setup and execution must instead be measured. Context changes select another view or answer key; no invalidation is needed for a fully context-keyed static mathematical function. Changing a rule or physical mapping is outside this benchmark and should be priced separately in a maintenance experiment. An optimally compressed cache may represent many entries with one rule, so no claim of information-theoretic lower bounds on physical storage follows.

The strongest defensible result is conditional: if learned answers are separately materialized, shared invariant semantics permit wider direct reuse; if a competing architecture shares generators and identity keys, it may tie. Equal information content and instantaneous cache retrieval alone do not establish equal acquisition cost, but the acquisition difference must be measured rather than inferred from record counts. The dual-lattice geometry provides a candidate organization for both generation and automatic recall. Human spatial learning is the final empirical argument, not an assumption used to manufacture the mathematical result.

## 7. Reproduction and next investigation

Run `python -m benchmark.knowledge_acquisition_v0_86` to reproduce the JSON and `python -m unittest discover -s tests -p 'test_knowledge_acquisition_v0_86.py' -v` to verify the targeted tests. The full Lean and Python suite is configured in GitHub Actions. This supplement extends rather than replaces the v0.84 and v0.85 results or the v0.83 experimental protocol. Next: develop matched training materials and a learning laboratory with separate acquisition, transfer, retrieval, and switching measures; include shared-architecture conventional and formula-based controls. Real learners, matched instruction, delayed retention and held-out tasks are required to substantiate educational superiority.
