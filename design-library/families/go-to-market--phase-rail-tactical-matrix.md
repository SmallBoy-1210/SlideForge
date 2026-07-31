---
spec_id: spec.go-to-market.phase-rail-tactical-matrix.001
spec_name: Go-to-Market — Phase-Rail Tactical Matrix
slide_archetype: go-to-market
design_family: phase-rail-tactical-matrix
source_references:
- source_id: src.test2
  pages:
  - 5
  note: 'Sole contributing observation (obs.test2.p005). Single-source draft — thin
    evidence. Part of this deck''s "dashboard_infographic_body" family (pp2-6) per
    its own family_hints, sharing the deck-wide Awareness/Consideration/Conversion
    funnel concept — but see Synthesis decisions for a flagged token conflict on that
    funnel''s color coding.

    '
confidence: 0.62
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A plain-titled media/channel plan built as a left-hand vertical phase-rail
  (3 colored cells: Awareness/Consideration/Conversion, each stating its budget %
  and date range) beside a 4-column x 3-row tactical matrix (Channels / Targeting
  / Creatives / Landing Page) whose column headers use their own unrelated color set.
  A pale-green dashed-outline closing note spans the bottom.

  '
use_cases:
- A funnel-phased media/channel plan where budget allocation, targeting logic, creative
  angle, and CTA must all be shown per phase in one scannable matrix
- Go-to-market slides that need to state a starting budget split explicitly and signal
  it will be iterated — paired with a closing assumption/next-step note
canvas:
  aspect_ratio: '16:9'
  grid: Top-left plain title; left-third phase rail (3 stacked cells); center-right
    4x3 matrix aligned to the rail's rows; bottom-strip closing note
  margins: Grid-aligned matrix with dashed row separators; phase-rail cells sized
    proportionally to budget weight
layout_zones:
- zone_id: title
  position: top-left
  section_id: sec-slide-title
- zone_id: phase-rail
  position: left-third
  section_id: sec-phase-rail
- zone_id: plan-matrix
  position: center
  section_id: sec-plan-matrix
- zone_id: closing-note
  position: bottom-strip
  section_id: sec-summary-note
reading_flow: 'Title -> top-to-bottom down the phase rail -> left-to-right across
  the matrix columns for each phase row -> bottom closing note.

  '
color_palette:
  awareness_phase: '#F4A94C'
  consideration_phase: '#5B9BD5'
  conversion_phase: '#8874C9'
  targeting_column_header: '#70AD47'
  closing_note_fill: '#D9EAD3'
typography:
  fonts: Plain bold black sans-serif title (no caps/color treatment, unlike other
    body slides in this deck); column headers bold black/white on solid color fills;
    body cells standard weight with bold spans for platform/tactic names
iconography: Brand platform logos (Google, Instagram, Facebook, YouTube, Amazon Advertising)
  used as literal channel icons within matrix cells
chart_patterns:
- none true chart — matrix/table only, no bar/line/pie objects on this page
section_archetypes:
- section_id: sec-slide-title
  section_name: '''Media Plan'' label'
  section_archetype: slide-title
  parent_slide_archetype: go-to-market
  relative_position: top-left
  section_purpose: Names the slide's content plainly, without an accompanying takeaway
    claim
  expected_content_type: short bold black title, left-aligned, no banner
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Unlike other body slides in this deck, the title here is plain black text with
    no color treatment or centering — a lighter-weight title style reserved for this
    planning-table slide
- section_id: sec-phase-rail
  section_name: Awareness/Consideration/Conversion budget rail
  section_archetype: phase-row
  parent_slide_archetype: go-to-market
  relative_position: left-third
  section_purpose: Anchors the matrix rows to the 3 funnel phases and states each
    phase's budget share, date range, and geo split
  expected_content_type: 3 stacked colored rail cells (orange/blue/purple), each with
    phase name, date range, and budget % + geo-split text
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Same 3-phase funnel color coding (orange/blue/purple) as this deck's p006 funnel
    diagram, reinforcing an apparent phase palette — but see Synthesis decisions for
    cross-page inconsistency in this same deck
- section_id: sec-plan-matrix
  section_name: Channels / Targeting / Creatives / Landing Page matrix
  section_archetype: framework-diagram-zone
  parent_slide_archetype: go-to-market
  relative_position: center
  section_purpose: Lays out the concrete tactical plan — which channels, targeting
    logic, creative angles, and CTAs — for each funnel phase
  expected_content_type: 4-column x 3-row matrix; each cell mixes channel/platform
    logos with bullet or prose detail
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Column headers are solid-fill colored boxes (orange/green/purple/blue) that don't
    match the row-phase colors, giving the matrix a 2-axis color system (columns =
    plan dimension, rail = funnel phase)
  - Dashed horizontal rules separate the 3 phase rows within each column
  - 'Render-verified 2026-07-29 (src.test2 p005): despite the ''funnel-phased media
    plan'' / ''funnel-phase concept'' wording elsewhere in this spec, no tapering
    funnel shape, closed cycle, layered pyramid, root/branch tree, or 2x2 grid is
    drawn anywhere on the page. The zone is a plain 4-column x 3-row grid/table (Channels/Targeting/Creatives/Landing
    Page columns x Awareness/Consideration/ Conversion rows) paired with a separate
    colored phase-rail -- none of the 5 framework-diagram-zone candidate blocks fit;
    see block_gap_note. The ''funnel'' language in this spec''s prose is marketing-funnel
    terminology, not a drawn diagram.'
  block_gap_note: sec-plan-matrix is a tactical grid/table (4 columns x 3 rows, each
    cell mixing channel-logo icons with bullet/prose detail), not a framework diagram.
    It does not match funnel-diagram, flywheel-diagram, pyramid-diagram, issue-tree,
    or two-by-two-matrix -- there is no tapering, no closed cycle, no layered hierarchy,
    no root/branch decomposition, and no 2-axis positioning grid, just a labeled data
    grid. Closest in spirit to a ruled/matrix table treatment, but that block family
    is scoped to evidence-block, not framework-diagram-zone, in this taxonomy. Left
    unlinked rather than forced.
- section_id: sec-summary-note
  section_name: Equal-budget/optimize closing note
  section_archetype: next-step-callout
  parent_slide_archetype: go-to-market
  relative_position: bottom-strip
  section_purpose: States the plan's starting assumption and signals it will be iterated
    based on performance data
  expected_content_type: single-sentence rounded callout, bold key phrases
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Pale-green dashed-outline rounded rectangle spanning most of the slide width,
    bottom-anchored
block_schemas:
- blk.ruled-comparison-table.001
- blk.staged-sequence-row.001
content_fit_rules:
- Fits a 3-phase x 4-dimension tactical plan (12 cells) where budget share per phase
  must also be visually legible via rail-cell height
- Best where the deck already carries a funnel-phase concept elsewhere, reinforcing
  continuity — though see the flagged palette caveat below
replication_rules:
- Keep the phase-rail and matrix vertically aligned row-for-row
- Keep the plain (non-bannered, non-centered) title style — distinct from this deck's
  other, more decorated body-slide titles
flexible_rules:
- Column count/dimension set (Channels/Targeting/Creatives/Landing Page) may flex
  per plan
- Closing note may be dropped where no explicit budget-iteration caveat is needed
anti_patterns:
- Do not assume the phase-rail's orange/blue/purple mapping is a fixed, deck-wide
  funnel-color legend — this deck reuses/reassigns the same three hues inconsistently
  across other funnel pages (see Synthesis decisions)
- Do not merge the rail's phase colors with the matrix's column colors — the deck
  deliberately keeps these as two independent color axes
downstream_generation_notes: 'Single-source draft. This deck''s own _deck-tokens.yaml
  explicitly documents a "funnel_palette_inconsistency": the Awareness/Consideration/Conversion
  concept is restated on 4 separate pages (this one plus p004, p006, p010) with 4
  different color mappings and no shared legend, and flags this as evidence of multi-author
  styling rather than a deliberate code. Downstream generation should NOT infer a
  fixed funnel-phase color token from this spec alone.

  '
token_overrides:
  competition: IIM Kozhikode case-competition deck (src.test2)
block_link_basis: 'orchestrator ruling 2026-07-30: the zone render-verified as a plain
  4x3 grid (Channels/Targeting/Creatives/Landing Page x Awareness/Consideration/Conversion).
  The verification brief offered only the five parametric DIAGRAM blocks, so ''none
  fit'' was correct for the options given - but a ruled criterion grid is a table,
  and blk.ruled-comparison-table.001 builds it'
---

## Visual description

A plain, uncentered black title ("Media Plan") sits top-left with no banner or color
treatment — a deliberately lighter title style than this deck's other body slides. A
left-third vertical rail holds 3 colored cells (orange Awareness, blue Consideration, purple
Conversion), each stating budget %, date range, and geo split, with cell height scaled to
budget share (60/20/10). To its right, a 4-column x 3-row matrix (Channels / Targeting /
Creatives / Landing Page) uses its own independent solid-color column headers and mixes
platform-logo icons with bullet/prose detail per cell, separated by dashed row rules. A
full-width pale-green dashed-outline closing note anchors the bottom.

## When to use / when not

Use for a funnel-phased channel plan that must show budget allocation, targeting logic,
creative direction, and landing-page CTA together in one matrix, phase by phase. Do not use
where the plan's substance is better served by short topic cards (no numeric/tactical
matrix needed) — see this archetype's `dashed-card-marketing-mix` sibling family — or where
two separable work-streams (e.g. retail + media) need independent internal phasing, better
served by the `dual-band-channel-timeline` sibling family.

## Section composition

Required, in observed order: title (slide-title) → phase rail (phase-row) → tactical matrix
(framework-diagram-zone). Closing note (next-step-callout) is optional. All were marked
`required` except the closing note in the sole observation — treat as provisional pending
corroboration.

## Synthesis decisions

- **Thin evidence (OPEN):** Drawn from exactly one observation (obs.test2.p005). Confidence
  capped at 0.69 by the single-source rule, but held further below at 0.62 because of the
  unresolved cross-page palette conflict below.
- **OPEN — funnel-phase color conflict, same deck.** The source deck's own `_deck-tokens.yaml`
  documents that this exact Awareness/Consideration/Conversion concept appears on 4 pages
  (this one, p004, p006, p010) with 4 mutually inconsistent color mappings, and one page
  (p006) drops per-stage color coding entirely. This spec's `sec-phase-rail` color reading
  (orange/blue/purple) is therefore recorded as this-page-only evidence, not a stable
  deck-wide or family-wide funnel-color token — flagged for the orchestrator rather than
  resolved by picking one mapping.
- Not merged with test6, test8, or test4's go-to-market observations: distinct color system,
  distinct section composition (single matrix vs. 3-column card grid, 2-band dual-timeline,
  or financial-hybrid) — structural, not cosmetic, differences.

## Source gallery

- src.test2, page 5 (obs.test2.p005) — sole source. IIM Kozhikode case-competition deck;
  "Media Plan" phase-rail + tactical-matrix slide.
