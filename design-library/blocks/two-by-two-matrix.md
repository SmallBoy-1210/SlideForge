---
block_id: blk.two-by-two-matrix.001
provenance: corpus
engineering_rationale: Not directly observed in this 9-deck corpus (comparison content
  used tables/cards — see design-library/families/comparison--*.md — not quadrant
  maps), but 2x2 positioning grids are named explicitly as a `framework-diagram-zone`
  discriminating signal in docs/section-archetype-taxonomy.md and are a canonical
  consulting device (competitive positioning, prioritization, risk-impact grids).
  Added to fill a gap the corpus's case-competition sample skewed away from (comparison
  content leaned tabular), not to contradict corpus evidence. Treat as a reference
  construction, not a learned pattern — re-evaluate confidence once a source deck
  actually uses one (FR-10).
block_name: N x N positioning/priority matrix
block_purpose: Plot options, competitors, or initiatives against two independent axes
  to argue relative position or priority, when the comparison is inherently spatial
  rather than criterion-by-criterion. Defaults to 2x2; 3x3 is corroborated and legal.
typical_section_archetypes:
- framework-diagram-zone
- comparison-criterion-row
parameters:
  axis_labels: 4 pole labels (e.g. low/high per axis) + optional axis titles
  item_count: 2-8 plotted items/dots, or 1 short label per quadrant for a conceptual
    (non-plotted) matrix
construction_notes: 'See workflows/generation/diagram-construction.md "2x2 matrix"
  recipe: 4 equal quadrant rects + a center cross-line + axis-end labels; plotted
  variant overlays labeled dots inside quadrants instead of quadrant-level text blocks.'
anatomy:
- an N x N grid formed by dividing two axes, N = 2 (default) or 3 (corroborated);
  the four-quadrant reading was the v1 assumption and is too narrow
- axis-end labels at the outer edges (and optional axis titles)
- 'per-cell: either a short conceptual label, or plotted labeled points'
- plotted variant carries 2-21 points; a trend/diagonal line across the field is a
  common annotation (itc-interrobang p010 captions its diagonal in plain language
  rather than %CAGR)
content_slots:
- slot_id: grid-size
  content_type: number
  constraints: 2 or 3; defaults to 2. Higher N is not corroborated
  required: false
- slot_id: axis-labels
  content_type: short-label
  constraints: 4 pole labels, 1-3 words each
  required: true
- slot_id: cell-content
  content_type: short-label-or-points
  constraints: conceptual label per cell OR 2-21 plotted items total
  required: true
- slot_id: trend-line
  content_type: short-label
  constraints: optional diagonal/trend annotation with a plain-language caption
  required: false
visual_rules:
- Use the conceptual (label-per-cell) variant when the brief has no real per-item
  data; use the plotted variant only when items have genuine, defensible positions
  on both axes — never plot items whose position is a guess.
- Do not use for criterion-by-criterion comparison (that is blk.ruled-comparison-table.001)
  — this block is for content whose argument IS spatial position.
- 'N is set by the axes, not by the item count: three meaningful bands per axis gives
  3x3, and forcing those items into four quadrants misstates the argument.'
variants:
- 2x2 conceptual quadrant (one label + short description per cell) — the default
- 3x3 conceptual grid — three decks were correctly declined against the old four-quadrant
  anatomy and are legal under this one
- 'plotted scatter: renew-relead p012 (21 points), itc-interrobang p010 (13), publicis-sapient
  p003, winzo-boss-2024-2 p006, asian-paints-canvas-2024 p005'
- plotted with a diagonal trend line cutting the field, captioned in plain language
source_references:
- source_id: src.strategy-lodha
  pages:
  - 2
  - 3
  - 12
- source_id: src.others-renew
  pages:
  - 2
  - 4
- source_id: src.strategy-tvs
  pages:
  - 2
  - 5
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 10
- source_id: src.prod-analytics-winzo-boss-2024
  pages:
  - 5
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 6
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 2
- source_id: src.strategy-ab-inbev
  pages:
  - 14
- source_id: src.strategy-accenture-b-school-challenge-2023
  pages:
  - 3
- source_id: src.strategy-ashok-leyland
  pages:
  - 11
- source_id: src.strategy-binance
  pages:
  - 5
- source_id: src.strategy-kotak
  pages:
  - 8
- source_id: src.strategy-renew-relead-8-0
  pages:
  - 12
- source_id: src.strategy-sunpharma
  pages:
  - 6
confidence: 0.85
confidence_basis: 13 independent voices (mean 0.78, +0.07)
corpus_evidence:
  occurrences: 21
  decks: 16
  voices: 13
  attaches_to_sections:
    framework-diagram-zone: 21
  parent_archetypes:
    recommendation: 6
    problem-framing: 3
    comparison: 2
    appendix: 2
    go-to-market: 2
provenance_note: Authored as an engineered block with no corpus evidence; the expanded
  corpus supplies 16 decks / 13 independent voices, so it is now corpus-backed. The
  anatomy was written before that evidence existed and should be checked against it.
anti_patterns:
- A 2x2 *arrangement of four unrelated charts* is not this block. The giveaway is
  that neither axis carries a shared meaning across the cells — flagged as a false
  positive by an extraction agent, and the easiest way to over-count this block.
- Do not plot points on invented coordinates to make a slide look analytical; use
  the conceptual variant instead.
- Do not extend past 3x3 — no corpus evidence, and readability collapses.
ruling_applied: '2026-07-28: re-parameterised from fixed four-quadrant to N x N (N=2
  default, 3 corroborated), plotted variant promoted to first-class with a point-count
  range, and the four-unrelated-charts false positive recorded. Resolves checkpoint-7
  ruling 3.'
---

# Block: two-by-two-matrix

Engineered, not corpus-learned — see `engineering_rationale`. Because it carries no observed
confidence score, retrieval should surface it only when explicitly requested or when no
corpus-grounded candidate fits a genuinely spatial (not tabular) comparison brief, and should
label it accordingly in fit notes (`match_basis: composed`, provenance: engineered).
