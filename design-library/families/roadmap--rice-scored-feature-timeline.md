---
spec_id: spec.roadmap.rice-scored-feature-timeline.001
spec_name: RICE-Scored Feature Table with Version Rollout Sequencing
slide_archetype: roadmap
design_family: rice-scored-feature-timeline
source_references:
- source_id: src.prod-analytics-big-basket-now-2024
  pages:
  - 5
  note: 'Hybrid (roadmap/recommendation, 0.60, escalated to orchestrator). 2x2-plus-footer
    grid: RICE-style prioritization table (top-left) + success-metrics table (top-right)
    + USP recommendation-panel band (mid) + icon-in-speech-bubble Current/V1/V2 rollout
    timeline (bottom).'
- source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
  pages:
  - 8
  note: Hybrid (roadmap/comparison, 0.60, escalated to orchestrator). Near- identical
    top-row shape to big-basket-now-2024 p5 (RICE table + metrics-definition table)
    but no USP band; bottom row is a pin-marker node-and-line timeline instead of
    icon-speech-bubble markers.
- source_id: src.prod-analytics-salesforce-round2
  pages:
  - 6
  note: Clean (0.85). RICE table + 3 deferred-feature cards (left) beside a per-version
    feature list + a numeric-axis Gantt BAR CHART + a rollout- plan callout (right).
    Only member with a true chart-object Gantt tied to a day-count x-axis.
- source_id: src.prod-analytics-salesforce-round3
  pages:
  - 6
  - 11
  - 12
  note: 'Same deck, three different sub-treatments across three pages. p6 (0.65, 3-way
    hybrid roadmap/comparison/recommendation): RICE table + dashed-card Version-2/3
    feature panels + 3-card rationale band, no timeline/Gantt at all. p11 (0.92, clean):
    no RICE table, just a Version-1/2/3 feature list beside a numeric-axis Gantt bar
    chart. p12 (0.81, clean): a feature-EVOLUTION comparison table (not RICE) beside
    a technical-scalability list and a V1/V2/V3 phase-row joined by green connector
    chevrons (no chart, no Gantt).'
confidence: 0.63
status: review-required
visual_summary: 'A dense, multi-panel canvas pairs a feature-scoring or feature-evidence
  table (most often RICE: Reach/Impact/Confidence/Effort, present in 4 of 6 members)
  with an explicit version/phase progression (Current/V1/V2/V3 or similar naming).
  The two zones are always both present and both load- bearing, but HOW the progression
  renders varies structurally across members: a numeric-axis Gantt bar chart with
  a colour legend (2 members), an icon-marker/pin-marker horizontal node timeline
  (2 members), or stacked phase-row cards joined by connector chevrons with no chart
  at all (2 members). This fork is recorded as an open structural question, not smoothed
  into one canonical device -- see Synthesis decisions.

  '
use_cases:
- A product/feature roadmap slide that must justify WHICH features ship when, using
  an explicit scoring or evidence table as the rationale for the sequencing shown
  below or beside it.
- Decks in the product-analytics case-competition genre that pair a RICE (or RICE-like)
  prioritization framework with a multi-version release plan on one dense slide.
canvas:
  aspect_ratio: '16:9'
  grid: Multi-zone dashboard grid -- most members split into an upper row of 1-2 tables
    and a lower/right zone for the version-sequencing device; exact proportions differ
    per member.
  margins: Dense to very-dense across all 6 members; minimal whitespace between zones.
layout_zones:
- zone_id: zone-title
  position: top-band
  approx_size: full-width, thin
  section_id: sec-title
- zone_id: zone-scoring-table
  position: top-left or left-half
  approx_size: ~40-50% width x ~40-55% height
  section_id: sec-scoring-table
- zone_id: zone-secondary-panel
  position: top-right or right-half
  approx_size: ~40-50% width x ~40-55% height
  section_id: sec-secondary-panel
- zone_id: zone-version-sequence
  position: bottom band, or right column
  approx_size: full-width x ~30-45% height, OR ~30-40% width x full height
  section_id: sec-version-sequence
reading_flow: 'Title, then the scoring/evidence table(s) (typically top or left, often
  with a red-boxed/highlighted top-N subset marking the selected features), then the
  version-sequencing zone (bottom or right), which resequences the same highlighted
  features into named versions/phases.

  '
color_palette:
  note: 'No shared palette across the 4 contributing decks -- olive-green (big-basket-now-2024),
    dark-teal (product-decipher), azure/navy (salesforce-round2), bright-blue/navy
    (salesforce-round3). A recurring non-palette convention IS shared: a red highlight
    box/border marking the top-scored or selected feature rows, present in all 6 members.

    '
typography:
  body: Deck-specific, but bold table headers + regular data rows recur across all
    6 members; several members use small-caps-style bold callout labels (e.g. 'MoonShot
    Feature', 'NorthStar Metric', 'MMP').
iconography: Deck-specific icon sets per member; no shared cross-deck icon convention
  beyond feature-row icon tiles.
chart_patterns:
- Horizontal Gantt-style bar chart with a numeric day-count x-axis (0-320 or 0-350)
  and a per-version colour legend -- 2 of 6 members only (salesforce-round2 p6, salesforce-round3
  p11).
- Icon-in-speech-bubble or pin-marker node timeline (no numeric axis) -- 2 of 6 members
  (big-basket-now-2024 p5, product-decipher p8).
- No chart at all -- stacked phase-row cards joined by connector chevrons/arrows --
  2 of 6 members (salesforce-round3 p6, p12).
section_archetypes:
- section_id: sec-title
  section_name: Slide title
  section_archetype: slide-title
  parent_slide_archetype: roadmap
  relative_position: top-band
  section_purpose: Names the slide topic and often the prioritization method used.
  expected_content_type: headline, optionally with a one-line descriptive subtitle
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in 4 of 6 members. Absent in big-basket-now-2024 p5 and product-decipher
    p8, where each panel instead carries its own small attached header label rather
    than one slide-wide title -- recorded as a genuine structural variant, not a missing-data
    gap.
- section_id: sec-scoring-table
  section_name: Feature scoring or evidence table
  section_archetype: comparison-criterion-row
  parent_slide_archetype: roadmap
  relative_position: top-left or left-half
  section_purpose: 'Scores or evidences candidate features (most often via RICE: Reach/Impact/Confidence/Effort)
    to justify the version sequencing shown elsewhere on the slide.'
  expected_content_type: 'table: feature rows x scoring/criterion columns, often with
    a highlighted top-N subset'
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Present in 5 of 6 members (all but salesforce-round3 p11, which instead uses a
    plain insight-card feature checklist with no scoring columns). Top-scored/selected
    rows are marked with a red highlight box or border in every member that has this
    table.
- section_id: sec-secondary-panel
  section_name: Secondary evidence/metrics/feature panel
  section_archetype: evidence-block
  parent_slide_archetype: roadmap
  relative_position: top-right or right-half
  section_purpose: Supplies supporting content alongside the scoring table -- a success-metrics
    definition table, deferred-feature description cards, or a rationale band, depending
    on the member.
  expected_content_type: table (metric/calculation/purpose) OR icon+heading+description
    cards, 3-6 items
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
- section_id: sec-version-sequence
  section_name: Version/phase rollout sequence
  section_archetype: phase-row
  parent_slide_archetype: roadmap
  relative_position: bottom band, or right column
  section_purpose: Sequences the prioritized features into named versions or phases
    (Current/V1/V2/V3), the slide's culminating strategic-sequencing statement.
  expected_content_type: either a chart-zone Gantt bar chart, a timeline-band icon/pin-marker
    node line, or stacked phase-row cards with connector arrows -- see section_specific_rules
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 'OPEN CONFLICT -- MAJOR: the rendering device for this section is NOT consistent
    across the family. 2 members render it as a chart-zone (numeric-axis Gantt bar
    chart with colour legend); 2 members render it as a timeline-band (icon-marker
    or pin-marker node-and-line, no numeric axis); 2 members render it with no timeline/chart
    element at all, purely as phase-row cards joined by connector chevrons. All three
    are recorded, none is treated as the family default.'
  - Version-selected features in the scoring table (sec-scoring-table) are consistently
    the same features that reappear named in this sequence -- a deliberate cross-reference
    device confirmed in 3 of 6 members.
block_schemas:
- blk.ruled-comparison-table.001
- blk.scored-heatmap-matrix.001
- blk.staged-sequence-row.001
content_fit_rules:
- Fits content where a small set (4-9 observed) of candidate features have been scored
  or evaluated, and a subset of them is then sequenced into 2-3 forward versions/phases.
- Does not assume a chart-object Gantt is present -- 4 of 6 members use a non-chart
  sequencing device instead (see block_schemas rejection note).
replication_rules:
- A feature-scoring/evidence table and a version-sequencing zone are always both present
  as the two dominant zones on the canvas.
- Where a scoring table is present, its top-N selected rows are visually flagged (red
  box/border), and those same features reappear named in the version sequence below/beside
  it.
flexible_rules:
- The version-sequencing device (chart-object Gantt / icon-marker timeline / connector-chevron
  phase cards) flexes freely across members -- not yet resolved which is canonical,
  if any is.
- Scoring-table presence and framework (RICE vs. a plain feature-evolution comparison
  table) flexes -- present in 5 of 6, absent/replaced in 1.
- Slide-title presence flexes -- absent in 2 of 6 members, which use per-panel attached
  labels instead.
anti_patterns:
- Do not default to a chart-object Gantt bar chart as 'the' rendering for the version-sequencing
  zone -- it is only 2 of 6 members' choice; forcing it onto the other 4 would misrepresent
  the majority of this family's own evidence.
- Do not treat this family's members' individual hybrid-archetype escalations (roadmap/recommendation,
  roadmap/comparison, 3-way roadmap/comparison/recommendation) as resolved -- 3 of
  6 source records are still below the 0.70 usable threshold and explicitly flagged
  for orchestrator decision on primary archetype.
downstream_generation_notes: 'REJECTED BLOCK LINK, stated explicitly per task guidance:
  blk.colored-cell-gantt.001 was considered for this family''s Gantt-bearing members
  (salesforce-round2 p6, salesforce-round3 p11) and rejected. That block''s defining
  anatomy is a shaded TABLE with no axis ("no native Gantt chart objects observed
  anywhere in the corpus -- the table idiom IS the convention"). Both Gantt instances
  in this family are the opposite: genuine chart objects plotted against a numeric
  day-count x-axis (0-320 / 0-350) with a colour legend, i.e. chart-zone content,
  not a shaded table. Linking blk.colored-cell-gantt.001 here would contradict that
  block''s own defining anti-pattern, so it is deliberately not linked.

  '
token_overrides:
  note: 'No shared palette; each of the 4 contributing decks carries its own brand
    colours. The one shared non-palette convention -- a red highlight box marking
    selected/top-scored feature rows -- recurs across all 6 members regardless of
    deck and is recorded as a replication_rule, not a token.

    '
source_decks: 4
effective_source_decks: 3
lineage_note: 'Deck count overstates independent evidence: salesforce (2 decks ->
  1 voice). These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

A dense, multi-panel canvas pairs a feature-scoring or feature-evidence
table with an explicit version/phase progression. Five of six members open
with (or prominently include) a RICE-style or RICE-like scoring table --
feature rows against Reach/Impact/Confidence/Effort or similar columns --
with the top-scored or selected rows marked by a red box or border. That
table sits alongside a secondary panel (a metrics-definition table,
deferred-feature cards, or a rationale band) and is paired with a version-
sequencing zone that resolves the scoring into a forward rollout: either a
numeric-axis Gantt bar chart with a colour legend, an icon-marker/pin-
marker horizontal timeline with no axis, or stacked phase-row cards joined
by green connector chevrons with no chart element at all. Which of the
three renders on any given instance is not predictable from the rest of the
composition.

## When to use / when not

Use for a product/feature roadmap that must show its scoring or evaluation
rationale (RICE or similar) on the same slide as the resulting version
sequence -- the genre convention of the "product-analytics case competition"
sub-corpus.

Do not use for a roadmap with no scoring/evidence justification at all (see
`roadmap--winding-snake-timeline`, `roadmap--vertical-gradient-timeline`,
or `roadmap--alternating-leader-line-timeline`, none of which carry a
scoring table), or where the roadmap's dominant device is an embedded
framework diagram rather than a feature table (see
`roadmap--phase-axis-matrix-dashboard`).

## Section composition

Required: `comparison-criterion-row` (scoring/evidence table, present in
5/6), `phase-row` (version-sequencing zone, present in 6/6 but rendered via
3 different devices -- see Synthesis decisions).

Optional: `slide-title` (4/6), `evidence-block` (secondary metrics table,
2/6), `insight-card` (deferred-feature cards, 3/6), `deck-navigation-tab`
(4/6), `recommendation-panel` (1/6), `supporting-rationale` (1/6),
`annotation-layer` (1/6), `logo-strip` (1/6), `next-step-callout` (1/6).

Order: title (if present) -> scoring/evidence table(s), typically upper
half -> version-sequencing zone, typically lower or right.

## Synthesis decisions

- **OPEN CONFLICT -- MAJOR, version-sequencing device.** The zone that
  resolves scored features into a forward rollout renders as a chart-object
  Gantt bar chart (salesforce-round2 p6, salesforce-round3 p11), an
  icon/pin-marker node timeline with no axis (big-basket-now-2024 p5,
  product-decipher p8), or a chart-free connector-chevron phase-card row
  (salesforce-round3 p6, p12). This is a genuine structural fork -- 3
  distinct visualization grammars for the same underlying purpose -- not a
  cosmetic skin difference, and it is recorded here unresolved rather than
  picking one as canonical.
- **OPEN -- primary-archetype disagreement, 3 of 6 members.**
  `prod-analytics-big-basket-now-2024` p5 (roadmap/recommendation, 0.60),
  `prod-analytics-product-decipher-iim-sambalpur-2024` p8
  (roadmap/comparison, 0.60), and `prod-analytics-salesforce-round3` p6
  (roadmap/comparison/recommendation, a genuine 3-way hybrid, 0.65) were
  all explicitly escalated by their classifiers as below the 0.70 usable
  threshold with no clean single-archetype fit. Kept in this family because
  each one's roadmap-relevant structure (scoring table + version sequence)
  matches the cluster, but the archetype-primary question itself remains
  open for the orchestrator, not resolved by inclusion here.
- **Rejected block link, stated explicitly.** `blk.colored-cell-gantt.001`
  does not apply to this family's two chart-object Gantt instances -- see
  `downstream_generation_notes` for the full reasoning. Its defining
  anatomy (shaded table, no axis) is the opposite of what appears here
  (chart with a numeric day-axis and legend).
- Confidence: mean of the 6 member confidences is 0.738 (0.60, 0.60, 0.85,
  0.65, 0.92, 0.81), and 4 corroborating decks would normally support a
  small upward adjustment. That adjustment is withheld given the scale of
  the two OPEN conflicts above (half the members are sub-threshold hybrids;
  the sequencing device itself has 3 incompatible renderings) -- scored at
  0.63, `status: review-required`.

## Source gallery

- `src.prod-analytics-big-basket-now-2024` p.5 -- RICE table + metrics table + USP band + icon-bubble Current/V1/V2 timeline; hybrid, escalated.
- `src.prod-analytics-product-decipher-iim-sambalpur-2024` p.8 -- RICE table + metrics-definition table + pin-marker Current/V1/V2 timeline; hybrid, escalated.
- `src.prod-analytics-salesforce-round2` p.6 -- RICE table + deferred-feature cards + version list + numeric-axis Gantt bar chart + rollout-plan callout.
- `src.prod-analytics-salesforce-round3` p.6 -- RICE table + dashed-card V2/V3 panels + 3-card rationale band; 3-way hybrid, escalated.
- `src.prod-analytics-salesforce-round3` p.11 -- Version 1/2/3 feature list + numeric-axis Gantt bar chart, no scoring table.
- `src.prod-analytics-salesforce-round3` p.12 -- feature-evolution comparison table + technical-scalability list + V1/V2/V3 phase-row with connector chevrons, no chart.
