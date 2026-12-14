# Architectural necessity and equivalent encodings — v0.78

## Research position
This follows v0.77 (verified commit 6d88675), and advances Stage IV of the intrinsic thesis. Stages I–III investigated ordinalization, unnecessary coupling of reference frames, their interaction and compensatory mechanisms. Stage IV asks whether an invariant generative pitch geography requires equivalent semantic corrections, even if historical notation remains visible. Later stages will quantify task sufficiency, selective views and cross-task integration. The three comparative strategies are reconciliation, cached lookup, and geometrical navigation; all may exploit caching. The proposed generative memory palace is a pedagogical hypothesis, not an established result about musicians.

## 1. Contract and necessity argument
We distinguish three claims:

1. A **stable, discriminating local identity** is invariant under changes to modal home and collection anchor. For arbitrary key K(p,h,a), invariance under each independent change implies K(p,h,a)=K(p,0,0) (or use any common admissible reference). If p→K(p,0,0) is injective, equality of keys is equivalent to equality of permanent points. Thus such a key is a re-encoding of permanent point identity. This is a general factorization theorem, not a claim that every musical operation requires a permanent key.
2. **Independent semantic frame readouts** require sufficient information to distinguish relative point, home and absolute alignment when the task contract asks for them. An arbitrary encoding supporting all three readouts recovers their tuple. A collision with different required outputs is an impossibility witness for a deterministic decoder. The encoding need not physically store three fields, two literal planes, or any particular symbols. Lossless encodings can transport the same semantic updates. A fixed home or anchor supplied as retained context counts as information, not an absent field.
3. **Direct additive signed distance** with d(p,q)+d(q,r)=d(p,r) implies d(p,q)=d(0,q)-d(0,p). With origin calibration d(0,p)=p on the registered integer line, d(p,q)=q-p. Conventional inclusive labels may encode those distances exactly; their raw positive inclusive values do not compose by ordinary addition. A transported composition law is legitimate and does not prove higher human cost. Circular pitch-class distances and diatonic step units are distinct contracts.

Together these show necessity of the specified semantic properties, not necessity of a unique drawing, syntax or storage format. They do not show that a conventional musician cannot visualize geography or that both corrections are independently necessary for every restricted task. A representation can expose an invariant local point while storing its absolute pitch instead of an explicit anchor, and recover the latter as needed. This is an equivalent semantic distinction, not evidence of a mandatory separate stored field.

## 2. Matched four-architecture comparison
Finite state (p,h,a): diatonic index p in 0..6, home h in 0..6, chromatic anchor a in 0..11 (C=0 for internal arithmetic, not the A=1 clock). Standard offsets D=(0,2,4,5,7,9,11); degree n=(p-h) mod 7 +1; star s=(a+D[p]) mod 12. Register, time and voices are excluded from these 588 states. The signed registered-distance audit is separate.

| Encoding | Complete fields | Minimal point readout | Minimal anchor readout |
|---|---|---|---|
| A | degree, star, home | degree + home | degree + home + star |
| B | point, star, home | point | point + star |
| C | degree, anchor, home | degree + home | anchor |
| D | point, anchor, home | point | anchor |

Each complete encoding is lossless on the same 588 states. These are controlled storage layouts, not comprehensive models of conventional musical practice. B and C are useful mixed controls: B already supports local identity without an explicit stored anchor; C stores independent alignment but still uses moving point labels. A also works with home known. The full four-way comparison is not a proof that D is faster. D makes both readouts direct under this field contract; other encodings may have advantages for their directly stored outputs (e.g., star or degree), and alternate packed or cached representations may tie.

### Collision example
Raw (degree, star)=(1, C) is consistent with Do at home Do in the C collection, and Re at home Re in the B-flat collection (anchor 10 relative to C), among others. With home withheld, there are 84 raw pairs, each with exactly seven context states. Thus neither permanent point nor anchor nor home can be uniquely recovered from the raw pair alone. With home provided, all 588 states are recovered. This isolates missing information rather than claiming that all conventional names are intrinsically lossy.

### The semantic equivalence distinction
A key invariant under both context transformations has seven distinct values if it distinguishes all seven points; each key has 84 possible home/anchor combinations. This partition is independent of labels. A complete record can be one integer, a tuple, a lookup index or another invertible code. Semantic independence means the two updates can be specified independently and commute on this state; it does not imply a particular physical layout or cost. Explicit geometry is a candidate interface exposing the invariant structure directly.

## 3. Finite results
`benchmark/architectural_necessity_v0_78.py` checks every state, groups observations by all eight field subsets in each architecture, and verifies formulas against enumerated equivalence classes. The saved JSON includes minimal determinant sets, collision witnesses, and changed-field counts. The checks are not disjoint experiments and should not be summed into a claim of human performance.

- 588 states, 2,352 complete encode/decode round trips across four layouts.
- 18,816 state/subset observations across 32 profiles (includes empty and full subsets); additional raw-pair profile duplicates one subset.
- 44,688 context update cases including unchanged cases; 197,568 two-order update cases (same semantic transformations transported through all layouts).
- Seven invariant point classes of 84 states each.
- For each layout, 3,528 nontrivial home updates and 6,468 nontrivial anchor updates. Home updates change two stored fields in A/C and one in B/D; anchor updates change one field in every layout. Counts are changed fields, not computation or memory-access counts. Lazy updates or a shared context object can avoid rewriting individual events; no event-level or asymptotic savings inferred here.
- 15,625 registered triples in [-12,12]^3 checked for signed composition and exact inclusive-label decode/compose/re-encode, including negative and zero movements. The Lean positive-label lemmas concern the positive inclusive rule; the Python signed extension is a separate finite check.

## 4. Interpretation and next steps
The strongest supported claim is conditional necessity: any encoding meeting the invariant-key and independent-readout contracts admits equivalent permanent identities and semantic frame distinctions, regardless of how they are stored. The geometric display itself is a choice. A conventional system can retain historical display labels and meet these contracts. This is architectural convergence at the semantic level, not a proof that adopting a particular terminology is necessary.

The finite model omits spelling, context inference, non-diatonic foregrounds, register in the context state, and human perception. It neither establishes minimality for all musical tasks nor a universal speed advantage. The next release (v0.79) should independently specify task outputs and determine their necessary information, using collision witnesses and sufficiency proofs. Then v0.80 investigates views, v0.81 information reuse, v0.82 matched reconciliation/caching/navigation workflows, v0.83 cognitive evidence and v0.84 consolidation. A lookup requires a key and acquisition mechanism; human recall can also be highly efficient. The generative geography hypothesis is that mathematical relationships can supply common retrieval cues and generate unfamiliar answers, a claim to test rather than assume.

The public v0.76 papers remain unchanged until consolidation. Lean compilation must be verified on GitHub Actions; the Python checks are independent finite checks, not a proof of the Lean code's compilation.
