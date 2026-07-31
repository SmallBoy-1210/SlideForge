---
spec_id: spec.market-sizing.plain-appendix-demand-quantification.001
spec_name: Market Sizing — Plain-Appendix Demand Quantification
slide_archetype: market-sizing
design_family: plain-appendix-demand-quantification
source_references:
- source_id: src.test6
  pages:
  - 11
  - 13
  note: '2 observations (obs.test6.p011, obs.test6.p013), both from src.test6''s own
    "appendix_family" (pp6-14 per _deck-tokens.yaml: pasted/imported supporting material,
    no shared design system beyond "default PowerPoint text box + pasted image/table").
    Single-SOURCE draft despite 2 observations — both pages come from the same deck
    — so the single-source confidence cap still applies. See Synthesis decisions for
    two unresolved within-cluster conflicts (title alignment; table presence).

    '
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A plain black title (no banner, no icon, no brand color) sits top-band
  over 1-3 zones of externally-sourced chart/table content, presented largely in its
  native/unedited styling rather than restyled to the deck''s navy/red brand. One
  variant (p011) is chart-only: a choropleth map, a bar chart, and a line chart together
  demand-size an adjacent/enabling market. The other variant (p013) mixes one pasted
  chart with two deck-native tables (a growth-rate assumptions table and a full-width
  top-down TAM-buildup table) performing the actual population -> segment -> addressable-premium
  calculation.

  '
use_cases:
- Backup/appendix slides that demand-quantify a market (own or adjacent/enabling)
  using externally sourced chart exports, kept deliberately plain and un-rebranded
- A top-down TAM buildup calculation (population -> segment % -> afford-market ->
  premium -> total) shown as a sequential-column table, optionally paired with sourced
  supporting charts and stated growth-rate assumptions
canvas:
  aspect_ratio: '16:9'
  grid: top-band plain title; 1-3 content zones below (chart-only trio, or chart +
    2 tables), no card framing, no fixed column count
  margins: No consistent margin system inherited from pasted material; some zones
    show large unused whitespace
layout_zones:
- zone_id: title
  position: top-band
  section_id: sec-title
- zone_id: primary-chart
  position: 'upper-half (varies: full-width map on p011, top-left on p013)'
  section_id: sec-primary-chart
- zone_id: secondary-chart-1
  position: lower-left
  section_id: sec-secondary-chart-1
- zone_id: secondary-chart-2
  position: lower-right
  section_id: sec-secondary-chart-2
- zone_id: assumptions-table
  position: top-right (p013 only)
  section_id: sec-assumptions-table
- zone_id: tam-buildup-table
  position: bottom-strip (p013 only)
  section_id: sec-tam-buildup-table
reading_flow: 'Title, then chart content read top-to-bottom or left-to-right depending
  on variant: p011 reads global map context down to two bottom charts (adoption rate,
  then growth trajectory); p013 reads the top band split left (sourced evidence chart)
  / right (assumption table), then the bottom-strip TAM calculation left-to-right
  across its columns.

  '
color_palette:
  background: '#FFFFFF'
  title_text: '#000000'
  native_chart_palette: 'purple choropleth gradient, #4472C4-ish blue, #ED7D31-ish
    orange (p011, unedited source-tool defaults)'
  table_header_navy: '#1F3864-ish (p013 tables only)'
  table_row_band: '#DCE6F1-ish (p013 tables only)'
typography:
  body: Plain default sans-serif, native chart-tool label fonts where charts are pasted
    unedited
  weight_contrast: low overall; moderate (bold headers) in p013's deck-native tables
    only
iconography: None
chart_patterns:
- native/unedited chart-tool exports (choropleth, bar, line) in source-tool default
  palette, not restyled to the deck's navy/red brand (p011)
- one pasted external chart image retaining its own native styling, alongside deck-native
  plain tables (p013)
section_archetypes:
- section_id: sec-title
  section_name: Slide Title
  section_archetype: slide-title
  parent_slide_archetype: market-sizing
  relative_position: top-band
  section_purpose: Label the demand-quantification content of this backup slide
  expected_content_type: Plain black text
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - 'OPEN: alignment conflicts between observations — see Synthesis decisions'
- section_id: sec-primary-chart
  section_name: Primary demand/penetration chart
  section_archetype: chart-zone
  parent_slide_archetype: market-sizing
  relative_position: upper-half
  section_purpose: Establish the market's scale or penetration via a sourced chart
  expected_content_type: choropleth map with callout stat (p011), or a pasted stacked-column
    claims/behavior chart (p013)
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Native/unedited source-tool styling retained in both observed instances
- section_id: sec-secondary-chart-1
  section_name: Secondary evidence chart
  section_archetype: chart-zone
  parent_slide_archetype: market-sizing
  relative_position: lower-left
  section_purpose: Add a second angle of demand/engagement evidence
  expected_content_type: horizontal bar chart, native blue styling (p011 only)
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Observed only in the chart-only variant (p011); absent in p013
- section_id: sec-secondary-chart-2
  section_name: Growth-trajectory chart
  section_archetype: chart-zone
  parent_slide_archetype: market-sizing
  relative_position: lower-right
  section_purpose: Show the multi-year growth trend supporting the demand-quantification
    case
  expected_content_type: dual-line chart, native blue/orange styling (p011 only)
  visual_priority: 1
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Observed only in the chart-only variant (p011); absent in p013
- section_id: sec-assumptions-table
  section_name: Growth-rate assumptions table
  section_archetype: assumption-note
  parent_slide_archetype: market-sizing
  relative_position: top-right
  section_purpose: State the growth-rate assumptions feeding the TAM calculation
  expected_content_type: navy-header 3-row table (2 timeline columns)
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Observed only in the table-buildup variant (p013); absent in p011
  - Navy header row is closer to the deck's brand palette than surrounding pasted
    elements — flagged as a design-care outlier, see Synthesis decisions
- section_id: sec-tam-buildup-table
  section_name: Top-down TAM buildup table
  section_archetype: evidence-block
  parent_slide_archetype: market-sizing
  relative_position: bottom-strip
  section_purpose: Perform the top-down TAM/demand-sizing calculation from population
    down to addressable premium
  expected_content_type: 'full-width sequential-column table: population -> segment
    % -> can-afford market size -> avg premium -> total new premium -> drivers ->
    conversion rate, one row per segment'
  visual_priority: 1
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Observed only in the table-buildup variant (p013); absent in p011
  - Widest/most prominent element on its slide despite being placed last in reading
    order
block_schemas:
- blk.chart-zone.001
- blk.ruled-comparison-table.001
content_fit_rules:
- Fits demand-quantification content sourced from 1-3 external chart exports and/or
  a top-down TAM buildup table, kept deliberately un-rebranded
- Fits both a pure-chart demand narrative (no math shown) and an explicit worked TAM
  calculation — treat as two sub-treatments of one plain-appendix family, not two
  families, pending corroboration (see Synthesis decisions)
replication_rules:
- Keep the plain black title with no banner/icon/color treatment — consistent across
  both observed instances
- Retain pasted charts in their native source-tool styling rather than re-skinning
  to deck brand
flexible_rules:
- Chart count and type may flex from the observed 1 (p013) to 3 (p011)
- The assumptions table and TAM-buildup table may be present or absent depending on
  whether the slide performs an explicit calculation or only shows demand-context
  charts
- Title alignment may flex (center or right observed) — not yet confirmed as deliberate;
  see Synthesis decisions
anti_patterns:
- Do not apply the deck's branded dashed-card/icon system to this family — the deck's
  appendix pages deliberately drop that system
- Do not assume every instance of this family includes a TAM-buildup table — half
  of the observed instances (p011) are demand-context charts only, with no calculation
  shown
downstream_generation_notes: '2 observations, but a single source deck (src.test6)
  — the single-source confidence cap (0.69) still applies per the confidence rubric,
  since "source" is scoped at the deck level. This deck''s own escalation note on
  p011 flags that market-sizing''s typical composition prior marks source-footnote-strip
  as required (R), yet neither p011 nor p013 carries one despite citing externally
  sourced data — worth checking at synthesis time whether the required/optional prior
  needs adjustment for appendix-placed demand-quantification variants.

  '
token_overrides:
  competition: Kotak Life Growth Manager Challenge — House Targaryen, JBIMS (src.test6)
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

A plain black title (centered on p011, right-aligned on p013 — see Synthesis decisions) sits
top-band with no banner, icon, or brand-color treatment. The rest of the canvas is filled
with externally sourced chart/table content in largely native styling: p011 stacks a
choropleth penetration map (upper-half) over a bar chart (lower-left) and a dual-line growth
chart (lower-right), all three untouched source-tool exports. p013 instead pairs one pasted
claims-mix chart (upper-left) with a navy-header growth-rate assumptions table (upper-right),
then adds a full-width, more prominent top-down TAM-buildup table across the bottom strip
performing the actual population-to-premium calculation.

## When to use / when not

Use for backup/appendix market-sizing content that leans on externally sourced chart exports
and/or an explicit top-down TAM buildup table, deliberately kept plain and un-rebranded to
signal "raw evidence" rather than "polished argument." Do not use for a front-matter,
nav-strip-integrated sizing slide meant to carry the deck's primary argument — that register
is served by this archetype's `branded-country-comparison-tam` sibling family instead.

## Section composition

Required across both observed instances: title (slide-title) → at least one chart-zone.
Beyond that, the two instances diverge structurally: p011 adds two further chart-zones (no
tables); p013 adds one assumption-note table and one evidence-block TAM-buildup table (no
further charts). Both patterns are recorded as optional/variant sections rather than forcing
one required composition — see Synthesis decisions for why this is flagged as an open
question rather than resolved by merging the two into one fixed sequence.

## Synthesis decisions

- **Thin evidence / single-source cap (OPEN):** 2 observations, but both from the same
  source deck (src.test6) — per the confidence rubric, "source" is scoped at the deck level,
  so the single-source cap (0.69) applies despite having 2 corroborating records. Mean of
  contributing observation confidences is ~0.73 (0.74, 0.72); held down to the 0.69 cap
  rather than up, per rubric guidance to cap single-source specs regardless of internal mean.
- **OPEN — section-composition conflict, not averaged.** p011 is a 3-chart, no-table
  demand-context page; p013 is a 1-chart, 2-table TAM-calculation page. Both are legitimate
  "demand quantification" per the taxonomy's broad definition, and both share the same plain/
  unbranded appendix visual register, which is why they are clustered together rather than
  split. But their section composition is genuinely different, not merely a content-volume
  variation — recorded as two named variants (chart-only vs. chart+table-buildup) under one
  family rather than forcing a single required sequence. Orchestrator should confirm whether
  this warrants a family split instead.
- **OPEN — title alignment conflict, not averaged.** p011's title is described as plain
  black *centered* text; p013's title is explicitly flagged in its own record as
  right-aligned, "breaking from the left/center pattern of every other appendix slide in
  this batch — minor layout outlier worth flagging." Both readings are kept, unreconciled.
- **OPEN — design-care spectrum, not averaged.** p013's own family_hints state its
  navy-header/light-blue-banded table styling is "a slightly more 'branded' treatment than
  the plain grids on p006/p007/p012... suggests a spectrum of design care within the
  appendix section rather than one uniform 'plain' family." This is recorded here rather than
  smoothed into a single "plain" description.
- Not merged with test1's `branded-country-comparison-tam` family: fully-branded,
  nav-strip-integrated, front-matter placement there vs. plain/unbranded appendix placement
  here — a structural (deck-position and design-care) difference, not cosmetic.

## Source gallery

- src.test6, page 11 (obs.test6.p011) — "Fitness Apps" adjacent-market demand-quantification
  page: choropleth penetration map + usage-rate bar chart + growth-trend line chart, all
  native/unedited chart-tool exports, no tables.
- src.test6, page 13 (obs.test6.p013) — "Financial Data" mixed evidence/assumptions page:
  pasted claims-mix chart + navy-header growth-rate assumptions table + full-width top-down
  TAM-buildup table (population -> segment -> addressable premium).
