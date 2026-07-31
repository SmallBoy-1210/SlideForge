---
spec_id: spec.market-sizing.gold-chevron-claim-caption-chart-dashboard.001
spec_name: "Market Sizing — Gold-Chevron Claim-Caption Chart Dashboard"
slide_archetype: market-sizing
design_family: gold-chevron-claim-caption-chart-dashboard
source_references:
  - source_id: src.prod-analytics-winzo-boss-2024-2
    pages: [2]
    note: >
      obs.prod-analytics-winzo-boss-2024-2.p002 — purple rail with rotated vertical zone
      labels, gold/black chevron nav, 3-column stat/chart/pie top band + competitor/growth
      bottom band.
  - source_id: src.prod-analytics-winzoboss5-national-2
    pages: [2]
    note: >
      obs.prod-analytics-winzoboss5-national-2.p002 — navy/gold chevron nav, 3 equal
      claim-caption-topped charts + characteristics-matrix/heatmap lower band.
confidence: 0.78
status: usable
visual_summary: >
  A navy/purple + gold/olive chevron deck-navigation strip tops the slide, followed by a
  3-column band of chart-zones, each preceded by a bordered claim-caption strip (an italic
  gold lead-in phrase plus a bold black sentence) stating the chart's so-what before the reader
  reaches it. A denser lower band mixes a criteria/characteristics table or matrix with a
  choropleth/heatmap geographic chart. Both members are "prod-analytics" case-competition
  decks (WinZO Boss series) and may share an underlying official competition template rather
  than having converged independently — see Synthesis decisions.
use_cases:
  - "A market-sizing slide whose evidence is carried almost entirely by native charts (3+ per
     slide) rather than tables or framework diagrams, each chart pre-framed by a one-line claim
     caption"
  - "A gaming/product-analytics case-competition deck reusing a gold/navy chevron-nav template
     across submission rounds"
canvas:
  aspect_ratio: "16:9"
  grid: "top-band nav strip (+ optional vertical rail); upper band 3 equal chart columns; lower band 2-column split (characteristics table/matrix + geographic heatmap, or competitor evidence + growth chart)"
  margins: "Tight, hairline-divided grid, minimal padding — dashboard-style density on both members"
layout_zones:
  - zone_id: nav-strip
    position: "top-band"
    section_id: sec-nav-strip
  - zone_id: rail-labels
    position: "left-rail"
    section_id: sec-rail-labels
  - zone_id: stat-headline
    position: "top-left"
    section_id: sec-stat-cluster
  - zone_id: chart-row
    position: "upper third, 3 equal columns"
    section_id: sec-claim-caption-charts
  - zone_id: matrix-panel
    position: "lower band, left"
    section_id: sec-characteristics-matrix
  - zone_id: geo-map
    position: "lower band, right"
    section_id: sec-geo-map
  - zone_id: evidence-column
    position: "bottom-left"
    section_id: sec-evidence-column
reading_flow: >
  Top chevron nav strip, then left-to-right across the 3-column claim-caption chart row, then
  left-to-right across the lower 2-column band (characteristics/competitor evidence, then
  geographic chart).
color_palette:
  navy_purple: "#2E1A5E"
  gold_olive: "#C9A227"
  maroon_alt: "#5A1030"
  lavender_fill: "#EFE6F7"
typography:
  family: "Sans-serif throughout"
  weight_contrast: "Bold sans-serif white-on-dark header chips; oversized bold numerals for stats; italic gold lead-in phrase followed by a bold black sentence in the claim-caption device"
iconography: "Flat duotone pictograms (headset, controller, coin, trend-arrow) in one member's stat cluster; circled-arrow bullet icons and flat national flags in the other — denotative, not decorative"
chart_patterns:
  - "claim-caption-topped chart panels: a bordered white strip (italic gold lead-in + bold black sentence) sits directly above each of 3 top-row charts, stating the so-what before the visual"
  - "stacked and combo bar+line charts with inline percentage labels and curved growth-trend arrows annotated with CAGR ranges"
  - "choropleth/heatmap geographic fill for state/region-level demand signal, paired with 4 short takeaway-callout boxes"
section_archetypes:
  - section_id: sec-nav-strip
    section_name: "Gold/navy chevron navigation strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: market-sizing
    relative_position: "top-band"
    section_purpose: "Show deck wayfinding across the competition's named stages"
    expected_content_type: "5-7 chevron segments, one highlighted gold/olive, sponsor logo at far right"
    visual_priority: 4
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
    required_or_optional: required
    repeat_behavior: repeated-fixed
  - section_id: sec-rail-labels
    section_name: "Vertical rotated zone-group rail"
    section_archetype: slide-title
    parent_slide_archetype: market-sizing
    relative_position: "left-rail"
    section_purpose: "Label stacked content bands running the full left edge with rotated caps text"
    expected_content_type: "rotated caps text on a solid purple rail, 1-2 labels stacked"
    visual_priority: 5
    linked_block_schema_ids: ["blk.section-header-chip.001"]
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Observed only in winzo-boss-2024-2 (1/2); winzoboss5-national-2 uses the nav strip alone with no left-rail — OPEN, not resolved (see Synthesis decisions)"
  - section_id: sec-stat-cluster
    section_name: "Market-trend stat cards"
    section_archetype: stat-cluster
    parent_slide_archetype: market-sizing
    relative_position: "top-left"
    section_purpose: "Ground the market-sizing argument in headline figures before detail"
    expected_content_type: "3-4 icon + oversized-numeral + caption cards"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Observed only in winzo-boss-2024-2; winzoboss5-national-2 embeds its headline stats inside the claim-caption chart panels instead rather than a standalone stat-cluster zone"
  - section_id: sec-claim-caption-charts
    section_name: "Claim-caption-topped chart trio"
    section_archetype: chart-zone
    parent_slide_archetype: market-sizing
    relative_position: "upper third, 3 equal columns (or top-center/top-right pair)"
    section_purpose: "Carry the primary quantitative evidence via native plotted charts, each pre-framed by a one-line claim"
    expected_content_type: "stacked bar, combo bar+line, or pie chart with a bordered claim-caption strip above it"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "2-3 instances per slide in both members; this is the family's dominant, near-universal device"
  - section_id: sec-characteristics-matrix
    section_name: "Category/criteria characteristics table"
    section_archetype: evidence-block
    parent_slide_archetype: market-sizing
    relative_position: "lower band, left (~60% width)"
    section_purpose: "Give descriptive segment/criteria data backing the charted market-size figures with granular facts"
    expected_content_type: "row-labeled matrix mixing logos, short text, and mini bar strips"
    visual_priority: 2
    linked_block_schema_ids: ["blk.icon-label-list.001"]
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "This is a data table, not a relationship diagram — the contributing record explicitly corrected a pass-1 framework-diagram-zone mislabel here"
  - section_id: sec-geo-map
    section_name: "Geographic demand heatmap/benchmark chart"
    section_archetype: chart-zone
    parent_slide_archetype: market-sizing
    relative_position: "lower band, right"
    section_purpose: "Show geographic or cross-country distribution of demand as a supplementary sizing signal"
    expected_content_type: "choropleth heatmap with a low-to-high legend, or a horizontal bar chart of station/venue counts by region"
    visual_priority: 2
    linked_block_schema_ids: ["blk.pin-marker-map.001"]
    required_or_optional: optional
    repeat_behavior: unique
  - section_id: sec-evidence-column
    section_name: "Competitive/context evidence column"
    section_archetype: evidence-block
    parent_slide_archetype: market-sizing
    relative_position: "bottom-left"
    section_purpose: "Establish competitive or category context the market-sizing argument sits within"
    expected_content_type: "parallel logo + fact columns"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Observed only in winzo-boss-2024-2's bottom-left competitor-profile columns"
block_schemas:
  - "blk.chevron-nav-strip.001"
  - "blk.section-header-chip.001"
  - "blk.icon-label-list.001"
  - "blk.pin-marker-map.001"
content_fit_rules:
  - "Fits a market-sizing argument carried primarily by 3+ real plotted charts rather than tables or framework diagrams — this is the most chart-led of the market-sizing families drafted here"
  - "Each top-row chart expects a one-line claim caption directly above it; a chart without this framing device is a content-fit mismatch for this family"
replication_rules:
  - "Keep the claim-caption-above-chart convention (italic gold lead-in + bold black sentence) as the signature device distinguishing this family from the broader chevron-nav-metric-dashboard family"
  - "Keep at least 3 real (axes/plotted-mark) charts as the evidence backbone"
flexible_rules:
  - "Left-rail rotated zone labels and a standalone stat-cluster are present in one member and absent in the other — either is acceptable"
  - "Lower-band content may be a characteristics matrix + geo heatmap (winzoboss5-national-2) or competitor evidence + growth chart (winzo-boss-2024-2)"
anti_patterns:
  - "Do not drop the claim-caption strip when reproducing the chart row — without it, this family collapses into the generic chevron-nav-metric-dashboard family and loses its distinguishing treatment"
downstream_generation_notes: >
  Both contributing decks are "prod-analytics" case-competition submissions in what appears to
  be the same underlying "WinZO Boss" competition series (2024 vs. a national round), so this
  family's 2-source corroboration may partly reflect one shared official template rather than
  two independent design convergences — flagged for the orchestrator to verify against the
  source manifests before treating this as strong cross-team validation.
token_overrides:
  competition: "WinZO Boss prod-analytics case-competition series (2 submissions/rounds)"
---

## Visual description

A gold/navy or maroon/purple chevron deck-navigation strip spans the top, in one member paired
with a vertical rotated-label rail running the left edge. A headline stat cluster (when present)
sits top-left. The upper third of the body is a 3-column row of charts, each topped by a
bordered claim-caption strip stating its so-what in an italic gold lead-in plus a bold black
sentence. The lower two-thirds splits into a characteristics/criteria table (or competitor
evidence columns) beside a geographic heatmap or growth chart.

## When to use / when not

Use for a market-sizing slide whose evidence is carried almost entirely by native, claim-framed
charts rather than tables or calculation diagrams — particularly for gaming/product-analytics
case-competition decks reusing a gold/navy template. Do not use when the slide's primary
evidence is a table or an explicit calculation chain/framework diagram; those registers belong
to the sibling `chevron-nav-metric-dashboard` family instead.

## Section composition

Required: deck-navigation-tab, and a 2-3-chart claim-caption row (chart-zone). Optional and
variable between the two members: left-rail zone labels, a standalone stat-cluster, a
characteristics/criteria table, a geographic heatmap, and a competitor-evidence column. Ordering:
nav strip (+ optional rail) leads, then the chart row, then the lower evidence band.

## Synthesis decisions

- **OPEN — left-rail and stat-cluster presence, not averaged:** winzo-boss-2024-2 has both a
  left-rail label device and a standalone stat-cluster; winzoboss5-national-2 has neither,
  embedding its headline figures inside the claim-caption chart panels instead. Both readings
  are kept as optional sections rather than picking one as canonical.
- **Likely shared-template corroboration, not independent convergence:** both sources are
  "WinZO Boss" prod-analytics submissions, plausibly built from the same organizer-provided
  template across competition rounds. This is noted rather than hidden — confidence is set at
  0.78 (not higher) partly because the 2-source count may not represent 2 independent design
  choices.
- Not merged with `chevron-nav-metric-dashboard`: although both share a chevron nav strip, this
  family's claim-caption-above-chart device and 3-chart-led evidence backbone do not recur in
  any of that family's 9 members, so it is kept as a narrower, more specific cluster.

## Source gallery

- src.prod-analytics-winzo-boss-2024-2, page 2 (obs.prod-analytics-winzo-boss-2024-2.p002)
- src.prod-analytics-winzoboss5-national-2, page 2 (obs.prod-analytics-winzoboss5-national-2.p002)
