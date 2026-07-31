---
block_id: blk.scored-heatmap-matrix.001
provenance: corpus
block_name: Scored heatmap matrix
block_purpose: Cross criteria against options in a matrix whose cells carry an encoded judgement — colour grade, fill level, or check/cross glyph — so the verdict is readable before any cell is read.
typical_section_archetypes: [comparison-criterion-row, option-column, evidence-block]
anatomy:
  - "a criterion x option grid, structurally the same as blk.ruled-comparison-table.001"
  - "each cell carries an ENCODED score rather than descriptive prose: a colour grade, a partial fill (pie/harvey ball), or a check/cross/dash glyph"
  - "a legend declaring what the encoding means — required whenever the encoding is colour or fill"
  - "label band and option headers distinguished from the scored cells by fill and weight"
  - "optional short verdict text alongside or beneath the encoded cell"
  - "optional winning row or column highlighted as the conclusion"
content_slots:
  - { slot_id: criteria, content_type: short-label, constraints: "2-8 criterion labels", required: true }
  - { slot_id: options, content_type: short-label, constraints: "2-8 option/entity names", required: true }
  - { slot_id: scores, content_type: short-label, constraints: "one encoded value per criterion x option; ordinal, from a single declared scale", required: true }
  - { slot_id: encoding, content_type: short-label, constraints: "colour-grade | fill-level | check-cross — exactly one per matrix", required: true }
  - { slot_id: legend, content_type: short-label, constraints: "required for colour and fill encodings; optional for check/cross", required: true }
  - { slot_id: verdict, content_type: sentence, constraints: "optional winning option and why", required: false }
visual_rules:
  - "One encoding per matrix. Mixing a colour gradient with check/cross glyphs in a single instance destroys the comparability the block exists to provide."
  - "The scale must be ordinal and declared. A reader cannot infer whether amber sits above or below blue without a legend."
  - "Use a sequential ramp (one hue, light to dark) for magnitude, or a diverging pair with a neutral midpoint for good/bad polarity — never a rainbow, and never a hue at the midpoint of a diverging scale."
  - "Never encode by colour alone: pair the colour with a glyph, a fill level, or a value so the matrix survives greyscale printing and colour-vision deficiency. Decks are printed and projected more often than they are viewed on a calibrated screen."
  - "Keep label band and headers visually distinct from scored cells, exactly as in the ruled sibling."
anti_patterns:
  - "Do not write descriptive prose in the cells — that is blk.ruled-comparison-table.001. The two blocks share a grid and differ entirely in what a cell contains, and this boundary is the reason both exist."
  - "Do not score on an invented scale to make a recommendation look derived. An encoded matrix asserts a judgement was applied consistently; if it was not, prose is the honest form."
  - "Do not use a full continuous gradient across many distinct values — 3-5 ordinal steps stay distinguishable, a 20-step ramp does not."
  - "Do not omit the legend because the colours 'read as obvious'. Red-good/green-bad conventions invert across cultures and deck palettes."
source_references:
  - { source_id: src.finance-hul-finace-finals-2024-watermarked, pages: [3, 5] }
  - { source_id: src.strategy-ab-inbev, pages: [3] }
  - { source_id: src.strategy-avalon-suntzu, pages: [14] }
  - { source_id: src.strategy-natwest-2022, pages: [4] }
  - { source_id: src.prod-analytics-winzoboss5-national-2, pages: [4] }
confidence: 0.78
confidence_basis: "5 independent decks; the encoding varies freely across them (colour grade, pie-fill, check/cross) so the shared grammar is the encoded cell, not any one encoding"
corpus_evidence:
  decks: 5
  encodings_observed: [colour-gradient, pie-fill, check-cross]
---

# Block: scored-heatmap-matrix

The judgement-encoding sibling of `blk.ruled-comparison-table.001`. Same grid; the difference is
entirely in the cell. A ruled comparison table puts a *descriptive fragment* in each cell and leaves
the reader to weigh it; this block puts an *encoded score* there and asserts the weighing was
already done consistently.

**This block had to exist for that boundary to mean anything.** `ruled-comparison-table`'s
anti-patterns already forbid colour-grading its cells and point here as the correct home — a
reference to a block that did not exist until now, which made the rule unenforceable.

**On colour.** The corpus is not a good guide here: its instances encode with whatever the deck's
palette offered, and none carries a legend consistently. The colour rules above are craft
guidance rather than corpus observation, and they matter more in this block than anywhere else in
the library, because a heatmap is the one component where colour *is* the data rather than the
styling. Decks get printed and projected; an encoding that survives only on a good screen is a
broken encoding.
