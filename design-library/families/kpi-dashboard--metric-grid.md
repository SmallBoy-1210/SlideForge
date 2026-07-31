---
spec_id: spec.kpi-dashboard.metric-grid.001
spec_name: Chevron-Nav Metric Grid
slide_archetype: kpi-dashboard
design_family: metric-grid
source_references:
- source_id: src.prod-analytics-salesforce-round1
  pages:
  - 5
  note: obs.prod-analytics-salesforce-round1.p005 (conf 0.78). 4-column solid-colour
    band stat-cluster, sentence-embedded headline metric, no icons; adds reference-list
    + logo-strip not seen elsewhere in this cluster.
- source_id: src.prod-analytics-salesforce-round2
  pages:
  - 11
  note: obs.prod-analytics-salesforce-round2.p011 (conf 0.88, secondary risk-mitigation).
    4-column table-row stat-cluster with colour-coded trend-arrow icons + red-outline
    "North Star" callout; adds a secondary 2x2 insight-card quadrant and a risk-mitigation-box
    table.
- source_id: src.prod-analytics-salesforce-round3
  pages:
  - 15
  note: obs.prod-analytics-salesforce-round3.p015 (conf 0.88). 3-column table-row
    stat-cluster with trend chevrons + alternating row shading + gold-star priority
    badge; no secondary panels.
- source_id: src.strategy-binance
  pages:
  - 7
  note: obs.strategy-binance.p007 (conf 0.90). Dominant 2x2 dashed-border insight-card
    grid (per-initiative metric cards) with stat-cluster demoted to a secondary footer
    row of 5 circular ring badges -- inverts which section is dominant relative to
    round2's grid-primary layout.
confidence: 0.68
status: review-required
visual_summary: 'A multi-column grid of headline/target metrics (stat-cluster) sits
  as the dominant content zone under a slide-title banner, framed by a persistent
  chevron/tab deck-navigation strip along the bottom edge. The metric grid''s own
  block realization genuinely disagrees across the four sources -- a sentence-embedded
  solid-colour band, a table row with colour-coded trend-arrow/chevron icons, and
  a row of circular ring badges are all in evidence and are NOT merged into one canonical
  form (see Synthesis decisions). Two of the four sources add a secondary insight-card
  cluster alongside the grid, one of which (Binance) inverts primary/secondary so
  the cards are dominant and the stat-cluster becomes the footer element.

  '
use_cases:
- A metrics/KPI-review slide inside a chevron-tab-navigated deck body, reporting 3-5
  target or headline metrics grouped by category or initiative.
- The closing 'Success Metrics' or 'Metrics & Evaluation' slide of a product-analytics
  or marketing case submission.
canvas:
  aspect_ratio: '16:9'
  margins: Full-width grid body; nav strip occupies a thin bottom band.
layout_zones:
- zone_id: zone-title
  position: top-band
  approx_size: full-width, thin
  section_id: sec-title
- zone_id: zone-metric-grid
  position: upper-band, full-width, 3-5 column grid
  approx_size: ~55-65% of canvas height
  section_id: sec-metric-grid
- zone_id: zone-insight-panel
  position: center or bottom-left (2x2 grid)
  approx_size: ~25-35% of canvas, present in 2/4 sources
  section_id: sec-insight-panel
- zone_id: zone-risk-table
  position: bottom-right
  approx_size: ~20% of canvas, present in 1/4 sources
  section_id: sec-risk-table
- zone_id: zone-reference-list
  position: bottom-band
  approx_size: ~20% of canvas, present in 1/4 sources
  section_id: sec-reference-list
- zone_id: zone-logo
  position: top-right-corner
  approx_size: small
  section_id: sec-logo
- zone_id: zone-nav-strip
  position: bottom-strip
  approx_size: full-width, thin
  section_id: sec-nav-strip
reading_flow: 'Title, then the metric grid read left-to-right across columns (top-to-bottom
  within each column), then any secondary insight/risk panel, then the bottom nav
  strip. One source (round1) instead reads down into a full-width reference list before
  the nav strip; one source (Binance) reads the card grid before the footer metric-badge
  row rather than after it.

  '
color_palette:
  note: 'No shared hex values across the cluster -- brand blue #1AA5E0 (round1), navy
    #16325C/#0A2A5E (round2/round3), and fully multicolor per-card thumbnails (Binance)
    are each that source''s own brand system. Treat as family-level token_overrides,
    not a shared-token default.

    '
typography:
  body: Sans-serif throughout across all 4 sources -- the one genuinely consistent
    trait.
  header: Bold, colour-accented headers (blue, navy, or per-card colour) naming each
    column/card; regular-weight body/rationale text.
iconography: 'Disagrees across sources: none (round1); red/green trend-arrow glyphs
  (round2); green/pink trend-chevron glyphs + gold star badge (round3); colour-block
  ring badges with no glyph plus duotone photo thumbnails (Binance). Treated as flexible,
  not a fixed family trait.

  '
chart_patterns: []
section_archetypes:
- section_id: sec-title
  section_name: Metrics/evaluation topic title
  section_archetype: slide-title
  parent_slide_archetype: kpi-dashboard
  relative_position: top-band
  section_purpose: Names the metrics topic the grid below reports on.
  expected_content_type: headline + optional one-line subtitle
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - One source (round2) tags this priority 1 rather than 2 -- kept as documented per-source
    variance, not normalized.
- section_id: sec-metric-grid
  section_name: Category/initiative metric grid
  section_archetype: stat-cluster
  parent_slide_archetype: kpi-dashboard
  relative_position: upper-band, full-width, 3-5 column grid (bottom-strip in the
    Binance variant -- see Synthesis decisions)
  section_purpose: Reports the headline/target metric plus 2-4 supporting figures
    for each of 3-5 categories or initiatives.
  expected_content_type: 'column or badge repeated 3-5x: headline metric + supporting
    detail, realized as a prose band, a trend-icon table row, or a ring badge depending
    on source'
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids:
  - blk.stat-ring-badge.001
  section_specific_rules:
  - 'OPEN: three distinct block realizations observed (prose band, trend-icon table
    row, ring badge) -- not merged into one canonical form; pick one per downstream
    project rather than assuming a default.'
- section_id: sec-insight-panel
  section_name: Secondary metric-card panel
  section_archetype: insight-card
  parent_slide_archetype: kpi-dashboard
  relative_position: bottom-left (2x2, round2) or center (2x2, Binance)
  section_purpose: Surfaces a secondary card-based cluster -- either second-order
    consequences or per-initiative performance cards -- alongside the main grid.
  expected_content_type: 2x2 grid of icon/photo + heading + 3-5 labeled figures or
    callouts
  visual_priority: 1
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  linked_block_schema_ids:
  - blk.insight-card.001
  section_specific_rules:
  - Present in 2/4 sources (round2, Binance). In Binance this panel is the DOMINANT
    zone (stat-cluster is secondary instead) -- see Synthesis decisions.
- section_id: sec-risk-table
  section_name: Pitfalls and mitigations table
  section_archetype: risk-mitigation-box
  parent_slide_archetype: kpi-dashboard
  relative_position: bottom-right
  section_purpose: Pairs anticipated adoption pitfalls with their mitigation actions.
  expected_content_type: 2-column table (Pitfalls | Mitigations), 2 paired rows
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present in 1/4 sources (round2) only.
- section_id: sec-reference-list
  section_name: Source citation list
  section_archetype: reference-list
  parent_slide_archetype: kpi-dashboard
  relative_position: bottom-band
  section_purpose: Cites external sources used to justify the KPI targets shown above.
  expected_content_type: 5-10 numbered hyperlinked URLs, single column
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in 1/4 sources (round1) only -- that deck's own closing-page convention,
    not a general family trait.
- section_id: sec-logo
  section_name: Sponsor logo
  section_archetype: logo-strip
  parent_slide_archetype: kpi-dashboard
  relative_position: top-right-corner
  section_purpose: Credits the case sponsor.
  expected_content_type: 1 logo
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in 1/4 sources (round1) only.
- section_id: sec-nav-strip
  section_name: Deck section chevron/tab strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: kpi-dashboard
  relative_position: bottom-strip
  section_purpose: Orients the reader within the deck's narrative structure.
  expected_content_type: chevron or tab segments, one highlighted, plus optional page-number
    badge
  visual_priority: 5
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids:
  - blk.chevron-nav-strip.001
  section_specific_rules:
  - 'Present in 4/4 sources at the bottom edge in every case (consistent position),
    though individual records tag required_or_optional inconsistently (round1: optional;
    round2: required; round3: optional; Binance: required) -- recorded as required
    here per 4/4 presence frequency.'
block_schemas:
- blk.chevron-nav-strip.001
- blk.insight-card.001
- blk.stat-ring-badge.001
content_fit_rules:
- Fits 3-5 parallel metric categories/columns; column count is fixed per deck (observed
  at 3, 4, and a 5-badge row), not an auto-flexing count.
- Supports 2-5 sub-metrics or detail lines per column/card.
- Does not fit a single freeform metric narrative -- the grid's column/card structure
  is the organizing device throughout.
replication_rules:
- Keep the chevron/tab deck-navigation strip at the bottom edge, consistent across
  every content page of the deck, not just this one -- confirmed as fixed deck-wide
  furniture in 3 of 4 sources' own family_hints.
- Keep the metric grid (or, in the Binance variant, the insight-card panel) as the
  single dominant full-width zone at visual_priority 1.
- 'OPEN: no single fixed block realization for the metric grid -- choose one of the
  three observed forms (prose band / trend-icon table row / ring badge) explicitly
  per project rather than assuming a canonical default; do not average them into a
  new hybrid form.'
flexible_rules:
- Column/card count (3-5) flexes with the number of metric categories or initiatives.
- Secondary insight-card panel and risk-mitigation-box table are optional add-ons
  present in only 2/4 and 1/4 sources respectively.
- Palette and icon system are fully brand-specific per source -- treat as token_overrides,
  not shared defaults.
anti_patterns:
- Do not treat the reference-list and logo-strip seen in round1 as required family
  furniture -- present in only 1 of 4 sources, reflecting that deck's own closing-page
  convention rather than a general trait.
- Do not silently pick one metric-grid block form as 'the' realization without flagging
  the disagreement -- three genuinely different visual treatments (prose band, trend-icon
  table, ring badge) are in evidence.
- Do not assume stat-cluster is always the single largest zone -- the Binance member
  inverts this, making insight-card dominant and stat-cluster a peripheral footer
  row.
downstream_generation_notes: 'This draft is the most internally contested of the four
  kpi-dashboard clusters in this batch: real disagreement in block realization plus
  a same-team correlation issue (see Synthesis decisions) mean it should be the first
  item the orchestrator reviews, not treated as a settled 0.68 "close enough" family.

  '
token_overrides:
  note: 'Per-source brand palettes (blue, navy, multicolor) are not shared tokens;
    each downstream project should supply its own via token_overrides.

    '
source_decks: 4
effective_source_decks: 2
lineage_note: 'Deck count overstates independent evidence: salesforce (3 decks ->
  1 voice). These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

A slide-title banner names the metrics topic; below it, a multi-column grid
of headline or target metrics (stat-cluster) dominates the canvas, realized
in one of three genuinely different ways across the four sources: a
solid-colour band with a sentence-embedded metric (round1), a table row with
a colour-coded trend-arrow icon per metric (round2/round3), or a row of
circular ring badges (Binance, where it is demoted to a secondary footer
element under a dominant 2x2 insight-card grid instead). A persistent
chevron/tab deck-navigation strip runs along the bottom edge in every
source. Two of the four sources add a secondary insight-card cluster; one of
those (round2) also adds a risk-mitigation-box table.

## When to use / when not

Use when: the deck needs a metrics-review page inside a chevron/tab-navigated
body, reporting 3-5 target or headline metrics per category, and the project
is prepared to pick one specific metric-grid block realization (band, table
row, or ring badge) rather than expecting this family to hand it one.

When not to use: the KPI content is *defined* rather than *valued* -- i.e.
the page is naming what will be measured (metric name + definition, no
numerals yet) rather than reporting headline figures -- use the sibling
`definition-table` family instead; or the page needs a causal
strategy-map/framework diagram paired with a scored measures table -- use
the sibling `balanced-scorecard` family instead.

## Section composition

Required: `slide-title`, `stat-cluster` (metric grid), `deck-navigation-tab`
(bottom-strip, present 4/4).
Optional: `insight-card` (2/4), `risk-mitigation-box` (1/4), `reference-list`
(1/4), `logo-strip` (1/4).

Order: title (top-band) -> metric grid (upper-band, dominant) -> optional
secondary panel(s) -> bottom nav strip. Binance's order inverts grid vs.
panel dominance (see Synthesis decisions).

## Synthesis decisions

- **OPEN -- stat-cluster block-realization disagreement.** Round1 uses a
  solid-colour band with the metric embedded in a sentence and no icons;
  round2 and round3 use a table row with a colour-coded trend-arrow/chevron
  icon per metric (round3 additionally adds a gold-star priority badge);
  Binance uses a row of plain circular ring badges with no icon glyph. These
  are not cosmetic variants of one block -- they are three different block
  schemas. Recorded here as an unresolved open item rather than averaged or
  silently picked.
- **OPEN -- primary/secondary inversion.** Round2 treats stat-cluster as the
  dominant zone (visual_priority 1, upper-band) with insight-card as a
  secondary quadrant (bottom-left). Binance treats insight-card as the
  dominant zone (center, visual_priority 1) with stat-cluster demoted to a
  peripheral footer row (also tagged visual_priority 1 in its own record,
  but positioned as a footer strip, not the canvas center). Retrieval
  consumers should not assume "stat-cluster = the largest zone" holds for
  every member of this family.
- **Same-team correlation discount.** `prod-analytics-salesforce-round1/2/3`
  read as three submission rounds from the same team (same brand-navy
  drift, same "Success Metrics" nav-tab framing, same chevron-nav
  convention), not three independent design voices. Effective independent
  corroboration for this cluster is closer to 2 (Salesforce-team-style +
  Binance-team-style) than 4. Raw mean of the four observation confidences
  is 0.86; discounted to **0.68** for this reason and for the unresolved
  block-realization disagreement above. Recommend this family be the first
  reviewed by the orchestrator among the four kpi-dashboard drafts in this
  batch.
- `deck-navigation-tab`'s `required_or_optional` tag is inconsistent across
  the four source records (optional/required/optional/required) despite
  100% presence -- recorded as required per frequency, inconsistency noted
  for the record rather than silently resolved.

## Source gallery

- `src.prod-analytics-salesforce-round1`, p.5
- `src.prod-analytics-salesforce-round2`, p.11
- `src.prod-analytics-salesforce-round3`, p.15
- `src.strategy-binance`, p.7
