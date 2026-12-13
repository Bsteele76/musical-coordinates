# v0.70 — Historical network effects and installed-base access

**Research checkpoint:** v0.69, commit `5b3b084`, user-supplied green GitHub Actions screenshot. This is Phase III, not a revision of the intrinsic claims. No empirical economic or adoption estimates are used.

## Research question

Does an individual need to abandon the existing musical network in order to adopt a different internal mathematical architecture? Separate direct access to musicians from indirect access to complementary resources (scores, software, curricula). Distinguish loss of access from the cost of preserving access. A common interface can preserve some network value without requiring all users to adopt the same internal mathematics. This is a conditional result, not a forecast or proof of collective optimality.

## Related research

- Katz, Michael L., and Carl Shapiro (1994), “Systems Competition and Network Effects,” Journal of Economic Perspectives 8(2), 93–115. https://ideas.repec.org/a/aea/jecper/v8y1994i2p93-115.html
- Farrell, Joseph, and Garth Saloner (1986), “Installed Base and Compatibility: Innovation, Product Preannouncements, and Predation,” American Economic Review 76(5), 940–955. https://ideas.repec.org/a/aea/aecrev/v76y1986i5p940-55.html
- Farrell, Joseph, and Garth Saloner (1992), “Converters, Compatibility, and the Control of Interfaces,” Journal of Industrial Economics 40(1), 9–35. https://ideas.repec.org/a/bla/jindec/v40y1992i1p9-35.html
- For the distinction between direct and indirect effects see the article “Direct and indirect network effects: are they equivalent?”, International Journal of Industrial Organization 22(5), 633–645 (2004), https://doi.org/10.1016/j.ijindorg.2004.01.003. The model here is a deliberately simpler accounting model, not a reproduction of any of those papers.

The bibliographic records and abstracts were consulted for the general context of compatibility, installed bases and distinct forms of network effects. None establishes the size of effects in music or endorses this project's results.

## Contract and accounting

Two independent channels: direct collaborators and complementary resources. Let p and z be fractions of the focal user's opportunity demand natively available in the new standard. These are *demand-weighted availability*, excluding the focal decision maker, not raw population shares. For simplicity each opportunity is classified as native to one side or the other, so the conventional native shares are 1-p and 1-z. Multi-standard resources and dual fluency are not separately modeled; that is a later coexistence study. Hold the demand pool, opportunity valuations and musical skill requirements fixed.

For each side and channel specify q in [0,1], the fraction of nonnative opportunity value served at the required quality by a bridge, and c >= 0, the conversion/verification cost per attempted cross-standard demand, normalized to full-channel demand per period. q is a stipulated quality-adjusted access fraction, not measured AI accuracy. Assume native access is complete and native transaction costs are common or already in the intrinsic ledger. Every cross-standard opportunity is attempted under the chosen policy; the isolated policy has q=c=0 (foregone opportunities, no translation spend).

Effective access for adopter: A=p+(1-p)q_a. For stayer: S=(1-p)+p q_s. Opportunity loss = (1-access)*v, with v the valuation of the entire channel. Crossing spend is separately (1-p)c_a or p c_s. The full crossing burdens are b_a=c_a+(1-q_a)v and b_s=c_s+(1-q_s)v. Incremental network penalty is (1-p)b_a-p b_s. Sum over the two channels. Opportunity loss is a hypothetical welfare valuation, not a cash expense; contracts with failed access are not identical realized musical outputs. For strictly required identical outputs, use only full-coverage policies or add a verified fallback and its cost rather than counting forgone value as if the output were delivered. No double-counting loss and fallback.

Let G be recurring intrinsic gains excluding bridge costs, U incremental upkeep, M incremental initial cost including training, material conversion and setup, and A_N the v0.69 discounted annuity factor. The net flow is G-U-network_penalty. Present benefit B=A_N*net_flow-M. A common base of 20 units cancels in both complete ledgers. Staying and adopting both receive their stated directional bridges. Bridge deployment has no separate fixed cost beyond M and U; if it does, increase those inputs. No assumed network growth, endogenous price, strategic equilibrium, path-dependent learning or social welfare aggregation.

If p=z=x, let a and s be sums of full crossing burdens. Then net flow = G-U-a+x(a+s). For a+s>0, nonnegative benefit iff x >= (M/A_N+U+a-G)/(a+s). If threshold <=0 all shares qualify; if >1 no share qualifies; if a+s=0, viability is share-independent. Strict preference requires a strictly positive benefit. At p=z=0 the exact condition is G>=U+a+M/A_N. With perfect costless bridges in both directions, network penalty is identically zero, not merely at 50% share. Perfect but costly bridge leaves a cost differential. A higher share raises net flow for fixed nonnegative burdens; changing bridge terms can reduce adoption incentive when already surrounded by new-standard opportunities.

With independent p,z, the boundary is p(ad+sd)+z(ar+sr)>=M/A_N+U+ad+ar-G. Thus resource availability cannot generally be inferred from peer adoption share.

## Census

Exact rational arithmetic. 5 direct shares (0,1/4,1/2,3/4,1), 3 resource shares (0,1/2,1), 6 policies, 3 intrinsic gains (0,4,8), 2 initial costs (0,60), 2 horizons (12,60), 2 monthly discount rates (0,1%). 2,160 rows. Fixed direct value 6, resource value 4, incremental upkeep 1. Parameter choices are illustrative, not empirical frequencies. See JSON policy parameters and CSV rows, including separate crossing spend and foregone value. Tied-share threshold columns are counterfactual thresholds for p=z, even in rows with independent shares. `all` with negative threshold denotes all feasible shares; `none` with threshold >1 denotes no feasible share; zero slope represented separately.

| Policy | Adoption wins | Staying wins | Ties | Adoption wins at p=z=0 (24 cases each) |
|---|---:|---:|---:|---:|
| isolated | 200 | 142 | 18 | 0 |
| partial | 226 | 134 | 0 | 6 |
| perfect costly | 214 | 134 | 12 | 6 |
| perfect cheap | 210 | 150 | 0 | 14 |
| asymmetric | 268 | 90 | 2 | 10 |
| perfect free | 210 | 150 | 0 | 14 |

The count of winners across a chosen grid is not an adoption probability, nor is it a policy ranking. All bridges are hypothetical. A cheap bridge can reduce the incentive to adopt at high shares because it also benefits stayers. An asymmetric bridge can favor adoption without increasing native share. No collective adoption dynamics are inferred.

## Illustrative benchmark

G=4, U=1, M=60, 60 months, no discount. Tied demand availability p=z=x. At x=0: isolated -480, partial -180, perfect costly -180, perfect cheap +75, asymmetric -51, perfect free +120. Tied-share thresholds respectively 40%, 30%, 30%, all, 17/192 (8.854%), all (share-independent for free bridge). At x=1: isolated +720, partial and perfect costly +420, perfect cheap +165, asymmetric +525, free +120. This is the counterexample to a claim that improving interoperability necessarily raises the incentive to change standards at every starting share. It can benefit both standards. Perfect costly access and partial access can produce equal economic burden even though they do not deliver identical outcomes; do not treat them as equivalent for mandatory-output tasks.

At x=0 isolated access to both channels is zero. Cheap and costly perfect bridges both deliver full access; they have different recurring crossing spend, 3/4 and 5 respectively. In the isolated case p=0,z=1 gives penalty +2, while p=1,z=0 gives -2. A majority of peers is neither necessary nor sufficient absent the other assumptions.

## Formal scope and reproduction

`MusicalCoordinates/NetworkCompatibility.lean`: 14 theorem candidates, access identities, monotonicity, burden change, independent channel reconciliation, share threshold, zero-share viability and free-bridge invariance. Algebra over real-valued variables; some identities intentionally hold outside feasible economic domains. Python enforces share bounds and nonnegative costs. Lean compilation pending CI. No AI performance claims.

From repository root: `python -m benchmark.network_compatibility_v0_70` then `python -m unittest discover -s tests -p 'test_network_compatibility_v0_70.py'`. Requires existing v0.69 benchmark. Output CSVs store exact rational strings. Tests include v0.69 complete-ledger equivalence. To compare actual standards, estimate demand-specific access, conversion and verification effort, independent resource availability, cost of missing opportunities, and common-task intrinsic savings. Use empirical task-level measures and avoid interpreting hypothetical thresholds as adoption forecasts.
