---
block_schemas:
- blk.chart-zone.001
- blk.numeric-data-table.001
- blk.staged-sequence-row.001
spec_id: spec.financial-projection.assumptions-pnl-dashboard.001
spec_name: Financial Projection — Assumptions + P&L Dashboard
slide_archetype: financial-projection
design_family: assumptions-pnl-dashboard
source_references:
- source_id: src.test8
  pages:
  - 6
  note: Sole contributing observation (obs.test8.p006). Single-source draft — thin
    evidence.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A full-width-titled financial dashboard: a dashed outer frame holds
  three columns (demographic/penetration assumptions, a multi-year P&L statement,
  and a stacked revenue/cost/profit trend chart paired with a Key Insights box), followed
  by a separate dashed panel below holding a full-width 3-phase execution timeline,
  closed with a source citation strip.

  '
use_cases:
- Financial model slide that must also justify the demand/penetration assumptions
  behind it AND show the go-to-market execution phases that will realize it
- Slides needing color-coded total/profit rows (not just bold) to distinguish expense
  totals from profit lines within a dense multi-year statement
canvas:
  aspect_ratio: '16:9'
  grid: Top band full-width title; upper dashed frame with 3 columns; lower dashed
    frame with a full-width phase timeline; footer citation
  margins: Dense tabular grid in the top zone; more open, evenly spaced markers in
    the bottom timeline
layout_zones:
- zone_id: title
  position: top-band
  section_id: sec-slide-title
- zone_id: assumptions
  position: left-third
  section_id: sec-key-assumptions-table
- zone_id: pnl
  position: center
  section_id: sec-pnl-statement
- zone_id: chart
  position: right-third (upper)
  section_id: sec-consolidated-projection-chart
- zone_id: insights
  position: right-third (lower, stacked)
  section_id: sec-key-insights-callout
- zone_id: timeline
  position: bottom-strip
  section_id: sec-execution-plan-timeline
- zone_id: footnote
  position: bottom-strip
  section_id: sec-source-footnote
reading_flow: 'Title anchors the subject; eye moves left-to-right across assumptions
  -> P&L detail -> trend chart -> distilled insights; drops to the execution-plan
  timeline as the closing "how we get there" band.

  '
color_palette:
  background: '#FFFFFF'
  outer_border: '#A9C9E8 (light-blue)'
  table_header_navy: '#1B4F91'
  expense_total_gold: '#C9971A'
  profit_green: '#4CAF50'
  chart_series: red / gold / green (Revenue/Cost/Profit)
typography:
  body: Sans-serif; bold caps section headers; bold table header rows; regular numeric
    data; bold-lead-in sentences in the Key Insights box
iconography: Checkered-flag and running-figure icons mark timeline phase transitions
  only; no icons within the financial tables
chart_patterns:
- Layered/stacked area chart, 3 labeled series (Revenue, Cost, Profit), per-year value
  callouts, no visible axis ticks
section_archetypes:
- section_id: sec-slide-title
  section_name: Financial Analysis title
  section_archetype: slide-title
  parent_slide_archetype: financial-projection
  relative_position: top-band
  section_purpose: Label the slide's overall subject as financial analysis, spanning
    the whole canvas width
  expected_content_type: short centered bold title
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-key-assumptions-table
  section_name: Key Assumptions table
  section_archetype: assumption-note
  parent_slide_archetype: financial-projection
  relative_position: left-third
  section_purpose: Expose the demographic/penetration assumptions driving the revenue
    model
  expected_content_type: 'multi-row table: city-tier counts and penetration/segment
    percentages across multi-year columns'
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-pnl-statement
  section_name: Estimated Profit & Loss Statement
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: center
  section_purpose: Detail the projected revenue, cost lines, and resulting profit
    across multiple years
  expected_content_type: line-item financial statement table (revenue, COGS, employee
    cost, advertisement, S&D, capex, total expense, PBT, tax, cumulative PBT) x multi-year
    columns
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-consolidated-projection-chart
  section_name: Consolidated Projections chart
  section_archetype: chart-zone
  parent_slide_archetype: financial-projection
  relative_position: right-third
  section_purpose: Visualize the trend of revenue, cost, and resulting profit growing
    over multiple years
  expected_content_type: layered area/line chart with revenue/cost/profit series and
    value labels at each year
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-key-insights-callout
  section_name: Key Insights box
  section_archetype: executive-takeaway
  parent_slide_archetype: financial-projection
  relative_position: right-third
  section_purpose: Distill the financial model into bottom-line takeaways (break-even
    timing, investment needs, penetration assumption)
  expected_content_type: boxed bullet list, bold-lead-in sentences
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-execution-plan-timeline
  section_name: Execution Plan phases
  section_archetype: phase-row
  parent_slide_archetype: financial-projection
  relative_position: bottom-strip
  section_purpose: Sequence the go-to-market execution into phases with paired activity
    descriptions
  expected_content_type: phase markers on a horizontal timeline, each with paired
    activity description boxes above/below
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-source-footnote
  section_name: Sources citation strip
  section_archetype: source-footnote-strip
  parent_slide_archetype: financial-projection
  relative_position: bottom-strip
  section_purpose: Disclose the basis for the financial calculations
  expected_content_type: small italic one-line citation
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
content_fit_rules:
- Fits a financial model that needs its demand-side assumptions, its full P&L, its
  trend visualization, AND its execution roadmap on one slide
- Requires enough data volume to justify separating the upper 'model' zone from the
  lower 'execution plan' zone with distinct dashed frames
- Color-coding (gold=expense total, green=profit) needs at least two distinct total/summary
  row types to be meaningful
replication_rules:
- Full-width whole-slide title (distinguishing this family from zone-scoped-header
  families in sibling decks)
- Dashed outer frame separates the upper financial-model zone from the lower execution-timeline
  zone
- Color-coded total/profit rows (gold=expense total, green=profit) used consistently,
  not just bold-only
flexible_rules:
- Forecast horizon (years) may flex from the observed 4
- Number of execution phases may flex from the observed 3
anti_patterns:
- Do not apply the gold/green color semantic inconsistently across rows within the
  same table
- Do not omit the source-footnote when the assumption table draws on third-party/regulatory
  inputs
downstream_generation_notes: 'Single-source draft. The source observation flags (via
  family_hints) that this is the only body slide in its deck with a true full-width
  whole-slide title, unlike sibling slides that use zone-scoped headers only — see
  Synthesis decisions.

  '
token_overrides:
  competition: Over the Wall — House Targaryen, JBIMS (Marico/Saffola case, src.test8)
  outer_border_blue: '#A9C9E8'
  navy_header: '#1B4F91'
  gold: '#C9971A'
  green: '#4CAF50'
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

A short, centered, full-width bold title ("Financial Analysis") spans the top. Below it, a
dashed rectangular frame contains three columns: a Key Assumptions table (demographic/
penetration figures across years), a dense Estimated Profit & Loss Statement (revenue
through cumulative PBT, gold-highlighted expense-total rows and green-highlighted
profit rows), and a stacked area chart of Revenue/Cost/Profit trends with a Key Insights
box beneath it. A second, separate dashed panel spans the full width below, holding a
3-phase execution timeline marked with checkered-flag and running-figure icons. A small
italic source citation closes the slide.

## When to use / when not

Use when a financial-projection slide must carry its own justifying assumptions, a full P&L
statement, a trend chart, AND the execution plan that will deliver it — this is the most
"complete" single-slide financial package in the cluster. Do not use for a lighter-weight
financial slide; the two-dashed-frame structure and full-width title signal a
comprehensive, standalone financial-analysis moment rather than a slide meant to sit
alongside sibling zone-scoped-header slides.

## Section composition

Required, in observed order: title (slide-title) → Key Assumptions table (assumption-note)
→ P&L statement (evidence-block) → Consolidated Projections chart (chart-zone) → Key
Insights box (executive-takeaway) → Execution Plan timeline (phase-row). Optional: source
citation strip (bottom-strip). All were marked `required` except the footnote in the sole
observation — treat as provisional pending corroboration.

## Synthesis decisions

- **Thin evidence (OPEN):** Drawn from exactly one observation (obs.test8.p006). Confidence
  capped at 0.69 (review-required) despite the source's own 0.82 classification confidence.
- **OPEN — title-convention outlier flagged, not resolved:** the source record's
  `family_hints` note that "this page is the only body slide with a true full-width
  whole-slide title... unlike [sibling pages] which use zone-scoped headers only — worth
  confirming whether title presence correlates with single- vs multi-topic zone count."
  This draft carries that open question forward rather than deciding it; it may indicate
  this slide is a distinct sub-family within its own deck, not just this cluster.
- No conflicts to average — single record.

## Source gallery

- src.test8, page 6 (obs.test8.p006) — sole source. "Over the Wall" (House Targaryen,
  JBIMS, Marico/Saffola case) deck; multi-year P&L + assumptions + execution-plan slide.
