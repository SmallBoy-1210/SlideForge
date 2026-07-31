---
spec_id: spec.solution-overview.dashed-card-mechanism-flow.001
spec_name: Dashed-Card Product Pitch with Mechanism Flow
slide_archetype: solution-overview
design_family: dashed-card-mechanism-flow
source_references:
  - source_id: src.test6
    pages: [2]
    note: "THIN EVIDENCE — single observation. Kotak Life 'Adjusted Premium Plans' Fit4Sure pitch."
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >-
  A navy/red branded pitch page split into a narrow left column of dashed-navy-border cards
  (each with a solid red pill header) and a wider right zone carrying a red claim banner that
  feeds a boxes-and-arrows mechanism-flow diagram terminating in a formula box. A small
  italic red "annex-reference" hyperlink sits top-right, pointing to a related backup slide.
use_cases:
  - "Naming a product concept and immediately explaining its computational/pricing mechanism"
  - "Decks that use a consistent dashed-card + red-pill-header component across multiple slide archetypes (this deck reuses it on a go-to-market slide too)"
  - "Pitches needing a lightweight cross-reference to backup/appendix detail without a full nav strip"
canvas:
  aspect_ratio: "16:9"
  grid: "left-third (2 stacked dashed cards) / right two-thirds (banner over mechanism flow)"
  margins: "consistent internal card padding; tight diagram-box spacing with uniform arrow gaps"
layout_zones:
  - zone_id: title-row
    position: "top-band"
    approx_size: "100% x ~8%"
    section_id: sec-slide-title
  - zone_id: annex-tag
    position: "top-right corner"
    approx_size: "small"
    section_id: sec-annex-tag
  - zone_id: left-cards
    position: "left-third"
    approx_size: "33% x ~85%"
    section_id: sec-consumer-insights
  - zone_id: right-banner-flow
    position: "right two-thirds"
    approx_size: "66% x ~85%"
    section_id: sec-mechanism-flow
reading_flow: >-
  Title (with annex link top-right) -> left column top-to-bottom (insights card, then plans
  card) in parallel with the right-side red banner feeding the mechanism flow down to the
  formula box.
color_palette:
  navy: "#16305C (titles, box borders, mechanism-flow input boxes)"
  red: "#E8262E (pill headers, claim banner, icon badges)"
  white: "#FFFFFF"
  light-gray: "#F2F2F2 (box fill)"
typography:
  family: "sans-serif; bold headers/keywords, regular body sentences"
  weight_contrast: "moderate — bold keywords embedded within regular-weight sentences"
iconography: >-
  Flat white line-icons on solid red rounded badges (~16-20px), one per bullet/card header.
chart_patterns:
  - "None — mechanism is a boxes-and-arrows process diagram, not an axis chart"
section_archetypes:
  - section_id: sec-slide-title
    section_name: "Slide title"
    section_archetype: slide-title
    parent_slide_archetype: solution-overview
    relative_position: top-band
    section_purpose: "Name the proposed product concept before supporting detail."
    expected_content_type: "small badge icon + bold navy headline"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-annex-tag
    section_name: "Annex cross-reference link"
    section_archetype: annex-reference-tag
    parent_slide_archetype: solution-overview
    relative_position: "top-right corner"
    section_purpose: "Point the reader to a related backup/appendix slide."
    expected_content_type: "short italic underlined red hyperlink-style phrase"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Recurs verbatim in position/style on this deck's other main-body slides (p003, p004) with different link text each time — a deck-wide device, thin as solution-overview-specific evidence."
  - section_id: sec-consumer-insights
    section_name: "Consumer insights / two-plans cards"
    section_archetype: supporting-rationale
    parent_slide_archetype: solution-overview
    relative_position: "left-third"
    section_purpose: "Justify the product's design choices with consumer-preference reasoning, then state its purchasable variants."
    expected_content_type: "dashed-navy-border card, solid red pill header, icon-led bullets or numbered list"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.insight-card.001", "blk.section-header-chip.001"]
  - section_id: sec-two-plans
    section_name: "Two plans available card"
    section_archetype: insight-card
    parent_slide_archetype: solution-overview
    relative_position: "left-third (lower)"
    section_purpose: "State the purchasable plan variants derived from the concept."
    expected_content_type: "same dashed-card treatment, numbered 2-item list"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.insight-card.001"]
  - section_id: sec-premium-score-claim
    section_name: "Mechanism claim banner"
    section_archetype: key-message-banner
    parent_slide_archetype: solution-overview
    relative_position: "right two-thirds (top)"
    section_purpose: "State the mechanism's so-what before detailing how it works."
    expected_content_type: "one-to-two sentence claim, solid red fill, white text"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Spans only the right-hand zone's width, not the full slide — differs from the full-width banner convention seen in other solution-overview families."
  - section_id: sec-mechanism-flow
    section_name: "Mechanism flow diagram"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: solution-overview
    relative_position: "center-right"
    section_purpose: "Explain how the pitched mechanism computes its output from inputs."
    expected_content_type: "chain of connected rounded-rectangle process boxes with arrow connectors, ending in a formula box"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
block_schemas:
  - "blk.insight-card.001"
  - "blk.section-header-chip.001"
content_fit_rules:
  - "Left-column cards need short icon-bulleted or numbered content (3-5 items) to fit the dashed-card format."
  - "Mechanism flow needs a clear input -> compute -> output chain that terminates in one final formula/result box."
replication_rules:
  - "Left-column cards always keep the dashed-navy-border + solid-red-pill-header treatment."
  - "The claim banner scoped to the right-hand zone only, never full-width, when this two-column split is used."
flexible_rules:
  - "Two-plans card is optional; a single insights card alone is sufficient if the product has no variant plans."
  - "Mechanism-flow branching pattern (single chain vs. branch-and-reconverge) flexes with mechanism complexity."
anti_patterns:
  - "Do not widen the claim banner to full-slide width in this two-column layout — no observation does this, and it would visually compete with the left column."
downstream_generation_notes: >-
  The dashed-card + red-pill-header block recurs on this same deck's go-to-market slide
  (p003), suggesting it is a deck-wide reusable component rather than solution-overview-specific;
  downstream generation should treat the card block as shared chrome, independent of slide
  archetype.
token_overrides:
  test6-branded-family: "navy #16305C / red #E8262E / white / light-gray #F2F2F2 — scoped to this deck's 'branded' front-matter pages (pp1-5, 15), distinct from its own appendix-family pages (see solution-overview--plain-appendix-backup)"
---

## Visual description

A two-column navy/red pitch page: a left-hand stack of two dashed-navy-border cards (each
topped by a solid red pill header) presents consumer-insight rationale and the product's plan
variants, while the right two-thirds carries a red claim banner feeding a boxes-and-arrows
mechanism-flow diagram that terminates in a formula box. A small italic red "annex" hyperlink
sits top-right pointing to a related backup slide.

## When to use / when not

**Use when:** the pitch needs to pair a short rationale/options column with a clear
input-to-output mechanism diagram, and the deck has (or wants) a lightweight per-slide
cross-reference to appendix detail instead of a full nav strip.

**Avoid when:** the mechanism has no clean linear/branching computation to diagram — this
family's right-hand zone depends entirely on that chain being legible.

## Section composition

Required (single-observation order): slide-title -> supporting-rationale (consumer insights
card) -> key-message-banner (mechanism claim) -> framework-diagram-zone (mechanism flow).
Optional: annex-reference-tag, insight-card (two-plans card).

## Synthesis decisions

- **THIN EVIDENCE:** this family is drawn from exactly one observation. Confidence is capped
  at 0.69 per the confidence rubric's single-source rule and the spec is marked
  `review-required` regardless of the source observation's own 0.82 classification confidence.
- The dashed-card + red-pill-header component is confirmed (via family_hints) to recur on this
  same deck's `go-to-market` slide (p003) — that is corroboration for the *block*, not for this
  *slide-archetype family*; per task boundaries this is noted here for traceability only and
  is not used to raise this spec's confidence or to merge across archetypes.
- No conflicting observations exist yet within this cluster (n=1), so there are no
  within-cluster token/ordering disagreements to record. The next solution-overview submission
  from this deck's competition template (or a sister deck using the same JBIMS-style dashed-card
  system) would be needed to move this out of `review-required`.

## Source gallery

- obs.test6.p002 — "Shared Value Life Insurance Product: Adjusted Premium Plans" (Kotak Life Fit4Sure) — the family's sole observation.
