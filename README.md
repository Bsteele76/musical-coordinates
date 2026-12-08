# Musical Coordinates

**Public repository candidate v0.5.2** | Lean 4 + Python | **Early-stage research; not peer-reviewed**

Musical Coordinates is a mathematical and software framework for representing music through explicit **points, signed distances, and declared reference frames**. It distinguishes a twelve-pitch chromatic (star) frame, a seven-point solfa frame, and a five-point pentatonic frame, with auxiliary addresses for all twelve pitch classes. The collection origin and modal center are independently selectable.

Two guiding design principles are **"Don't ordinalize; coordinatize"** and **"Once you know the landscape, don't triangulate."** This proposal studies operational and notation costs for specific tasks; it does not assert that conventional musical systems are universally inefficient.

## Evidence and scope

- **Lean proof modules:** `MusicalCoordinates/` contains signed-distance algebra, reference-frame invariance, pitch-address coverage, the six-tick ocean/pentatonic identity, conditional cost formulas, and finite chord-census arithmetic. The full six-module development project compiled on GitHub Actions in its **private research repository** at commit `93fd76c` (the `v0.5.1` tag), as documented by the owner's workflow screenshots. Subsequent documentation/licensing edits also passed the private CI. **This clean repository must be tested independently before public publication.**
- **168 synthetic chord cases:** The declared input and encoding conventions yield totals of **540** (absolute quality), **468** (relative quality), **408** (absolute stack), **336** (relative stack), and **444** (defined Roman baseline) characters. In this bounded corpus, relative stack saves 204/540 = **37.78%** against the specified absolute-quality baseline, and is shorter in 104 cases, tied in 44, longer in 20. This is a defined corpus comparison, **not a universal minimum-length theorem**.
- **Operations:** Literal inclusive-ordinal chaining has `n−1` endpoint corrections for `n` segments; direct signed composition has zero. Optimized conventional software can also use signed distances. A materialized absolute transcription across 12 keys adds `24×11=264` source-label occurrences for 24 events; relative or deferred-transposition workflows also avoid those source rewrites.
- **Pentatonic:** For `S7 = {0,2,4,5,7,9,11}`, oceans `O7 = {1,3,6,8,10}`, and `P5 = {0,2,4,7,9}`, the set identity **`O7 + 6 = P5` (mod 12)** holds. The six-tick pivot is a coordinate relationship, not a proven cognitive or universal runtime advantage.

## Build and reproduce

The project declares Lean 4 `v4.36.0` and Mathlib `v4.36.0` (see `lean-toolchain` and `lakefile.toml`). In a terminal at the repository root:

```bash
lake update
lake exe cache get
lake build
python3 tests/check_proof_holes.py
python3 -m unittest discover -s baseline_v0_2/reference -p 'test_*.py' -v
python3 baseline_v0_2/reference/exhaustive_report.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 benchmark/measure.py
```

The workflow [`.github/workflows/verify.yml`](.github/workflows/verify.yml) automatically performs the Lean build and both unittest suites. This public candidate **repairs an issue in the original archive:** `tests/test_efficiency_formal_v0_5.py` and `benchmark/export_chord_census_lean.py` are now in the directories expected by imports and CI, so the v0.5 Python checks are discoverable. The six existing Lean modules are byte-for-byte unchanged.

The generated Lean census can be checked against the CSV without changing files:

```bash
python3 -m unittest discover -s tests -p "test_efficiency_formal_v0_5.py" -v
```

## Research documents

- [v0.4 working paper (PDF)](paper/Musical_Coordinates_Verified_Foundation_and_Efficiency_v0_4.pdf) and [editable Markdown](paper/Musical_Coordinates_Verified_Foundation_and_Efficiency_v0_4.md) — written **before** the v0.5.1 cost proofs; retained as a historical working paper.
- [v0.2 mathematical specification](docs/SPECIFICATION_v0_2.md) — historical specification with some intentionally unresolved conventions.
- [Proof and comparator boundaries](docs/V0_5_PROOF_BOUNDARIES.md) and [formal-language scope](docs/FORMAL_BOUNDARY.md).
- [Data provenance and limits](docs/DATA_PROVENANCE.md) and [verification provenance](docs/VERIFICATION_HISTORY.md).

## Licensing

The **original software source and software-use documentation** are provided under the [MIT License](LICENSE), copyright © 2026 **Bsteele76**. See [LICENSING.md](LICENSING.md) for the exact scope. Research manuscripts, tables, datasets, and independently authored music remain under separately reserved rights unless an individual file says otherwise. Third-party dependencies are not relicensed by this repository. Public visibility is not equivalent to a general redistribution license for non-code materials.

## Boundaries and future research

The formal proofs check precise mathematical statements in their source definitions. They do **not** demonstrate a general speed-up for musicians, educational outcomes, all chord vocabularies, exact expressive intent, or arbitrary voicing and timing. Future work includes typed parser/decoder semantics at equivalent information levels, benchmark methods with full parity, and user-approved rules for movement starting at auxiliary pentatonic sand addresses.

See [PUBLICATION_STATUS.md](PUBLICATION_STATUS.md) before changing the repository's visibility.
