# Research v0.37 — Chromatic and registered construction mathematics

## Prerequisite and intent

Build on v0.36, verified in GitHub Actions at commit `ed63615` (user-provided screenshot). The v0.34 clockwise repair remains intact. No website or prior source module is replaced except the root import aggregator. The new module formalizes the integer lift and basic voice operations and the mathematical lower bound for a separable normal form. The new Python parser is a distinct **experimental registered profile**; the v0.36 cyclic grammar and its character-count results are not revised.

## 1. Three independent quantities

Let `r` be the fixed zero-based continental coordinate (Do=0, Sol=4). Let `s` be the direction (+1 clockwise, -1 counterclockwise), and `d` the nonnegative UNWRAPPED continental distance measured in that direction. The offsets of a regular stack are 0,2,4,...,2j (j=0..6). Let `A` be an integer pitch anchor for Do of the declared collection. The anchor is allowed outside the MIDI range in the mathematical model.

Define `L(n) = 12 floor(n/7) + [0,2,4,5,7,9,11][n mod 7]` with Euclidean remainder 0..6. The pitch of a typed voice is:

`P(A,r,s,d,c,q) = A + L(r+s*d) + c + 12*q`.

Here `c` is a signed chromatic SEMITONE alteration, not another continental step; `q` is an octave displacement. An alteration of +1 always raises pitch by one semitone, even in a reverse construction. A modal-home change does not change the permanent point or this pitch function. A collection transposition shifts the anchor by the signed transposition interval, without resetting register at the 12-clock boundary. MIDI rendering may reject pitches outside 0..127 rather than clamp them.

`L(n+7)=L(n)+12`. Hence clockwise offsets d and d+7 differ by +12 semitones; reverse offsets differ by -12. Their pitch classes coincide, but their registered addresses differ. This is why cyclic address 3 cannot stand for registered distance 10. The five ocean classes relative to Do are 1,3,6,8,10; +/-1 from a continental address can reach all five (not every such shift reaches an ocean). The current profile permits chromatic additions and alterations via continental addresses, not independent ocean-root stacks.

## 2. Proposed registered surface profile (not recovered Excel shorthand)

Root letters `i d p y x a n` are unchanged. A bare letter is a default triad; a leading minus reverses construction; an explicit jump count 0..6 or a `>` endpoint precedes any modifier. Offsets 0..9 use one digit; offsets 10..12 use brackets `[10]`, `[11]`, `[12]` so adjoining additions are never confused with a compound distance. Range prefixes determine 0..6 jumps as in v0.31. The implicit-triad deletion shorthand investigated in v0.36 is not enabled in this registered profile. The old profile is unchanged.

A modifier consists of an optional operation sign, a distance, an optional occurrence selector, an optional chromatic shift, and an optional octave shift. A bare distance adds a natural voice if absent; on an existing voice a bare distance with no shifts is rejected (redundant). A minus deletes an existing selected voice. A bare distance with `~+1`, `~-1`, `~+2`, or `~-2` and/or `^1`, `^-1`, etc. shifts the selected existing voice in place; if absent, it adds a new voice with those adjustments. A leading plus before the modifier distance duplicates an existing selected voice and applies shifts to the copy, preserving the original. A plus in a chromatic or octave sign is not a duplication. One-token octave magnitude is 1..4; repeated shifts can accumulate. `#1`, `#2`, ... select the 1-based occurrence among currently surviving voices at that exact address; bracket multi-digit selectors, e.g. `#[10]`. The selector is only necessary when multiple voices share an address. A duplicate without a shift is an intentional unison. Invalid, absent or ambiguous selections are rejected. Ordered edit history is retained; optimizing is a separate explicit operation.

Examples at clock 4 with Do=MIDI 48 (C3):

| Expression | Registered result | Explanation |
|---|---|---|
| `x3` | G3 B3 D4 F4 | regular Sol seventh |
| `-x3` | G3 E3 C3 A2 | reverse construction |
| `x3-4` | G3 B3 F4 | omit distance 4 |
| `x16` | G3 B3 F4 | build short and add distance 6 |
| `a22~+1` | A3 C#4 E4 | raise Do one chromatic semitone |
| `x32^1` | G3 B4 D4 F4 | move existing Ti one octave |
| `x3+2^1` | G3 B3 D4 F4 B4 | duplicate existing Ti an octave above |
| `x3+2^1-2#1` | G3 D4 F4 B4 | omit original Ti occurrence only |
| `x6-[10]` | G3 B3 D4 F4 A4 E5 | remove compound distance 10 (C5) |

## 3. Minimum cost: precisely matched information

The optimization contract is a nonempty set of typed voices, unique by **unwrapped** address, with fixed root and direction, each target's chromatic adjustment in -2..2 and octave adjustment in -4..4. Output order, exact edit history and duplicates at one address are deliberately outside this optimization contract. The model and parser do handle duplicates. Both baseline and optimized expressions preserve the same full typed set, and both use the same grammar, anchor and root/direction. No conventional chord label or Roman numeral is being compared. The baseline is the zero-jump prefix, with omissions/additions/modifiers as needed (even the root can be omitted). The optimizer competes over all explicit stack prefixes, plus the terminal default triad. Modal-range prefixes are one character longer than the equivalent explicit stack prefix, so cannot improve this contract. The terminal default cannot take edits in this profile.

For a fixed seed, each address can be handled independently: keep if equal; delete if surplus; add if missing; shift if different. For an altered existing voice the alternative is delete then add, which incurs extra characters. The independent normal-form costs add, so summing local minima gives a lower bound and a construction that attains it. Lean proves the abstract two-choice separability result, not the completeness of the parser or a lower bound for unrestricted histories. Python checks the formula against exhaustive Cartesian enumeration of the allowed local alternatives for every candidate prefix. No unrestricted optimality, exact MIDI-multiset optimality allowing arbitrary source changes, duplicate optimization, or author-provenance compression claim is made.

Synthetic census: 127 nonempty subsets of seven lifted stack addresses under four modifier profiles (plain, chromatic, octave, combined), plus 13 single-address targets, for 521 typed targets (profile cases, not necessarily distinct mathematical sets) × 14 root/direction frames = 7,294 cases. Baseline 123,529 ASCII characters; optimized 116,837; 2,366 shorter, 4,928 tied, zero longer. Reduction 5.41735%. Brackets and modifier signs are counted. This measures an internal grammar optimization only. It does not establish superiority to traditional notation or learning performance.

## 4. Formal verification scope

New Lean module: `MusicalCoordinates/ChromaticRegisteredConstruction.lean`. Theorem candidates cover the octave-periodic lift, compound distance in both directions, chromatic and octave shift arithmetic, pitch-class invariance under octave shifts, nonzero registered octave changes, active transposition, occurrence replacement length versus duplication, and a separable minimum-cost lower bound with an attaining choice. The root module imports it. The existing v0.34 and v0.36 definitions are preserved. New Python tests independently compare the lift with a repeating interval walk, compare the registered projection with the actual v0.36 implementation, exercise all 12 collections and 7 modal homes, all ocean classes, selectors and duplicate cases, and the finite optimizer. Formal proof of all surface string rules, arbitrary-history optimality, independently chosen ocean roots and historical workbook shorthand remain open.

Lean 4.36.0 / Mathlib compilation is pending GitHub Actions; Lean is not available locally. Only the new suite and v0.36 Python suite were run locally, not every historical module. Future comparison against alternative notation requires identical information contracts, shared context, and equivalent shorthand permissions.
