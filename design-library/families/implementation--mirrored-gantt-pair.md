---
spec_id: spec.implementation.mirrored-gantt-pair.001
spec_name: "Mirrored Colored-Cell Gantt Pair"
slide_archetype: implementation
design_family: mirrored-gantt-pair
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
confidence: 0.62
source_references:
  - source_id: src.test4
    pages: [9]
    note: >
      Sole contributing observation (obs.test4.p009). Single-source, single-observation draft
      — thin evidence. Classification itself is a hybrid: primary `implementation` with
      `secondary_archetype: roadmap` at 0.88 confidence, meaning with n=1 there is no way to
      confirm which purpose (schedule-as-plan vs. schedule-as-sequencing) would dominate a
      second instance. Confidence held at 0.62, below the 0.69 single-source cap, because of
      this unresolved hybrid signal.
visual_summary: >
  A clean, sparse slide: a short bold word on a yellow rounded banner ("Implementation Gantt
  charts") sits top-center over two mirrored 7-row x 8-month colored-cell schedule tables
  placed side by side, one per feature. Each task row is shaded a distinct pastel per
  development phase (green=concept, gray=approvals/mockups, peach=development, blue-gray=beta
  testing, tan/orange=launch/promotion). A thin orange footer strip with the deck's
  WIRED + Power-of-1 logo lockup closes the bottom edge. Notably airier than most of this
  deck's other content slides.
use_cases:
  - "Comparing the phased build/rollout schedule of two (or more) parallel features/initiatives side by side using a native, fully-editable table rather than a chart object"
  - "A clean, low-narrative schedule-summary page late in a deck, where the schedule itself (not supporting rationale or evidence) is the entire content"
canvas:
  aspect_ratio: "16:9 widescreen"
  grid: "top-center banner, two mirrored Gantt tables side by side filling ~60% of canvas height, generous whitespace below before the footer"
  margins: "much more whitespace than this deck's other content slides — one of its cleanest pages"
layout_zones:
  - zone_id: banner
    position: top-center
    approx_size: "40% x 8%"
    section_id: sec-gantt-banner
  - zone_id: gantt-left
    position: left-half
    approx_size: "48% x 55%"
    section_id: sec-gantt-chart
  - zone_id: gantt-right
    position: right-half
    approx_size: "48% x 55%"
    section_id: sec-gantt-chart
  - zone_id: footer
    position: bottom-strip
    approx_size: "100% x 6%"
    section_id: sec-footer-branding
reading_flow: "Banner first, then the left Gantt table top-to-bottom, then the right Gantt table top-to-bottom."
color_palette:
  yellow_banner: "#FFC220 Flipkart/competition yellow-gold — section-label banner, consistent with this deck's cross-slide token"
  orange_footer: "#F2662A Flipkart/competition orange — footer strip, paired with WIRED + Power-of-1 logo lockup on every content slide in this deck"
  navy_text: "navy/black table borders and header text"
  phase_fills: "pastel per-phase cell fills — green (concept), gray (approvals/mockups), peach (development), blue-gray (beta testing), tan/orange (launch/promotion); consistent between the two mirrored tables"
  background: "#FFFFFF white"
typography:
  body: "Bold table header text; regular task-name cells; bold parenthetical sub-descriptions beneath each task name"
iconography: "None"
chart_patterns:
  - "Colored-cell Gantt table (native table, not a chart object) — see blk.colored-cell-gantt.001"
  - "Identical phase-color token reused verbatim between the two mirrored tables"
section_archetypes:
  - section_id: sec-gantt-banner
    section_name: '"Implementation Gantt charts" section banner'
    section_archetype: slide-title
    parent_slide_archetype: implementation
    relative_position: top-center
    section_purpose: "Labels the slide's topic as a short section heading."
    expected_content_type: "short bold label on a yellow rounded banner"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: []
    section_specific_rules: []
  - section_id: sec-gantt-chart
    section_name: "Feature implementation Gantt table"
    section_archetype: timeline-band
    parent_slide_archetype: implementation
    relative_position: "left-half / right-half"
    section_purpose: "Shows the phased development schedule for each feature."
    expected_content_type: "7-row task list x 8 month-column colored-cell schedule table, one per feature"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.colored-cell-gantt.001"]
    section_specific_rules:
      - "Two mirrored instances observed (Flipkart Friends left, Flipkart Stars right), both spanning Oct 2022-May 2023."
      - "Each task row uses a distinct pastel fill color per phase; the phase-color mapping is identical across both mirrored tables — see blk.colored-cell-gantt.001, whose own visual_rules cite this exact page as evidence that the palette must stay consistent when the block repeats."
  - section_id: sec-footer-branding
    section_name: "Deck footer lockup"
    section_archetype: logo-strip
    parent_slide_archetype: implementation
    relative_position: bottom-strip
    section_purpose: "Persistent deck branding."
    expected_content_type: "WIRED + Power-of-1 logo lockup on an orange bar"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: []
    section_specific_rules: []
block_schemas: ["blk.colored-cell-gantt.001"]
content_fit_rules:
  - "Fits exactly two (or a small fixed number of) parallel feature/workstream schedules that share the same time axis and phase taxonomy"
  - "Best when the schedule itself is the entire message — no room/need in this treatment for supporting rationale, evidence, or narrative framing on the same slide"
replication_rules:
  - "Keep the pastel phase-fill palette consistent across all mirrored tables on the slide — this is the block's own core visual rule (blk.colored-cell-gantt.001)"
  - "Keep the table-based (not native-Gantt-object) construction — matches the corpus-wide convention noted on the block schema"
  - "Keep generous surrounding whitespace; this page is a deliberate density outlier (cleanest page in its deck) relative to this deck's denser content slides"
flexible_rules:
  - "Number of mirrored tables may vary with the number of features/workstreams being scheduled (only 2 observed)"
  - "Row count and phase taxonomy per table may vary with the underlying project plan"
  - "Banner text and footer lockup are swappable per deck/brand"
anti_patterns:
  - "Do not add native chart/Gantt objects — the shaded-table idiom is the deliberate, deck-wide convention (per blk.colored-cell-gantt.001, no native Gantt chart object appears anywhere in the corpus)"
  - "Do not assume this treatment always carries a `roadmap` framing — this single instance was classified as a hybrid implementation/roadmap slide, and with n=1 it is unclear which reading generalizes (see Synthesis decisions)"
downstream_generation_notes: >
  Directly reuses blk.colored-cell-gantt.001, whose own source_references already include this
  exact page (src.test4, p9) alongside src.test2 p5. That block is itself only review-required
  (confidence 0.60, two-deck evidence) — this family spec inherits that same evidentiary
  thinness one level up, compounded by being single-observation at the family level.
token_overrides:
  competition_brand: "Flipkart WIRED 6.0 Campus Case Challenge brand kit (navy/yellow/orange + WIRED/Power-of-1 lockup) per src.test4 _deck-tokens.yaml — institution/competition-specific, not a shared-token candidate."
---

## Visual description

A short bold word sits inside a yellow rounded banner top-center. Below it, two identical-
structure colored-cell Gantt tables sit side by side — each a 7-row task list against an
8-month column header, with contiguous cell runs shaded a consistent pastel per development
phase (green/gray/peach/blue-gray/tan-orange). Bold parenthetical sub-descriptions sit beneath
each task name. The page is notably airier than the rest of its deck's content slides, with a
thin orange footer strip and logo lockup closing the bottom edge.

## When to use / when not

Use for a clean, editable, side-by-side comparison of two parallel initiatives' build
schedules, where a native shaded table (not a chart object) is the desired idiom and no
supporting rationale needs to share the page. Do not use where the slide also needs to carry
research evidence, validation methodology, or release-staging detail alongside the schedule —
that denser combination is this archetype's `roadmap-band-triad` family (src.test9) instead,
which pairs a custom timeline with three detail columns rather than two bare schedule tables.

## Section composition

Required, in observed order: banner (`slide-title`) -> two mirrored schedule tables
(`timeline-band`, `repeated-fixed` at 2 instances) read left-to-right -> footer branding
(`logo-strip`, optional). With only one observation there is no evidence yet on whether the
mirrored-pair count is truly fixed at 2 or could flex — `repeated-fixed` here reflects this
single instance's own extraction call, not a corroborated generalization.

## Synthesis decisions

- **Thin evidence (OPEN).** Exactly one observation contributes to this family. Confidence
  capped per the single-source rule; held at 0.62 rather than the 0.69 ceiling because of the
  additional hybrid-classification signal below.
- **OPEN — hybrid archetype fit, unresolved with n=1.** The sole observation's classification
  carries `secondary_archetype: roadmap` at the same 0.88 confidence as its primary
  `implementation` call. A single instance cannot establish whether this treatment's "true"
  identity is an implementation-plan schedule or a roadmap-style sequencing chart — the two
  readings are recorded here unreconciled. This is exactly the kind of hybrid-slide ambiguity
  the confidence rubric and CLAUDE.md's escalation ladder reserve for orchestrator judgment;
  it is not resolved in this draft.
- No section-ordering or zone-geometry conflict to record — again, only one source record
  exists, so there is nothing yet to disagree with it.

## Source gallery

- `src.test4` p9 (obs.test4.p009) — sole source. Flipkart WIRED 6.0 Campus Case Challenge deck;
  mirrored Flipkart Friends / Flipkart Stars Gantt-table pair, Oct 2022-May 2023.
