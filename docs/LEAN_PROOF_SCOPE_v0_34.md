# v0.34 Lean proof audit — do not overclaim

Module: `MusicalCoordinates/CanonicalChordModifications.lean`

New proof candidates, awaiting GitHub Actions:

1. Forward-point stacking is definitionally identical to the already-verified v0.31 regular stack.
2. Direction reversal is subtracting continental steps; going forward then backward by the same step returns to the same seven-point address.
3. Explicit Sol-point examples produce `Sol–Mi–Do–La` going counterclockwise, and deleting relative ±4 produces the correct three-point subsequences.
4. The specific `x3-4` and `x16` sounding-point constructions coincide in both clockwise and reverse directions.
5. Reframing the collection changes the absolute pitch classes by the declared transposition for *any* point sequence, independent of stack direction.
6. Moving a typed relative voice's octave does not change its fixed continental address; a list-map replacement does not change the number of voices; explicit duplication increases the count by exactly one.
7. Authored base method and change-operation list are typed, so different instructions can remain distinct even if their sounding projection coincides.

**NOT proved by these Lean theorems:**

- The Python parser's full string-language injectivity, or lack of unknown ambiguous strings.
- The full Python program's validity preconditions, especially ambiguity after duplication.
- Global minimality across every imaginable chord spelling; the encoder enumerates a finite declared *normal form* and the Python suite checks it.
- Musical cognition, actual composition intent, or superiority to the best possible conventional or numerical system.
- Historical Excel `034` interpretations, ocean-root edits, or complete extended registered-note selectors.
- No theorem uses `sorry`; run Lean and report any compiler diagnostics before calling it verified.

The GitHub action is the authoritative Lean compilation gate; the local container does not provide the Lean compiler.
