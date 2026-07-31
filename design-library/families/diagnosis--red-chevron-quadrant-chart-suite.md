---
spec_id: spec.diagnosis.red-chevron-quadrant-chart-suite.001
spec_name: "Red-Chevron Quadrant Chart Suite"
slide_archetype: diagnosis
design_family: red-chevron-quadrant-chart-suite
source_references:
  - source_id: src.strategy-avalon-suntzu
    pages: [4, 5, 6, 7, 8, 9, 10, 11, 12]
    note: >-
      Single-source spec: all 9 diagnosis observations from this deck's "Market
      Research" section (Present Scenario -> Issue Tree Hypothesis -> Key Segments
      Analysis nav-tab beats). Capped at 0.69 confidence per the confidence rubric
      regardless of the classifiers' own 0.75-0.92 per-slide scores.
confidence: 0.69
status: review-required
visual_summary: >
  Every slide carries a 5-segment red-accented chevron nav strip (one segment
  highlighted, Avalon Consulting logo at the strip's right end) beneath an
  optional full-width key-message-banner claim sentence. The body is organized
  into 2-4 roughly equal panels, each headed by a solid red section-header chip,
  built from a wide native-chart vocabulary not seen together this densely
  elsewhere in the corpus: gradient-tapered funnels, variable-width mekko/marimekko
  charts, waterfall/bridge charts, choropleth and cluster maps, semicircular
  gauges, root-cause issue trees (both rectangular and nested-ellipse variants),
  and paired stacked-bar-plus-annotation charts (growth ovals + arrow-linked
  speech-bubble callouts). Icon-label lists appear both with and without icons
  (color-chip-only variant) inside the same deck. Density is uniformly dense.
use_cases:
  - "Market-research diagnosis sections that need to combine several distinct native chart types (funnel, mekko, waterfall, map, gauge) on a handful of slides rather than a single repeating chart form."
  - "As-is market-structure and root-cause slides feeding directly into an explicit issue-tree hypothesis slide later in the same section."
canvas:
  aspect_ratio: "16:9"
  margins: "Thin gutters between 2-4 roughly equal panels per slide; consistent red section-header-chip banding across every panel."
layout_zones:
  - zone_id: zone-nav-strip
    position: top-band
    approx_size: "full-width, thin band, logo at right end"
    section_id: sec-nav-strip
  - zone_id: zone-key-message
    position: top-band
    approx_size: "full-width, ~8% height"
    section_id: sec-key-message
  - zone_id: zone-panel-grid
    position: center (full-bleed)
    approx_size: "2-4 panels filling remaining canvas"
    section_id: sec-chart-panel
reading_flow: >
  Nav strip, then (if present) the full-width key-message claim, then the panel
  grid read left column top-to-bottom before the right column (or, on 2x2
  quadrant slides, Z-pattern across all four panels).
color_palette:
  header_red: "#C0272D (section-header chips, nav-strip active tab, root-problem boxes)"
  navy_accent: "#1F3864 / #1E4E8C (chart bars, dashed callout borders)"
  funnel_gradient: "teal-to-pink gradient tiers (#2E8B84 to #D45C8A)"
typography:
  general: "Bold sans-serif red section headers on white bars; regular sans-serif body; bold red inline emphasis on named entities and key figures."
iconography: "Flat multicolor cartoon icons for challenge/trend tiles; black-line icons for root-problem issue-tree nodes; no icons at all in some icon-label-list instances (color-chip-only variant) — inconsistent within this single deck."
chart_patterns:
  - "5-tier gradient-tapered funnel with external side-text annotations (blk.funnel-diagram.001, 2nd corpus occurrence)"
  - "Variable-width mekko/marimekko chart (column width = segment share) — not yet in the block library"
  - "Waterfall/bridge chart with connector step-lines"
  - "Choropleth and region-highlight cluster maps (blk.pin-marker-map.001)"
  - "4-segment semicircular gauge with numbered legend — no library match"
  - "Root-cause issue tree, both rectangular (blk.issue-tree.001 textbook) and nested-ellipse variants"
  - "Stacked bar (2014/2020/2026) + growth-oval + arrow-linked speech-bubble annotation, reused verbatim 3x across a segment-deep-dive mini-series"
section_archetypes:
  - section_id: sec-nav-strip
    section_name: "Market Research chevron nav strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: diagnosis
    relative_position: top-band
    section_purpose: "Shows progress through the Present Scenario / Issue Tree Hypothesis / Key Segments Analysis narrative."
    expected_content_type: "5-segment chevron strip, one segment highlighted red, Avalon Consulting logo at the right end"
    visual_priority: 5
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
  - section_id: sec-key-message
    section_name: "So-what claim banner"
    section_archetype: key-message-banner
    parent_slide_archetype: diagnosis
    relative_position: "top-band, below nav"
    section_purpose: "States the slide's governing claim (e.g. cluster concentration, growth-blocker framing) when present."
    expected_content_type: "full-width bold claim sentence"
    visual_priority: 1
    required_or_optional: optional
    repeat_behavior: unique
  - section_id: sec-chart-panel
    section_name: "Red-chip-headed chart/framework panel"
    section_archetype: chart-zone
    parent_slide_archetype: diagnosis
    relative_position: "varies (2-4 panels tiling the canvas)"
    section_purpose: "Carries one native chart or framework device (funnel, mekko, waterfall, map, gauge, issue tree) per panel, each under its own red header chip."
    expected_content_type: "one distinct chart/diagram type per panel, red section-header-chip label"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.section-header-chip.001", "blk.funnel-diagram.001", "blk.issue-tree.001"]
  - section_id: sec-evidence-support
    section_name: "Supporting evidence / list panel"
    section_archetype: evidence-block
    parent_slide_archetype: diagnosis
    relative_position: "varies"
    section_purpose: "Backs the chart panels with named-entity facts (competitor investments, sub-segment lists) or numbered category cards."
    expected_content_type: "stacked paragraphs or numbered category cards, icon presence flexes"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.icon-label-list.001"]
block_schemas:
  - "blk.chevron-nav-strip.001"
  - "blk.section-header-chip.001"
  - "blk.funnel-diagram.001"
  - "blk.issue-tree.001"
  - "blk.pin-marker-map.001"
  - "blk.icon-label-list.001"
content_fit_rules:
  - "Fits a market-research section that needs several distinct native chart forms (funnel, mekko, waterfall, map) across consecutive slides rather than one repeating chart type."
  - "The segment-deep-dive mirrored two-column template (pp9-11) specifically fits content with an even number (2-4) of parallel sub-segments each needing an identical stacked-bar-plus-annotation treatment."
replication_rules:
  - "The 5-segment chevron nav strip with logo at the right end must persist on every slide in this section — confirmed identically across all 9 members."
  - "Every chart/framework panel gets its own solid red section-header chip — the device that lets 2-4 distinct chart types coexist legibly on one slide."
flexible_rules:
  - "Panel count (2-4) and specific chart/framework type flex entirely with the slide's analytical topic."
  - "Icon-label-list items flex between icon-bearing (p9) and icon-less color-chip-only (p10-11) variants within the same deck — an acknowledged in-deck inconsistency, not a rule violation."
  - "Key-message-banner claim is present on some slides (pp7, 8) and absent on others (pp4-6, 9-12) depending on whether the slide needs an explicit so-what framing."
anti_patterns:
  - "Do not let a chart/framework panel appear without its red section-header chip label — every member confirms panels are always chip-labeled."
  - "Do not assume the icon-label-list items always carry icons — this deck itself alternates between icon-bearing and icon-less variants across adjacent slides."
downstream_generation_notes: >
  All charts (funnel, mekko, waterfall, gauge, stacked bar, choropleth) are
  native/editable in every source observation, never flattened images — generation
  should preserve this. The mekko/marimekko chart type has no existing block
  schema and should be flagged to the block-authoring workflow if this family is
  promoted.
token_overrides:
  note: >
    Red #C0272D + navy #1F3864/#1E4E8C + white is this deck's own consistent
    analysis-chassis system — high internal reliability (consistent across all 9
    members) but scoped to this single source, not verified as a shared token.
---

## Visual description

A 5-segment red-accented chevron nav strip with the Avalon Consulting logo at its
right end runs across the top of every slide, occasionally followed by a
full-width red-bannered key-message claim. The body tiles 2-4 roughly equal
panels, each under its own solid red section-header chip, drawing on an unusually
wide native-chart vocabulary: gradient-tapered funnels, variable-width mekko
charts, waterfall/bridge charts, choropleth/cluster maps, semicircular gauges, and
root-cause issue trees (rectangular and nested-ellipse variants). A distinctive
recurring device — a stacked bar chart (2014/2020/2026) paired with growth-rate
ovals and an arrow-linked speech-bubble callout — repeats verbatim across a
three-slide segment-deep-dive mini-series (pp9-11), confirming a deck-level
reusable master rather than one-off design.

## When to use / when not

Use when: a market-research section needs to present several genuinely different
native chart forms (funnel, mekko, waterfall, map, gauge) across a short run of
consecutive diagnosis slides feeding into an explicit issue-tree hypothesis slide.

When not to use: the diagnosis is a single argument better served by one
dominant chart per slide, or the deck lacks the chevron-nav-plus-red-chip chassis
this family assumes as its wayfinding device.

## Section composition

Required on all 9 members: `deck-navigation-tab` (5-segment chevron),
`chart-zone`/`framework-diagram-zone` panels (2-4 per slide, each red-chip-headed).
Optional: `key-message-banner` (present on ~3/9 members), `evidence-block`
supporting panels.

Order: nav strip -> (optional) key-message claim -> 2-4 red-chip-headed chart/
framework panels, read left-column-then-right-column or Z-pattern for 2x2 grids.

## Synthesis decisions

- No within-cluster conflicts requiring reconciliation beyond ordinary
  content-driven variation (panel count, chart type, icon presence) — all
  documented as `flexible_rules` above rather than treated as disagreements.
- Single-source spec (`src.strategy-avalon-suntzu` only) — capped at 0.69 per the
  confidence rubric despite 9 internally consistent observations (mean member
  confidence ~0.83). `status: review-required`.
- Cross-reference: this deck's chassis (chevron nav + red section-header chips)
  is structurally similar to the broader `diagnosis--chevron-nav-dense-evidence-dashboard`
  family drafted alongside this one, but was kept separate because its specific
  chart vocabulary (funnel + mekko + waterfall + issue-tree, much less
  table/PESTLE-heavy) and single-deck internal consistency are distinct enough to
  warrant its own family rather than folding it in as one more palette variant —
  flagged for orchestrator confirmation on whether these two families should
  ultimately merge.

## Source gallery

- `src.strategy-avalon-suntzu`, p.4 — market snapshot + India growth-map + notable trends + Advantage India gauge.
- `src.strategy-avalon-suntzu`, p.5 — growth drivers + challenges-ahead grid + need-gap matrix.
- `src.strategy-avalon-suntzu`, p.6 — imports bar chart + export table + choropleth map.
- `src.strategy-avalon-suntzu`, p.7 — cluster map + import-bill scenarios + Make-in-India impact.
- `src.strategy-avalon-suntzu`, p.8 — textbook root-cause issue tree.
- `src.strategy-avalon-suntzu`, p.9 — segment grid + funnel + stacked-bar performance chart.
- `src.strategy-avalon-suntzu`, p.10 — segment-deep-dive mirrored template (Consumables/Diagnostics).
- `src.strategy-avalon-suntzu`, p.11 — segment-deep-dive mirrored template (Surgical/Patient-Aids).
- `src.strategy-avalon-suntzu`, p.12 — nested-ellipse challenges + waterfall + 2 mekko charts.
