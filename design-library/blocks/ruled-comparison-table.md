---
block_id: blk.ruled-comparison-table.001
provenance: corpus
block_name: Ruled comparison table
block_purpose: Cross a set of criteria against 2-8 options/entities in one ruled table whose label band and data cells are visually distinct — the corpus's default way to compare anything.
typical_section_archetypes: [comparison-criterion-row, option-column, evidence-block, chart-zone]
anatomy:
  - "label band: one criterion column (left) or one entity header row (top), on a solid fill with bold reversed text"
  - "2-8 option/entity columns of equal width, headed by plain text, an entity logo, or a chip"
  - "data cells carrying qualitative descriptive text — not scores, not colour grades"
  - "optional zebra/alternating row tint aligned across every column"
  - "optional full-width merged summary row at the foot (verdict / value proposition)"
  - "optional footnote strip beneath the table for sources"
content_slots:
  - { slot_id: criteria, content_type: short-label, constraints: "2-8 labels; 1-4 words each", required: true }
  - { slot_id: options, content_type: short-label, constraints: "2-8 option/entity names, or logo refs", required: true }
  - { slot_id: cells, content_type: sentence, constraints: "one fragment per criterion x option; keep parallel length across a row", required: true }
  - { slot_id: verdict-row, content_type: sentence, constraints: "optional merged full-width row; 1 sentence", required: false }
  - { slot_id: footnote, content_type: sentence, constraints: "optional source line", required: false }
visual_rules:
  - "The table must be the slide body's single dominant element — it is not a panel among panels."
  - "Label band and data cells must differ in fill AND weight; a table where the header looks like its body reads as a spreadsheet dump."
  - "Row tint, when used, runs across all option columns so the eye tracks a criterion horizontally."
  - "Transposition is free: criteria may run down the left column or across the top row. Neither is canonical — both are corroborated."
  - "A merged full-width final row is the observed way to close with a verdict without adding a second section."
variants:
  - "criteria-left / options-across, solid dark label column (netmeds p006, p015)"
  - "transposed: entities down the rows, criteria across the top (renew p002)"
  - "logo-headed option columns instead of text (netmeds p034)"
  - "bare table, no deck chrome, generous margins (test8 p011-p013)"
  - "paginated series: same options, different criterion groups across 2-4 pages (test8, tatasteel)"
anti_patterns:
  - "Do not colour-grade or heat-map the cells — that is the sibling scored-heatmap-matrix treatment, and mixing them destroys the distinction."
  - "Do not pick a canonical header colour. Seven different header fills were observed across seven decks (dark teal, navy, red-dashed, purple, dark green, deep blue, orange) with no shared convention."
  - "Do not let a single populated criterion row stand as a finished slide — one observed instance leaves two-thirds of the canvas blank and reads as unfinished."
source_references:
  - { source_id: src.finance-exchequer-iima-netmeds, pages: [6, 15, 34, 35, 55] }
  - { source_id: src.strategy-tatasteel, pages: [3, 5, 6, 10] }
  - { source_id: src.strategy-vodafone-2020, pages: [4, 5, 6] }
  - { source_id: src.marketing-asian-paints-canvas-2021, pages: [2, 5, 7] }
  - { source_id: src.strategy-flipkart-wired-7-0-hr-track, pages: [2, 4, 8] }
  - { source_id: src.test8, pages: [11, 12, 13] }
  - { source_id: src.finance-exchequer-iima-pharmeasy, pages: [2, 5] }
  - { source_id: src.strategy-natwest-2022, pages: [3, 4] }
  - { source_id: src.strategy-wipro-round-2, pages: [3, 4, 5] }
  - { source_id: src.others-renew, pages: [2, 4] }
confidence: 0.85
---

# Block: ruled-comparison-table

**Why this block exists.** It was missing. A generation test against
`spec.comparison.ruled-criterion-matrix.001` — the corpus's canonical comparison grammar — found
that spec carrying `block_schemas: []`, with no table block anywhere in the library to instantiate
it. The 17 existing blocks cover cards, chips, navs, badges and five parametric diagrams, but not
the single most common structure in a consulting deck.

**Evidence.** `comparison-criterion-row` is one of the best-evidenced patterns in the corpus: **92
occurrences across 50 decks**, appearing under `comparison` (30), `competitive-landscape` (10),
`recommendation` (10), `go-to-market` (7) and `solution-overview` (6). Its partner `option-column`
adds 33 occurrences across 14 decks. Confidence 0.85 reflects that breadth; it is capped below the
0.90 band because the *styling* is genuinely unsettled — no header colour, no orientation and no
chrome density recurs across decks.

**The one thing that is fixed** is the label-band/data-cell distinction. Every observed instance
separates them by fill and weight; nothing else about this block is canonical.

## Known gap this does not close

Financial tables are a different animal — dense numeric grids with alignment, units and totals
rather than descriptive fragments — and `financial-projection--native-table-financial-model` (0.88,
the corpus's highest-confidence spec) still has no block. That needs `blk.numeric-data-table.001`,
authored separately rather than stretched out of this one.
