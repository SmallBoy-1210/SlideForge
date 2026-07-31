---
spec_id: spec.kpi-dashboard.definition-table.001
spec_name: KPI Definition Table Panel
slide_archetype: kpi-dashboard
design_family: definition-table
source_references:
- source_id: src.prod-analytics-winzo-boss-2024
  pages:
  - 6
  note: 'obs.prod-analytics-winzo-boss-2024.p006 (conf 0.72, secondary financial-projection).
    Top two-thirds: 2 mirrored Platform/Feature-level KPI-definition tables + 2 AARRR-lettered
    impact-metric columns. Bottom third pivots to a monetization band with a revenue-growth
    line chart -- this deck''s own weakest, most hybrid member.'
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 11
  note: obs.prod-analytics-winzo-boss-2024-2.p011 (conf 0.87). Near-identical structure
    to the -2024 sibling above (2 mirrored KPI-definition tables + AARRR impact columns
    + monetization band), no chart this time; adds an explicit star/circled-minus
    legend-key.
- source_id: src.strategy-flipkart-wired-7-0-hr-track
  pages:
  - 13
  note: obs.strategy-flipkart-wired-7-0-hr-track.p013 (conf 0.85). Independent team/deck.
    3 KPI-definition tables arranged around a central hub-and-spoke framework-diagram-zone
    instead of side impact-metric columns; no chart, no monetization band.
confidence: 0.73
status: usable
visual_summary: 'A KPI panel built from multi-column "define-the-metric" tables (metric
  name + platform/feature-level definition or target, no oversized numerals) rather
  than a big-number stat-cluster -- explicitly distinguished from stat-cluster during
  extraction on all three source records, each of which independently corrected a
  pass-1 stat-cluster mislabel to evidence-block because no numerals were present.
  A deck-navigation chevron strip runs along the top edge; slide-title/topic banners
  name each table zone. Two of the three sources (from the same team) add AARRR-lettered
  impact-metric side columns and a monetization/supporting-rationale band; the third
  (an independent team) instead pairs its tables with a central hub-and-spoke framework-diagram-zone.

  '
use_cases:
- A 'success metrics' or 'measuring KPIs' slide that defines what will be tracked
  per feature/segment before any values exist to report -- a KPI specification page
  rather than a live dashboard.
- Pairing a KPI-definition table set with a supporting diagram (audience/segment hub,
  or impact-metric framework columns) that explains who or what each table's metrics
  apply to.
canvas:
  aspect_ratio: '16:9'
  margins: Full-width table zones; nav strip occupies a thin top band.
layout_zones:
- zone_id: zone-nav-strip
  position: top-band
  approx_size: full-width, thin
  section_id: sec-nav-strip
- zone_id: zone-title
  position: top-band
  approx_size: small to full-width; may repeat per table zone
  section_id: sec-title
- zone_id: zone-kpi-tables
  position: left-third / right-third (full-height columns), optionally + bottom-center
  approx_size: ~60-70% of canvas, the dominant zone
  section_id: sec-kpi-tables
- zone_id: zone-diagram
  position: center
  approx_size: ~20% of canvas, present in 1/3 sources
  section_id: sec-diagram
- zone_id: zone-impact-columns
  position: far-left and far-right narrow columns
  approx_size: ~10% of canvas each, present in 2/3 sources
  section_id: sec-impact-columns
- zone_id: zone-legend
  position: center
  approx_size: small
  section_id: sec-legend
- zone_id: zone-monetization-band
  position: bottom-band
  approx_size: ~25-35% of canvas, present in 2/3 sources
  section_id: sec-monetization-band
- zone_id: zone-chart
  position: bottom-center
  approx_size: present in 1/3 sources only
  section_id: sec-chart
- zone_id: zone-footer
  position: bottom-strip
  approx_size: thin, present in 1/3 sources
  section_id: sec-footer
reading_flow: 'Nav strip and title first, then each KPI-definition table read top-to-bottom,
  tables scanned left-to-right or around a central diagram; any secondary impact-column,
  legend, or monetization band read last.

  '
color_palette:
  note: 'No shared hex across the cluster. The two winzo-boss sources share a near-identical
    purple family-header colour (#4B2E83 / #5c2d91 -- itself evidence they are the
    same team''s two rounds); Flipkart is an unrelated maroon-on-deep-blue system
    (#8B1E1E header, #1464B4 background). Treat as family-level token_overrides, not
    a shared-token default.

    '
typography:
  body: Sans-serif throughout across all 3 sources -- consistent.
  header: Bold, colour-accented header bars naming each table/zone; regular table
    body text -- consistent pattern, inconsistent colour.
iconography: 'Winzo sources use flat/duotone header icons (gauge, shield, controller)
  beside each KPI-zone banner; Flipkart uses flat-illustration segment icons (delivery
  worker, remote worker, wheelchair user) around its central hub. Different icon systems
  realizing the same "icon identifies the table''s owning segment" idea -- treated
  as flexible/brand-specific.

  '
chart_patterns:
- One source (winzo-boss-2024) includes a single multi-series line chart (chart-zone)
  in its monetization band -- the only chart in this cluster (1/3); treated as an
  optional add-on, not a defining trait.
section_archetypes:
- section_id: sec-nav-strip
  section_name: Deck section chevron strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: kpi-dashboard
  relative_position: top-band
  section_purpose: Orients the reader within the deck's narrative structure.
  expected_content_type: chevron segments, one highlighted, plus optional sponsor
    logo
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids:
  - blk.chevron-nav-strip.001
  section_specific_rules:
  - Present in 3/3 sources, consistently top-band -- the opposite edge from the sibling
    metric-grid family's bottom-strip placement (worth noting as a cross-family distinguishing
    signal, not a conflict within this cluster).
- section_id: sec-title
  section_name: KPI-zone topic label(s)
  section_archetype: slide-title
  parent_slide_archetype: kpi-dashboard
  relative_position: top-band
  section_purpose: Names the slide topic and/or each individual table zone.
  expected_content_type: single topic pill/banner, or one small banner per table zone
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - winzo-boss-2024-2 uses 3 separate small per-zone title banners (repeated); winzo-boss-2024
    and Flipkart use a single slide-title/topic-pill (unique). Recorded as repeated-variable
    rather than picking one form.
- section_id: sec-kpi-tables
  section_name: Per-segment KPI-definition tables
  section_archetype: evidence-block
  parent_slide_archetype: kpi-dashboard
  relative_position: left-third / right-third (full-height columns), optionally +
    bottom-center
  section_purpose: Defines, per feature or segment, the specific KPI name and its
    target/definition -- no oversized numerals.
  expected_content_type: 2-3 native tables, each a nested platform-level + feature-level
    metric-name/definition structure
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 'This is the section-level trait that distinguishes this family from the sibling
    metric-grid family: pass-1 mislabeled this section stat-cluster in 2 of 3 sources;
    extraction corrected it to evidence-block specifically because no oversized numerals
    are present anywhere on these tables.'
- section_id: sec-diagram
  section_name: Audience/segment hub diagram
  section_archetype: framework-diagram-zone
  parent_slide_archetype: kpi-dashboard
  relative_position: center
  section_purpose: Decomposes the audience/segment structure that the surrounding
    KPI tables are each scoped to.
  expected_content_type: central icon hub with branches to segment nodes
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: unique
  linked_block_schema_ids:
  - blk.issue-tree.001
  section_specific_rules:
  - Present in 1/3 sources (Flipkart) only. Mutually exclusive with sec-impact-columns
    in the evidence to date -- no source combines both.
  - 'blk.issue-tree.001 is linked per the source record''s own re-evaluation note:
    this hub uses a circular icon hub + curved connectors + icon-labeled branch nodes,
    not the block''s assumed rectangular root node and orthogonal elbow connectors.
    Flagged for orchestrator re-evaluation of that block''s anatomy description (may
    need a ''hub-and-spoke'' visual variant), not resolved here.'
- section_id: sec-impact-columns
  section_name: AARRR impact-metric columns
  section_archetype: evidence-block
  parent_slide_archetype: kpi-dashboard
  relative_position: far-left and far-right narrow columns
  section_purpose: Breaks each feature's impact down by acquisition/retention framework
    stage (A/R or AARRR lettered).
  expected_content_type: vertical stack of letter badges, each with a one-line bullet
    metric
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present in 2/3 sources (both winzo-boss decks) only. Mutually exclusive with sec-diagram
    in the evidence to date.
- section_id: sec-legend
  section_name: North Star / Negative metric legend
  section_archetype: candidate:legend-key
  parent_slide_archetype: kpi-dashboard
  relative_position: center
  section_purpose: Defines the star/minus-circle glyphs used throughout the KPI tables.
  expected_content_type: 2 glyph + label pairs
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in 1/3 sources (winzo-boss-2024-2) only. Not promoted here -- orchestrator-only
    decision.
- section_id: sec-monetization-band
  section_name: Monetization synergy rationale
  section_archetype: supporting-rationale
  parent_slide_archetype: kpi-dashboard
  relative_position: bottom-band
  section_purpose: Argues how the prioritized features reinforce the deck's existing
    monetization model.
  expected_content_type: dashed-border boxes, each 3 bullet points
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present in 2/3 sources (both winzo-boss decks) only -- a same-team convention,
    not corroborated by the independent Flipkart source.
- section_id: sec-chart
  section_name: Revenue growth chart
  section_archetype: chart-zone
  parent_slide_archetype: kpi-dashboard
  relative_position: bottom-center
  section_purpose: Projects multi-year revenue growth to support a monetization strategy
    alongside the KPI tables.
  expected_content_type: multi-series line chart with legend
  visual_priority: 1
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in 1/3 sources (winzo-boss-2024) only -- this is also the source whose
    own primary classification confidence is the cluster's weakest (0.72, secondary_archetype
    financial-projection).
- section_id: sec-footer
  section_name: Confidentiality/footnote strip
  section_archetype: source-footnote-strip
  parent_slide_archetype: kpi-dashboard
  relative_position: bottom-strip
  section_purpose: Carries the deck's persistent confidentiality/brand footer.
  expected_content_type: small confidentiality line + logo
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in 1/3 sources (Flipkart) only.
block_schemas:
- blk.chevron-nav-strip.001
- blk.issue-tree.001
content_fit_rules:
- Fits 2-3 parallel KPI-definition tables (one per feature/segment), each with 2-4
  rows of metric name + definition/target -- not designed for a single flat table.
- Supports an optional central diagram OR optional side impact-metric columns, but
  not both at once in observed evidence -- no source combines a central framework-diagram-zone
  with AARRR impact columns.
replication_rules:
- Keep the KPI content as structured definition tables (metric name + definition/target
  text) rather than big isolated numerals -- this is the trait that separates this
  family from the sibling metric-grid family.
- Keep the deck-navigation chevron strip at the top edge in this family (opposite
  the bottom-edge placement in the sibling metric-grid family).
- Do not combine the central-diagram and side-impact-column secondary devices -- treat
  them as alternatives, chosen per project, not additive.
flexible_rules:
- Central framework-diagram-zone vs. side AARRR impact-metric columns are alternative
  secondary devices, not required together or apart from each other.
- Monetization/chart band is optional; only 1 of 3 sources includes a literal chart.
- Palette, icon system, and table header colour are fully brand-specific per source.
anti_patterns:
- Do not render this family's KPI zone with large isolated numerals -- that pattern
  belongs to the sibling metric-grid family; the defining trait here is definitional
  text, not headline figures.
- Do not assume the central diagram and the AARRR impact columns are both required
  -- no source in evidence combines them.
downstream_generation_notes: 'Two of the three corroborating sources (winzo-boss-2024
  and winzo-boss-2024-2) are very likely the same team''s two submission rounds --
  see Synthesis decisions for the confidence discount this produced. Flipkart is this
  family''s one fully independent corroborating deck and is also its cleanest, least
  hybrid member; if further sources are added, weight new Flipkart-like (diagram-paired)
  evidence over further winzo-style (impact-column-paired) evidence when deciding
  whether to split this family. The linked blk.issue-tree.001 usage on sec-diagram
  is a visual-variant stretch of that block''s documented anatomy (hub-and-spoke vs.
  rectangular/orthogonal) and should be re-evaluated by the orchestrator before being
  treated as a confirmed match.

  '
token_overrides:
  note: 'Purple header family (#4B2E83/#5c2d91) is specific to the winzo-boss brand;
    maroon/deep-blue (#8B1E1E/#1464B4) is specific to the Flipkart source. Neither
    should be promoted to shared tokens.

    '
source_decks: 3
effective_source_decks: 2
lineage_note: 'Deck count overstates independent evidence: winzo-boss-2024 (2 decks
  -> 1 voice). These are rounds or draft/final versions of a single submission, not
  independent design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

A chevron deck-navigation strip runs along the top edge; below it, 2-3
structured "define-the-metric" tables dominate the canvas, each pairing a
platform-level and feature-level metric name with a short definition or
target -- deliberately not big isolated numerals. Two of the three sources
flank these tables with narrow AARRR-lettered impact-metric columns and
close with a monetization/supporting-rationale band (one of the two also
plots a revenue-growth line chart there); the third source instead threads
the tables around a central hub-and-spoke framework-diagram-zone naming the
audience segments each table applies to.

## When to use / when not

Use when: the page needs to specify *what will be measured* per
feature/segment (metric name + definition/target) rather than *report
current values* -- and the project is prepared to choose either a central
segment-hub diagram or side impact-metric columns as the supporting device,
not both.

When not to use: the page is reporting live headline/target figures with
big numerals -- use the sibling `metric-grid` family instead; or the page
needs a causal strategy-map diagram paired with a scored measures table --
use the sibling `balanced-scorecard` family instead.

## Section composition

Required: `deck-navigation-tab` (top-band, 3/3), `slide-title` (3/3),
`evidence-block` (KPI-definition tables, dominant, 3/3).
Optional: `framework-diagram-zone` (1/3, Flipkart only), `evidence-block`
(AARRR impact columns, 2/3, winzo only -- mutually exclusive with the
diagram in evidence to date), `candidate:legend-key` (1/3),
`supporting-rationale` (monetization band, 2/3, winzo only), `chart-zone`
(1/3, winzo-boss-2024 only), `source-footnote-strip` (1/3, Flipkart only).

Order: nav strip + title -> KPI-definition tables (dominant, with either the
central diagram or the flanking impact columns) -> optional legend ->
optional monetization/chart band -> optional footer.

## Synthesis decisions

- **Correlated sources.** `prod-analytics-winzo-boss-2024` and
  `prod-analytics-winzo-boss-2024-2` read as the same team's two submission
  rounds (near-identical purple header family, identical AARRR-column +
  dashed-card idiom, identical "Success Metrics" nav-tab label). Only
  Flipkart is a fully independent corroborating deck. Effective independent
  corroboration is closer to 2 than 3; raw mean of the three observation
  confidences is 0.81, discounted to **0.73** for this reason plus the
  hybrid caveat below.
- **OPEN -- winzo-boss-2024's own weak/hybrid status.** That source's
  primary classification confidence is 0.72 with an explicit
  `secondary_archetype: financial-projection` for its bottom-third
  revenue-chart content. The chart-zone/monetization-band material is real
  but is this family's weakest, most hybrid member. Kept in the cluster
  because its top two-thirds (the KPI-definition tables) is a clean,
  unambiguous match; flagged so the orchestrator can decide whether the
  chart-zone/monetization-band optional sections belong in this family's
  scope or should be trimmed at promotion.
- **OPEN -- central-diagram vs. side-impact-columns mutual exclusivity.**
  Only 3 sources exist and each uses exactly one of these two secondary
  devices, never both or neither. Not enough evidence to know whether they
  could combine; recorded as alternatives, not merged.
- **OPEN -- blk.issue-tree.001 anatomy stretch.** The Flipkart hub diagram
  uses a circular icon hub with curved connectors and icon-labeled branch
  nodes, not the block's documented rectangular root node and orthogonal
  elbow connectors. Linked as real corpus evidence per the source record's
  own note, but flagged for orchestrator re-evaluation of that block's
  anatomy description rather than treated as a confirmed match.
- Title/banner structure disagreement: winzo-boss-2024-2 uses 3 separate
  small per-zone title banners (repeated) while the other two sources use a
  single topic banner/pill (unique) -- recorded as `repeated-variable`
  rather than resolving to one form.

## Source gallery

- `src.prod-analytics-winzo-boss-2024`, p.6
- `src.prod-analytics-winzo-boss-2024-2`, p.11
- `src.strategy-flipkart-wired-7-0-hr-track`, p.13
