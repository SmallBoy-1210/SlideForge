---
block_id: blk.numeric-data-table.001
provenance: corpus
block_name: Native numeric data table
block_purpose: Carry exact quantitative content — P&L bridges, cost/revenue breakdowns, scenario matrices — as native editable cells with a chip/banner header and highlighted roll-up rows, never as a plotted chart.
typical_section_archetypes: [evidence-block, chart-zone, assumption-note, stat-cluster]
anatomy:
  - "header band: brand-colored chip or banner naming the table, consistent across every table on the slide"
  - "left-most column of line-item labels, left-aligned"
  - "2-8 period/scenario/entity columns of figures, right-aligned on the digit"
  - "one or more highlighted total/summary rows — bold weight or tinted fill — separating roll-ups from line items"
  - "optional units/currency declared once in the header or a corner cell, not repeated per cell"
  - "optional dashed-border assumption-note callout adjacent to the table"
content_slots:
  - { slot_id: table-title, content_type: short-label, constraints: "chip/banner text; 2-6 words", required: true }
  - { slot_id: row-labels, content_type: short-label, constraints: "2-12 line items; 1-4 words each", required: true }
  - { slot_id: columns, content_type: short-label, constraints: "2-8 period/scenario headers (FY25, Base/Bull/Bear, ...)", required: true }
  - { slot_id: figures, content_type: number, constraints: "one per row x column; consistent precision down a column", required: true }
  - { slot_id: total-rows, content_type: number, constraints: "optional; which row indices are roll-ups", required: false }
  - { slot_id: units, content_type: short-label, constraints: "optional; declared once (INR Cr, %, x)", required: false }
  - { slot_id: assumption-note, content_type: sentence, constraints: "optional dashed callout; 1-3 lines", required: false }
visual_rules:
  - "Figures right-align so digits stack; labels left-align. A numeric column that is centred or left-aligned cannot be scanned for magnitude."
  - "Precision is consistent down a column — do not mix 12.4 and 12.40 and 12 in one column."
  - "Roll-up rows must differ from line items by weight or fill, never by colour alone."
  - "Declare units once. Repeating 'INR Cr' in every cell is the most common density waste in this family."
  - "Multiple tables on one slide share one header-chip system; varying it per table reads as three unrelated exhibits."
variants:
  - "single full-width table (rb p006, tatasteel p007)"
  - "two stacked tables under one chip system (hul p008-p009, wipro p006-p007)"
  - "2x2 grid of parallel scenario tables (renew-2 p013-p014)"
  - "table plus dashed assumption-note callout (lodha p017-p018)"
anti_patterns:
  - "Do not add a plotted chart to a slide using this block — that is the defining boundary against the sibling chart-led-financial-dashboard family, and crossing it changes the family."
  - "Do not render figures as an image or a flattened screenshot; NFR-6 requires editable cells, and financial numbers are the content most likely to need late correction."
  - "Do not force one fixed grid geometry — single-table, two-table and 2x2 variants are all corroborated."
source_references:
  - { source_id: src.finance-hul-finace-finals-2024-watermarked, pages: [8, 9] }
  - { source_id: src.finance-sud-life, pages: [9] }
  - { source_id: src.others-renew-2, pages: [10, 13, 14] }
  - { source_id: src.strategy-lodha, pages: [17, 18] }
  - { source_id: src.strategy-wipro-round-2, pages: [6, 7] }
  - { source_id: src.strategy-tatasteel, pages: [7] }
  - { source_id: src.strategy-rb, pages: [6] }
  - { source_id: src.strategy-flipkart-wired-7-0-hr-track, pages: [9] }
  - { source_id: src.prod-analytics-makemytripyoungturks, pages: [8] }
  - { source_id: src.strategy-accenture-b-school-challenge-2023, pages: [6] }
  - { source_id: src.marketing-asian-paints-canvas-2020-3, pages: [12] }
  - { source_id: src.strategy-renew-relead-8-0, pages: [20] }
confidence: 0.85
---

# Block: numeric-data-table

**Why this block exists.** `financial-projection` had **nine family specs and not one linked block**
— including `financial-projection--native-table-financial-model` at **0.88, the highest-confidence
spec in the entire library**. The archetype was fully described and completely uninstantiable.

**Distinct from `blk.ruled-comparison-table.001`.** That block carries *descriptive fragments*
compared across options; this one carries *figures* across periods or scenarios. The differences
are load-bearing at generation time — digit alignment, consistent precision, declared units, and
highlighted roll-up rows have no analogue in a qualitative comparison table, and a generator that
treats the two as one block will produce centred, unit-cluttered financials.

**The boundary that defines the family.** No plotted chart may appear on a slide using this block.
That is not a stylistic preference: it is the recorded line between
`native-table-financial-model` and its sibling `chart-led-financial-dashboard`, and crossing it
means the wrong family was chosen.

## Still missing after this

`financial-projection--chart-led-financial-dashboard` (0.86) remains block-less — it needs a chart
block, which is a larger piece of work than a table and should not be improvised here. See
[docs/block-coverage-gap.md](../../docs/block-coverage-gap.md).
