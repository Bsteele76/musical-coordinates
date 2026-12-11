# Research v0.36 — Exact minimum-cost continental chord encoding

## Research question and contract

Extend the verified v0.34 directed-stack model with an exact optimization problem rather than another bounded heuristic. The target is an **unordered set of distinct diatonic pitch classes**, expressed on the seven permanent continental points. Collection and modal home are supplied separately. In the primary fixed-frame experiment the construction starting point and direction are also fixed. The alternate experiment lets the encoder choose the starting point and direction (the starting point must sound). Neither experiment preserves register, note order, multiplicity, chromatic alterations, rhythm, or authored construction history. The chosen construction starting point is not necessarily the conventional harmonic root or bass. Do not replace the authored expression automatically.

This new experiment uses cyclic addresses in `0..6` (as in the typed v0.34 Lean definitions), not unwrapped registered distances. E.g., after four or more regular jumps, a selected address may wrap around the seven-point cycle. `x6-3` deletes the point at cyclic distance 3, not an unwrapped stack position. This is not a decision about the still-unresolved registered grammar.

## Exact surface grammar under test

ASCII, no spaces; root alphabet `idpyxan`, seven letters in permanent order. Optional leading `-` reverses all relative movements. A stack-count digit `0..6` represents regular jumps of two cyclic points; a bare root alone represents two jumps. A range `root>endpoint` defines the unique count in `0..6`. After an explicit stack or range prefix, a bare single digit adds an absent cyclic point, and `-digit` deletes a present point. Modifications may be performed in any order; redundant cycles can occur but cannot improve cost. A final target must be nonempty. Intermediate empty masks are allowed. Deletion of the construction root is allowed in the root-omitted research subset, not a claim about harmonic analysis.

Two profiles are measured:

- Conservative: the bare default is terminal only; edits follow an explicit stack or range prefix.
- Experimental: a first deletion after a bare root (e.g. `x-4`) also identifies a default triad without ambiguity. This is a proposed research syntax, not a claim that the original v0.34 text parser supports it. The optimizer starts from the post-deletion state at the correct prefix cost, then allows ordinary edits. This covers all possible first deletions. The headline free-root and root-retained character results are identical in both profiles.

No octave exponents, intentional copies, ocean notes or multi-digit registered addresses enter this grammar. Those will be consolidated later, not erased from the previous research.

## The mathematical result

Let B be the initial point set from a chosen prefix, T the target set, and c the prefix length. For each missing point in T not in B an addition is necessary, costing at least one character. For each surplus point in B not in T a deletion is necessary, costing at least two. An edit changes at most one point. These costs are independent. Thus every path from B to T has cost at least

`c + |T \ B| + 2 |B \ T|`.

Deleting the surplus points once each and adding the missing points once each attains the bound. Thus the formula is exact for every expandable prefix. Enumerate all seven stack counts, all seven endpoint forms, and (experimental profile only) the three legal first-deletion prefixes of the default triad. Also consider a bare default as a terminal-only candidate when its set matches T. Taking the minimum over those candidates is exact for the stated grammar, regardless of the number or ordering of edits a competing expression uses. Ties prefer the longer original stack, then a stable deterministic tie rule (clockwise, lower root index, lexical string). The latter is an implementation choice, not a musical principle.

Example: in collection 4, `x3-4` is G–B–F after deleting Re from G–B–D–F. Its four characters compete with `x16` (Sol/Ti base, add Fa) at three. They have the same fixed starting point and direction and the same target point set. The latter is minimum in that fixed frame and grammar. Preserve `x3-4` when the intentional omission is required information. Reverse construction obeys the identical cyclic cost model.

## Finite independent checks

The formula optimizer enumerates prefix seeds and constructs direct edits. A separate Dijkstra implementation treats the 128 possible point masks as graph vertices and each single-bit toggle as an edge of cost 1 or 2. A virtual source enters every legal expandable base at its prefix cost. The bare default candidate is checked separately to prevent illegal free edits from a one-character root. This independent graph search confirms the formula across all 1,778 fixed root/direction/target cases, for each of two profiles (3,556 minimum-cost comparisons). A separately written sequential decoder checks candidate strings. The tests also check every expandable experimental prefix and target (30,226 cases), all 21,336 target/frame/collection combinations, and every one-bit edge/target combination (114,688 inequalities). Home is separate metadata and not a decoder input. The 12 new Python unittest methods passed locally.

## Results

- 127 nonempty point subsets, all enumerated.
- 1,778 fixed starting-point/direction/target cases, including 896 with the root retained and 882 with the root omitted.
- Root retained: 3,878 minimum characters in both profiles, compared with 4,928 characters for a fixed-frame zero-jump prefix followed by individually listing all other points (21.31% fewer characters). This is an internal grammar baseline, not conventional chord notation.
- All fixed frames: conservative total 9,499; experimental total 9,401 (98 one-character improvements, all in root-omitted cases). This is why the optional syntax is kept separate.
- Free starting point and direction, with the starting point sounding: 359 characters over 127 sets (mean 2.827). Counts: 7 of length 1, 36 of length 2, 56 of length 3, 28 of length 4. The maximum is four, in both profiles. Allowing an absent starting point does not improve these minima.
- A plain sorted point list costs 448 characters on the same 127 sets. The optimized grammar totals 359 (19.87% fewer overall), winning in 57 sets, tying in 42, losing in 28. The direct list has no distinguished root or construction history, so this is only a pitch-set compression control, not an equal-provenance test or a universal conventional-notation comparison.
- These numbers are exhaustive for the defined finite problem, not weighted by real musical frequency. The free-root result must not be applied when the author's starting point or direction is required. No claim of universal compression or of faster learning.

## Lean scope and verification

`MusicalCoordinates/MinimumChordEncoding.lean` imports the verified v0.34 module. It adds a typed seven-bit mask, a weighted edit cost, the directed triangle inequality, a lower bound for every edit path, a constructive exact-cost witness by finite-set induction, a minimum-completion theorem, and a generic certificate for choosing the minimum among expandable prefixes. These are proof candidates pending actual Lean compilation. The theorem concerns the typed edit model; the finite surface-grammar enumeration and parser are checked in Python, not machine-proved in Lean. The actual v0.34 Python source was not recovered; this is a deliberately separate pitch-class experiment derived from the documented grammar and available Lean module. No existing Lean definitions are modified. No website HTML or JavaScript is modified.

## Next research milestone

After GitHub verification, consolidate chromatic and registered selection: distinguish cyclic point address, unwrapped directed distance, exact octave, voice occurrence and construction provenance. Develop a separate minimum-cost problem for exact registered multisets and full-information targets; do not assume the four-character result transfers to them. Then measure rule complexity and actual musical passage workloads before integrating the website.
