---
spec_id: spec.implementation.chevron-annotated-diagram.001
spec_name: "Chevron-Flanked Network Diagram with Node Annotations"
slide_archetype: implementation
design_family: chevron-annotated-diagram
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
confidence: 0.65
source_references:
  - source_id: src.test3
    pages: [3]
    note: >
      Sole contributing observation (obs.test3.p003). Single-source, single-observation draft
      — thin evidence. Classification confidence is high (0.90) and unhybridized (no
      secondary_archetype recorded), but the record itself is unusually dense (8 distinct
      section entries covering title, dual chevron-nav bands, a central diagram, two
      annotation-cluster columns, a summary strip, and a logo strip) — held below the 0.69
      single-source cap because a single instance cannot establish which of these 8 zones are
      structurally required vs. incidental to this one slide's specific two-topic framing.
visual_summary: >
  A very dense distribution-network execution slide. A two-part title names two strategy
  topics side by side over a full-width rule. A 3-label chevron progress band (case-phase
  navigation, second stage active) sits just below. The canvas center holds a labeled
  distribution-network diagram (Manufacturing -> Centralized DC -> Transit Location ->
  Depot/TDP) connected by truck-icon arrows, flanked left and right by stacked, color-tabbed
  annotation boxes explaining per-cluster (K1-K4) inventory/replenishment rules at each node.
  A dashed-border summary line closes the argument along the bottom, followed by a second
  chevron band (third stage active) showing the slide bridges two case phases. A small
  dual-logo lockup sits in the header corner.
use_cases:
  - "An execution slide that must ground a strategic recommendation in a concrete physical network diagram, with per-cluster/per-segment operating rules annotated directly at each node rather than in a separate table"
  - "A slide that bridges two adjacent phases of a multi-phase case argument (here: network design and replenishment strategy) and needs to visually signal that bridge via a persistent deck-level navigation device shown twice"
canvas:
  aspect_ratio: "16:9"
  grid: "top-band dual title over a full rule; chevron nav band; center diagram flanked by left-third/right-third annotation stacks; bottom-strip summary line then a second chevron band"
  margins: "very tight; annotation boxes sit nearly touching with minimal margin"
layout_zones:
  - zone_id: title-zone
    position: top-band
    approx_size: "100% x 10%"
    section_id: sec-title-dual
  - zone_id: chevron-top-zone
    position: "r2c1"
    approx_size: "100% x 6%"
    section_id: sec-nav-chevron-top
  - zone_id: diagram-zone
    position: center
    approx_size: "40% x 55%"
    section_id: sec-network-diagram
  - zone_id: annotation-left-zone
    position: left-third
    approx_size: "28% x 55%"
    section_id: sec-annotation-left
  - zone_id: annotation-right-zone
    position: right-third
    approx_size: "28% x 55%"
    section_id: sec-annotation-right
  - zone_id: summary-zone
    position: bottom-strip
    approx_size: "100% x 6%"
    section_id: sec-replenishment-summary
  - zone_id: chevron-bottom-zone
    position: bottom-strip
    approx_size: "100% x 6%"
    section_id: sec-nav-chevron-bottom
  - zone_id: logo-zone
    position: "r1c3"
    approx_size: "10% x 5%"
    section_id: sec-logo-strip
reading_flow: >
  Top-down through title and nav, then radially outward from the center diagram to its
  surrounding annotation boxes, ending at the bottom summary and second nav band.
color_palette:
  tab_pink: "#E91E63 pink/magenta — Depot node annotation tabs"
  tab_red: "#D0202B red/crimson — Centralized DC / TDP node annotation tabs and borders"
  tab_teal: "#1E88A6 teal-blue — CDC/TL transition annotation boxes"
  chevron_gold: "#F0B90B gold — active chevron fill (shared with this deck's chevron-nav-strip block)"
  background: "#FFFFFF white with black body text"
typography:
  font_tendencies: "Sans-serif; bold vertical tab labels; small regular body text throughout due to density"
iconography: "Flat black line icons for facilities (factory, warehouse, depot house); small truck icons on connector arrows; colored vertical tab labels function as node-type micro-icons"
chart_patterns:
  - "none — pure diagram, no charts"
section_archetypes:
  - section_id: sec-title-dual
    section_name: "Two-part strategy heading"
    section_archetype: slide-title
    parent_slide_archetype: implementation
    relative_position: top-band
    section_purpose: "Name the two strategy topics the slide covers (inventory management and replenishment/supply)."
    expected_content_type: "two icon+label headings separated by a center icon, over a full-width rule line"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: []
    section_specific_rules: []
  - section_id: sec-nav-chevron-top
    section_name: "Case-phase chevron nav (upper)"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: implementation
    relative_position: r2c1
    section_purpose: "Show the slide begins at the Distribution Network Design phase."
    expected_content_type: "3 chevron labels, active stage filled gold"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
    section_specific_rules:
      - "Same 3-label chevron component as this deck's p002 (per blk.chevron-nav-strip.001's own source_references, which already include src.test3 pp2-3); here the 2nd stage is active."
  - section_id: sec-network-diagram
    section_name: "Distribution network diagram"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: implementation
    relative_position: center
    section_purpose: "Show the physical distribution network nodes and flow (Mfg -> Centralized DC -> Transit Location -> Depot/TDP)."
    expected_content_type: "labeled facility icons connected by directional truck-icon arrows"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: []
    section_specific_rules: []
  - section_id: sec-annotation-left
    section_name: "Left-side node strategy callouts"
    section_archetype: annotation-layer
    parent_slide_archetype: implementation
    relative_position: left-third
    section_purpose: "Explain the inventory/push-pull strategy rules attached to the CDC, Depot and TL-to-DP legs of the network."
    expected_content_type: "stacked color-tabbed text boxes, each listing per-cluster (K1-K4) strategy rules, positioned beside their diagram node"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: []
    section_specific_rules:
      - "Vertical color tab (pink/blue) identifies which node/leg each box annotates."
  - section_id: sec-annotation-right
    section_name: "Right-side node strategy callouts"
    section_archetype: annotation-layer
    parent_slide_archetype: implementation
    relative_position: right-third
    section_purpose: "Explain the inventory strategy rules attached to the Centralized DC, Transit Location and TDP nodes."
    expected_content_type: "stacked color-tabbed text boxes, each listing per-cluster (K1/K3) strategy rules, positioned beside their diagram node"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: []
    section_specific_rules:
      - "Vertical color tab (red/blue) identifies which node/leg each box annotates."
  - section_id: sec-replenishment-summary
    section_name: "Replenishment cadence summary"
    section_archetype: supporting-rationale
    parent_slide_archetype: implementation
    relative_position: bottom-strip
    section_purpose: "Summarize the replenishment cadence/trigger rule chosen for each cluster, tying the diagram together."
    expected_content_type: "single dashed-border full-width line listing K1-K4 replenishment rules"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: []
    section_specific_rules: []
  - section_id: sec-nav-chevron-bottom
    section_name: "Case-phase chevron nav (lower)"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: implementation
    relative_position: bottom-strip
    section_purpose: "Show the slide also reaches into the Replenishment/supply-strategy phase."
    expected_content_type: "3 chevron labels, active stage filled gold"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
    section_specific_rules:
      - "Second instance of the same chevron component with a different active stage than sec-nav-chevron-top — slide bridges two case phases within one page."
  - section_id: sec-logo-strip
    section_name: "Header logo lockup"
    section_archetype: logo-strip
    parent_slide_archetype: implementation
    relative_position: r1c3
    section_purpose: "Recurring brand/case identification."
    expected_content_type: "small dual-logo lockup"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: []
    section_specific_rules: []
block_schemas: ["blk.chevron-nav-strip.001"]
content_fit_rules:
  - "Fits a physical-network execution diagram (3-5 nodes) that needs per-node/per-segment operating-rule annotations directly attached to the diagram rather than in a separate table"
  - "Fits a slide that must visually bridge two adjacent phases of a multi-phase case argument via a persistent chevron nav device shown at both top and bottom"
replication_rules:
  - "Keep the chevron nav component identical in style top and bottom, changing only the active-stage fill — matches blk.chevron-nav-strip.001's own replication rule that the strip must appear consistently, not intermittently"
  - "Keep the diagram centered with annotation boxes flanking it left/right rather than stacked below — this radial-outward reading flow is the family's structural signature"
  - "Keep vertical color tabs on each annotation box as the node-type coding device"
flexible_rules:
  - "Number of annotation boxes per side flexes with node/cluster count (repeated-variable on both sides in the sole observation)"
  - "Tab color assignment (pink/red/teal) flexes per node/leg type"
anti_patterns:
  - "Do not assume all 8 observed sections are equally load-bearing — with only one instance, it is unclear which of the two chevron bands, the dual title, or the logo strip are this family's fixed structure versus this slide's specific two-phase-bridging need (see Synthesis decisions)"
  - "Do not treat this as a low-density family — this is the densest of this archetype's 6 observed instances (very-dense per the source record) and should not be used where a cleaner, sparser execution page is wanted"
downstream_generation_notes: >
  Reuses blk.chevron-nav-strip.001 (confidence 0.75, three-deck evidence) for both nav
  sections — that block is comparatively well-evidenced even though this family spec as a
  whole is not. The block's own documentation already cites this exact page's "3-phase gold
  chevron process bar, repeated top and bottom" as one of its named variants.
token_overrides:
  competition_brand: "Asian Paints red/purple/orange 'Chain Reaction' brand lockup (src.test3 _deck-tokens.yaml) — sponsor-brand material, not a shared-token candidate."
  cluster_coding: "K1-K4 cluster color-coding (gray/blue/yellow/peach elsewhere in this deck) is flagged by this deck's own tokens as a case-specific analytical convention, not a deck-wide semantic — do not assume it generalizes."
---

## Visual description

A two-part title names two strategy topics side by side over a full-width rule, with a 3-label
gold-active chevron nav band directly below signaling the case-phase position. The canvas
center holds a labeled distribution-network diagram connected by truck-icon arrows, flanked on
both sides by stacked, vertically color-tabbed annotation boxes explaining per-cluster
inventory and replenishment rules at each node. A dashed-border summary line ties the argument
together along the bottom, followed by a second instance of the chevron nav band (a different
stage active) showing the slide spans two adjacent case phases. A small dual-logo lockup sits
in the header corner. Overall density is very high — annotation boxes sit nearly touching with
minimal margin.

## When to use / when not

Use for a physical-network execution slide that must attach operating rules directly to
specific network nodes (rather than in a separate table) and that needs to visually signal it
bridges two adjacent phases of a multi-phase case argument. Do not use for a lighter-density
execution page, or where per-node annotation detail is not the point — this is the densest
treatment in this archetype's observed set and its radial diagram-plus-flanking-annotations
structure does not compress gracefully.

## Section composition

Required, in observed order: dual title (`slide-title`) -> upper chevron nav
(`deck-navigation-tab`, optional) -> central diagram (`framework-diagram-zone`) flanked by
left and right annotation stacks (`annotation-layer` x2, both `repeated-variable`) -> summary
line (`supporting-rationale`) -> lower chevron nav (`deck-navigation-tab`, optional) -> header
logo strip (`logo-strip`, optional). With only one observation, the `required` marks on the
title, diagram, both annotation stacks, and the summary line reflect this single slide's own
authoring choices, not a corroborated frequency — treat as provisional, per the same caveat
used for this archetype's other single-source drafts.

## Synthesis decisions

- **Thin evidence (OPEN).** Exactly one observation contributes. Confidence set at 0.65 —
  below the 0.69 single-source ceiling despite a high (0.90) classification confidence and no
  hybrid secondary_archetype — because the sheer section count (8 zones) makes it unusually
  hard to separate this family's durable structure from this one slide's specific two-topic,
  two-phase-bridging framing. A second corroborating instance would materially change what
  counts as "required" here.
- **OPEN — dual chevron-nav bands as slide-level chrome vs. family structure.** Both chevron
  sections are marked `optional` (consistent with `blk.chevron-nav-strip.001`'s framing as
  deck-level wayfinding chrome dropped on closing slides, not core slide content), yet their
  repetition *twice on one page* to show a phase-bridge is a distinctive structural choice
  specific to this slide, not confirmed elsewhere in the archetype's other 5 observations
  (none of which use chevron nav at all). Orchestrator should decide whether "dual chevron
  bridge" deserves to stay a first-class part of this family's identity or should be
  reclassified as slide-specific chrome incidental to the family.
- No cross-source conflict to record — single observation, nothing yet to disagree with it.

## Source gallery

- `src.test3` p3 (obs.test3.p003) — sole source. "Chain Reaction" (Asian Paints Supply Chain
  case, IIM Mumbai); distribution-network diagram (Mfg -> CDC -> Transit Location -> Depot/TDP)
  with K1-K4 per-cluster inventory/replenishment annotations, dual chevron nav bridging the
  Network Design and Replenishment/Supply Strategy case phases.
