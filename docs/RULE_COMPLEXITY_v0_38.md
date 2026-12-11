# Musical Coordinates v0.38 — Rule complexity and information cost

## Scope and fair comparison

This study extends the v0.37 verified regular-stack model. It compares regular forward triads and sevenths, not chromatic or modified chords, arbitrary voicings, or authored construction histories. The target is the fixed continental root, distinct sounding pitch classes, collection, and modal home. Every profile receives the identical shared header `clock:home`. There are 12 collections × 7 homes = 84 contexts, each containing all seven roots and both chord sizes (14 chords), or 1,176 chord events per profile. Headers and spaces count in section totals. No trailing line breaks or file-level overhead are charged. This is a uniformly weighted synthetic census, not a music corpus or estimate of typical usage. Absolute symbols use canonical sharp pitch-class spelling rather than context-dependent enharmonic orthography. Roman tokens use an explicitly declared ASCII dialect, relative to either the home or fixed parent collection. The study does not claim that these spellings are universally shortest or that these are the only ways to use Roman symbols.

The seven profiles are:

- Musical Coordinates: `idpyxan`, with default triad and suffix `3` for three stacking jumps (seventh).
- Fixed numeric: same architecture and defaults, digits 1–7 in place of letters.
- Home numeric: digits 1–7 relative to modal home, same default and jump suffix. This is an optimized contextual control, not a claim about a single standard Nashville dialect.
- Absolute quality symbol: canonical absolute root with ``, `m`, `dim`, `maj7`, `m7`, `7`, `m7b5` suffixes.
- Home Roman: uppercase/lowercase Roman degree relative to home; explicit `o`, `maj7`, `7`, `7b5` when required, as defined in the code.
- Fixed Roman: same explicit quality vocabulary, fixed collection degree.
- Absolute-root stack: absolute pitch-class root, same default triad and jump suffix as Musical Coordinates. This is an experimental contextual control; `G3` means G-root with three jumps, not an octave or a conventional chord symbol. It ensures absolute roots also get a derived-quality option.

All seven decoders recover the same target in the allowed workload. Each absolute-root token is mapped back to a fixed point under the shared collection. The v0.38 coordinate decoder calls the actual v0.37 Python parser; other profiles use independent template or map decoding. The independent pitch reference is the v0.37 interval-walk implementation.

## Structural derivation, not human learning scores

Let L be the registered seven-point lift from v0.37. The ordered root-relative interval signature of a regular stack is `L(r+2k)-L(r)` for k=0,...,j. The shared map and one stacking operation generate all seven triads and all seven sevenths.

| Permanent root | Triad signature | Seventh signature |
|---|---|---|
| Do | 0,4,7 | 0,4,7,11 |
| Re | 0,3,7 | 0,3,7,10 |
| Mi | 0,3,7 | 0,3,7,10 |
| Fa | 0,4,7 | 0,4,7,11 |
| Sol | 0,4,7 | 0,4,7,10 |
| La | 0,3,7 | 0,3,7,10 |
| Ti | 0,3,6 | 0,3,6,10 |

A literal quality-template decoder for this workload contains 3 triad templates and 4 seventh templates, 18 nonzero interval entries, and 14 root/family assignments if those assignments are stored explicitly. A map-derived decoder uses the shared seven-point map, one stacking operation schema, and two family parameters (2 and 3). This inventory is not a comparison of total grammar sizes or a count of independent concepts a musician must memorize: address alphabets, context handling, syntax, and rule dependencies also matter. The tables themselves are derivable from the map for *any* notation. Conventional musicians may derive qualities, and the fixed numeric, home numeric, and absolute-root stack controls explicitly use the same generative rule. No universal minimum-description-length or educational claim is made.

## Character census and transformation cost

| Profile | Chord characters | With shared headers and separators | Changed tokens under active transposition | Changed tokens under home change |
|---|---:|---:|---:|---:|
| Coordinate | 1764 | 3213 | 0 | 0 |
| Fixed numeric | 1764 | 3213 | 0 | 0 |
| Home numeric | 1764 | 3213 | 0 | 7056 |
| Absolute quality symbol | 3766 | 5215 | 12936 | 0 |
| Home Roman | 3696 | 5145 | 0 | 7056 |
| Fixed Roman | 3696 | 5145 | 0 | 0 |
| Absolute-root stack | 2254 | 3703 | 12936 | 0 |

Each profile gets 1,449 identical header/separator characters. For each original event we test eleven nonidentity collection transpositions with root and home preserved, and six nonidentity home changes at fixed collection and fixed sounding pitches. Counts are 12,936 and 7,056 potential chord-token changes per profile, respectively. Changes to shared header fields are required for all profiles and excluded from these *token* change counts. Counts are string changes, not CPU runtime, cognitive effort, or edits to individual characters. A passive collection reframe at fixed absolute pitches is a separate operation and is not benchmarked here: the new collection may not contain every sounding tone.

The result isolates two distinct properties: deriving quality from a shared landscape can reduce explicit symbol length in this workload; fixed collection addresses remain stable under both active transposition and a modal-home change. Neither property is exclusive to the letter alphabet. Fixed numeric ties the coordinates on every metric. Home numeric ties length and transposition invariance but changes under home shifts. Fixed Roman also retains fixed addresses. The absolute-root stack control shares the generative rule but changes tokens under transposition. We do not compare an explicit coordinate construction to an implicitly defined competing chord without giving the coordinate side equivalent defaults.

## Conditional context recovery

An absolute quality symbol can constrain or even identify a parent collection if we assume it is a regular diatonic triad/seventh in the tested map. Across 84 unique absolute tokens, 36 fit exactly one collection, 12 fit two, and 36 fit three. In collection clock terms, `G` fits C (4), D (6), or G (11); `G7` fits C (4) only. Each still permits all seven independent modal homes. `Am` fits C (4), F (9), or G (11); `Bm7b5` fits C (4) only. Outside the restricted assumption (e.g. borrowed chords, chromatic alterations), these inference bounds do not apply. No general claim that absolute chord symbols lack contextual information is justified. Conversely, an unframed coordinate token does not give absolute pitches. The equal-header census therefore measures explicit, unambiguous declared information, not optimal conditional inference from musical passages.

## Lean formal scope

`RuleComplexity.lean` states the finite seven-root triad/seventh template identities, anchor-independent interval differences, home-relative address inversion and injectivity in home, fixed-degree home invariance, and the nonidentity absolute-root rotation property. The formal results concern these definitions. The Python text encoders, choice of ASCII dialect, character counts, decoder equivalence, and context histogram are computational experiments, not Lean-certified parser theorems. Lean compilation must be confirmed in GitHub Actions; no claim of a proof of learning speed or universal superiority.

## Next research stage

Real passage experiments: matched-information melody/chord passages, transformations with declared chromatic escape rules, and independently specified evaluation targets. Keep the application separate until the mathematical grammar and test corpus stabilize.
