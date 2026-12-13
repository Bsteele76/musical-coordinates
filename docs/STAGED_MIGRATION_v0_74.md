# v0.74 — Partial adoption and incremental migration

## Scope
The two corrections are represented by independent bits: O (permanent identities and signed distances, the ordinal-architecture correction) and F (independent reference frames and direct operations, the triangulation correction). A state is legacy (0), O only (1), F only (2), or both (3). This is a stylized architectural model, not a claim that every concrete teaching method can be cleanly decomposed into these two switches. It does not require abandoning external notation. All states are stipulated to deliver equivalent musical services; no new musical-task or human trial was conducted. The model extends the accounting framework of v0.69–v0.73 rather than summing their heterogeneous benchmark operation counts.

## Timing and ledgers
For periods t=0,...,N-1, let a be the previous state and b the chosen state. The change is paid at the start of t; the operating benefit is received at the end of t. Initial state is legacy. With effective periodic discount rate r, the incremental present benefit of a path is

    sum_t [(G(b)+S(b)-C(t,b)-H(b))/(1+r)^(t+1) - M(a,b)/(1+r)^t].

G = 4 per period if O is active, plus 3 if F is active. S = 0 or 4 when both are active; this is stipulated complementarity, not an empirical finding or a third architectural correction. C = per-active-bit compatibility burden: stable 1; improving 5 in first half and 0 in second; worsening 0 in first half and 8 in second. H = 0, 3 or 7 only when exactly one correction is active. C and H are assumed disjoint costs. No separate innovation benefit is included. Gross baseline operating cost is 30 per period (common costs cancel); selected paths independently reconcile discounted full baseline and adopted cost ledgers. All numbers are illustrative and commensurate by assumption, not measured money, human learning time or execution time.

M charges the initial cost of each newly enabled bit and 1 per disabled bit; re-entry pays again. Setup schedules: balanced (4,4), ordinal expensive (8,2), bundle (5,5) with discount 4 only for simultaneous entry into both from legacy. No refund on exit. An optional cap of 5 applies to each period's transition cost, not the cumulative budget, and there is no borrowing or carryover. Retaining a state costs no setup. No terminal value or forced final adoption, no modeled uncertainty, and no learning/forgetting or option value of experimentation. The reversible optimum assumes perfect knowledge of all future costs. A real-world pilot may involve uncertain outcomes and irreversible investments.

## Policies and verification
- stay: legacy throughout.
- immediate: both from the first period onward, possibly infeasible.
- deferred: choose when to adopt both directly, or remain legacy forever.
- monotone: enable either/both corrections as desired; never disable.
- single_step: monotone with at most one newly enabled bit per period.
- reversible: choose any feasible state each period, including reverting or re-entering.

The dynamic program keeps the highest discounted cumulative value for each ending state. An independent exhaustive path enumerator computes policy eligibility with whole-path conditions and checks both value and lexicographically first maximizing path. Both algorithms share the payoff matrix; the full baseline/adoption ledger is separately recomputed for each selected feasible path. The integer scaling of rational scores is exact. Equal-value paths are resolved lexicographically, not claimed unique. Policy inclusion guarantees reversible >= monotone >= deferred >= stay in this model; single-step is not a superset of deferred. The Lean module states algebraic ledger and generic feasible-policy bounds, not a formal proof of the Python solver.

## Census
3 cost schedules × 3 compatibility patterns × 3 hybrid penalties × 2 synergy levels × 2 rates (0, 10% per abstract period) × 2 caps (none, 5) × 2 horizons (4,6) = 432 scenarios. 2,592 policy rows, 940,032 candidate paths considered before budget filtering. All policy optima agree between methods. See CSV and JSON. Scenario frequencies are not adoption probabilities.

| Policy | Positive | Zero | Negative | Infeasible |
|---|---:|---:|---:|---:|
| Stay | 0 | 432 | 0 | 0 |
| Immediate | 156 | 3 | 57 | 216 |
| Deferred | 180 | 252 | 0 | 0 |
| Monotone | 288 | 144 | 0 | 0 |
| Single-step | 244 | 188 | 0 | 0 |
| Reversible | 358 | 74 | 0 | 0 |

Monotone improves on deferred in 109 cases (323 tie). Reversible improves on monotone in 111 (321 tie). Single-step is better than deferred in 109, ties 145 and is worse in 178. Deferred improves on feasible immediate in 72 of 216 matched scenarios, ties 144. Of 216 scenarios with infeasible immediate migration, 108 have positive optimal monotone benefit. Reversible selected terminal states: legacy 185, O 4, F 18, both 225; these are selected paths under deterministic tie-breaking, not necessarily unique optimal endpoints.

## Worked examples (zero discount)
1. Balanced, stable, hybrid 0, synergy 0, cap 5, four periods: direct full adoption costs 8 > cap. O then both for three periods pays 4+4 and earns 3+5+5+5=18, net +10. Staying and deferred full-only policy both 0. With hybrid penalty 7 for the first period, the same path earns net +3.
2. Ordinal-expensive, stable, hybrid 0, synergy 0, cap 5, four periods: F only throughout costs 2, earns 2 per period, net +6. O cannot be enabled under the cap. Partial adoption can be the best feasible final state.
3. Balanced, improving, hybrid 3, synergy 0, no cap, four periods: full now earns -3,-3,7,7 less 8 = 0. Wait two periods then both earns 14 less 8 = +6.
4. Bundle, stable, hybrid 0, synergy 0, no cap, four periods: full now earns 20 less 6 = +14. Forced one-at-a-time O then both earns 18 less 10 = +8. Mandatory staging sacrifices the bundle discount and first-period benefit.
5. Balanced, worsening, hybrid 3, synergy 4, no cap, six periods: both now earns 11 each for three periods and -5 each for the next three, less 8 = +10. Both for three periods then revert to legacy pays 8+2, earns 33, net +23. Reversal can be preferable even when permanent adoption is profitable. This is a known future path, not a trial-information valuation.

## Reproduction
Run `python benchmark/staged_migration_v0_74.py` from repository root (standard library only; writes two result files). `python -m unittest discover -s tests -p test_staged_migration_v0_74.py` runs 19 targeted tests. The full path census is separated from the regular tests to keep CI lightweight; a representative subset is checked independently in tests. Lean compilation is required in GitHub Actions. No prior source module is replaced; the root import list is extended by one import only. The results establish conditional economics, not measured adoption behavior or actual human/software costs.
