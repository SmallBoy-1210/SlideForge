---
spec_id: spec.implementation.roadmap-band-triad.001
spec_name: Execution-Plan Roadmap Band + Three-Column Detail
slide_archetype: implementation
design_family: roadmap-band-triad
status: review-required
confidence: 0.69
source_references:
- source_id: src.test9
  pages:
  - 4
  - 6
  - 8
  note: 'RECONFIRMED, unchanged. Re-checked against the full 57-observation implementation
    pull: no other observation shares this custom arrow-chained roadmap timeline +
    3-column (UAT/AB-testing/MVP) detail treatment. All 3 observations still share
    one source deck (src.test9) — deck-internal repetition, not cross-deck corroboration
    — capped at 0.69.

    '
visual_summary: 'A full-width custom arrow-chained roadmap timeline (triangle milestones,
  dashed buffer zone, italic market-window note, pink circular "Roadmap" anchor) sits
  below a plain black title and pink "Category:" tag. Below the timeline, three equal-width
  columns — UAT evidence, AB-testing methodology steps, and MVP/update release stages
  — each open with a deep-purple header bar and carry small flat-colored icons beside
  bulleted content.

  '
use_cases:
- A per-initiative execution/rollout plan showing both a build-phase schedule and
  the supporting rationale/detail behind that schedule in one glance
- Decks pitching multiple parallel ideas that each get their own execution-detail
  page using one repeatable template
canvas:
  aspect_ratio: '16:9'
  grid: top-band title + full-width timeline band, then a 3-column grid below
  margins: dense; three-column grid has equal gutters
layout_zones:
- zone_id: title-zone
  position: top-band
  section_id: sec-slide-title
- zone_id: roadmap-zone
  position: upper-band
  section_id: sec-roadmap-band
- zone_id: uat-zone
  position: left-third
  section_id: sec-uat-column
- zone_id: abtesting-zone
  position: center
  section_id: sec-abtesting-column
- zone_id: mvp-zone
  position: right-third
  section_id: sec-mvp-column
reading_flow: 'Title and category tag first, then the roadmap band left-to-right,
  then the three columns left-to-right (UAT evidence -> AB-testing method -> MVP/update
  output).

  '
color_palette:
  header_purple: '#5B2C8C'
  accent_pink: '#EC1279'
typography:
  font_tendencies: Sans-serif; bold white on purple header bars and pink circles;
    italic for market-window sentence
iconography: Small flat colorful stock icons; mixed-style, not a unified custom system
chart_patterns:
- Custom horizontal arrow/triangle-milestone roadmap timeline — explicitly not a Gantt
  chart
section_archetypes:
- section_id: sec-slide-title
  section_name: Execution Plan for IDEA n title
  section_archetype: slide-title
  parent_slide_archetype: implementation
  relative_position: top-band
  section_purpose: Names the execution-plan slide for a given idea/feature.
  expected_content_type: short title phrase + pink 'Category:' tag
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-roadmap-band
  section_name: Feature-to-MVP roadmap timeline
  section_archetype: timeline-band
  parent_slide_archetype: implementation
  relative_position: upper-band
  section_purpose: Sequences build phases with durations and target market window.
  expected_content_type: horizontal arrow-chained phase labels with duration captions
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-uat-column
  section_name: User Acceptance Testing insights column
  section_archetype: evidence-block
  parent_slide_archetype: implementation
  relative_position: left-third
  section_purpose: Backs the plan with primary-research testing evidence.
  expected_content_type: purple header bar + labeled metric rows
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-abtesting-column
  section_name: AB Testing methodology steps
  section_archetype: implementation-step
  parent_slide_archetype: implementation
  relative_position: center
  section_purpose: Details the statistical test plan validating the feature before
    MVP.
  expected_content_type: purple header bar + exactly 4 numbered sub-blocks
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-mvp-column
  section_name: MVP & Update release stages
  section_archetype: phase-row
  parent_slide_archetype: implementation
  relative_position: right-third
  section_purpose: Lists what ships in the MVP and each subsequent update.
  expected_content_type: purple header bar + pink vertical stage tabs
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-variable
- section_id: sec-footnote
  section_name: Research sample-size footnote
  section_archetype: source-footnote-strip
  parent_slide_archetype: implementation
  relative_position: bottom-strip
  section_purpose: Discloses sample sizes behind the UAT statistics.
  expected_content_type: tiny footnote text
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.staged-sequence-row.001
- blk.stat-ring-badge.001
content_fit_rules:
- Fits a single idea/feature's execution plan where a build-schedule and 3 supporting-detail
  zones all need to be visible on one page
replication_rules:
- Keep the full-width roadmap band above the 3-column grid
- Keep the fixed internal 4-step AB-testing sub-structure
flexible_rules:
- MVP-column stage count and labels (2-3 stages) flex per idea
- Roadmap durations and market-window framing flex per idea
anti_patterns:
- Do not assume the MVP column always has 3 stages — confirmed variable (2 on p8)
- Do not confuse this custom arrow-and-milestone roadmap band with a Gantt chart
downstream_generation_notes: 'Unchanged from the 9-deck-corpus draft. Strong internal
  candidate for a dedicated block schema per this deck''s own family_hints, but no
  such block exists yet.

  '
token_overrides:
  competition_brand: Myntra brand palette (purple/pink) adopted wholesale for this
    deck
block_link_basis: 'evidence-block resolved to blk.stat-ring-badge.001, render-verified
  on test9 p004/p006/p008 (identical on all three). The zone pairs bold labels with
  circular percentage badges that ARE the data payload - which blk.icon-label-list.001''s
  own anti-patterns explicitly hand to stat-ring-badge. Recorded 2026-07-29 by the
  orchestrator: the verification brief offered only four candidate containers and
  omitted stat-ring-badge, so the agent correctly reported ''none fits'' among the
  options it was given while naming the right block in its rationale.'
block_gap_note: 'Confirmed by render on all three source pages (test9 p004, p006,
  p008); the sec-uat-column container is identical on every page, no disagreement.
  Under the purple "User Acceptance testing" header bar and a pink vertical side-tab
  ("Prototype Testing- Primary Insights"), the column is a plain, unbordered vertical
  stack of labeled items (e.g. "Visibility of the feature", "Problem Solver", "Feature
  Adaptability"), each pairing a bold label + italic parenthetical sub-question with
  either a pink circular percentage badge (52%, 36%, 3%, 6% on p004; 87%, 42%, 8%,
  67% on p006; 68%, 79%, 19%, 8% on p008) or a horizontal high/medium/low progress
  bar. None of the four candidates fits: not ruled-comparison-table or numeric-data-table
  (no ruled cells, no row/column figure grid -- the percentages sit as standalone
  circular badges beside prose, not table cells); not icon-label-list, because its
  own anti-pattern excludes this exact case -- "a large embedded numeral/statistic
  meant to be read as content itself (icon + big number + caption) is blk.stat-ring-badge.001''s
  territory", and here the pink circle percentage IS the payload, not an order/identifier
  marker; and not insight-card, because insight-card''s own anti-pattern requires
  "a border, fill, or divider separating it from its neighbors" and this column has
  none -- items are separated only by whitespace under one shared header, not individually
  carded. The closest match is a stat-ring-badge-style circular stat marker attached
  to a plain labeled list, which is not one of the four candidates; no existing block
  schema covers this labeled-stat-list container cleanly.'
---

## Visual description

Each page opens with a plain black centered title and a pink "Category:" tag, then a
full-width custom timeline with triangle milestone markers and an italic market-window
sentence. Below, three equal-width columns each open with a purple header bar: UAT evidence
on the left, a fixed 4-step AB-testing methodology in the center, and a variable-length MVP/
update stage stack on the right.

## When to use / when not

Use for a per-idea execution-plan page needing both schedule and supporting evidence on one
slide. Do not use where only the schedule matters — see this archetype's `mirrored-gantt-pair`
family for that simpler case.

## Section composition

Required, in observed order on all 3 pages: title -> roadmap band -> [UAT column, AB-testing
column, MVP column] left-to-right -> footnote (optional). MVP column stage count is the
family's one confirmed content-volume flex point.

## Synthesis decisions

- **Single-source cap, reconfirmed.** All 3 contributing observations still share one source
  deck (src.test9) after re-checking the full 57-observation implementation pull. Capped at
  0.69 despite 0.88 classification confidence and verbatim structural agreement on every page.
- **OPEN — unassigned "Feature Adaptability" rating element (unchanged).** Present in
  token_readings on all 3 pages but never assigned a section_id — still flagged, not resolved.
- No new disagreement found; the wider corpus did not surface any corroborating or conflicting
  observation for this treatment.

## Source gallery

- src.test9, page 4 — Execution Plan for IDEA 1; 3 MVP stages.
- src.test9, page 6 — Execution Plan for IDEA 2; 3 MVP stages (3rd relabeled).
- src.test9, page 8 — Execution Plan for IDEA 3; 2 MVP stages.
