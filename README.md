# Musical Coordinates

<!-- MC-RESEARCH-V049-START -->
## Featured research paper — v0.49

### [Read the Plain-English Research Paper →](https://bsteele76.github.io/musical-coordinates/research/paper/)

**Is there a more efficient way to represent music?** Start with the accessible explanation of the architectural argument, measured results and limitations. No programming or advanced mathematics required.

[Download PDF](https://bsteele76.github.io/musical-coordinates/research/paper/musical-coordinates-research.pdf) · **[Open the research hub](https://bsteele76.github.io/musical-coordinates/research/)** · [Interactive musical labs](https://bsteele76.github.io/musical-coordinates/) · [GitHub Actions](https://github.com/Bsteele76/musical-coordinates/actions)

| Resource | Start here |
|---|---|
| Plain-English explanation | [Read paper](https://bsteele76.github.io/musical-coordinates/research/paper/) · [Markdown](docs/PLAIN_ENGLISH_THESIS_v0_49.md) |
| Consolidated mathematical argument | [Read the thesis](docs/CONSOLIDATED_THESIS_v0_49.md) |
| Exact theorem inventory | [Browse statements](docs/THEOREM_INVENTORY_v0_49.md) · [CSV](results/theorem_inventory_v0_49.csv) |
| Quantitative results | [Evidence and limitations](docs/QUANTITATIVE_EVIDENCE_v0_49.md) · [Audit JSON](results/consolidation_audit_v0_49.json) |
| Formal proof | [Architectural dominance](MusicalCoordinates/ArchitecturalDominance.lean) · [Adversarial audit](MusicalCoordinates/AdversarialAudit.lean) |
| Reproduction | [Source manifest](results/source_manifest_v0_49.json) · [Audit script](benchmark/consolidation_audit_v0_49.py) |

The three-stage argument isolates ordinalization, isolates unnecessary reference-frame coupling, then investigates compensating synergy. The v0.49 inventory covers 198 core declarations (251 indexed in 15 recovered modules). The matched optimized v0.48 census used 16.43% fewer modeled logical units across 2,914 workloads, with 1,613 improvements, 1,301 ties and no higher-cost cases. These are conditional results, not universal superiority or measured human learning. Historical adoption costs are separate and deferred.

Verified research snapshot: [`432560f`](https://github.com/Bsteele76/musical-coordinates/commit/432560f). The material below is the earlier project overview; older version and verification references are historical, not the current research status.
<!-- MC-RESEARCH-V049-END -->



**Public research project** | Lean 4 + Python | Interactive v0.6 teaching prototype | **Early-stage research; not peer-reviewed**

### Try the interactive demonstration

**[Launch Musical Coordinates — Interactive Website](https://bsteele76.github.io/musical-coordinates/)**

Six guided chapters let you rotate a twelve-position collection clock, separate the collection origin from the modal center, construct chords using point-and-distance instructions, explore the six-tick pentatonic pivot, and inspect measured costs and proof boundaries.

- [Interactive website](https://bsteele76.github.io/musical-coordinates/) — for musicians and teachers; no installation required.
- [Source of the demonstration](docs/index.html) — self-contained prototype HTML.
- [Lean + Python verification status](https://github.com/Bsteele76/musical-coordinates/actions/workflows/verify.yml) — check the **latest** build and tests.
- [Formal proof source](MusicalCoordinates/) — for mathematicians and developers.

**Start here:** In the live demo, choose clock position **4 · C**, try chord **`62`** (La–Do–Mi in the C collection), then switch to the pentatonic chapter and examine the **4 → 10** six-tick pivot. The pentatonic pivot preserves a specified *set* of pitches under a change of coordinate frame; it does not establish a learning advantage.


Musical Coordinates is a mathematical and software framework for representing music through explicit **points, signed distances, and declared reference frames**. It distinguishes a twelve-pitch chromatic (star) frame, a seven-point solfa frame, and a five-point pentatonic frame, with auxiliary addresses for all twelve pitch classes. The collection origin and modal center are independently selectable.

Two guiding design principles are **"Don't ordinalize; coordinatize"** and **"Once you know the landscape, don't triangulate."** This proposal studies operational and notation costs for specific tasks; it does not assert that conventional musical systems are universally inefficient.

## Evidence and scope

- **Lean proof modules:** [`MusicalCoordinates/`](MusicalCoordinates/) contains signed-distance algebra, reference-frame invariance, pitch-address coverage, the six-tick ocean/pentatonic identity, conditional cost formulas, and finite chord-census arithmetic. **The clean public repository passed both Lean and Python checks at commit [`713b0d8`](https://github.com/Bsteele76/musical-coordinates/commit/713b0d8)**. The interactive website was subsequently deployed through GitHub Pages; the **website itself is not a Lean-verified theorem**. Consult the [latest Actions results](https://github.com/Bsteele76/musical-coordinates/actions) for the current state.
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

The workflow [`.github/workflows/verify.yml`](.github/workflows/verify.yml) automatically performs the Lean build and both unittest suites. The clean repository places `tests/test_efficiency_formal_v0_5.py` and `benchmark/export_chord_census_lean.py` in their intended directories so tests and imports are discoverable. The six original Lean proof modules were retained unchanged for the initial public verification.

The generated Lean census can be checked against the CSV without changing files:

```bash
python3 -m unittest discover -s tests -p "test_efficiency_formal_v0_5.py" -v
```

## Research documents

- [Live v0.6 interactive teaching demonstration](https://bsteele76.github.io/musical-coordinates/) — a separate prototype illustrating the proposed frame operations; it is not evidence that musicians learn faster.
- [v0.4 working paper (PDF)](paper/Musical_Coordinates_Verified_Foundation_and_Efficiency_v0_4.pdf) and [editable Markdown](paper/Musical_Coordinates_Verified_Foundation_and_Efficiency_v0_4.md) — written **before** the v0.5.1 cost proofs; retained as a historical working paper.
- [v0.2 mathematical specification](docs/SPECIFICATION_v0_2.md) — historical specification with some intentionally unresolved conventions.
- [Proof and comparator boundaries](docs/V0_5_PROOF_BOUNDARIES.md) and [formal-language scope](docs/FORMAL_BOUNDARY.md).
- [Data provenance and limits](docs/DATA_PROVENANCE.md) and [verification provenance](docs/VERIFICATION_HISTORY.md).

## Licensing

The **original software source and software-use documentation** are provided under the [MIT License](LICENSE), copyright © 2026 **Bsteele76**. See [LICENSING.md](LICENSING.md) for the exact scope. Research manuscripts, tables, datasets, and independently authored music remain under separately reserved rights unless an individual file says otherwise. Third-party dependencies are not relicensed by this repository. Public visibility is not equivalent to a general redistribution license for non-code materials.

## Boundaries and future research

The formal proofs check precise mathematical statements in their source definitions. They do **not** demonstrate a general speed-up for musicians, educational outcomes, all chord vocabularies, exact expressive intent, or arbitrary voicing and timing. Future work includes typed parser/decoder semantics at equivalent information levels, benchmark methods with full parity, and user-approved rules for movement starting at auxiliary pentatonic sand addresses.

See [PUBLICATION_STATUS.md](PUBLICATION_STATUS.md) for the initial publication audit and its historical limitations. The repository is now public; the audit document records an earlier stage.

## How to cite or discuss this project

Until a persistent archive or DOI is issued, link to this repository and identify the **specific Git commit** used. GitHub's passing checks establish what its Lean source proves under the stated definitions, not peer review or universal superiority over conventional notation.

**Feedback is welcome** on exact semantics, fair conventional comparisons, missing cases, and ways the visualization could better explain its assumptions. [Open an issue](https://github.com/Bsteele76/musical-coordinates/issues) with a concrete example or counterexample.
