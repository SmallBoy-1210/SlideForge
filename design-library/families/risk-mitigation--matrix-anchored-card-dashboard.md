---
spec_id: spec.risk-mitigation.matrix-anchored-card-dashboard.001
spec_name: "Matrix-Anchored Risk Card Dashboard"
slide_archetype: risk-mitigation
design_family: matrix-anchored-card-dashboard
source_references:
  - source_id: src.finance-bikajifoods-stockpitch
    pages: [9]
    note: >-
      "Investment Risks": 3x5 probability/severity risk-matrix (framework-diagram-zone)
      + risk-code legend + 6 numbered risk-detail cards (BR1-3, CR1-2, MR1)
      each with its own small chart. No mitigation content anywhere on this
      page -- mitigation-less variant.
  - source_id: src.strategy-ashok-leyland
    pages: [11]
    note: >-
      "LAUNCHING PRODUCT: Risk Assessment": clean 2x2 probability x impact
      matrix (framework-diagram-zone, blk.two-by-two-matrix.001-grounded) +
      4 numbered risk-category boxes + a DEDICATED 5-item mitigation-pill
      list + a bottom regulatory-compliance band with its own risk row and
      logo strip. Explicit paired risk->mitigation structure, unlike the
      other member.
confidence: 0.62
status: review-required
visual_summary: >
  A dedicated risk-positioning matrix (a `framework-diagram-zone`, plotting
  risk by probability and/or impact) anchors one side of a very-dense,
  multi-column canvas, paired with a separate cluster of numbered/categorised
  risk-detail cards elaborating individual risks. The matrix and the card
  cluster are always both present and both visually dominant (visual_priority
  1). Beyond that shared skeleton, the two known members diverge
  structurally rather than just cosmetically: one has no mitigation content
  at all, the other pairs the cards with an explicit dedicated mitigation-pill
  list and an extra bottom compliance band -- see Synthesis decisions for
  both readings, kept open rather than averaged.
use_cases:
  - "A single dense risk-assessment slide (not a multi-slide sequence) that needs both a positioning/severity matrix AND itemised detail on individual risks in one canvas."
  - "Investment or launch-risk pages where risk severity is argued visually via a matrix, not just a table."
canvas:
  aspect_ratio: "16:9"
  grid: "Multi-column macro-grid: matrix in one column/zone, risk-detail cards filling the remainder -- exact column count and bottom-band presence differ between the two members (see Synthesis decisions)."
  margins: "Very-dense; both members pack matrix + multiple card zones into one canvas with minimal whitespace."
layout_zones:
  - zone_id: zone-title
    position: top-band
    approx_size: "full-width, thin"
    section_id: sec-title
  - zone_id: zone-nav
    position: top-band
    approx_size: "full-width, thin"
    section_id: sec-nav
  - zone_id: zone-matrix
    position: "left-column or far-left, full height"
    approx_size: "~20-30% width"
    section_id: sec-risk-matrix
  - zone_id: zone-risk-cards
    position: "center, one or two columns"
    approx_size: "~40-50% width"
    section_id: sec-risk-cards
  - zone_id: zone-mitigation-or-none
    position: "right column (when present)"
    approx_size: "~20-30% width"
    section_id: sec-mitigation
reading_flow: >
  Title/nav -> matrix (left) -> risk-detail cards (center, top-to-bottom per
  column) -> mitigation zone if present (right) -> optional bottom band.
color_palette:
  note: >
    No shared palette across the two members -- gold/red banner-and-badge
    system (bikajifoods) vs. navy/pale-green/dashed-blue system
    (ashok-leyland). Deck-specific; record as token_overrides per instance.
typography:
  body: "Both members use bold banner/header text with regular-weight card body text; exact typeface differs per deck (gold-on-white bold banners vs. navy serif title bar)."
iconography: "Deck-specific -- circular red numbered badges (bikajifoods) vs. flat colourful risk/finance/HR icons plus outline regulatory-body icons (ashok-leyland). No shared icon convention."
chart_patterns:
  - "Small-multiple mixed chart types embedded inside individual risk cards (bikajifoods: line, stacked-bar, donut, pie, nested 3x3 matrix, bar -- one per card, not standardized)."
  - "Small inline demand-decline bar chart inside one risk-category box (ashok-leyland)."
section_archetypes:
  - section_id: sec-title
    section_name: "Slide title"
    section_archetype: slide-title
    parent_slide_archetype: risk-mitigation
    relative_position: top-band
    section_purpose: "Names the slide topic (investment risks / risk assessment)."
    expected_content_type: "bold header, optionally with an italic editorial subhead"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-nav
    section_name: "Deck navigation strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: risk-mitigation
    relative_position: "top-band or bottom-strip"
    section_purpose: "Orients the audience within the deck's section structure."
    expected_content_type: "chevron or tab strip, one segment highlighted"
    visual_priority: 4
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
  - section_id: sec-risk-matrix
    section_name: "Risk-positioning matrix"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: risk-mitigation
    relative_position: "left-column or far-left, full height"
    section_purpose: "Plots identified risks by probability and/or impact/severity to communicate relative priority at a glance."
    expected_content_type: "NxM colored grid (3x5 severity grid, or a clean 2x2 probability x impact quadrant) with risk codes/labels placed in cells"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.two-by-two-matrix.001"]
    section_specific_rules:
      - "OPEN CONFLICT: matrix geometry differs between members -- bikajifoods uses a 3x5 severity/probability grid with risk-code labels (BR1, CR2, etc.) in cells; ashok-leyland uses a genuine 2x2 probability x impact quadrant, the first real corpus grounding for blk.two-by-two-matrix.001's conceptual (label-per-quadrant) variant. Both satisfy framework-diagram-zone but are not the same construction -- not averaged into one shape."
  - section_id: sec-risk-cards
    section_name: "Numbered/categorised risk-detail cards"
    section_archetype: risk-mitigation-box
    parent_slide_archetype: risk-mitigation
    relative_position: center
    section_purpose: "Elaborates individual risks (or risk categories) named in or beside the matrix with supporting narrative and/or data."
    expected_content_type: "numbered or category-headed cards, each icon/badge + short narrative, repeated 4-6x"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
  - section_id: sec-mitigation
    section_name: "Dedicated mitigation zone"
    section_archetype: risk-mitigation-box
    parent_slide_archetype: risk-mitigation
    relative_position: "right column, or absent"
    section_purpose: "When present, pairs the identified risks with concrete mitigation actions in their own zone, separate from the risk-detail cards."
    expected_content_type: "list of mitigation-action pills or a bottom compliance/regulatory band"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "OPEN CONFLICT -- MAJOR: bikajifoods has NO mitigation content anywhere on the slide (mitigation-less variant of risk-mitigation-box, matching the taxonomy's 2026-07-15 broadened definition). ashok-leyland has a dedicated 5-item mitigation-pill list PLUS an entire additional bottom band (5-step regulatory-compliance sequence, a 4-item international-risk row, and a regulatory-body logo strip) that bikajifoods lacks entirely. This is recorded as OPEN, not resolved -- with n=2 there is no basis to call either the norm."
block_schemas:
  - "blk.two-by-two-matrix.001"
  - "blk.chevron-nav-strip.001"
content_fit_rules:
  - "Fits a single dense slide (not a multi-slide sequence) that must both plot risk severity/position on a matrix AND give individual risks their own detail cards."
  - "Does not assume a mitigation zone is present -- treat as a per-instance decision (0 or 1 dedicated mitigation zone, optionally plus a bottom compliance band)."
replication_rules:
  - "The matrix + risk-detail-card pairing, both at visual_priority 1, is this family's one confirmed constant."
  - "Risk-detail cards are always numbered/badged and grouped (by column or category), never a loose unstructured list."
flexible_rules:
  - "Matrix geometry (3x5 severity grid vs. 2x2 quadrant) flexes freely -- not yet resolved which is more representative."
  - "Mitigation-zone presence, and any accompanying bottom compliance/regulatory band, flexes freely -- confirmed present in one member, entirely absent in the other."
  - "Card count (6 in one member, 4 in the other) is deck-specific, not a fixed structural constant."
anti_patterns:
  - "Do not assume every instance of this family needs a dedicated mitigation zone -- roughly half the evidence (n=1 of 2) has none at all."
  - "Do not force the matrix into one fixed geometry (always 2x2, or always NxM) -- both constructions are attested and neither dominates with only 2 sources."
downstream_generation_notes: >
  With only 2 members and two unresolved structural OPEN conflicts
  (mitigation-zone presence, matrix geometry), this spec should not be
  treated as a stable template. A downstream generator should expose both
  "matrix geometry: 2x2 | NxM severity grid" and "dedicated mitigation zone:
  yes/no" as explicit per-slide choices rather than defaulting to either
  observed member.
token_overrides:
  note: >
    Gold/red badge system (bikajifoods) and navy/pale-green/dashed-blue
    system (ashok-leyland) are each deck-specific brand kits, not shared
    tokens -- record separately per instance at generation time.
---

## Visual description

A risk-positioning matrix anchors one side of a very-dense, multi-column
canvas, always paired with a cluster of numbered/categorised risk-detail
cards at equal visual priority. In `finance-bikajifoods-stockpitch` p9, a
3x5 gold-and-red severity grid sits over a risk-code legend in the left
column, with two further columns of 3 numbered risk cards each (BR1-3,
CR1-2, MR1), every card carrying its own small chart (line, donut, bar,
pie, or a nested 3x3 matrix) -- no mitigation content appears anywhere. In
`strategy-ashok-leyland` p11, a clean navy/light-blue 2x2 probability x
impact quadrant sits far-left, 4 pale-green risk-category boxes with
bulleted sub-risks fill the center, a column of 5 dashed blue mitigation
pills sits far-right, and a bottom band adds a 5-step regulatory-compliance
sequence, a 4-item international-risk row, and 3 regulatory-body logos.

## When to use / when not

Use when a single risk-assessment slide needs both a positioning/severity
matrix and individually elaborated risk-detail cards on the same canvas,
and density is acceptable.

Do not use for a recurring one-risk-per-slide sequence (see
`risk-mitigation--paired-mitigation-matrix-table`), or when the slide's risk
content is a simple heterogeneous grid of risk categories with no matrix at
all (see `risk-mitigation--heterogeneous-challenge-grid`).

## Section composition

Required: `slide-title`, `deck-navigation-tab`, `framework-diagram-zone`
(the matrix), `risk-mitigation-box` (numbered/categorised risk cards).

Optional: `risk-mitigation-box` (a second, dedicated mitigation zone --
present in only 1 of 2 members; see Synthesis decisions), `implementation-step`
and `logo-strip` (ashok-leyland's bottom compliance band only).

Order: title/nav -> matrix -> risk-detail cards -> mitigation zone (if
present) -> optional bottom band.

## Synthesis decisions

- **OPEN CONFLICT -- mitigation-zone presence.** `finance-bikajifoods-stockpitch`
  p9 carries no mitigation content at all (pure risk detail, the
  taxonomy's mitigation-less/caveat variant). `strategy-ashok-leyland` p11
  carries a dedicated 5-item mitigation-pill list plus an entire additional
  regulatory-compliance bottom band. With n=2 there is no basis to treat
  either as the family default; both readings are recorded, unresolved.
- **OPEN CONFLICT -- matrix geometry.** One member uses a 3x5
  probability/severity grid with risk-code cell labels; the other uses a
  genuine 2x2 probability x impact quadrant (first corpus grounding for
  `blk.two-by-two-matrix.001`'s conceptual variant). Not averaged into a
  single "typical" matrix shape.
- **Colour/brand variation treated as cosmetic**, per convention, and
  pushed to `token_overrides` rather than into the shared spec -- this is
  the one axis of difference between the members that is NOT recorded as an
  open structural conflict.
- Confidence: mean of the two source classification confidences
  (0.90, 0.88) would nominally support "solid" (0.70-0.89), but the two
  unresolved structural conflicts above are large enough (mitigation
  presence is close to a coin flip at n=2) that this is scored in the
  rubric's "Uncertain ... spec from very few examples with real
  disagreement" band instead: 0.62, `status: review-required`.

## Source gallery

- `src.finance-bikajifoods-stockpitch` p.9 -- "Investment Risks"; 3x5 severity matrix + 6 numbered risk cards with mixed embedded charts; no mitigation content.
- `src.strategy-ashok-leyland` p.11 -- "Risk Assessment"; 2x2 probability x impact matrix + 4 risk-category boxes + dedicated mitigation-pill list + regulatory-compliance bottom band.
