# v0.53 — Modal compression, information recovery and knowledge reuse

Verified predecessor: v0.52 repair commit `fab418b`, green Lean/Python #84 and Pages #81 in the user's screenshot. This is an additive Stage III audit; adoption economics and empirical learning-time measurements remain excluded.

## Research contract

Seven modes of one diatonic collection in 12-EDO. Home indices 0–6: Ionian, Dorian, Phrygian, Lydian, Mixolydian, Aeolian, Locrian. Permanent ring offsets 0,2,4,5,7,9,11. Cue indices 0–5 refer to degrees 2–7; tonic 0 and octave 12 are shared constants. Each encoder receives the declared collection anchor and home, and must preserve all six exact tonic-relative intervals, pitch classes and home pitch. Recognition is a different task: home identity is unknown, the observer may ask for an exact tonic-relative interval at a named degree. No audio perception, noise, key estimation or prior probabilities from real repertoire are modeled. The coordinate recognition system is not given the home for free. The anchor in the benchmark is an abstract semitone shift, not the one-based A clock.

## Representation comparison

| Mode | 2 | 3 | 4 | 5 | 6 | 7 | Base and modifications |
|---|---:|---:|---:|---:|---:|---:|---|
| Ionian | 2 | 4 | 5 | 7 | 9 | 11 | Ionian |
| Dorian | 2 | 3 | 5 | 7 | 9 | 10 | Aeolian raise 6 |
| Phrygian | 1 | 3 | 5 | 7 | 8 | 10 | Aeolian lower 2 |
| Lydian | 2 | 4 | 6 | 7 | 9 | 11 | Ionian raise 4 |
| Mixolydian | 2 | 4 | 5 | 7 | 9 | 10 | Ionian lower 7 |
| Aeolian | 2 | 3 | 5 | 7 | 8 | 10 | Aeolian |
| Locrian | 1 | 3 | 5 | 6 | 8 | 10 | Aeolian lower 2 and 5 |

Four equivalent implementations: seven explicit formulas, two base formulas plus six individual patch occurrences, permanent ring rotation, and conventional shared diatonic rotation control (same algorithm). For degree displacement d=1..6 and home h, the shared formula is `(ring[(h+d)%7] - ring[h])%12`. All 12 anchors × 7 homes × 6 degrees × 4 implementations = 2,016 records; all exact observations match. This is not a comparison against a claim that conventional instruction universally memorizes seven independent formulas.

### Fact-slot ledger

| Profile | Numeric formula/adjustment values | Patch-position slots | Total numeric payload slots |
|---|---:|---:|---:|
| Independent materialized tables | 42 | 0 | 42 |
| Two bases + patches | 18 | 6 | 24 |
| Permanent ring | 6 | 0 | 6 |
| Conventional rotation control | 6 | 0 | 6 |

Two-base payload consists of 12 base interval values and six signed adjustments; each adjustment also needs its position. If base selection is stored as a separate seven-entry table, the total becomes 31; a rule can replace that table. Mode identity labels, row delimiters, algorithms, shared zero and octave, selector costs and register conventions are separate, not encoded in these scalar counts. Repeated patch occurrences can themselves be compressed. This is an explicit representation ledger, not a minimum-description-length proof or estimate of human memory. Compared with 42 values, the 24-slot payload reduces modeled stored numeric slots by 42.86%; the 6-slot ring reduces them by 85.71%. Relative to the 24-slot payload, the ring reduces slots by 75%. Conventional rotation ties; the underlying reusable geometry is the shared benefit, not exclusive terminology.

The direct materialized table can be faster per interval query. In an illustrative logical-unit model, table lookup costs one and uncached rotation costs six (two reads, index addition and modulo, subtraction and modulo). If storage slots and query operations are provisionally given equal unit weight and table construction is ignored, `42 + q <= 6 + 6*q` iff `36 <= 5*q`; at eight queries the table is cheaper. These weights are not empirically established; the Lean lemma only proves the conditional arithmetic. Both architectures may cache a table or generate it lazily. No general runtime dominance is inferred from reduced stored facts.

## Information vs postponement

Third quality partitions the seven modes into three major-third and four minor-third modes (Locrian has a diminished tonic triad, not a minor triad). Under a uniform seven-mode prior: H(mode)=log2(7)=2.807355 bits; H(mode|third)=3/7 log2(3)+4/7 log2(4)=1.822127 bits; the bucket supplies 0.985228 bits. 64.9055% of the initial uncertainty remains. This is Shannon uncertainty under the chosen prior, not knowledge-acquisition time. A two-bucket label cannot recover full mode identity without more observations. If the output is only third quality, it is complete and not lossy for that task.

The third/sixth/seventh cues distinguish Dorian and Mixolydian individually, but Ionian/Lydian collide and Phrygian/Aeolian/Locrian collide. This refines the project's earlier cue suggestion. Adding the second, fourth and fifth as needed resolves those collisions.

## Exact recognition: fixed vs adaptive

All 64 subsets of the six available cues × 7 true modes = 448 records. Every cue takes exactly two values in the modeled modes. For each omitted cue there is a pair differing only in that cue:

| Omitted degree | Indistinguishable pair |
|---|---|
| 2 | Phrygian / Aeolian |
| 3 | Dorian / Mixolydian |
| 4 | Ionian / Lydian |
| 5 | Phrygian / Locrian |
| 6 | Dorian / Aeolian |
| 7 | Ionian / Mixolydian |

Thus no fixed proper subset identifies every mode, although a subset may identify some. The full six-cue signature does distinguish all modes. Lean verifies the individual omission witnesses, bounded table equivalence and full-signature injectivity. The Python exhaustive subset test checks the full conclusion.

Adaptive exact classification can do better. Dynamic programming considers every informative next cue for each candidate set, minimizing total queries over equally probable modes, then worst-case queries. Recurrence: for candidate set S, cost=|S|+sum(optimal costs of each distinct cue-value subset), singleton cost zero. Each informative split strictly shrinks the set. No other sensor or arbitrary compound cue is granted. Forced-first totals: second 21, third 20, fourth 23, fifth 23, sixth 20, seventh 21. Corresponding worst cases: 4,3,4,4,3,4. The optimal third-first tree takes two cues for Lydian and three for each other mode, total 20, expected 20/7=2.8571, worst three. The sixth-first tree also attains 20. A binary tree with seven equiprobable leaves needs at least total depth 20: a minimum-depth-sum tree balances leaves to depths 2 and 3 (one at depth 2, six at depth 3). This bound follows also by enumeration via the recurrence over arbitrary binary partitions; the cue DP independently verifies optimality within the allowed cue set. Lean proves correctness and count of the explicit third-first tree, not the general coding lower bound or DP optimality.

Third-first tree: major third -> query fourth; raised fourth identifies Lydian, else seventh distinguishes Ionian/Mixolydian. Minor third -> query second; lowered second then fifth distinguishes Phrygian/Locrian; otherwise sixth distinguishes Dorian/Aeolian.

**Counterexample to a universal bucket-first penalty:** an optimal adaptive third-first classifier ties the best classifier under the chosen observations and equal costs. Both architectures can use it. A bucket-only classification remains incomplete for full identity; a bucket-first complete strategy need not incur extra queries. Real-world listening cues may be correlated, missing or noisy; different priors/costs can change the best order. This experiment does not establish a preferred teaching order. If the collection and exact tonic are already known, permanent identity is directly available, but that is a different input contract; both systems receive that same information in any such comparison.

## Six-based minor and reconciliation

Retaining collection identities makes Ionian↔Aeolian changes cost zero materialized point rewrites, versus 14 across the two ordered transitions of seven tonic-numbered labels. Across all 42 distinct ordered home pairs, stable collection labels change zero, versus 294 materialized tonic-relative labels. This repeats the v0.40/v0.52 identity result as context; no new independent savings are added. Six-based minor repairs the relative major/minor case; generalized collection-relative identities repair all seven modeled homes. A requested tonic-relative output still must change in both architectures. These counts are neither required runtime writes for lazy views nor human learning requirements.

Reconciliation: the two-base formula strategy removes duplicated interval data; shared rotation can remove additional duplicated values under the declared model. The underlying ring is reusable in conventional theory too. Bucket information omission is not itself an equivalent full-mode compression, but the optimal adaptive recovery strategy is an independent shared optimization. The remaining selection/coordination and learning-rule costs must be measured separately (v0.56), not assumed from the count of representations. A genuine architectural comparison requires identical information and equal optimization privileges.

## References and relationship to prior work

The prior v0.52 audit documents Trevor de Clercq (2021), *The Logic of Six-Based Minor for Harmonic Analyses of Popular Music*, Music Theory Online 27(4), https://mtosmt.org/issues/mto.21.27.4/mto.21.27.4.de_clercq.html — six-based practice and relative tonal-center tracking. See also v0.52 references for Do/La-based solfege. The present all-mode extensions, interval-table experiments and classification algorithms are our own finite models; no claim that the cited authors use or endorse them. Bibliographic links carried forward from the previous audit, not independently rechecked in this release.

## Reproduce

`python benchmark/modal_knowledge_v0_53.py` regenerates the two CSVs and JSON. `python -m unittest discover -s tests` runs Python regressions. `lake build` checks the formal module using the repository's existing toolchain. Lean is not available locally: 14 new theorem candidates await GitHub CI. No changes to the website, public paper or verified predecessor files except adding the root import.
