# Musical Coordinates v0.77 — Generative pitch geometry and local working space

## Research roadmap after the v0.76 publication

1. Prior work: isolate inclusive ordinal arithmetic and movable identity (O), and unnecessary absolute/local coupling (F).
2. Prior work: compare the four O/F combinations, grant corrective mechanisms their full non-overlapping savings, and credit independent innovations to both architectures. No general impossibility of independent synergy has been proved.
3. Prior work: even a zero-residual local task can incur integration cost under forced separate interfaces; optimized conventional shared state may tie.
4. v0.77: define a common pitch geometry independently of notation; distinguish absolute and relative frames, home, registered lifts and optional views. State the exact restricted necessity results.
5. v0.78: characterize architectural necessity under explicit task and observation contracts; test equivalently encoded states, derived identities, lazy transformations and counterexamples. Do not define the winner by its vocabulary.
6. v0.79: independent information sufficiency and lower bounds for specified pitch tasks.
7. v0.80: selective projection, pan, zoom, foreground and registration; account for view generation, storage and loss.
8. v0.81: shared information across task sequences; identify changed and retained fields and derivable information.
9. v0.82: optimized workflow costs; compare retained geometry with specialized templates, cached, deferred and shared-core controls. Treat human and computational costs separately.
10. v0.83: spatial cognition and ear-training evidence, study design and empirical hypotheses.
11. v0.84: consolidate and publish; retain the existing v0.76 thesis as historical record. Later generalize where warranted and conduct adversarial review.

## Mathematical geometry

Let x,y be signed integer map coordinates; right adds one semitone and down adds five. The lift L(x,y)=x+5y and pitch class P(x,y)=L(x,y) mod 12 describe one pitch geometry with two navigation generators. Each 12-by-12 tile contains 144 positions and each of 12 pitch classes occurs 12 times. Both dimensions wrap modulo 12 in the pitch-class view; the registered lift does not wrap. A horizontal wrap adds 12 semitones, a vertical wrap adds 60. The torus is a presentation of the tile, not a claim that the pitch classes themselves have 144 independent values. The same pitch can have several map positions: L(x+5k,y-k)=L(x,y). A single row already represents every registered pitch; the second direction is useful for displaying fourth/fifth relationships, not required as an independent pitch dimension.

Two semantic frames: s=a+p, where a is registered collection anchor, p a registered relative point and s its absolute realization. The context also has home h, foreground selection and, where required, voice assignments. Absolute-only tasks can work on s without selecting an anchor; local-only tasks can work on p without consulting a; cross-frame tasks need their relationship. Physical 3D appearance is a visualization metaphor, not three independent pitch coordinates. The model also admits a one-dimensional local pitch line.

Active transposition changes a while preserving p; passive reframing changes a and p oppositely while preserving s. Modal rehoming changes the descriptor, not the permanent point. For a fixed anchor, s(q)-s(p)=q-p. Across anchors a,b, the registered difference is (q-p)+(b-a). No re-alignment per local note is required if the fixed context and local state are retained; a boundary conversion is required if the input/output contract asks for it. Prior v0.42 already proves an arbitrary fixed-anchor local-block equivalence, reused here rather than claimed as new. A sequence may require more alignments if its anchors actually change. The intended sense of 'triangulate once' is establish alignment once per unchanged contextual block, not a universal one-conversion theorem.

## Restricted necessity, not uniqueness

- For seven points and seven homes, d(p,h)=1+((p-h) mod 7). d(0,0)=d(1,1), so no decoder from d alone recovers p for every home. The full pair (h,d) permits recovery. Stable local labels can be computed rather than stored.
- s=1 occurs for (a,p)=(0,1) and (1,0). No decoder from s alone recovers p for all anchors. The pair (a,s) does permit recovery. Conventional notation can be an interface over an equivalent architecture.
- p=0 and p=12 have equal pitch class but unequal register. A class-only projection cannot recover full register without extra information.
- Signed differences compose directly. Inclusive ordinal labels may encode the same information, with a decoding/composition rule. We do not prove that a human cannot picture stable geometry while using ordinal labels.
- These collision results apply only to the specified observation contracts. They are not a proof that the proposed two-plane lattice is the only, or globally minimal, representation. A group action, a table, a relative interval chain, or a different coordinate encoding may implement the same semantics. Future tests must examine those alternatives.

## Foreground and selective attention

D={0,2,4,5,7,9,11}; P={0,2,4,7,9}. The complementary five ocean points equal P+6 modulo 12. This is foreground selection plus rotation; a rotation alone cannot change cardinality. The identity holds under any common rotation. A task can hide the stars, suppress register, display one row, a column, a local arc, a tile or a practical registered span. Hide rather than destroy information if subsequent work requires it. A view is sufficient for an output if the output factors through that view. This generic conditional statement is not a claim that all proposed views suffice for all tasks.

## Concrete example

Within one collection, La to Re ascending means +3 continental steps, +5 semitones, independent of the absolute anchor. A modal-home change alone is not necessarily a melodic movement. For voices (Do,Mi,So) to (Ti below,Re,So), local registered pitch offsets (0,4,7) and (-1,2,7) give (-1,-2,0) semitones; if the second anchor is two semitones higher, the absolute differences are (1,0,2). Voice association and order are required inputs, not free information. Timing, meter, tempo and performance attributes are separate layers, outside this pitch geometry. Exact written spelling or instrument positions may also require additional data. No claim that a static pitch lattice decides functional interpretation, auditory center inference or compositional choices.

## Finite cross-checks

Run `python benchmark/generative_geometry_v0_77.py` and `python -m unittest discover -s tests -p test_generative_geometry_v0_77.py`. The audit uses a unit-step walker independent of the closed-form multiplication. Checks: 144 tile positions, 144 paired period checks, 20,736 tile-position/translation pairs; 2,401 registered locations in [-24,24]^2; 12 complementary foreground orientations; 588 anchor/home/point tuples; 15,625 registered distance tuples (3,125 fixed-anchor cases included, not additional). These are finite checks, not disjoint experiments, proofs of universal efficiency or human data. Exact formulas and necessity statements are in the new Lean module; compilation remains for GitHub CI.

## Cognitive scope and further measurement

A familiar house analogy describes a shared retained map, not a literal claim that people mentally construct an infinite lattice. A local task can focus on the kitchen; a task switch can pan, zoom or rotate the same conceptual space. This may aid transfer and reduce search or retrieval, but navigation itself has a cost, and familiar retrieval can be faster. Compare matched output contracts, necessary new information, retained state, derivation, encoding, view generation, storage, acquisition and task switching without double-counting. The hypothesis is that shared geometry supports ear training and other pitch tasks, not that visual cognition substitutes for listening. No cognitive study or new measured efficiency estimate is included in v0.77. Future research should verify prior literature citations, examine diagrammatic reasoning, spatial memory, mental rotation and music-specific auditory/visual mapping, and test the proposed architecture directly.
