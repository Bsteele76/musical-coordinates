# Scope and formal verification boundary

## Positive mathematical statements (proved only after Lean compilation)

1. Registered semitone point differences compose, reverse, and survive transposition.
2. The S7-ocean half-turn gives P5; +6 is the unique translation in the 12-class group; it works at all 12 origins and an additional +6 undoes it.
3. All twelve **valid enumerated** S7 addresses and all twelve valid enumerated P5 addresses map bijectively to the 12 pitch classes, with fixed point/inset enumeration derived from the v0.2 specification.
4. Origin transposition and selected mode center are independent of the fixed-address decoder.

Python exhaustively confirms the finite statements at all twelve origins. The registered-distance identities are algebraic identities over arbitrary integers, separately checked over a large bounded set in Python. Python tests **do not turn these into universally quantified Lean proofs**.

## Source-grounding and limitations

- Based on v0.2 `SPECIFICATION.md`, `SOURCE_AUDIT.md`, and `reference/model.py`, copied to `baseline_v0_2/`. No silent alteration of the user's solfa/pentatonic address tables.
- `PentatonicRotation.lean` proves a **set identity**, not ordered equivalence. The reindexing is in the Python tests; a typed Lean proof of the exact P5→pivoted-ocean permutation is planned as a further milestone.
- `Addresses.lean` uses an enumerated valid-address type instead of a fully generic record with validity proof, so the theorem does not yet establish the correctness of text parsing or allow user-specified arbitrary point/inset pairs.
- Sand-node movements, negative steps from auxiliaries, ocean-root chords, octave and guitar rendering remain unchanged/open from v0.2.
- The signed-distance theorem is an elementary and established integer-group identity; it is not in itself a demonstration that any teaching method is faster.
- No measured human learning speed or cognitive benefits are claimed. No blanket optimality or notation dominance is claimed.

## Certification checklist

- [x] Reopen source v0.2 specification and program for exact definitions.
- [x] Write a Lake project with an explicitly chosen Lean and Mathlib release tag.
- [x] Add four Lean source modules without `sorry`, `admit`, `axiom`, `unsafe` or `native_decide`.
- [x] Pass Python reference tests and independent finite cross-checks.
- [ ] **Run `lake build` successfully, in an actual Lean environment.**
- [ ] Commit resolved `lake-manifest.json` so exact dependency commits are captured.
- [ ] Review compiled proof goals and eliminate any unexpected new axioms/warnings.
- [ ] Record a passing GitHub Actions run and release commit hash.

A green CI build would clear the first outstanding item; it would not automatically resolve the remaining design or educational claims.
