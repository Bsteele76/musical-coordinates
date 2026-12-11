# Research v0.34 — Local QA

- Python: **672 unittest cases executed, 671 passed, one intentional historical skip, zero failures** (`python -m unittest discover -s tests -q`), measured in the assembled historical v0.33 regression tree with all historical fixture JSON results retained.
- New v0.34 test file: **53 tests**. All passed.
- Bounded chord-encoding experiment: **16,800 valid authored constructions** verified with the new parser and typed musical decoder; all passed full source serialization and ordered-relative-register equivalence after compact spelling.
- Valid encodings shortened: **2,184**; tied: **14,616**.
- Source spelling characters: **79,296**; canonical normal-form characters: **76,272**; savings: **3,024** (3.81% of defined authored sample; not universal).
- Shared-context passage: **84** context/home combinations verified, clock and home printed once per passage; authored 2205 and compact 1869 chars (defined synthetic 6-chord sequence).
- Test coverage includes `x3-4 ≡ x16` and `-x3-4 ≡ -x16` in ordered relative sound, but distinct construction provenance; a changed octave versus a doubled voice is **not** equivalent.
- Bounded normal-form minimization independently checked on target subsets of seven addresses for both directions and preserved ordered voice sequences.
- No changes to old source imports except adding the new v0.34 module in `MusicalCoordinates.lean`. No changes to legacy benchmark code, public website, app, or user's Git repository metadata.
- Python source syntax checked. Results are generated from executable benchmark code, not made up.
- **Lean compilation unavailable locally; v0.34 proofs are candidates until GitHub Actions.** Also verify the v0.33 dependency if not already green.
- The historical `034` grammar, root-ocean editing, semitone accidental syntax, full extensions beyond 7-point tone selectors, exact timing and human-efficiency results remain unverified/out of scope.

## Reproduce

```bash
python -m unittest discover -s tests -q
python -m benchmark.canonical_chord_grammar_v0_34
```

The first command assumes execution from an existing fully populated research checkout with the historical fixtures. This release ZIP is an incremental patch, **not** a complete standalone checkout.
