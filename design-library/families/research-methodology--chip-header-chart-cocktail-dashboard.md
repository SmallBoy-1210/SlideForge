---
spec_id: spec.research-methodology.chip-header-chart-cocktail-dashboard.001
spec_name: Chip-Header Chart-Cocktail Research Dashboard
slide_archetype: research-methodology
design_family: chip-header-chart-cocktail-dashboard
source_references:
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 4
  note: obs.marketing-itc-interrobang-2024.p004 — burnt-orange/maroon solid-fill chip
    headers (blk.section-header-chip.001) organize a research base-size stat row,
    a dashed-border word-cloud evidence box, a 4-column real-photo quote-card row
    (shopkeeper/customer testimony + field photo + "INSIGHTS" chip takeaway), and
    a 3-column secondary-research bottom strip (market-sizing donut + bar chart +
    news-clip evidence) — three distinct chart forms on one slide (word cloud, donut,
    bar chart).
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 3
  note: obs.prod-analytics-winzoboss5-national.p003 — purple/orange-red gradient chip
    headers (blk.section-header-chip.001) organize a 5-step methodology flow, an SEO
    keyword bar chart, a Google-Trends dual-line chart, a choropleth region map with
    4 dashed stat callouts, a Reddit sentiment bar chart plus 2 color-coded (green/red)
    quote-bubble groups, and an AppStore review word cloud — five distinct chart forms
    on one slide.
confidence: 0.62
status: review-required
visual_summary: 'A very-dense research slide organized entirely by repeated solid-fill
  "chip" header labels (blk.section-header-chip.001) rather than a single slide-title
  or a small fixed set of named panels — each chip introduces its own small evidence
  zone (a chart, a quote group, or a stat row), and the chips tile the canvas into
  4-6+ sub-zones. Multiple genuinely different chart forms coexist on one slide (bar,
  donut/pie, line, choropleth map, word cloud), rather than one chart type reused.
  Real photographic evidence (respondent quote cards, field photos) and color-coded
  sentiment quote bubbles (e.g. green = positive, red = negative) are woven directly
  into the chip-zone tiling.

  '
use_cases:
- Presenting a wide, heterogeneous evidence base (multiple survey/social/secondary-research
  sources, each with its own native chart type) on one very-dense slide, organized
  by small repeated chip labels rather than a few large named panels.
- Decks that want visible sentiment/quote evidence (color-coded quote bubbles or photographed
  respondent cards) directly beside quantitative charts rather than segregated into
  a separate quote slide.
canvas:
  aspect_ratio: '16:9'
  margins: Thin, consistent outer margins; sub-zones tile edge-to-edge with minimal
    internal padding given the sheer number of small multiples.
layout_zones:
- zone_id: zone-nav
  position: top-band
  approx_size: full-width, thin band
  section_id: sec-nav
- zone_id: zone-claim-banner
  position: top-band, below nav
  approx_size: full-width, thin band
  section_id: sec-claim-banner
- zone_id: zone-chip-tiles
  position: body, 3+ columns
  approx_size: remaining canvas, tiled into 4-6+ sub-zones
  section_id: sec-chip-tiles
reading_flow: 'Nav strip, then (if present) a full-width claim banner, then left-to-right
  and top-to-bottom across the chip-labeled tiles, each read as its own small evidence
  unit (chart, quote group, or stat row) rather than in one continuous narrative.

  '
color_palette:
  note: 'No shared cross-deck hex values — itc-interrobang-2024 uses burnt orange
    (~#B5451D) and dark maroon (~#7A1F12) chip fills with yellow (~#F2C230) claim
    banners; winzoboss5-national uses deep purple (~#3D1152) chip fills with an orange-red
    gradient (~#F0592B-#FBB040). Both reuse blk.section-header-chip.001 as the structural
    device regardless of hue — treat any specific hex as family-level.

    '
typography:
  body: Bold sans-serif all-caps for chip headers and respondent names; regular sans-serif
    for quotes and body bullets; multi-size/multi-color decorative type in word clouds
    (size encodes frequency).
iconography: Black line icons for research-method stat rows (people, gear-head, mic,
  phone); brand/product logos used as source markers (Google Trends, Dream11, WinZo,
  Reddit, Apple); color-coded speech-bubble icons for quote sentiment.
chart_patterns:
- word cloud (frequency-by-size)
- donut/pie chart
- horizontal or vertical bar chart
- dual-line time-series chart
- choropleth map with 2-color legend
- 3+ distinct chart forms coexist on a single member, never just one type reused
section_archetypes:
- section_id: sec-nav
  section_name: Deck navigation chevron strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: research-methodology
  relative_position: top-band
  section_purpose: Shows current position in the deck's fixed section flow.
  expected_content_type: chevron tab strip, current section highlighted
  visual_priority: 4
  linked_block_schema_ids:
  - blk.chevron-nav-strip.001
  required_or_optional: optional
  repeat_behavior: repeated-fixed
- section_id: sec-claim-banner
  section_name: Research-scope claim banner
  section_archetype: key-message-banner
  parent_slide_archetype: research-methodology
  relative_position: top-band, below nav
  section_purpose: States the section's so-what before the chip-tiled evidence begins.
  expected_content_type: one full claim sentence on a solid-color band
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - 'OPEN: appears once as a single full-width banner in itc-interrobang-2024, but
    as 4 separate repeated chip-header instances (one per sub-zone) in winzoboss5-national
    — not the same cardinality, see Synthesis decisions.'
- section_id: sec-chip-tiles
  section_name: Chip-labeled mixed-evidence tiles
  section_archetype: evidence-block
  parent_slide_archetype: research-methodology
  relative_position: body
  section_purpose: Each chip-labeled tile presents one evidence type (a chart, a quote
    group, or a stat row) as an independent small multiple within the larger dashboard.
  expected_content_type: solid-fill chip header + one chart, quote group, or stat
    row beneath it, repeated 4-6+ times
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  linked_block_schema_ids:
  - blk.section-header-chip.001
  section_specific_rules:
  - 'OPEN: the specific evidence types and chart forms used per tile differ completely
    between the two members (word cloud + donut + bar + real-photo quote cards in
    itc-interrobang-2024, vs. bar + line + choropleth + sentiment bar + word cloud
    + color-coded quote bubbles in winzoboss5-national) — the shared pattern is the
    chip-tiling structure and evidence-type diversity, not any specific chart or quote
    form.'
  - 'Each chip-labeled tile carries one evidence type and the type varies per tile:
    chart-zone, quote-block, evidence-block or stat-cluster. Recorded as evidence-block
    as the umbrella for a mixed-evidence tile; the varying tile type is the defining
    feature of this family, not an inconsistency.'
block_schemas:
- blk.section-header-chip.001
- blk.chevron-nav-strip.001
content_fit_rules:
- Fits a very wide, heterogeneous evidence base (5+ distinct sources/methods, each
  producing a different native chart or evidence type) that the deck wants tiled onto
  one dashboard slide rather than split across several single-purpose slides.
- Assumes real photographic or quote evidence is available to sit directly beside
  quantitative charts, not just numbers alone.
replication_rules:
- Keep every sub-zone introduced by its own solid-fill chip header (blk.section-header-chip.001)
  — this is the family's organizing device, replacing a single title or a small set
  of named panel headers.
- Do not force all chip tiles to use the same chart type — genuine diversity of chart/evidence
  form per tile is the family's defining trait.
flexible_rules:
- Number of chip tiles (4-6+ observed) and their specific evidence type (chart form,
  quote group, stat row) both flex by content.
- Whether the section's claim statement appears once as a full-width banner or repeated
  per-tile as multiple chip instances is content-driven, not fixed.
anti_patterns:
- Do not consolidate the chip tiles into a small number of large named panels — the
  granular, repeated chip-per-evidence-unit structure is this family's identity, distinct
  from `double-arrow-banner-research-dashboard`'s 2-3 large evidence columns.
- Do not force a single chart type across all tiles — both contributing members deliberately
  mix 3+ distinct chart/evidence forms.
downstream_generation_notes: 'The repeated section-header-chip block is the load-bearing
  organizing device for this family — generation should treat it as a tiling mechanism
  (one chip per independent evidence unit) rather than a one-off decorative label.
  This family and `double-arrow-banner-research- dashboard` both use quote evidence,
  but this family additionally requires genuine chart-type diversity (3+ forms) to
  qualify; a slide with just one or two chart types belongs to a different family.

  '
token_overrides:
  note: Burnt-orange/maroon (itc-interrobang-2024) and purple/orange-red (winzoboss5-national)
    are two unrelated decks' independent palette choices sharing only the underlying
    chip-tiling structure — do not promote either specific hex set to shared-tokens;
    if the section-header-chip BLOCK itself is promoted, keep its color slot fully
    parametric.
---

## Visual description

Two observations, from two unrelated decks and competitions (ITC
Interrobang 2024, WinZo Boss national), independently converge on the same
organizing device: repeated solid-fill chip headers
(`blk.section-header-chip.001`) tile the canvas into 4-6+ small evidence
zones, each introduced by its own short chip label rather than a handful of
large named panels. Within those tiles, both members deliberately mix 3 or
more genuinely different chart/evidence forms on one slide — word clouds,
donut/pie charts, bar charts, a dual-line time series, and a choropleth map
in winzoboss5-national; word cloud, donut, and bar chart plus 4 real-photo
respondent quote cards in itc-interrobang-2024. Quote evidence is present
in both, but rendered differently: real photographed respondent/shopkeeper
cards with speech-bubble quotes in one, color-coded (green/red)
sentiment quote-bubble groups with no photos in the other.

## When to use / when not

Use when: a very wide, heterogeneous evidence base (several distinct
research methods, each with its own native chart or evidence type) should
be tiled onto one dense dashboard slide using small repeated chip labels
rather than a handful of large named panels.

When not to use: the deck wants 2-3 large, named evidence columns instead
of many small chip tiles — see `double-arrow-banner-research-dashboard`.
Not for a single-chart-type or chart-free slide (compare the existing
single-source spec `badge-table-dashboard`, or the unclustered
`isb-analytics-strategy` observation noted in this run's report).

## Section composition

Required in both contributing observations: `deck-navigation-tab`,
`key-message-banner`, and multiple chip-tiled evidence sections spanning
`chart-zone`, `quote-block`, and `evidence-block`/`stat-cluster` types.
itc-interrobang-2024 additionally carries `stat-cluster` (research
base-size row) as its own tile; winzoboss5-national additionally carries
`implementation-step` (methodology flow), `annotation-layer` (region
callouts), `source-footnote-strip`, and `team-attribution`. Neither extra
set is treated as required.

Order: nav strip, then the claim banner(s), then left-to-right/top-to-bottom
across the chip-labeled tiles.

## Synthesis decisions

- **OPEN — claim-banner cardinality differs.** itc-interrobang-2024 has one
  full-width `key-message-banner` before the tiled evidence; winzoboss5-
  national instead repeats 4 separate `key-message-banner` chip instances,
  one per major tile. Both are recorded as valid readings of "state the
  claim before the evidence," not merged into a single cardinality rule.
- **OPEN — chart-form diversity is real, not superficial.** No single chart
  type is shared as a "typical" chart for this family; the two members
  overlap only on "donut/pie chart" and "word cloud" as chart forms, out of
  5-6 total forms observed across the two. This is the deliberate signature
  of the family (evidence-type diversity) rather than something to smooth
  into one representative chart set.
- **THIN EVIDENCE.** Only 2 observations, 2 decks. Confidence set to 0.62,
  review-required — genuinely independent sources (different companies/
  competitions), but the specific chip contents and chart forms differ
  enough that the shared pattern rests on structure (chip-tiling +
  chart-type diversity) rather than any repeated content detail.
- **Cross-family note:** a third deck in this synthesis run
  (`strategy-flipkart-wired-7-0-hr-track`, kept unclustered — see report)
  also uses `blk.section-header-chip.001` including a rotated pill
  variant, but without the chart-type diversity or quote evidence that
  define this family here. Flagged for the orchestrator as a possible
  fourth data point once more chart/quote-bearing chip-header pages
  surface in the corpus.

## Source gallery

- src.marketing-itc-interrobang-2024, p.4 — burnt-orange/maroon chip
  tiles: stat row, word-cloud evidence, 4-column real-photo quote-card
  row, secondary-research donut + bar chart + news-clip strip.
- src.prod-analytics-winzoboss5-national, p.3 — purple/orange-red chip
  tiles: 5-step methodology flow, SEO bar chart, Google-Trends line
  chart, choropleth map + region callouts, Reddit sentiment bar chart +
  color-coded quote bubbles, AppStore word cloud.
