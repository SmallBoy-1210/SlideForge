---
spec_id: spec.solution-overview.feature-benefit-table-pitch.001
spec_name: Single-Table Feature/Benefit Reference Pitch
slide_archetype: solution-overview
design_family: feature-benefit-table-pitch
source_references:
- source_id: src.prod-analytics-big-basket-now-2024
  pages:
  - 4
- source_id: src.prod-analytics-salesforce-round2
  pages:
  - 5
- source_id: src.prod-analytics-salesforce-round3
  pages:
  - 5
  note: Same "Dr. Astro" product concept and near-identical table shape as round2
    p005 — likely the same team's deck across competition rounds rather than fully
    independent design convergence. Flagged under Synthesis decisions as a possible
    non-independence risk to the cross-deck confidence claim.
confidence: 0.72
status: usable
visual_summary: 'The minimal opposite of the dense-panel-grid family: a slide-title
  (plain topic label, no claim banner) sits above a single large reference table spanning
  nearly the full canvas — either a per-feature attribute specification (feature/description/pain-point/value/pitfall/
  metric) or a feature-to-pain-point-to-benefit mapping grouped into named feature
  bands. No diagrams, mockups, or icon grids compete with the table; an optional deck-navigation-tab
  footer is the only other chrome.'
use_cases:
- Presenting a finished feature list as a structured reference table rather than a
  narrative pitch, when the audience needs to scan feature-by-feature detail
- Grounding a named solution's pillar features in explicit pain-point-to-benefit mappings
  for each stakeholder
canvas:
  aspect_ratio: '16:9'
  grid: title band (top) / single full-width, full-height reference table (body) /
    optional nav-strip footer
  margins: table occupies nearly the entire canvas; minimal surrounding whitespace
layout_zones:
- zone_id: title-band
  position: top-band
  approx_size: 100% x ~8%
  section_id: sec-slide-title
- zone_id: reference-table
  position: full-width body
  approx_size: 100% x ~85%
  section_id: sec-reference-table
- zone_id: nav-footer
  position: bottom-strip
  approx_size: 100% x ~5%
  section_id: sec-nav-footer
reading_flow: Title, then the table read row-by-row top-to-bottom, each row left-to-right
  across its columns.
color_palette:
  note: Family-level override per deck (olive-green header row in prod-analytics-big-basket-now-2024;
    indigo/light-blue header + pink-tinted "consequence" cells in the prod-analytics-salesforce
    pair). No fixed cross-deck hex system.
typography:
  family: sans-serif throughout
  weight_contrast: bold header row/feature-band labels vs. regular body cell text;
    consequence/risk cells sometimes tinted for emphasis
iconography: A small flat icon per row, leading the first column, in all 3 observations.
chart_patterns:
- None — pure tabular content, no charts or diagrams
section_archetypes:
- section_id: sec-slide-title
  section_name: Plain topic title
  section_archetype: slide-title
  parent_slide_archetype: solution-overview
  relative_position: top-band
  section_purpose: Name the slide's topic as a bare label, not a claim sentence.
  expected_content_type: short topic headline (e.g. 'Recommended Features')
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - 3/3 observations were corrected at extraction time from an initial key-message-banner
    reading — the text is consistently a bare topic label, never a full so-what claim,
    in this family.
- section_id: sec-reference-table
  section_name: Feature/benefit reference table
  section_archetype: evidence-block
  parent_slide_archetype: solution-overview
  parent_slide_archetype_note: prod-analytics-big-basket-now-2024 proposes candidate:feature-specification-table
    for this zone (no existing archetype cleanly fits a fixed-column per-feature attribute
    table); the prod-analytics-salesforce pair uses evidence-block after both were
    corrected from an initial comparison-criterion-row misreading (rows map one feature
    to its pain point and benefit, not competing options against shared criteria).
  relative_position: full-width body
  section_purpose: Specify the solution's features (or feature-to-benefit mapping)
    as a dense structured reference table, the sole content-bearing zone on the slide.
  expected_content_type: wide table, 5-7 columns (feature/description/pain-point/value/pitfall/metric,
    or journey step/pain-point/consequence/patient-benefit/hospital-benefit), grouped
    by feature-band header rows in the salesforce variant
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - 'OPEN — table shape disagreement: prod-analytics-big-basket-now-2024''s table
    is a flat 6-row x 6-column feature-attribute grid (no grouping bands); the prod-analytics-salesforce
    pair''s table is grouped into named feature-band header rows spanning the full
    table width, each introducing 2-4 data rows beneath it. Both are recorded under
    this one section_id as content-driven table-shape variants, not resolved into
    a single fixed grid — see Synthesis decisions.'
- section_id: sec-nav-footer
  section_name: Deck navigation footer
  section_archetype: deck-navigation-tab
  parent_slide_archetype: solution-overview
  relative_position: bottom-strip
  section_purpose: Orient the reader within the deck's structure.
  expected_content_type: chevron/tab strip with page-number badge
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  linked_block_schema_ids:
  - blk.chevron-nav-strip.001
  section_specific_rules:
  - Present in the prod-analytics-salesforce pair (2/3); absent in prod-analytics-big-basket-now-2024
    (1/3).
block_schemas:
- blk.ruled-comparison-table.001
content_fit_rules:
- The table must be the sole content-bearing zone — do not add a competing insight-card
  grid or diagram alongside it; that would shift the slide into dense-panel-grid-pitch
  instead.
- Column count of 5-7 is legible at this density; more would require either shrinking
  type below this family's observed floor or splitting into feature-band groups (as
  the salesforce variant does).
replication_rules:
- Title is always a bare topic label, never a claim/so-what sentence, across all 3
  observations.
- The table always spans nearly the full canvas width and the majority of its height.
flexible_rules:
- Table shape flexes between a flat per-feature attribute grid and a feature-band-grouped
  pain-point/benefit mapping — both are equally valid within this family (see OPEN
  item).
- Deck-navigation-tab footer is optional, present in 2/3 observations.
anti_patterns:
- Do not add icon-card panels, framework diagrams, or a stat-cluster alongside the
  table on the same slide — this family's identity is a single dominant table with
  no competing zones.
downstream_generation_notes: New family identified from cross-deck evidence not available
  to the prior (test-deck-only) synthesis pass. Treat the "feature-specification"
  vs. "feature-benefit-mapping" table shapes as a generation-time content choice.
token_overrides: {}
source_decks: 3
effective_source_decks: 2
lineage_note: 'Deck count overstates independent evidence: salesforce (2 decks ->
  1 voice). These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

A minimal, table-dominant treatment: a bare topic-label title sits above one large reference
table spanning nearly the entire canvas — either a flat per-feature attribute grid or a table
grouped into named feature-band header rows mapping each feature to its pain point and
stakeholder benefit. No diagrams, mockups, or icon-card grids compete with the table; an
optional deck-navigation-tab footer is the only other chrome.

## When to use / when not

**Use when:** the solution's features are best communicated as a scannable structured reference
(pain point, value, pitfall, metric per feature) rather than a narrative pitch with diagrams or
mockups.

**Avoid when:** the pitch benefits from a visual mechanism diagram, a hero product image, or
parallel pillar cards — those needs are better served by `dense-panel-grid-pitch` or
`hero-anchored-pitch`.

## Section composition

Required, in observed order: slide-title (bare topic label) -> evidence-block (full-canvas
reference table). Optional: deck-navigation-tab (footer).

## Synthesis decisions

- **New family, cross-deck evidence:** identified from 3 observations across 3 distinct source
  decks not available to the original (test-deck-only) synthesis pass. Confidence set at 0.72
  (usable) reflecting genuine but thin (n=3) cross-deck corroboration.
- **OPEN — possible non-independence between the two Salesforce sources:** prod-analytics-salesforce-round2 and
  prod-analytics-salesforce-round3 both pitch the same "Dr. Astro" product concept with a
  near-identical grouped-table shape, strongly suggesting these are the same team's deck across
  successive competition rounds rather than two independent teams converging on the same design
  by chance. If so, this family's true cross-deck corroboration is closer to n=2 independent
  decks (prod-analytics-big-basket-now-2024 + one Salesforce lineage), not n=3. Flagged for
  orchestrator judgment rather than silently treated as 3 independent data points.
- **OPEN — table-shape variation:** the flat feature-attribute grid (big-basket-now-2024) versus
  the feature-band-grouped pain-point/benefit mapping (salesforce pair) are recorded as the same
  section archetype with two content-driven shapes, not merged into one rigid table format — see
  `sec-reference-table` section_specific_rules.

## Source gallery

- obs.prod-analytics-big-basket-now-2024.p004 — "Recommended Features" — flat 6x6 feature-attribute grid, no nav footer.
- obs.prod-analytics-salesforce-round2.p005 — "Introducing Dr. Astro" — feature-band-grouped pain-point/benefit table, nav footer present.
- obs.prod-analytics-salesforce-round3.p005 — "Introducing Dr. Astro" (round 3) — near-identical grouped table to round2, nav footer present.
