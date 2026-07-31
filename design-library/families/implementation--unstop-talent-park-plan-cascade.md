---
spec_id: spec.implementation.unstop-talent-park-plan-cascade.001
spec_name: "Implementation — Unstop Talent Park Plan Cascade"
slide_archetype: implementation
design_family: unstop-talent-park-plan-cascade
source_references:
  - source_id: src.strategy-unstop-talent-park
    pages: [4, 5, 6]
    note: >
      Three observations, one source deck. Deck-internal repetition (one page per numbered
      "Plan," each with the deck's own gold/navy/dashed-border chrome and a cost table), not
      cross-deck corroboration — capped at 0.69 per the single-source rule. This deck's
      go-to-market-classified pages (p003, p007) share the identical chrome but were correctly
      reclassified go-to-market by the source's own pass-2 review (no phases/owners/timeline on
      those pages) — see this family's Synthesis decisions for the boundary note, and see
      go-to-market's `unclustered` list for those companion pages.
confidence: 0.69
status: review-required
visual_summary: >
  A gold title band with a corner competition logo tops each "Plan N" page. The body varies by
  page but consistently pairs an execution-step device (a dotted-line icon+text timeline, an
  arrow-chained circular-icon-badge chain, or a numbered chevron/arrow-connected list) with a
  dashed-border cost table (right column, categorized or flat line-item) and a supporting
  creative/mockup element (a billboard photo, a success-story poster, or a chained phone-screen
  UI flow). Each page explicitly or implicitly names its execution mechanics before its cost.
use_cases:
  - "A per-segment execution plan page in a multi-plan deck, where each plan needs its own
     numbered step sequence, a supporting creative/mockup, and a cost estimate"
canvas:
  aspect_ratio: "16:9"
  grid: "Top gold title band with corner logo; center execution-step device; supporting
    creative/mockup zone; right-column dashed-border cost table"
  margins: "Very dense; dashed borders delineate the cost-table zone from body content"
layout_zones:
  - zone_id: title
    position: "top-band"
    section_id: sec-title
  - zone_id: step-sequence
    position: "center, full-width band"
    section_id: sec-implementation-steps
  - zone_id: creative-support
    position: "bottom-center or full-width"
    section_id: sec-creative-support
  - zone_id: cost-table
    position: "right-column"
    section_id: sec-cost-table
reading_flow: >
  Title, then the execution-step sequence left-to-right, then supporting creative/mockup
  content, with the cost table read as a parallel right-column reference throughout.
color_palette:
  gold: "#F5C518 (title band, cost-table header, deck-consistent)"
  navy: "#1F3A66 (sub-header bars, rotated label rails)"
  burnt_orange: "#C0622A (bold inline emphasis text)"
  red: "#D6202C (pointer-line/flow-arrow annotations)"
typography:
  font_tendency: "Sans-serif; bold on gold/navy fills; color-coded bold spans for emphasis"
iconography: "Flat multicolor clipart/duotone icons for step sequences; photorealistic phone
  frames for product-mockup flows"
chart_patterns:
  - "None — cost data is always tabular, never charted"
section_archetypes:
  - section_id: sec-title
    section_name: "Plan N topic label"
    section_archetype: slide-title
    parent_slide_archetype: implementation
    relative_position: top-band
    section_purpose: "Names which numbered plan/segment this page covers."
    expected_content_type: "bare topic-label headline, no claim sentence"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-implementation-steps
    section_name: "Execution-step device"
    section_archetype: implementation-step
    parent_slide_archetype: implementation
    relative_position: "center, full-width band"
    section_purpose: "Sequences the concrete execution actions for this plan."
    expected_content_type: "varies: dotted-line icon+text timeline, arrow-chained circular
      icon-badges, or a chevron/arrow-connected text list"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Device construction varies page to page (p004's icon-badge chain differs from p005's
         AI-feature-plus-mockup framing) — the deck varies its step-sequence device
         intentionally rather than reusing one template."
  - section_id: sec-creative-support
    section_name: "Supporting creative/mockup evidence"
    section_archetype: product-mockup
    parent_slide_archetype: implementation
    relative_position: "bottom-center or full-width"
    section_purpose: "Demonstrates the plan concretely via a mockup, poster, or screen flow."
    expected_content_type: "billboard/poster photo, success-story creative, or chained
      phone-screen UI flow"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: unique
  - section_id: sec-cost-table
    section_name: "Plan N cost estimate"
    section_archetype: evidence-block
    parent_slide_archetype: implementation
    relative_position: right-column
    section_purpose: "Quantifies the plan's cost, ending in a highlighted total."
    expected_content_type: "categorized or flat 2-column cost table with a total row"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Table shape (category-grouped vs. flat line-item) flexes page to page — same
         purpose, different construction, confirmed across p004/p005/p006."
block_schemas: ["blk.section-header-chip.001", "blk.product-mockup-flow.001"]
content_fit_rules:
  - "Fits a multi-plan deck where each numbered plan needs its own execution-step device,
     supporting creative, and standalone cost estimate on one page"
replication_rules:
  - "Keep the gold title band and corner competition logo identical across every plan page"
  - "Keep the dashed-border, right-column cost-table convention"
flexible_rules:
  - "Execution-step device construction varies freely per page (dotted timeline, icon-badge
     chain, or chevron list)"
  - "Cost-table shape (categorized vs. flat) flexes per page"
anti_patterns:
  - "Do not assume one fixed step-sequence device — this deck deliberately varies it per plan"
downstream_generation_notes: >
  This deck's go-to-market-classified pages (p003, p007) share identical gold/navy chrome and
  cost-table conventions but were correctly reclassified go-to-market since they lack phases,
  owners, or a timeline (channel/campaign/cost content only) — per this task's discriminator.
  Orchestrator may want to note the shared chrome across both archetype-specific families as
  one deck's overall visual system, without merging the families themselves.
token_overrides:
  competition_brand: "Unstop Talent Park case-competition deck — gold/navy/dashed-border
    (src.strategy-unstop-talent-park)"
---

## Visual description

A gold title band with a corner competition logo tops each "Plan N" page. The center band
holds an execution-step device whose construction varies by page (a dotted-line icon+text
timeline, an arrow-chained circular icon-badge chain, or a chevron/arrow-connected list).
Supporting creative evidence (a billboard mockup, a success-story poster, or a chained
phone-screen UI flow) sits below or beside it. A dashed-border, right-column cost table closes
every page with a highlighted total.

## When to use / when not

Use for a per-segment execution-plan page in a multi-plan deck needing its own step device,
supporting creative, and cost estimate. Do not use for this deck's channel/campaign-only pages
(p003, p007) — those lack phases/owners/timeline and are correctly filed under this archetype's
go-to-market counterpart instead.

## Section composition

Required, in observed order: title -> execution-step device (construction varies) -> optional
supporting creative -> cost table (required, shape varies).

## Synthesis decisions

- **Thin evidence (OPEN).** All 3 observations share one source deck. Confidence capped at
  0.69 (review-required) per the single-source rule.
- **Boundary note, not a conflict.** This deck also contributes 2 observations to
  go-to-market (p003, p007) sharing the identical gold/navy chrome but correctly classified
  go-to-market by the source's own pass-2 review, since those pages carry channel-mix/campaign/
  cost content with no phases, owners, or timeline — exactly the discriminator this task asked
  reviewers to apply. Recorded here for cross-reference, not merged across archetypes per task
  boundaries.
- Execution-step device construction and cost-table shape both vary page to page; treated as
  flexible_rules, not a conflict, since the deck's own family_hints explicitly note it varies
  the device by design.

## Source gallery

- src.strategy-unstop-talent-park, page 4 — "Plan 2" (Tier 2/3 colleges), icon-badge step chain.
- src.strategy-unstop-talent-park, page 5 — "Plan 3" (AI chatbot engagement), phone-flow mockup.
- src.strategy-unstop-talent-park, page 6 — implementation-step x2 + product-mockup.
