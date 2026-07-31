---
spec_id: spec.implementation.phased-timeline-narrative.001
spec_name: Implementation — Phased-Timeline Narrative
slide_archetype: implementation
design_family: phased-timeline-narrative
source_references:
- source_id: src.finance-hdfc-life-aspire
  pages:
  - 11
  note: timeline-band + comparison-criterion-row + risk-mitigation-box, no workstream
    lanes.
- source_id: src.marketing-asian-paints-canvas
  pages:
  - 5
  note: phase-row + supporting-rationale x2.
- source_id: src.marketing-asian-paints-canvas-round-2
  pages:
  - 7
  note: phase-row x2 + framework-diagram-zone.
- source_id: src.marketing-canvas-teamphoenix-xlri-copy-2
  pages:
  - 5
  note: phase-row + framework-diagram-zone + supporting-rationale x2.
- source_id: src.marketing-colgate-transcend-2025
  pages:
  - 8
  note: phase-row + timeline-band, sparse.
- source_id: src.marketing-drl-ac-dc
  pages:
  - 8
  note: phase-row + executive-takeaway + stat-cluster.
- source_id: src.marketing-rebel-foods
  pages:
  - 12
  note: phase-row + timeline-band.
- source_id: src.others-asian-paints-chain-reaction
  pages:
  - 4
  note: phase-row + framework-diagram-zone x2.
- source_id: src.others-pwc
  pages:
  - 8
  note: phase-row + framework-diagram-zone.
- source_id: src.others-redefine
  pages:
  - 8
  note: timeline-band + phase-row, sparse.
- source_id: src.others-renew
  pages:
  - 3
  - 8
  note: 'p003: phase-row x2. p008: phase-row + evidence-block.'
- source_id: src.others-renew-2
  pages:
  - 11
  note: phase-row x2, very sparse.
- source_id: src.prod-analytics-big-basket-now-2024
  pages:
  - 8
  note: timeline-band Gantt + phase-row (chevron flow) + owner-responsibility-box
    captions.
- source_id: src.prod-analytics-isb-analytics-strategy
  pages:
  - 4
  note: 'phase-row + supporting-rationale x2 + option-column. Secondary archetype:
    go-to-market.'
- source_id: src.prod-analytics-makemytripyoungturks
  pages:
  - 9
  note: framework-diagram-zone x2 + timeline-band.
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 10
  note: timeline-band + framework-diagram-zone, multi-page merged record.
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 10
  note: phase-row, dense multi-zone page, low confidence (0.60), secondary financial-projection.
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 11
  note: phase-row + timeline-band.
- source_id: src.strategy-avalon-suntzu
  pages:
  - 16
  note: timeline-band + phase-row x4.
- source_id: src.strategy-binance
  pages:
  - 6
  note: phase-row + chart-zone + implementation-step.
- source_id: src.strategy-flipkart-wired-7-0-hr-track
  pages:
  - 12
  note: phase-row x2 + annotation-layer.
- source_id: src.strategy-mmt-young-turks
  pages:
  - 6
  note: phase-row + comparison-criterion-row + evidence-block.
- source_id: src.strategy-natwest-2022
  pages:
  - 7
  note: phase-row + framework-diagram-zone.
confidence: 0.75
status: usable
visual_summary: 'A phase-row (named, sequential stages) and/or timeline-band (dated
  axis) establishes the rollout sequence as the slide''s single organizing device,
  WITHOUT a workstream-lane grid crossing it. The remaining canvas supports that sequence
  with one or two secondary elements — most often a framework-diagram-zone, but also
  comparison-criterion-row, stat-cluster, executive-takeaway, evidence-block, or an
  owner-responsibility-box of captions beneath a chevron flow. This is the simpler,
  single-axis counterpart to the archetype''s workstream-lane-swimlane-roadmap family:
  one phased sequence, not a full grid.

  '
use_cases:
- A single-track execution rollout (not multiple parallel workstreams) that needs
  its phases/dates named explicitly, with supporting diagram or evidence
- A lighter-weight implementation slide where a full swimlane grid would be overkill
canvas:
  aspect_ratio: '16:9'
  grid: Top-band title; phase-row and/or timeline-band as the dominant time-anchor;
    1-2 supporting zones (diagram, evidence, or stat) filling the remaining canvas
  margins: Varies from very sparse (2-section pages) to dense (comparison/evidence-heavy
    pages)
layout_zones:
- zone_id: title
  position: top-band
  section_id: sec-title
- zone_id: time-sequence
  position: upper-band or full-width
  section_id: sec-phase-sequence
- zone_id: supporting-content
  position: remaining canvas — center, right column, or bottom band
  section_id: sec-supporting-content
reading_flow: 'Title, then the phase/timeline sequence left-to-right (or top-to-bottom),
  with supporting diagram/evidence read either in parallel or immediately following.

  '
color_palette:
  note: 'No shared palette across the 17+ contributing decks — entirely deck-specific.
    See Synthesis decisions.

    '
typography:
  font_tendency: Sans-serif throughout; bold phase-name labels are the one recurring
    convention across all contributing decks
iconography: Not a shared convention — varies freely by deck
chart_patterns:
- Chevron/arrow phase strips (most common)
- Dated-axis timeline bands, sometimes rendered as a Gantt bar chart (prod-analytics-
  big-basket-now-2024)
section_archetypes:
- section_id: sec-title
  section_name: Rollout/plan title
  section_archetype: slide-title
  parent_slide_archetype: implementation
  relative_position: top-band
  section_purpose: Names the execution topic, plainly.
  expected_content_type: short bold topic label
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-phase-sequence
  section_name: Phase or timeline sequence
  section_archetype: phase-row
  parent_slide_archetype: implementation
  relative_position: upper-band or full-width
  section_purpose: Establishes the single rollout sequence the rest of the slide supports.
  expected_content_type: named sequential phases (chevron/arrow strip) and/or a dated
    timeline axis, with no crossing workstream-lane grid
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - May render as phase-row alone, timeline-band alone, or both together (most common)
    — treated as one interchangeable time-anchor section.
  - Phase count ranges from 2 to 4+ across contributing decks.
- section_id: sec-supporting-content
  section_name: Supporting diagram/evidence
  section_archetype: framework-diagram-zone
  parent_slide_archetype: implementation
  relative_position: remaining canvas
  section_purpose: Grounds the phase sequence in a diagram, comparison, stat, or takeaway.
  expected_content_type: 'varies widely: a single framework diagram, a comparison-criterion
    row, stat-cluster, executive-takeaway, evidence-block, or owner-caption row beneath
    a chevron flow'
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Content type is the family's main flex point — 8+ distinct secondary section archetypes
    were observed across the 22 contributing observations. Treated as cosmetic/optional
    variety around a fixed phase-sequence core, not a structural conflict.
block_schemas:
- blk.staged-sequence-row.001
content_fit_rules:
- Fits a single-track rollout (one sequence of phases/dates) that does not need to
  cross that sequence against multiple parallel workstream rows
- Scales from a very sparse 2-section page (others-renew-2 p011) to a dense multi-zone
  page (prod-analytics-winzoboss5-national p010)
replication_rules:
- Keep the phase/timeline sequence as the single dominant time-anchor — do not add
  a crossing workstream-lane grid, which would move this into the sibling workstream-lane-swimlane-roadmap
  family instead
flexible_rules:
- Supporting content type is fully flexible (diagram, comparison, stat, takeaway,
  evidence, owner-caption row) — this is this family's expected variety, not a defect
- Phase count and whether phase-row, timeline-band, or both render flexes per deck
- Color palette is entirely deck-specific
anti_patterns:
- Do not add a workstream-lane row structure — once the phase sequence is crossed
  with multiple functional lanes, the slide belongs to the workstream-lane-swimlane-roadmap
  family instead
- Do not assume a shared color token exists for phase names or highlight states
downstream_generation_notes: 'This is the archetype''s largest and most cross-deck-corroborated
  family (22 observations across 21 independent decks) — a genuinely common, low-complexity
  implementation treatment. Given the size and diversity of secondary content, orchestrator
  may want to consider whether finer sub-families (e.g. "phase-plus-diagram" vs. "phase-plus-comparison")
  would better serve retrieval precision, at the cost of splitting a well-corroborated
  cluster.

  '
token_overrides:
  note: No shared palette; entirely deck-specific. See per-source token_readings.
source_decks: 23
effective_source_decks: 21
lineage_note: 'Deck count overstates independent evidence: winzoboss5 (2 decks ->
  1 voice); renew (2 decks -> 1 voice). These are rounds or draft/final versions of
  a single submission, not independent design voices. Confidence must follow effective
  voices, not deck count.'
---

## Visual description

A phase-row (named sequential stages, usually a chevron/arrow strip) and/or a timeline-band
(dated axis) is the slide's single organizing device. No workstream-lane grid crosses it.
Supporting content fills the remainder of the canvas and varies freely across the 22
contributing observations: a framework diagram, a comparison-criterion row, a stat-cluster, an
executive-takeaway, an evidence-block, or a row of owner captions beneath a chevron flow.

## When to use / when not

Use for a single-track execution rollout where naming the phases/dates is the point, and no
crossing multi-workstream grid is needed. Do not use where the plan genuinely spans multiple
parallel functions/teams that each need their own lane — see the
`workstream-lane-swimlane-roadmap` sibling family for that denser case.

## Section composition

Required, in observed order: title -> phase/timeline sequence (phase-row and/or timeline-band).
Supporting content (framework-diagram-zone or another evidence/comparison/stat section) is
optional and highly variable in type — present on the large majority of the 22 observations,
but its specific archetype is this family's main flex point, not a fixed requirement.

## Synthesis decisions

- **Very strong cross-deck corroboration.** 22 observations across 21 independent decks
  (finance, marketing, product-analytics, strategy, and general "others" source categories all
  represented) converge on the same minimal structural signature: one phase/timeline sequence,
  no crossing workstream lanes. Confidence set at 0.75, near the top of the review-required
  band, reflecting the confidence rubric's +0.05-0.10 adjustment for abundant consistent
  sources.
- **OPEN — supporting-content diversity is large.** At least 8 distinct secondary section
  archetypes were observed (framework-diagram-zone, comparison-criterion-row, stat-cluster,
  executive-takeaway, evidence-block, option-column, chart-zone, owner-responsibility-box).
  This is recorded as the family's expected flex point rather than forced into one dominant
  secondary type — but the orchestrator may reasonably choose to split this into narrower
  sub-families at synthesis time (see downstream_generation_notes).
- **OPEN — one low-confidence, secondary-tagged member.** prod-analytics-winzoboss5-national
  p010 carries only 0.60 classification confidence and a `financial-projection` secondary tag;
  included here on the strength of its phase-row section, but flagged as the weakest single
  contributor to this cluster.
- No shared color palette across contributing decks — treated as expected diversity, not a
  conflict to resolve.

## Source gallery

- src.finance-hdfc-life-aspire, page 11; src.marketing-asian-paints-canvas, page 5;
  src.marketing-asian-paints-canvas-round-2, page 7; src.marketing-canvas-teamphoenix-xlri-
  copy-2, page 5; src.marketing-colgate-transcend-2025, page 8; src.marketing-drl-ac-dc, page 8;
  src.marketing-rebel-foods, page 12; src.others-asian-paints-chain-reaction, page 4;
  src.others-pwc, page 8; src.others-redefine, page 8; src.others-renew, pages 3 and 8;
  src.others-renew-2, page 11; src.prod-analytics-big-basket-now-2024, page 8;
  src.prod-analytics-isb-analytics-strategy, page 4; src.prod-analytics-makemytripyoungturks,
  page 9; src.prod-analytics-winzo-boss-2024-2, page 10; src.prod-analytics-winzoboss5-national,
  page 10; src.prod-analytics-winzoboss5-national-2, page 11; src.strategy-avalon-suntzu, page 16;
  src.strategy-binance, page 6; src.strategy-flipkart-wired-7-0-hr-track, page 12;
  src.strategy-mmt-young-turks, page 6; src.strategy-natwest-2022, page 7.
