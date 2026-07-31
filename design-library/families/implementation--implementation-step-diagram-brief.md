---
spec_id: spec.implementation.implementation-step-diagram-brief.001
spec_name: Implementation — Implementation-Step Diagram Brief
slide_archetype: implementation
design_family: implementation-step-diagram-brief
source_references:
- source_id: src.others-jsw-2023
  pages:
  - 4
  note: key-message-banner + framework-diagram-zone + implementation-step.
- source_id: src.strategy-sparsh-iimb-submission
  pages:
  - 4
  note: framework-diagram-zone + implementation-step + annotation-layer + risk-mitigation-box
    + supporting-rationale.
- source_id: src.marketing-asian-paints-canvas-2020
  pages:
  - 5
  note: implementation-step x2 + product-mockup x2 + annotation-layer + supporting-rationale
    x2 + evidence-block + framework-diagram-zone + insight-card.
confidence: 0.7
status: usable
visual_summary: 'A numbered or arrow-chained implementation-step sequence (not a phase-row/timeline
  axis) anchors the execution argument, paired with a framework-diagram-zone that
  grounds the steps in a concrete mechanism or architecture. Supporting risk, annotation,
  or product-mockup content fills the remaining canvas. Distinguished from phased-timeline-narrative
  by using a numbered step device rather than a dated/phased axis, and from workstream-lane-swimlane-
  roadmap by having no crossing lane grid.

  '
use_cases:
- An execution slide whose sequencing is naturally a numbered 'how it works' step
  list rather than a dated phase/timeline, paired with a diagram of the mechanism
  itself
canvas:
  aspect_ratio: '16:9'
  grid: Top-band title/key-message; framework-diagram-zone and implementation-step
    sequence sharing the body, arrangement varies by page; optional risk/annotation/mockup
    support
  margins: Dense; varies from a compact 3-section page (jsw-2023) to a very dense
    9-section page (canvas-2020 p005)
layout_zones:
- zone_id: title
  position: top-band
  section_id: sec-title
- zone_id: diagram
  position: center or upper body
  section_id: sec-diagram
- zone_id: step-sequence
  position: adjacent to or below the diagram
  section_id: sec-step-sequence
- zone_id: supporting-content
  position: remaining canvas
  section_id: sec-supporting-content
reading_flow: 'Title, then the diagram and its numbered step sequence read together
  (diagram establishes the mechanism, steps walk through it), with supporting risk/annotation/mockup
  content read as a parallel or closing track.

  '
color_palette:
  note: No shared palette across the 3 contributing decks — entirely deck-specific.
typography:
  font_tendency: Sans-serif; bold numbered step labels are the one recurring convention
iconography: Not a shared convention across the 3 decks
chart_patterns: []
section_archetypes:
- section_id: sec-title
  section_name: Execution topic title
  section_archetype: slide-title
  parent_slide_archetype: implementation
  relative_position: top-band
  section_purpose: Names the execution mechanism/topic.
  expected_content_type: short bold title, occasionally a claim-style key-message-banner
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-diagram
  section_name: Mechanism/architecture diagram
  section_archetype: framework-diagram-zone
  parent_slide_archetype: implementation
  relative_position: center or upper body
  section_purpose: Grounds the implementation steps in a concrete mechanism or architecture.
  expected_content_type: a labeled diagram the numbered steps refer back to
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-step-sequence
  section_name: Numbered implementation-step sequence
  section_archetype: implementation-step
  parent_slide_archetype: implementation
  relative_position: adjacent to or below the diagram
  section_purpose: Walks through the ordered actions that operationalize the diagram.
  expected_content_type: numbered or arrow-chained step boxes, 2 or more per page
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - canvas-2020 p005 uses 2 separate implementation-step groups on one page — a repeated-variable,
    not fixed, count.
- section_id: sec-supporting-content
  section_name: Supporting risk/annotation/mockup content
  section_archetype: risk-mitigation-box
  parent_slide_archetype: implementation
  relative_position: remaining canvas
  section_purpose: Adds risk callouts, diagram annotations, or product-mockup evidence.
  expected_content_type: 'varies: risk-mitigation-box, annotation-layer, or product-mockup'
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: repeated-variable
block_schemas:
- blk.staged-sequence-row.001
content_fit_rules:
- Fits an execution argument built around a numbered mechanism walkthrough rather
  than a dated phase/timeline or a multi-workstream grid
replication_rules:
- Keep the diagram and its numbered step sequence visually paired — the steps should
  read as an explanation of the diagram, not a separate, unrelated list
flexible_rules:
- Number of step sequences per page and supporting-content type both flex freely
anti_patterns:
- Do not substitute a dated phase-row/timeline for the numbered step sequence — that
  moves the slide into the phased-timeline-narrative sibling family instead
downstream_generation_notes: 'Thinner cluster than this archetype''s two flagship
  families (3 decks vs. 10-21), but structurally distinct enough from both to warrant
  its own family rather than forcing these 3 observations into either.

  '
token_overrides:
  note: No shared palette; entirely deck-specific.
---

## Visual description

A numbered or arrow-chained implementation-step sequence pairs with a framework-diagram-zone
that grounds the steps in a concrete mechanism or architecture. A title sits top-band (plain or
occasionally claim-style). Supporting risk callouts, diagram annotations, or product-mockup
evidence fill the remaining canvas, varying freely by page.

## When to use / when not

Use where the execution argument is naturally a numbered "how it works" walkthrough tied to a
diagram, rather than a dated phase/timeline or a multi-workstream grid. Do not use for a dated
rollout schedule (see `phased-timeline-narrative`) or a multi-function execution grid (see
`workstream-lane-swimlane-roadmap`).

## Section composition

Required, in observed order: title -> diagram + numbered step sequence (paired, order varies by
page). Supporting risk/annotation/mockup content is optional and varies freely in type.

## Synthesis decisions

- **Thin-to-moderate evidence.** 3 observations across 3 independent decks (others-jsw-2023,
  strategy-sparsh-iimb-submission, marketing-asian-paints-canvas-2020) — enough for cross-deck
  corroboration above the single-source cap, but still a small sample. Confidence set at 0.70,
  the minimum usable threshold, kept `review-required` given the small n.
- No section-ordering or zone-geometry conflicts identified across the 3 contributing
  observations at the section-skeleton level available for this pass; supporting-content type
  varies freely and is treated as expected flexibility.
- **Not independently re-read for this draft beyond section-skeleton and family_hints level**
  for others-jsw-2023 and strategy-sparsh-iimb-submission — cluster membership rests on shared
  implementation-step + framework-diagram-zone signature in the extraction records; a full
  render re-check is recommended before promoting this family to `usable`.

## Source gallery

- src.others-jsw-2023, page 4.
- src.strategy-sparsh-iimb-submission, page 4.
- src.marketing-asian-paints-canvas-2020, page 5.
