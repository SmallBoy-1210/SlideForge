---
spec_id: spec.diagnosis.pink-border-pill-quadrant.001
spec_name: "Pink-Border Pill-Header Quadrant"
slide_archetype: diagnosis
design_family: pink-border-pill-quadrant
source_references:
  - source_id: src.test5
    pages: [2, 6]
    note: >-
      Single-source spec (both pages from src.test5). obs.test5.p002:
      current distribution network diagnosis (network flow diagram + cost
      donut, left; demand/seasonality/category evidence, right).
      obs.test5.p006: AS-IS scenario diagnosis (network + India bubble map,
      left; transportation cost table, left-bottom; production/storage
      trend charts + capacity donut, right column). Both use the identical
      pink-bordered, purple-nav-tab, pill-header quadrant chassis confirmed
      across pp2-11 of this deck per its own family_hints.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >
  Every page opens with a 6-tab purple deck-navigation strip (active tab
  lighter-filled) plus a small ITC logo, all inside a thick magenta/pink
  outer border frame. Content is organized into 2-3 zones, each announced by
  a bold color-coded pill-shaped header with an arrow tail and a dashed
  color-matched connector line tracing down/across its zone (magenta =
  network/current-state theme, navy = results/demand theme, green = cost).
  A left column carries a network-flow or bubble-map diagram plus a
  multi-ring donut cost-breakdown chart; a right column stacks 2-3
  chart-plus-bullets evidence sub-blocks (demand heat map, seasonality line
  chart, category donut, or production/storage trend lines) separated by
  thin rules. Density is very high — near edge-to-edge packing with almost
  no whitespace margin.
use_cases:
  - "As-is / current-state diagnosis slides in a multi-part analytical deck that needs a persistent nav strip to orient the audience within a longer 6-part narrative."
  - "Diagnosis slides that must pair a spatial/flow diagram (network map, bubble map) with a cost-breakdown donut and a stack of supporting evidence charts, all on one dense slide."
canvas:
  aspect_ratio: "16:9"
  margins: "~15-20px outer margin from the pink chassis border to slide edge, never crossed by content; dense quadrant grid inside."
layout_zones:
  - zone_id: zone-nav-strip
    position: top-band
    approx_size: "full-width, thin band"
    section_id: sec-nav-tabs
  - zone_id: zone-network-diagram
    position: left-top
    approx_size: "~50% width x ~45% height"
    section_id: sec-network-diagram
  - zone_id: zone-cost-cluster
    position: left-bottom
    approx_size: "~50% width x ~40% height"
    section_id: sec-cost-cluster
  - zone_id: zone-evidence-column
    position: "right-column (full height)"
    approx_size: "~50% width x ~85% height"
    section_id: sec-evidence-column
reading_flow: >
  Nav strip, then left column top-to-bottom (spatial diagram, then cost
  cluster), then right column top-to-bottom through 2-3 stacked evidence
  sub-blocks.
color_palette:
  chassis_border: "#C0176B magenta pill header / outer frame accent"
  nav_tab: "#7B2D8B purple nav-tab fill"
  results_pill: "#12235A navy pill header"
  cost_pill: "#4EA72E green pill header"
  divider: "#29ABE2 cyan divider lines"
  background: "#FFFFFF inside a thick magenta outer border frame"
typography:
  header: "Bold sans-serif, near-uppercase, used in pill headers and nav-tab labels"
  body: "Plain sans-serif; bold spans for key figures within bullet sentences"
iconography: "Flat, gradient-shaded corporate icon set (factory, warehouse, storefront) used identically at 1:1 scale in flow diagrams; circular color-coded map pin icons on bubble maps."
chart_patterns:
  - "multi-ring donut chart with inline % + leader-line labels and a center total-cost figure"
  - "multi-line trend chart with legend below"
  - "India bubble/choropleth map with a colored facility-type pin legend"
section_archetypes:
  - section_id: sec-nav-tabs
    section_name: "Deck section tab strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: diagnosis
    relative_position: top-band
    section_purpose: "Orients the audience within the deck's 6-part analytical flow, highlighting the active section."
    expected_content_type: "6-tab horizontal strip of rounded-rectangle labels; active tab lighter fill"
    visual_priority: 4
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
    section_specific_rules:
      - "Same 6 tabs and order recur on every internal analysis slide (pp2-11); only the active-tab styling changes."
  - section_id: sec-network-diagram
    section_name: "Current/AS-IS network or map diagram"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: diagnosis
    relative_position: left-top
    section_purpose: "Shows the as-is physical network structure (flow diagram and/or geographic facility map)."
    expected_content_type: "icon-flow diagram with connecting arrows and node counts, and/or an India bubble map with a facility-type legend"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.pin-marker-map.001", "blk.icon-label-list.001"]
  - section_id: sec-cost-cluster
    section_name: "AS-IS cost breakdown"
    section_archetype: stat-cluster
    parent_slide_archetype: diagnosis
    relative_position: left-bottom
    section_purpose: "Quantifies the current total cost and highlights the dominant cost driver."
    expected_content_type: "multi-ring donut chart (or leg-cost bar table) + supporting bullets with bolded cost figures"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-evidence-column
    section_name: "Demand / results evidence column"
    section_archetype: evidence-block
    parent_slide_archetype: diagnosis
    relative_position: "right-column (full height)"
    section_purpose: "Backs the diagnosis with demand, seasonality, category, or trend evidence."
    expected_content_type: "2-3 stacked chart-plus-bullets sub-blocks (heat map, line chart, donut), each under its own pill header, separated by thin rule dividers"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Sub-block count varies (3 on p002: distribution/seasonality/category sharing one pill header; 2 distinct-pill sub-blocks plus a capacity-cost cluster on p006) — not a fixed count."
block_schemas:
  - "blk.chevron-nav-strip.001"
  - "blk.pin-marker-map.001"
  - "blk.icon-label-list.001"
  - "blk.section-header-chip.001"
content_fit_rules:
  - "Fits a 2-column (spatial diagram + cost cluster on the left, stacked evidence on the right) structure; needs enough distinct sub-topics to fill 2-3 pill-headed zones without leaving whitespace, consistent with the deck's very-dense character."
  - "Pill-header + dashed connector-line device requires each zone to have a short (2-4 word) noun-phrase label, not a full sentence."
replication_rules:
  - "Thick magenta/pink outer border frame plus the 6-tab purple nav strip (with a small persistent ITC logo) must appear on every slide in this family — the deck-wide wayfinding device."
  - "Each content zone gets its own color-coded pill-shaped header with an arrow tail and a dashed color-matched connector line — this is the chassis's defining structural device, confirmed identically on both members."
  - "CAVEAT: both members are from a single source deck (src.test5) — capped at 0.69 confidence per the confidence rubric regardless of the classifiers' own 0.85/0.82 per-slide scores."
flexible_rules:
  - "Left-top diagram content flexes between a pure icon-flow diagram (p002) and a flow diagram plus a full India bubble map (p006) depending on whether geographic facility placement is part of the diagnosis."
  - "Number and grouping of right-column evidence sub-blocks flexes (2-3 observed) with available supporting data."
  - "Pill-header color assignment (magenta/navy/green) is a per-zone-theme convention observed consistently across both members but not independently confirmed against other decks."
anti_patterns:
  - "Do not drop the pink outer border or the 6-tab nav strip mid-deck — both members confirm these persist unchanged across every analytical page, and the recommendation-archetype sibling slide p008 in this same deck explicitly demonstrates what happens when the pill/quadrant motif is dropped (a visually distinct, denser sub-treatment — see spec.recommendation.scenario-results-chassis.001)."
  - "Do not let the right-column evidence stack lose its per-sub-block pill headers and thin-rule separators — without them the dense right column reads as an undifferentiated wall of charts."
downstream_generation_notes: >
  The pill-header + dashed-connector-line device should be implemented as
  editable vector shapes (not flattened images) since it repeats per zone
  and its color coding is the primary wayfinding cue within each slide.
token_overrides:
  note: >
    Magenta/purple/navy/green pill palette and the pink outer-border frame
    are this deck's own consistent analysis-chassis system (consistency_score
    0.85 per its deck-tokens record) — high internal reliability, but scoped
    to this source/competition template, not verified as a shared token.
---

## Visual description

Every slide opens with a 6-tab purple navigation strip (active tab lighter)
and a small ITC logo, framed by a thick magenta/pink outer border. Content
zones are announced by bold color-coded pill-shaped headers with an arrow
tail and a dashed connector line tracing down or across the zone: magenta
pills mark the current-state/network zone, navy pills mark
results/demand-evidence zones, and green pills mark cost zones. A left
column pairs a network-flow or India bubble-map diagram with a multi-ring
donut cost-breakdown chart; a right column stacks 2-3 chart-plus-bullets
evidence sub-blocks (heat map, seasonality line chart, category donut, or
production/storage trend charts), separated by thin rule dividers. Density
is very high — content packs edge-to-edge with almost no breathing room.

## When to use / when not

Use when: the deck needs a persistent, reusable analytical chassis for
multiple as-is/current-state diagnosis slides within a longer multi-part
narrative, pairing a spatial/flow diagram with cost and demand evidence.

When not to use: the diagnosis needs to drop the quadrant/pill-header device
in favor of a denser, plainer results layout — see the explicit sub-treatment
split noted in this same deck's `recommendation` archetype siblings
(`spec.recommendation.scenario-results-chassis.001`), where p008 drops this
exact motif.

## Section composition

Required on both members: `deck-navigation-tab` (6-tab strip),
`framework-diagram-zone` (network/map diagram), `stat-cluster` (cost
cluster), `evidence-block` (right-column results stack).

Order: nav strip -> left column (diagram, then cost) -> right column
(stacked evidence sub-blocks, top to bottom).

## Synthesis decisions

- No within-cluster conflicts to reconcile beyond ordinary content variation
  (left-top diagram content and right-column sub-block count flex with
  topic, documented as flexible_rules above, not treated as a disagreement).
- Both members are from a single source deck (`src.test5`) — per the
  confidence rubric, capped at 0.69 despite 2 internally consistent
  observations (mean member confidence ~0.835, source's own consistency_score
  0.85 for this chassis). `status: review-required`.
- Cross-reference: this deck's `recommendation` archetype includes a sibling
  page (p008) whose own family_hints explicitly state it "drops the
  pill-header/dashed-arrow quadrant motif seen on pp2-3/6-7" — confirming
  this diagnosis-family chassis is deliberately distinct from that
  recommendation-page sub-treatment, not an inconsistency within this
  family itself.

## Source gallery

- `src.test5`, p.2 (obs.test5.p002) — current distribution network
  diagnosis.
- `src.test5`, p.6 (obs.test5.p006) — AS-IS (16+8) scenario diagnosis.
