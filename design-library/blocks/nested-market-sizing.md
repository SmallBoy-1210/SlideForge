---
block_id: blk.nested-market-sizing.001
provenance: corpus
block_name: Nested market-sizing circles (TAM/SAM/SOM)
block_purpose: Show a market narrowing from total to addressable to obtainable as concentric or nested shapes, where each ring is a labelled figure and the containment itself carries the argument.
typical_section_archetypes: [framework-diagram-zone, stat-cluster, chart-zone]
anatomy:
  - "3 nested shapes — concentric circles, or a funnel-like stack of decreasing widths — outermost = largest market"
  - "each ring carries a tier label (TAM / SAM / SOM, or named equivalents) AND its figure; the figure is not optional"
  - "labels placed inside the ring where it is wide enough, otherwise on leader lines outside"
  - "optional per-tier basis note stating how the number was derived"
  - "optional adjacent stat-cluster restating the obtainable figure as the headline"
content_slots:
  - { slot_id: tiers, content_type: short-label, constraints: "3 tier names, outermost first; 2 or 4 occur but 3 is the norm", required: true }
  - { slot_id: figures, content_type: number, constraints: "one per tier, same unit and precision throughout", required: true }
  - { slot_id: basis, content_type: sentence, constraints: "optional derivation note per tier", required: false }
  - { slot_id: headline, content_type: number, constraints: "optional restatement of the obtainable figure", required: false }
visual_rules:
  - "Every tier carries its figure. A nested-circle diagram with labels but no numbers asserts a shape and proves nothing — it is the commonest failure of this block."
  - "Keep one unit and one precision down the stack. Mixing a TAM in billions with a SOM in lakhs makes the narrowing unreadable."
  - "Ring AREA is not to scale in any observed instance and should not be presented as if it were. The nesting shows containment, not proportion — if proportion is the point, use a chart."
  - "State the basis for at least the innermost figure. An obtainable market with no derivation is the number a reader will challenge first."
variants:
  - "concentric circles, classic TAM/SAM/SOM (airtelicreate p005, p012)"
  - "nested funnel or stacked-width variant — see blk.funnel-diagram.001 when tiers taper rather than nest"
  - "paired nested-circle sets showing two market-size figures side by side (marico p001 — two bubble pairs joined by growth arrows)"
  - "circles plus an adjacent derivation table carrying the arithmetic"
anti_patterns:
  - "Do not draw the rings to scale by area unless the figures actually support it; no observed deck does, and a reader who measures will find the diagram lying."
  - "Do not use this for a general funnel — that is blk.funnel-diagram.001. This block is containment (a market inside a market); the funnel is attrition (a population falling through stages)."
  - "Do not omit the derivation entirely; market sizing is the content most often challenged in a Q&A."
source_references:
  - { source_id: src.marketing-airtelicreate, pages: [5, 12] }
  - { source_id: src.marketing-asian-paints-canvas-2024, pages: [4] }
  - { source_id: src.marketing-marico, pages: [1] }
  - { source_id: src.prod-analytics-salesforce-round3, pages: [13] }
  - { source_id: src.prod-analytics-winzo-boss-2024-2, pages: [2] }
  - { source_id: src.strategy-ashok-leyland, pages: [6] }
  - { source_id: src.strategy-lodha, pages: [3] }
  - { source_id: src.strategy-renew-relead-8-0, pages: [5] }
confidence: 0.78
confidence_basis: "10 decks — solid breadth for a specialised device, but narrower than the general-purpose blocks and confined almost entirely to market-sizing content."
corpus_evidence:
  decks: 10
  note: "Counted from records describing nested/concentric market-sizing circles. Not a link count — the block did not exist when extraction ran."
---

# Block: nested-market-sizing

Authored to close `market-sizing--logo-header-dense-metric-dashboard`, whose framework zone
render-verified as *"nested TAM-SAM-SOM circles plus a separate physical+digital merge diagram"* and
matched none of the six parametric diagram blocks.

**It is a distinct grammar, not a funnel.** The nearest existing block is
`blk.funnel-diagram.001`, and the distinction is what the shape asserts: a funnel shows
**attrition** — a population falling through stages, each smaller because some were lost. Nested
circles show **containment** — a market inside a market, each smaller because it is a subset. The
same three numbers mean different things in the two shapes, so they are not interchangeable even
where they look similar.

## The rule the corpus does not follow, recorded anyway

**No observed instance draws the rings to area scale.** A TAM three times a SAM is not drawn three
times the area, and the diagrams are read as schematic rather than quantitative. That is fine so
long as nothing implies otherwise — but it makes the figures load-bearing, which is why "every tier
carries its figure" is the block's first visual rule. A nested diagram with tier labels and no
numbers is the failure mode this block most needs to prevent.
