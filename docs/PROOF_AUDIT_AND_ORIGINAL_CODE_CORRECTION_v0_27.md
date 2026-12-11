# Proof audit / Original-code correction — v0.27

## User-ratified seven original Greek-letter identifiers

`i=Ionian (Do)`; `d=Dorian (Re)`; `p=Phrygian (Mi)`; `y=Lydian (Fa)`; `x=Mixolydian (Sol)`; `a=Aeolian (La)`; `n=Locrian (Ti)`.

- `v` is not in the seven confirmed codes. Historical appearances of `v034` should **not be deleted** because we should retain the evidentiary audit trail; neither should they be described as proof of an authentic original symbol.
- The **letter-to-point mapping is confirmed**. How a mode letter functions inside `y034`, `i/y034` and `a#/y034` is **not fully determined** until `034`, slash, sharp and any frame changes are specified.
- Existing v0.26 `62`, `63`, `53`, `6/12`, `6/42` remain examples of **their stated prior hypothetical or documented rules**, not a validated general historical shorthand grammar.

## Audit: what a successful Lean CI run means

| Stage | Previously verified kind of claim | What it cannot show |
|---|---|---|
| v0.23 | Typed record packing preserves defined fields | That opaque original text has the intended construction semantics |
| v0.24 | Selected approved legacy text is not silently interpreted | That each original letter/slash/number was identified correctly |
| v0.25 | Lexical token reconstruction preserves characters | That tokens represent musical steps |
| v0.26 | Five defined constructions decode under their stated rules | That those rules cover historical spreadsheet code |
| **v0.27** | Proposed: frame completeness, reframe invariance, interval table, ocean starts and typed perspective non-injectivity | General superiority of notation, complete legacy decoder, real-world cognition |

Lean certifies the theorem **as formalized**, not that formal choices reflect an undocumented historical intention. This distinction is central to the methodology.

## Future semantic gate

Before coding the original `034`, record at least two concrete worked examples with collection, user-designated starting mode letter, each digit's exact counting rule, each resulting permanent point, any ocean and octave handling, and the final physical notes. Then write a Lean evaluator for *that documented grammar* and compare it against the same examples. Until then, treat opaque suffixes as opaque.
