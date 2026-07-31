---
spec_id: spec.market-sizing.logo-header-dense-metric-dashboard.001
spec_name: Market Sizing — Logo-Header Dense Metric Dashboard
slide_archetype: market-sizing
design_family: logo-header-dense-metric-dashboard
source_references:
- source_id: src.finance-hdfc-life-aspire
  pages:
  - 4
  note: 'obs.finance-hdfc-life-aspire.p004 — no deck-nav strip; HDFC Life logo top-right;
    4 native chart-zones (donut, 2 stacked bars, benchmark bar) + a step-diagram channel
    breakdown feeding a 3-stat headline.

    '
- source_id: src.marketing-asian-paints-canvas-2024
  pages:
  - 4
  note: 'obs.marketing-asian-paints-canvas-2024.p004 — no deck-nav strip; red-banner
    slide-title; nested TAM-SAM-SOM circle diagram + phygital-synthesis diagram, zero
    chart-zones.

    '
confidence: 0.62
status: review-required
visual_summary: 'A branded standalone title/logo header (no persistent chevron nav
  strip) tops a dense, multi-column dashboard combining an oversized-numeral stat
  cluster with a framework-diagram as the visual-priority-1 element. Dashed-border
  boxes recur in both members as the default content-grouping device. The two contributing
  decks diverge sharply on whether native charts are present at all (see Synthesis
  decisions) — this is thin, provisional evidence.

  '
use_cases:
- A market-sizing slide in a deck that does not carry a persistent chevron-nav header
  system, instead branding each page with a corner logo and a standalone title
- A sizing argument whose primary visual device is a custom framework diagram (nested-circle
  TAM-SAM-SOM, or a stepped channel/tier breakdown) rather than a native chart
canvas:
  aspect_ratio: '16:9'
  grid: top-band logo + title; 2+ column dense body mixing stat-cluster, framework-diagram,
    and (in one member only) multiple chart-zones
  margins: Dense two-column or four-column grid; dashed-border rounded-rectangle grouping
    boxes recur in both members
layout_zones:
- zone_id: title-logo
  position: top-band
  section_id: sec-title-logo
- zone_id: stat-headline
  position: left-column or lower-left
  section_id: sec-stat-cluster
- zone_id: framework-diagram
  position: left-column, upper, or center-column
  section_id: sec-framework-diagram
- zone_id: chart-body
  position: right-column (variable)
  section_id: sec-chart-body
- zone_id: evidence-notes
  position: scattered dashed-border boxes
  section_id: sec-evidence-notes
reading_flow: 'Top-band title/logo first, then a two-column sweep (top-down within
  each column): the framework diagram and stat cluster generally lead one column,
  with chart or evidence content filling the other. Exact sweep direction is deck-specific.

  '
color_palette:
  note: Only 2 contributing decks, with unrelated brand palettes (HDFC Life blue-dominant
    vs. Asian Paints red/purple/magenta) — do not treat either as canonical.
  hdfc_blue: '#1B6FB5'
  paints_red: '#F0391A'
  paints_purple: '#4B2E83'
typography:
  family: Sans-serif in both members
  weight_contrast: High — bold oversized currency/percentage figures vs. small dense
    chart-segment labels
iconography: 'hdfc-life-aspire: flat denotative icons (globe/wifi, bank, coin-in-hand)
  on its channel-breakdown diagram only. marketing-asian-paints-canvas-2024: a single
  lightbulb icon plus brand logos used as the right-column''s ''icons'''
chart_patterns:
- donut chart, two 100%-stacked bar charts (fully data-labeled), one vertical benchmarking
  bar chart, and a stepped ascending-block channel diagram (hdfc-life-aspire only)
- nested/concentric-circle diagram used for TAM-SAM-SOM instead of a conventional
  funnel or chart (marketing-asian-paints-canvas-2024 only) — a distinct, non-interchangeable
  device from blk.funnel-diagram.001 (see Synthesis decisions)
section_archetypes:
- section_id: sec-title-logo
  section_name: Standalone branded title + corner logo
  section_archetype: slide-title
  parent_slide_archetype: market-sizing
  relative_position: top-band
  section_purpose: Name the slide's framing without a persistent deck-wide nav strip
  expected_content_type: bold header text (color varies) with a company logo docked
    top-left or top-right
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - 'Present in both members (2/2) — the defining absence signal for this family:
    neither carries deck-navigation-tab'
- section_id: sec-stat-cluster
  section_name: Headline sizing/demographic stat cluster
  section_archetype: stat-cluster
  parent_slide_archetype: market-sizing
  relative_position: left-column or lower-left
  section_purpose: Anchor the sizing argument with oversized headline figures
  expected_content_type: 3-4 oversized bold currency/percentage figures with captions
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-framework-diagram
  section_name: Custom sizing framework diagram
  section_archetype: framework-diagram-zone
  parent_slide_archetype: market-sizing
  relative_position: left-column, upper, or center-column
  section_purpose: Carry the slide's primary sizing/breakdown logic via a bespoke
    diagram rather than a native chart
  expected_content_type: nested-circle TAM-SAM-SOM diagram, or a stepped ascending-block
    channel/tier breakdown
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  linked_block_schema_ids: []
  section_specific_rules:
  - 'GENUINE distinct devices, not interchangeable: hdfc-life-aspire uses a 4-step
    ascending channel-tier diagram; asian-paints-2024 uses 3 concentric TAM-SAM-SOM
    circles plus a separate physical+digital=phygital synthesis diagram. Neither matches
    blk.funnel-diagram.001''s tapering-trapezoid-tier construction — REJECTED for
    both: no single-direction narrowing taper is present in either device.'
  - 'Render-verified 2026-07-29 against all five framework-diagram-zone candidates,
    not just funnel: hdfc-life-aspire p004''s device is 4 diagonal ascending ribbon/step
    shapes (Agents -> Banks -> Corporate Agents (NBFCs) -> Direct-Digital Sales, each
    stepping up and to the right) with a denotative icon + solid-border caption box
    under each step — not a pyramid (no widening base), not a flywheel (no closed
    loop), not an issue-tree (no root+branches), not a two-by-two (no axes/grid).
    asian-paints-2024 p004 has TWO separate framework devices on one page: (a) 3 concentric/nested
    purple circles for TAM-SAM-SOM containment (not stacked tapering tiers, so not
    a pyramid either), and (b) a "Pre-Pandemic Physical" box + "During-Pandemic Digital"
    box joined by a plus sign feeding one arrow into a "Post-Pandemic Phygital" label
    — a 2-input merge/convergence diagram, not a taper, cycle, tree, or grid. None
    of the five parametric diagram blocks fit either member; left unlinked (see block_gap_note).'
- section_id: sec-chart-body
  section_name: Supporting benchmark/trend charts
  section_archetype: chart-zone
  parent_slide_archetype: market-sizing
  relative_position: right-column (variable)
  section_purpose: Provide additional trend or benchmark evidence via native plotted
    charts
  expected_content_type: donut, 100%-stacked bar, or vertical benchmark bar charts
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Present only in hdfc-life-aspire (4 chart-zones); wholly ABSENT in asian-paints-2024
    (zero chart-zones) — a stark, unresolved OPEN divide (see Synthesis decisions),
    not a minor content-volume variation
- section_id: sec-evidence-notes
  section_name: Dashed-border supporting evidence/benchmark rows
  section_archetype: evidence-block
  parent_slide_archetype: market-sizing
  relative_position: scattered, dashed-border boxes
  section_purpose: Add interpretive notes, regulatory context, or brand-benchmark
    examples grounding the sizing claim
  expected_content_type: dashed-border box with 2-4 bullets, or a repeated brand-logo
    + caption row
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: repeated-variable
  linked_block_schema_ids:
  - blk.insight-card.001
  - blk.icon-label-list.001
  section_specific_rules:
  - Both members independently use a recurring dashed-border rounded-rectangle grouping
    box as their default content container — the one confirmed shared device between
    them
  - 'Render-verified 2026-07-29: hdfc-life-aspire p004 carries two standalone dashed-border
    boxes (a "Sum assured as % of GDP" context box with 2 bulleted, inline-bold-emphasized
    fragments, and a "Regulatory Developments" box with a bold heading + 2 bulleted
    fragments) — bordered header+bullets anatomy matching blk.insight-card.001, though
    deployed as scattered singles rather than a parallel grid (a minimal/singleton
    deployment already attested elsewhere for this block, e.g. strategy-renew-relead-8-0
    p003''s single numbered risk item). asian-paints-2024 p004 instead carries a right-column
    stack of 4 dashed-border rows, each pairing a brand logo (Walmart, Nike, McDonald''s,
    Amazon) with a caption sentence and a highlighted bold-italic product-name label
    — matching blk.icon-label-list.001''s long-form variant, which is itself documented
    as commonly "double-linked" with blk.insight-card.001 when nested inside a bordered
    card, exactly as observed here. Both blocks linked; neither ruled-comparison-table
    nor numeric-data-table fits — no tabular figure grid on either page.'
block_schemas:
- blk.chart-zone.001
- blk.icon-label-list.001
- blk.insight-card.001
- blk.nested-market-sizing.001
- blk.stat-ring-badge.001
content_fit_rules:
- Fits a market-sizing slide in a deck without persistent nav-strip chrome, where
  a corner logo plus standalone title carries the branding instead
- Fits either a chart-heavy financial-benchmarking argument (hdfc-life-aspire) or
  a diagram-only TAM-SAM-SOM buildup with zero charts (asian-paints-2024) — these
  are recorded as two divergent sub-treatments under one thin family pending further
  evidence, not resolved into a single required composition
replication_rules:
- Keep the absence of a persistent deck-navigation-tab as the structural signal distinguishing
  this family from chevron-nav-metric-dashboard
- Keep dashed-border rounded-rectangle boxes as the default content-grouping device
flexible_rules:
- Chart-zone count may flex from 0 (asian-paints-2024) to 4 (hdfc-life-aspire) — content_fit,
  not a broken family
- The specific framework-diagram grammar (nested circles vs. stepped tier diagram)
  is deck-specific and not fixed by this family
anti_patterns:
- Do not force a shared color palette onto this family — its 2 members belong to unrelated
  brands (insurance vs. paint/DIY) with no color overlap
- Do not relabel either member's framework diagram as a funnel — neither uses a tapering
  single-direction narrowing shape
downstream_generation_notes: 'Only 2 observations from 2 different decks with genuinely
  divergent primary devices (chart-led financial dashboard vs. diagram-only TAM-SAM-SOM
  buildup). This family is retained as a single cluster because both share the rarer
  "no nav-strip, corner-logo, dashed-border-box" treatment signal not found elsewhere
  in the market-sizing corpus slice — but it is the thinnest and least cohesive of
  the four families drafted here. The orchestrator should treat this as a placeholder
  pending a third corroborating deck, and should consider splitting on first sight
  of contradicting evidence rather than defaulting to merge.

  '
token_overrides:
  note: Two unrelated brand systems (HDFC Life blue; Asian Paints red/purple/magenta)
    — no shared token set.
block_link_basis: render-verified as nested TAM/SAM/SOM circles; blk.nested-market-sizing.001
  authored 2026-07-30 from 10 decks to close it
block_gap_note: 'sec-framework-diagram render-verified 2026-07-29 against both members
  and neither uses any of the five parametric diagram blocks. hdfc-life-aspire p004:
  a 4-step diagonal ascending ribbon/chevron sequence (Agents -> Banks -> Corporate
  Agents (NBFCs) -> Direct-Digital Sales), each step stepping up-and-right with a
  denotative icon and a caption box beneath — a staged/ascending sequence, not a taper,
  cycle, tree, or axis grid. asian-paints-2024 p004: two distinct devices on one page
  — (a) 3 concentric/nested circles (TAM $32Bn > Organized $6.4Bn > Premium $1.9Bn)
  reading as containment, not stacked tiers; (b) a 2-input merge diagram ("Pre-Pandemic
  Physical" + "During-Pandemic Digital" -> arrow -> "Post-Pandemic Phygital"). No
  block currently in the library models an ascending-step sequence, a nested-containment
  circle diagram, or a 2-input convergence/merge diagram; a future staged-sequence
  or containment-circle block would need separate corpus grounding before authoring.'
---

## Visual description

Both members open with a standalone branded title (no chevron nav strip) and a corner company
logo. hdfc-life-aspire packs a two-column dense grid: 3 headline currency stats, a donut +
stacked-bar chart pair, a dark-blue executive-takeaway banner, a benchmark bar chart, and a
4-step ascending channel-tier diagram with denotative icons, source-cited at the bottom.
marketing-asian-paints-canvas-2024 instead opens with a full-width red banner title, then a left
column of 3 concentric TAM-SAM-SOM circles over a 4-stat millennial panel, a center
physical+digital="phygital" synthesis diagram, and a right column of 4 dashed-border
brand-benchmark rows — with no native chart anywhere on the page.

## When to use / when not

Use for a market-sizing slide in a deck that brands each page with a standalone title + corner
logo rather than a persistent nav strip, and whose primary sizing device is a stat cluster paired
with a bespoke framework diagram. Do not use when the deck carries a chevron/pill nav strip (see
`chevron-nav-metric-dashboard`), and do not assume this family guarantees native charts — half of
its only two members have none at all.

## Section composition

Required in both members (2/2): standalone title+logo header, stat-cluster, framework-diagram
(different grammar per deck). Chart-zone and dashed-border evidence notes are optional/variable
— chart-zone in particular is present in one member (4 instances) and entirely absent in the
other.

## Synthesis decisions

- **OPEN — chart-zone presence, not averaged:** hdfc-life-aspire is chart-heavy (4 chart-zones,
  the most chart-dense record in that deck per its own extraction note); asian-paints-2024 has
  zero. Both readings are kept as the family's flexible content_fit_rules rather than picking
  one as typical.
- **OPEN — framework-diagram grammar, not merged into one device:** hdfc-life-aspire's 4-step
  ascending channel-tier diagram and asian-paints-2024's nested-circle TAM-SAM-SOM diagram are
  genuinely different constructions sharing only "framework-diagram-zone, visual_priority 1" at
  the taxonomy level. Neither is treated as the family's canonical device.
- **Thin evidence (OPEN):** 2 observations from 2 different decks — not single-source per the
  rubric's deck-scoped definition, so not automatically capped at 0.69, but the internal
  divergence above is severe enough that confidence is set at 0.62 (review-required),
  reflecting genuine synthesis uncertainty rather than a confident 2-source corroboration.
- Not merged with `chevron-nav-metric-dashboard`: neither member carries a deck-navigation-tab,
  the one clean, easily-observed structural signal separating this family from that one.

## Source gallery

- src.finance-hdfc-life-aspire, page 4 (obs.finance-hdfc-life-aspire.p004)
- src.marketing-asian-paints-canvas-2024, page 4 (obs.marketing-asian-paints-canvas-2024.p004)
