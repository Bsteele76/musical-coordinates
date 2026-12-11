# Musical Coordinates — Research v0.25: Chord-code surface grammar and ambiguity audit

**Status:** New Python source and tests pass locally. `LegacySurfaceGrammar.lean` is a **Lean proof candidate** pending GitHub Actions verification. This is not a claim that the author's full historical chord-code language has been decoded.

## Research question

Can the raw syntax of the original chord labels be preserved, inspected, and transported **without attributing musical meanings that the author has not defined**? Can `collection:home` frame fields be distinguished from historical chord-code text without accidental conversion?

**Answer for the implemented bounded model:** Yes. v0.25 supplies a lossless syntax scanner, a strict frame-field grammar, canonical lexical transport, a source-gated semantic decoder, and a review worksheet. It does **not** provide a verified semantic parser for `y034`, `v034`, `a#/y034`, `i/y034`, `i/v034`, or `4:4034`.

## 1. Definitions and scope

Two separate input fields are modeled:

- **Frame field:** `collection:home`, with the collection an integer 1–12 and modal home 1–7, no leading zeros or spacing. E.g. `4:6` and `9:4`. Exact valid pairs: 12 × 7 = 84. A frame provides the analytical reference; it does not specify a sounding chord.
- **Chord code field:** an author-authored literal string. A code is *not* automatically reinterpreted as a frame, even if it contains a colon. Meaning is assigned only through documented source-approved rules.

`62` is the one previously documented chord construction: root point 6 (La), followed by two regular +2-point jumps, giving La–Do–Mi, or A–C–E in collection 4. A `6:2` frame is a different statement. The v0.24 typed decoder remains authoritative for the confirmed case.

## 2. Lexical grammar (not a musical grammar)

The scanning algorithm assigns **maximal runs** of ASCII letters, ASCII digits, whitespace, and other characters, and **individual separator tokens** for `/`, `:`, and sharp glyphs (`#` or `♯`). Each token stores its original raw text and code-point start/end offsets. The scanner preserves exact case, spaces, symbols, punctuation, Unicode, and empty strings. It never silently normalizes enharmonic spellings or punctuation.

| Historical input | Purely lexical tokenization | Meaning status |
|---|---|---|
| `62` | `digits("62")` | **Confirmed:** La + two regular jumps |
| `y034` | `letters("y"), digits("034")` | Undecoded |
| `a#/y034` | `letters("a"), sharp("#"), slash("/"), letters("y"), digits("034")` | Undecoded |
| `v034` | `letters("v"), digits("034")` | Undecoded |
| `i/v034` | `letters("i"), slash("/"), letters("v"), digits("034")` | Undecoded |
| `i/y034` | `letters("i"), slash("/"), letters("y"), digits("034")` | Undecoded |
| `4:4034` | `digits("4"), colon(":"), digits("4034")` | Undecoded; not a valid frame |

**Critical boundary:** There is no evidence yet that `034` denotes degrees 0, 3, and 4; that `y`, `v`, or `i` is a construction source; that `a#` is a pitch/alteration; or that `/` signifies a slash bass, division, nesting, or precedence. A visible `#` is classified only as a *character*, not an inferred alteration operation. Likewise the `4:` prefix inside `4:4034` has no demonstrated frame semantics.

## 3. Information-preserving transport

A canonical JSON packet has three elements: `["MC25S", fieldKind, [[tokenKind, tokenText],...]]`. An illustrative packet for `y034` is:

```json
["MC25S","chord",[["letters","y"],["digits","034"]]]
```

The decoder rejects mutated kinds, split maximal runs, malformed packets, noncanonical whitespace, and inputs beyond the inherited v0.24 200-code-point label limit. A token packet is **not** a compact notation proposal and its length is **not** compared to traditional chord symbols. It exists to preserve and inspect source spelling.

The paired Python functions `review → encode → decode → render` preserve the original spelling and its declared field type. The meanings still come from v0.24's strict evidence gate; only `62` produces a v0.23 typed chord. The new lexical layer does not overwrite a verified existing chord's note identities, bass, construction or MIDI registers.

## 4. Formal Lean properties and limitations

`MusicalCoordinates/LegacySurfaceGrammar.lean` represents a character as a pair of the original `Char` and a purely descriptive character class. It proposes proofs that:

1. Lexical classification followed by extraction returns exactly the original character sequence.
2. Lexical classification is injective, so source strings cannot collapse into one label sequence.
3. The v0.24 semantic gate still renders the source spelling unchanged.
4. Attaching lexical metadata to an existing v0.23 full chord and removing it leaves the **entire chord** identical; notably registered notes, bass address, and construction remain unchanged.

**Proof boundary:** The Lean theorems do not compile the Python parser, prove its UTF-8 JSON behavior, or establish any as-yet-unknown semantic rule. The Lean classifier is a simpler *per-character* model; the Python implementation groups token runs. Their correspondence is finite-tested, not formally proved across programming languages.

## 5. Test evidence

- Seven historical code spellings: **1 confirmed**, **6 undecoded**.
- All **84** `collection:home` frame pairs recognized when entered in a frame field.
- **588** historical-code × frame-context checks preserve the evidence gate.
- **4,000** deterministic generated strings tested for tokenization and canonical encode/decode round trips, including Unicode and punctuation.
- **26 new Python tests passed** locally.
- Full available regression suite: **190 discovered; 189 passed; 1 intentional skip; 0 failures**. The skipped test is pre-existing.

All these are implementation and finite-property tests, not a representative musical corpus or evidence that the notation improves learning or compression.

## 6. Required next step — obtain the author's codebook

The included `docs/CHORD_SYMBOL_RULE_REVIEW_v0_25.csv` is designed for author review. To extend the semantic decoder, we need **the author's actual rule** for each unresolved component and at least one worked example with exact pitches and declared collection/home (plus bass, drops and voice-leading details if encoded). Specifically resolve: `y`, `v`, `i`, `a#`, `034`, `4034`, `/` and its precedence, and the possible difference between a modal source and a chord-root token.

Do not promote a lexical guess to a confirmed construction merely because its sounding pitch classes resemble a known chord. Two authored constructions can sound identical while carrying different instructions, as demonstrated in v0.23.

## 7. Reproduce

After copying the update to the existing repository root:

```bash
python3 -m benchmark.legacy_surface_grammar_v0_25 > results/legacy_surface_grammar_v0_25.json
python3 -m unittest discover -s tests -p 'test_legacy_surface_grammar_v0_25.py' -v
python3 -m unittest discover -s tests -p 'test_*.py' -v
lake build
```

`lake build` will certify the new Lean candidate on GitHub if it passes. This research update leaves the separately published browser application v1.0.0 unchanged.
