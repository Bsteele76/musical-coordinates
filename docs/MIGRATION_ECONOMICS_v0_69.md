# Musical Coordinates — migration economics and break-even conditions

Version 0.69 · 13 December 2026 · Robert (Bob) Steele research project

## Scope and starting point

Phase III begins with an incremental cost-accounting model, separate from the intrinsic mathematical and educational investigation in v0.39–0.67 (public papers v0.68). User-provided GitHub Actions screenshot reports successful workflows at publication commit `12f7ae0` (Lean/Python #103, browser #48, Pages #100). No existing mathematical module or published web resource is replaced. The new Lean statements are candidates until CI succeeds.

The thesis is not that a transition must be worthwhile. The relevant comparison is the future cost of staying versus the future cost of changing, for equivalent musical objectives. Remaining with a historical standard is not free; existing investment in knowledge is not a new expense either. The cost of learning an established language in the past is sunk, whereas the useful capability that it supplies affects future training and compatibility needs. No charge is made for previously incurred spending simply because a person adopts a new system. Retain all transferable musical knowledge and useful optimizations, including conventional shared-core teaching. An equivalent architecture may have zero intrinsic advantage, in which case paying to rename it has no benefit in this model.

## 1. Incremental ledger

Choose one decision-maker perspective (learner, teacher, ensemble, or software provider), a fixed set of musical capabilities and outputs, an evaluation horizon N and a common cost unit. Count time, money and other resources separately until explicit conversion weights are supplied; the illustrative grid uses abstract cost units only. Do not count both time and its monetized value. For each option j in {stay, adopt}, record:

- I_j: future initial learning, material conversion, verification and setup. Only prospective incremental costs. The stay option may also require future education or setup.
- S_j,t: recurring internal code switching and integration.
- O_j,t: other recurring avoidable work, such as residual arithmetic or additional learning, explicitly excluding S.
- X_j,t: recurring external compatibility, translation and checking those external outputs. Initial migration verification belongs in I, not here.
- U_j,t: other recurring maintenance, excluding S, O and X.
- W_j,t: common necessary musical work when the information contract is matched.

All actual cost entries are nonnegative; differences may have either sign. If the two options differ in their quality, risk or information content, reconcile those differences first or value them explicitly. The supplied model uses equal outputs, no terminal value, no revenue effects and no uncertainty probabilities. It does not infer cost weights from previously counted Lean operations or knowledge entries.

Define M = I_adopt - I_stay, G_t = (S_stay,t - S_adopt,t) + (O_stay,t - O_adopt,t), C_t = X_adopt,t - X_stay,t, U_t = U_adopt,t - U_stay,t. For equal W, the incremental benefit in period t is g_t = G_t - C_t - U_t. Let r >= 0 be the effective monthly discount rate and q = 1/(1+r). End-of-month convention:

B_N = -M + sum(t=1..N) q^t g_t.

This is PV(stay) - PV(adopt), positive in favor of adoption, zero a tie. The Python implementation separately sums both full ledgers and checks equality with the component differences. Common costs cancel, but they still exist. No double counting of earlier benchmark gains. A single conceptual transition to a common foundation is not necessarily one literal conversion: learning, materials and external interfaces can remain significant.

## 2. Constant recurring flow

For g = G-C-U constant and N>0, B_N = g A_N - M, where A_N = sum(q^t, t=1..N). At r=0, A_N=N. At r>0, A_N=(1-(1+r)^(-N))/r. Adoption weakly beats staying exactly when g A_N >= M. If M>0 and g<=0, no payback occurs. For r=0 and g>0, fractional break-even M/g; first monthly crossing is ceil(M/g). For a finite horizon, the required net saving is M/A_N, maximum tolerable initial incremental cost is g A_N, and maximum tolerable incremental compatibility is G-U-M/A_N. A negative M represents lower future initial cost of the new option; this is not a sunk-cost credit. If M=0 a zero balance at month 0 is not evidence of a positive return. For r>0, constant g>0, positive M, the infinite-horizon discounted sum approaches g/r. A finite crossing exists only if M<g/r (equality is approached, not attained in finite time). This last geometric-limit observation is analytic, not a Lean theorem in this release.

## 3. Changing costs, payback and reversal

B_0=-M; B_t follows the full incremental ledger. First payback is earliest t in [0,N] with B_t>=0. Sustained-through-horizon payback is earliest t for which all subsequent balances through N are nonnegative. Neither is a promise about periods beyond N. If costs vary, first payback can be reversed. The adoption decision in this release is based on B_N, not first crossing.

## 4. Exact scenario census

Three initial increments (0,60,120), four mature internal savings (0,3,6,9), four extra external compatibility costs (0,2,5,10), three horizons (12,36,60 months), three effective monthly discount rates (0,0.5%,1%), and three patterns (steady, ramp, late burden): 1,296 matched cost ledgers. These are deliberately selected scenarios, not a sample or probability distribution. No estimate of actual migration costs or discount rates is implied.

The stay option incurs internal switching 8, other 4, compatibility 2, maintenance 1, common work 20 per month. Stay initial cost is 0 in the grid, but the evaluator supports positive stay initial cost. Adopt initial cost M is split illustratively into learning M/2, materials M/4, verification M/4. Mature savings reduce switching first up to 8, then other work. In the ramp pattern, months 1–6 realize half the savings and incur 2 extra maintenance units. The late burden pattern adds 8 compatibility units after the midpoint of the horizon. All entries are nonnegative. A shift in horizon also shifts the midpoint of this constructed stress test, so do not compare late-burden horizons as one continuous history.

| Pattern | Cases | Adopt cheaper | Stay cheaper | Tie |
|---|---:|---:|---:|---:|
| Steady | 432 | 150 | 271 | 11 |
| Ramp | 432 | 131 | 301 | 0 |
| Late burden | 432 | 66 | 358 | 8 |
| Total | 1296 | 347 | 930 | 19 |

261 cases show a nonnegative first balance followed by negative final benefit, including 240 with a zero initial increment and a month-zero crossing; the 21 with positive initial cost are all late-burden cases. These counts are not probabilities, policy recommendations or evidence that actual migration is unattractive. They reflect the deliberately chosen grid.

### Example A: sustained payback

M=120, G=9, C=2, U=0, horizon 60. Undiscounted B=300; first and sustained month 18. At 1% monthly discount B=194.685269; first and sustained month 19. With ramp-up at that rate, B=157.014672; first and sustained month 26. For M=120, N=60, required constant net saving is 2 without discount and about 2.669334 at 1% monthly discount.

### Example B: first crossing can reverse

M=60, G=6, C=2, U=0, 36 months, no discount. First 18 months g=4; month 15 crosses zero, month 18 benefit is +12. Last 18 months extra compatibility is 8, making g=-4. Month 36 benefit is -60; no sustained crossing through horizon. This is a concrete counterexample to using first payback alone.

### Example C: strong incumbent and external compatibility

M=120, G=0, C=0, N=60 gives -120. This models an incumbent with the same shared architecture and no intrinsic differential. M=120, G=6, C=10 yields -360 at month 60. Positive intrinsic savings do not imply net economic benefit.

## 5. Formal scope and checks

`MusicalCoordinates/MigrationEconomics.lean` contains 13 theorem candidates: cancellation of equal initial and recurring costs, incremental reconciliation, constant break-even, impossibility with positive migration and nonpositive net saving, per-period increment, annuity nonnegativity and positivity, no-discount identity, discounted break-even and threshold, savings monotonicity, and a crossing reversal witness. The formal discount sum uses an arbitrary real q, with relevant assumptions, not a theorem about actual discount rates or adoption. Python additionally calculates time-varying flows with exact fractions and checks both full ledgers and incremental components. Neither establishes empirical learning costs.

## 6. Next phases

v0.70 should model the installed base and compatibility exposure, with separate private and social costs; v0.71 should distinguish novices from experienced musicians and transferable knowledge from true retraining; v0.72 should measure deterministic/AI translation and verification, including missing source information; v0.73 should consider mixed use, staged adoption and reversibility. These are proposed, not implemented here. Avoid attributing costs from the network-effect model to the intrinsic architecture, or the reverse. Do not treat scenario counts as observed evidence. The v0.68 publication remains unchanged.

## Reproduction

From repository root: `python benchmark/migration_economics_v0_69.py` regenerates the three result files. `python -m unittest discover -s tests -p test_migration_economics_v0_69.py` runs the new tests. For the full local recovered archive, v0.33 has an unavailable v0.32 dependency (exclude only that test file); this is a historical archive limitation, not an assertion about the installed repository. CI should run the normal repository workflow. Source counts and verification details are in `LOCAL_QA_v0_69.md`.
