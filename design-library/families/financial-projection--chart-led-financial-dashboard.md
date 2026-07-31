---
block_schemas:
- blk.chart-zone.001
spec_id: spec.financial-projection.chart-led-financial-dashboard.001
spec_name: Financial Projection — Chart-Led Financial Dashboard
slide_archetype: financial-projection
design_family: chart-led-financial-dashboard
source_references:
- source_id: src.marketing-asian-paints-canvas-2024
  pages:
  - 21
  note: Cost/revenue table pair over a bar chart with a hand-drawn trend-arrow annotation.
- source_id: src.others-rb-global-challenge
  pages:
  - 16
  note: Single-series line chart + 3 dashed insight cards, clean two-column split.
- source_id: src.strategy-ab-inbev
  pages:
  - 11
  note: '2x2 quadrant grid: 3 cost-breakdown pies (solid border) + profitability table
    (top); profit bar chart + revenue pie (dashed border) + YoY table (bottom).'
- source_id: src.strategy-ashok-leyland
  pages:
  - 13
  - 14
  note: '4-column mirrored top/bottom grid: 3D bar chart + assumption box + donut
    chart + table/snapshot, repeated for revenue and expense.'
- source_id: src.strategy-asianpaintschainreaction
  pages:
  - 8
  note: Genuine waterfall/bridge chart (Y0-Y4 investment build-up) alongside cost-model
    methodology and a CAPEX/OPEX table.
- source_id: src.strategy-ey-quest
  pages:
  - 10
  note: 'Business-model-canvas framing strip over a 4-column bottom band: cost table,
    growth chart, revenue table, dual-line YoY chart with breakeven annotation.'
- source_id: src.strategy-lodha
  pages:
  - 5
  note: Stat-trio banner + P&L unit-economics table + 3-series cashflow line chart
    + land-distribution table.
- source_id: src.strategy-sunpharma
  pages:
  - 9
  note: Investment table + blk.stat-ring-badge.001 ratio row + payout waterfall chart
    + heat-colored feasibility table.
- source_id: src.test6
  pages:
  - 4
  note: Formerly spec.financial-projection.dashed-card-scenario-model.001 (deprecated
    draft). Dashed red-header-card system around a paired NPV bar chart, cost table,
    scenario table, and assumptions card.
- source_id: src.test8
  pages:
  - 6
  note: Formerly spec.financial-projection.assumptions-pnl-dashboard.001 (deprecated
    draft). Dashed-frame 3-column model (assumptions table, P&L table, stacked-area
    chart+insights) plus a separate execution-timeline frame.
confidence: 0.86
status: usable
visual_summary: 'A dense financial-projection treatment built around one or more genuinely
  plotted charts (bar, pie/donut, line, waterfall, or stacked-area) integrated into
  a multi-panel grid alongside supporting native tables and assumption/insight boxes.
  Panel count and arrangement flex with content (2-column, 4-column, or 2x2 quadrant),
  but a real chart with axes/plotted marks is always present and carries visual priority
  1 for at least one panel — the defining contrast against the sibling `native-table-financial-model`
  family.

  '
use_cases:
- Financial-projection slides whose point is a trend or composition (growth trajectory,
  cost-category mix, investment build-up) best shown as a chart rather than a table
- Multi-panel financial dashboards mirroring revenue and expense (or cost and profit)
  structures in parallel grid columns
- Slides that need a chart-carried headline (CAGR arrow, breakeven annotation, waterfall
  build-up) alongside supporting tabular detail
canvas:
  aspect_ratio: '16:9'
  grid: Top-band title/nav; body as a 2-, 3-, or 4-column grid (or 2x2 quadrant),
    each panel holding a chart, a table, or an assumption/insight card; panel borders
    sometimes distinguish solid (descriptive) vs. dashed (forward-looking/projective)
    groups
  margins: Panels are evenly sized and tightly gridded; minimal whitespace given data
    density
layout_zones:
- zone_id: title
  position: top-band
  section_id: sec-title
- zone_id: nav
  position: top-band
  section_id: sec-nav-strip
- zone_id: chart-panel-primary
  position: upper or left panel
  section_id: sec-chart-primary
- zone_id: chart-panel-secondary
  position: lower or right panel (when present)
  section_id: sec-chart-secondary
- zone_id: table-panel
  position: adjacent panel(s)
  section_id: sec-supporting-table
- zone_id: assumption-panel
  position: adjacent panel
  section_id: sec-assumption-note
- zone_id: closing-callout
  position: bottom-strip or dedicated panel
  section_id: sec-closing-callout
reading_flow: 'Title/nav first, then left-to-right and top-to-bottom across the panel
  grid, generally reaching the chart panel(s) before or interleaved with their supporting
  tables; any breakeven/CAGR/takeaway annotation is read as the panel''s own closing
  note rather than a separate terminal section.

  '
color_palette:
  background: '#FFFFFF'
  chart_accent: varies by deck — orange 3D bars (#E07A2E, strategy-ashok-leyland),
    red/gold (finance-bikajifoods-stockpitch-style valuation decks are a separate
    family), navy/red paired bars (test6), green waterfall (strategy-asianpaintschainreaction,
    strategy-sunpharma)
  table_stripe: deck-specific alternating row tint, paired to the same accent as the
    charts on that slide
typography:
  body: Sans-serif; bold panel headers/chip labels; bold total or highlighted table
    rows; regular chart axis/legend labels
iconography: Sparse — confined to Excel-model-link affordances, ring-badge stat icons
  (blk.stat-ring-badge.001), or none at all; never inside the charts themselves
chart_patterns:
- 3D or 2D vertical bar chart for multi-year revenue/expense/profit projections
- Pie or donut chart for cost- or revenue-mix composition
- Waterfall/bridge chart for investment or cash-flow build-ups
- Line or dual-line chart for YoY cost-vs-revenue trajectories, often with a breakeven
  annotation
section_archetypes:
- section_id: sec-title
  section_name: Slide/topic title
  section_archetype: slide-title
  parent_slide_archetype: financial-projection
  relative_position: top-band
  section_purpose: Name the financial content, typically as a plain topic label
  expected_content_type: short bold heading, sometimes with a company logo
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-nav-strip
  section_name: Deck section navigation strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: financial-projection
  relative_position: top-band
  section_purpose: Orient the reader within the deck's fixed section flow
  expected_content_type: chevron/tab strip, current segment highlighted
  visual_priority: 4
  linked_block_schema_ids:
  - blk.chevron-nav-strip.001
  required_or_optional: optional
  repeat_behavior: repeated-fixed
- section_id: sec-chart-primary
  section_name: Primary financial chart
  section_archetype: chart-zone
  parent_slide_archetype: financial-projection
  relative_position: upper or left panel
  section_purpose: Carry the slide's headline trend or composition as a genuinely
    plotted chart
  expected_content_type: bar/pie/donut/line/waterfall chart with axes or plotted marks
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-chart-secondary
  section_name: Secondary financial chart
  section_archetype: chart-zone
  parent_slide_archetype: financial-projection
  relative_position: lower or right panel
  section_purpose: Show a second, parallel trend or breakdown (e.g. expense mirroring
    revenue)
  expected_content_type: chart matching the primary panel's grammar
  visual_priority: 1
  required_or_optional: optional
  repeat_behavior: repeated-fixed
- section_id: sec-supporting-table
  section_name: Supporting financial table
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: adjacent panel(s)
  section_purpose: Ground the chart(s) in exact figures — cost breakdowns, scenario
    tables, or statement detail
  expected_content_type: native table, panel-sized
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
- section_id: sec-assumption-note
  section_name: Assumption box
  section_archetype: assumption-note
  parent_slide_archetype: financial-projection
  relative_position: adjacent panel
  section_purpose: State the inputs/assumptions driving the chart(s) and table(s)
  expected_content_type: dashed-border box, 2-4 short lines
  visual_priority: 2
  linked_block_schema_ids:
  - blk.insight-card.001
  required_or_optional: optional
  repeat_behavior: repeated-fixed
- section_id: sec-closing-callout
  section_name: Closing takeaway / stat panel
  section_archetype: executive-takeaway
  parent_slide_archetype: financial-projection
  relative_position: bottom-strip or dedicated panel
  section_purpose: Distill the dashboard into a headline figure, ratio row, or bottom-line
    sentence
  expected_content_type: stat-ring-badge row, speech-bubble callout, or boxed paragraph
  visual_priority: 2
  linked_block_schema_ids:
  - blk.stat-ring-badge.001
  required_or_optional: optional
  repeat_behavior: repeated-fixed
content_fit_rules:
- Fits financial content whose point is best made visually — growth trajectory, cost/
  revenue composition, investment build-up, breakeven timing
- Scales from a simple chart+cards two-column layout to a mirrored 4-column or 2x2
  quadrant grid as the number of parallel financial dimensions (revenue vs. expense,
  current vs. projected) grows
- Accommodates one dashed-card branded system (test6) as a cosmetic skin over the
  same underlying chart+table+assumptions structure
replication_rules:
- At least one panel carries a genuinely plotted chart (axes, bars, lines, pie slices,
  or waterfall segments) — never a table standing in for a chart
- Supporting tables and assumption boxes are visually subordinate to the chart panel(s)
  they explain
- Solid vs. dashed panel borders, when used, distinguish descriptive/current-state
  groups from forward-looking/projective groups (strategy-ab-inbev)
flexible_rules:
- Panel count and grid arrangement flex (2-column, 4-column mirrored, or 2x2 quadrant,
  all observed)
- Chart type flexes freely (bar, pie/donut, line, waterfall, stacked-area) with no
  fixed cross-deck color/type convention
- A branded dashed-card skin (test6) or an execution-timeline trailer (test8) may
  sit on top of this family's core chart+table structure without changing the treatment
anti_patterns:
- Do not substitute a table where the content is fundamentally a trend or composition
  — that collapses this family into the sibling native-table-financial-model treatment
- Do not treat any one deck's chart-type/color choice as a fixed cross-deck token;
  type and hue vary per source with no corroborated standard
downstream_generation_notes: 'Second-strongest financial-projection family by cross-deck
  corroboration (10 decks, 11 observations). Absorbs two former single-source placeholder-corpus
  drafts: spec.financial-projection.dashed-card-scenario-model.001 (src.test6, p004)
  and spec.financial-projection.assumptions-pnl-dashboard.001 (src.test8, p006) —
  both showed a real chart integrated into a multi-panel financial grid, matching
  this family''s core treatment once their deck-specific branding (dashed red-header
  cards; full-width title + execution-timeline trailer) is filed as cosmetic/optional
  rather than structural.

  '
token_overrides:
  chart_accent_by_deck:
    strategy-ashok-leyland: '#E07A2E (orange 3D bars)'
    strategy-asianpaintschainreaction: navy/light-blue/green waterfall segments
    strategy-sunpharma: '#C1652C (orange waterfall/header)'
    test6: '#16305C (navy) / #E8262E (red) paired bars'
    test8: red/gold/green stacked-area series
---

## Visual description

A multi-panel financial-projection dashboard in which at least one panel holds a genuine
plotted chart — a bar, pie/donut, line, or waterfall — rather than a table standing in for
one. Supporting panels hold native tables, dashed-border assumption boxes, or closing
stat/takeaway callouts. Panel count ranges from 2 (a single chart plus a card column) to a
mirrored 4-column or full 2x2 quadrant grid when the slide must show parallel dimensions
(e.g. revenue structure mirrored by expense structure, or a descriptive solid-border group
beside a projective dashed-border group).

## When to use / when not

Use whenever the financial story is a trend, trajectory, or compositional split that a chart
communicates faster than a table — multi-year growth, cost/revenue-mix breakdowns, investment
waterfalls, breakeven trajectories. Do not use when every figure needs to be read exactly (no
plotted chart is present in roughly a third of this archetype's corpus, per the sibling
`native-table-financial-model` family, which several source decks explicitly prefer instead).

## Section composition

Required, in observed order: title (slide-title) → primary chart (chart-zone) → at least one
supporting table (evidence-block). Optional and frequently present: a second chart panel
mirroring the first, a dashed-border assumption-note, a deck-navigation-tab strip, and a
closing stat-cluster/executive-takeaway (ring badges, speech bubble, or boxed paragraph).

## Synthesis decisions

- **Strong cross-deck corroboration (10 decks, 11 observations).** Confidence set at 0.86
  (mean observation confidence ~0.90, moderated down from the raw bonus-adjusted figure to
  account for real panel-count/grid-geometry diversity across sources).
- **Consolidation of two former placeholder-corpus drafts:**
  `spec.financial-projection.dashed-card-scenario-model.001` (src.test6, single-source, capped
  0.69) and `spec.financial-projection.assumptions-pnl-dashboard.001` (src.test8,
  single-source, capped 0.69) both showed the chart-in-a-multi-panel-grid treatment central to
  this family. Their deck-specific extras (test6's dashed red-header-card branding and
  annex-reference-tag; test8's full-width whole-slide title and trailing execution-timeline
  phase-row) are carried forward as optional/flexible rather than required, since no other
  source in this cluster shows them. The orchestrator should deprecate both old specs with a
  pointer to this one.
- **OPEN — grid geometry diversity not averaged:** 2x2 quadrant (strategy-ab-inbev), mirrored
  4-column (strategy-ashok-leyland, strategy-ey-quest), and simpler 2-3 panel layouts
  (others-rb-global-challenge, marketing-asian-paints-canvas-2024) are all recorded as
  flexible variation under one family. As with the sibling native-table family, the
  orchestrator should confirm this is acceptable lumping rather than a forced merge.
- **OPEN — test8's execution-timeline trailer (phase-row) is unique to that one observation**
  within this cluster and is not reflected in the required section list; flagged rather than
  generalized into the family's core structure.

## Source gallery

- src.marketing-asian-paints-canvas-2024, page 21 — bar chart with hand-drawn trend-arrow annotation.
- src.others-rb-global-challenge, page 16 — line chart + 3 dashed insight cards.
- src.strategy-ab-inbev, page 11 — 2x2 quadrant, solid vs. dashed panel-border distinction.
- src.strategy-ashok-leyland, pages 13, 14 — mirrored 4-column revenue/expense grids.
- src.strategy-asianpaintschainreaction, page 8 — genuine waterfall investment chart.
- src.strategy-ey-quest, page 10 — business-canvas strip + 4-column bottom band with breakeven callout.
- src.strategy-lodha, page 5 — stat trio + P&L table + cashflow line chart.
- src.strategy-sunpharma, page 9 — stat-ring badges + payout waterfall + heat-colored table.
- src.test6, page 4 — formerly the sole source of `dashed-card-scenario-model`.
- src.test8, page 6 — formerly the sole source of `assumptions-pnl-dashboard`.
