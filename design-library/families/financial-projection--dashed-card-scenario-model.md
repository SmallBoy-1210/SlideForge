---
block_schemas:
- blk.chart-zone.001
- blk.numeric-data-table.001
spec_id: spec.financial-projection.dashed-card-scenario-model.001
spec_name: Financial Projection — Dashed-Card Scenario Model
slide_archetype: financial-projection
design_family: dashed-card-scenario-model
source_references:
- source_id: src.test6
  pages:
  - 4
  note: Sole contributing observation (obs.test6.p004). Single-source draft — thin
    evidence.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A textbook 3-column financial-model slide inside the deck''s branded
  dashed-border red-header card system: a cost-input table (left), a paired-bar NPV
  cash-flow chart with a 3-scenario NPV table beneath it and a comic-style speech-bubble
  takeaway (center), and a numbered assumptions card with a nested legend (right),
  all beneath an icon-prefixed title band carrying an annex cross-reference link.

  '
use_cases:
- Multi-year NPV/cash-flow financial model needing costs, a trajectory chart, a scenario
  comparison, and explicit assumptions on one slide
- Slides in a branded case-competition deck that must match a sibling front-matter
  card system (icon-prefixed titles, dashed-border red-header cards, annex links)
canvas:
  aspect_ratio: '16:9'
  grid: Top-band title + 3 side-by-side card columns; bottom speech-bubble takeaway
    overlapping the center column
  margins: 3 card zones of comparable width, consistent card padding, alternating
    table row banding
layout_zones:
- zone_id: title
  position: top-band
  section_id: sec-slide-title
- zone_id: annex-tag
  position: top-right (corner)
  section_id: sec-annex-tag
- zone_id: cost-table
  position: left-third
  section_id: sec-cost-table
- zone_id: npv-chart
  position: center
  section_id: sec-npv-chart
- zone_id: scenario-table
  position: center (below chart)
  section_id: sec-scenario-table
- zone_id: assumptions
  position: right-third
  section_id: sec-assumptions
- zone_id: takeaway
  position: bottom-strip / center
  section_id: sec-takeaway-callout
reading_flow: 'Top-band title first, then left-to-right across the 3 zones (costs
  -> chart+scenario table -> assumptions), with the speech-bubble takeaway anchoring
  attention at bottom-center last.

  '
color_palette:
  navy: '#16305C'
  red: '#E8262E'
  white: '#FFFFFF'
  row_banding: light-gray
typography:
  body: Sans-serif; bold headers/totals, regular body and table text
  weight_contrast: moderate-high — bold consistently for headers and total rows
iconography: Flat white line-icons on solid red rounded badges, matching sibling front-matter
  slides in the same deck
chart_patterns:
- Paired/grouped bar chart, navy = inflow PV, red = outflow PV, 10-year categories,
  brand-aligned data color rather than default charting-tool colors
section_archetypes:
- section_id: sec-slide-title
  section_name: Slide Title
  section_archetype: slide-title
  parent_slide_archetype: financial-projection
  relative_position: top-band
  section_purpose: Name the slide's topic (financial feasibility) before the supporting
    model detail
  expected_content_type: Small badge icon + bold navy headline
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Same icon + arrow-rule treatment as sibling front-matter slides in this deck
- section_id: sec-annex-tag
  section_name: Annex Cross-Reference Link
  section_archetype: annex-reference-tag
  parent_slide_archetype: financial-projection
  relative_position: top-right (corner)
  section_purpose: Point the reader to the backup slide containing the detailed financial
    calculations
  expected_content_type: Short italic underlined red hyperlink-style phrase
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Identical styling/position to the annex-link on sibling slides in this deck, different
    link text each time
- section_id: sec-cost-table
  section_name: Estimated Costs Table
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: left-third
  section_purpose: Itemize the cost inputs feeding the financial model
  expected_content_type: Red-header card with a 2-column line-item table (7 cost items
    plus subtotal and grand-total rows)
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Dashed-border card matches sibling cards but content is tabular here, not bullets
  - Total rows bolded and ruled off from line items
- section_id: sec-npv-chart
  section_name: Forecasted NPV of Cash Flows Chart
  section_archetype: chart-zone
  parent_slide_archetype: financial-projection
  relative_position: center
  section_purpose: Show the projected cash-flow trajectory over the forecast horizon
  expected_content_type: Grouped/paired bar chart, navy = inflow PV, red = outflow
    PV
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Dual-color paired bars per year, values grow in both directions over time
  - Chart sits directly beneath its red-pill card header; no dashed border around
    the chart plot itself
- section_id: sec-scenario-table
  section_name: Scenario NPV Table
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: center (below chart)
  section_purpose: Quantify the NPV outcome under multiple named scenarios
  expected_content_type: 3-row x 3-col table (Pessimistic/Base/Optimistic x Cash Inflow/Outflow/NPV),
    navy header row
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Solid navy header row, white body with light row banding
  - Paired with a speech-bubble callout annotation directly beneath, pointing at the
    key takeaway
- section_id: sec-assumptions
  section_name: Data and Estimates Used Card
  section_archetype: assumption-note
  parent_slide_archetype: financial-projection
  relative_position: right-third
  section_purpose: Make explicit the estimates/assumptions underlying the cost and
    revenue model
  expected_content_type: Numbered list of 5 assumption statements with bolded key
    figures
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Dashed-border card, red-pill header
  - Small gradient-bar comparison legend nested beneath the list, visually part of
    this card
- section_id: sec-takeaway-callout
  section_name: Bottom-Line Speech-Bubble Callout
  section_archetype: executive-takeaway
  parent_slide_archetype: financial-projection
  relative_position: bottom-strip / center
  section_purpose: State the bottom-line implication of the financial model in plain
    language
  expected_content_type: Single-sentence speech-bubble annotation
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Rendered as a comic-style speech bubble pointing up at the scenario table, not
    a boxed banner like other slides' takeaways
content_fit_rules:
- Fits multi-year NPV/cash-flow models that need cost inputs, a trajectory chart,
  a scenario table, and explicit assumptions together
- Requires an icon-prefixed title convention shared with sibling body slides in the
  same deck (this is a mid-deck slide matching a front-matter card system, not a standalone
  template)
replication_rules:
- Dashed-border card per zone with red-pill header, consistent across cost/assumptions
  cards
- Annex cross-reference tag stays top-right on every financial/body slide in this
  family
- Chart color-coding stays brand-aligned (navy inflow / red outflow), never default
  charting-tool colors
- Speech-bubble takeaway stays comic-style, not a boxed banner
flexible_rules:
- Number of scenario columns/rows may flex (3 scenarios x 3 metrics observed)
- Number of assumption statements may flex (5 observed)
anti_patterns:
- Do not drop the red-pill dashed-card framing on the cost/assumptions cards — that
  framing is this family's signature, shared with sibling front-matter slides in the
  same deck
- Do not substitute default charting-tool palette colors — this deck deliberately
  distinguishes its branded body slides from its plain native-chart appendix pages
  by keeping brand-aligned chart colors here
downstream_generation_notes: 'Single-source draft. The `sec-annex-tag` section is
  carried forward as `annex-reference-tag` since it is not confirmed as a canonical
  section archetype (quality_flags on the source record: candidate-section-archetype-proposed).

  '
token_overrides:
  competition: Kotak Life Growth Manager Challenge — House Targaryen, JBIMS (src.test6)
  navy: '#16305C'
  red: '#E8262E'
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

An icon-prefixed navy title sits top-band with a thin arrow-rule and a red italic
underlined annex-link top-right. Below, three dashed-border, red-pill-header cards run
left to right: a cost-input table, a paired navy/red bar chart of 10-year NPV cash flows
with a 3-scenario NPV table beneath it, and a numbered assumptions list with a nested
gradient-bar legend. A comic-style speech bubble points up at the scenario table from
bottom-center, stating the bottom-line implication in plain language.

## When to use / when not

Use for a mid-deck financial-model slide in a branded case-competition deck that already
established a dashed-border red-header card system on earlier pages — this slide extends
that system to tabular/chart content. Do not use as a freestanding template outside that
branded system; the dashed-card + icon-title + annex-link conventions only make sense
alongside sibling slides using the same system.

## Section composition

Required, in observed order: title (slide-title) → cost table (evidence-block) → NPV chart
(chart-zone) → scenario table (evidence-block) → assumptions card (assumption-note).
Optional: annex cross-reference tag (`annex-reference-tag`, top-right) and the
speech-bubble takeaway (executive-takeaway, bottom-center). All required sections were
marked `required` in the sole observation — treat as provisional pending corroboration.

## Synthesis decisions

- **Thin evidence (OPEN):** Drawn from exactly one observation (obs.test6.p004). Confidence
  capped at 0.69 (review-required) despite the source's own high 0.92 classification
  confidence — the cap is about corroboration count, not about how textbook the single
  example looks.
- **OPEN — candidate section archetype not promoted:** `sec-annex-tag`'s
  `annex-reference-tag` archetype is flagged `candidate-section-archetype-proposed` in the
  source record; carried forward here as `annex-reference-tag`, not silently
  treated as canonical.
- No conflicts to average — single record.

## Source gallery

- src.test6, page 4 (obs.test6.p004) — sole source. Kotak Life Growth Manager Challenge
  (House Targaryen, JBIMS) deck; "Financial Feasibility" NPV/cost/scenario model slide.

## Orchestrator ruling (2026-07-17)

`candidate:annex-reference-tag` was adjudicated during synthesis review: promoted to the canonical section taxonomy as `annex-reference-tag` (3 consistent occurrences in src.test6; see docs/section-archetype-taxonomy.md). This spec's section labels were normalized accordingly; narrative references to the former candidate status are historical.
