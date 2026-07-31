---
spec_id: spec.comparison.quadrant-scenario-chassis.001
spec_name: Quadrant Scenario Chassis
slide_archetype: comparison
design_family: quadrant-scenario-chassis
status: review-required
confidence: 0.69
source_references:
- source_id: src.test5
  pages:
  - 7
  - 9
  - 10
  note: 'Scenario Analysis pages (Scenario 1 "15+8", Scenario 2 "17+8", Scenario 3
    "19+8") from the 6-tab "Interrobang" nav chassis. All 3 observations come from
    a single source deck -- carried forward from the prior draft; no sibling observation
    found in this pass''s 33-record comparison set. Placeholder-corpus source.

    '
confidence_note: 'Single-source spec (one deck''s internal repetition, not independent
  cross-deck corroboration). Confidence capped at 0.69 per the confidence rubric''s
  single-source rule, unchanged from the prior draft.

  '
visual_summary: 'A dense two-column "chassis" page framed by a pink rounded-rectangle
  border and topped by a 6-tab purple/lavender navigation strip. The left column carries
  one scenario''s network-configuration diagram; the right/center column carries a
  substitutable cost or results visualization (circular stat badge, double-ring donut,
  or treemap) surrounded by short evidence or arrow-annotated callouts. This family
  shows exactly one option/scenario per slide and relies on the deck''s nav strip
  -- not a side-by-side matrix -- to signal "these are alternatives," distinguishing
  it structurally from the sibling ruled-criterion-matrix and scored-heatmap-matrix
  families.

  '
use_cases:
- Presenting 2-4 mutually exclusive network/strategy scenarios one-per-slide inside
  a multi-tab analytical deck, each scored on cost/structure against a stated baseline
- Comparative option evaluation where each option needs its own dedicated structural
  diagram plus a quantified cost breakdown, rather than a shared side-by-side matrix
canvas:
  aspect_ratio: '16:9'
  grid: top nav-strip row + 2-column body (left ~40%, right ~60%); right column subdivides
    into stacked or radial sub-panels depending on chart type
  margins: ~15-20px inset from the pink chassis border; border is a hard content boundary
layout_zones:
- zone_id: nav-strip
  position: top-band
  approx_size: 100% x 8%
  section_id: sec-nav-tabs
- zone_id: network-diagram
  position: left-third (upper)
  approx_size: ~40% x 45%
  section_id: sec-scenario-network
- zone_id: cost-visualization
  position: center-right
  approx_size: ~35% x 40-45%
  section_id: sec-cost-visualization
- zone_id: explanatory-callouts
  position: surrounding right or bottom-right
  section_id: sec-cost-callouts
reading_flow: 'Nav strip top, then left column top-to-bottom (network diagram, then
  location map where present), then right/center cost-visualization read radially
  or top-to-bottom.

  '
color_palette:
  primary_magenta: '#C0176B -- scenario-label pill header, all 3 pages'
  secondary_navy: '#12235A -- analysis/results-label pill header, all 3 pages'
  accent_cyan: '#29ABE2 -- stat-badge ring / connector lines, p7 only'
  accent_purple: '#8E44AD -- ''vs. AS-IS'' delta callout box fill, p9/p10 only'
typography:
  font_family_display: bold sans-serif pill headers, consistent across all 3 pages
  weight_contrast: high -- bold pill headers and bold named entities/figures against
    regular body text
iconography: flat corporate 'flat-2.5D' icon set for network-flow nodes; colored bubble/dot
  map pins for facility and customer locations
chart_patterns:
- icon-flow network diagram (all 3 pages)
- double-ring donut chart with leader-line callouts (p9)
- treemap/mosaic cost-breakdown chart (p10)
- circular stat badge (p7)
section_archetypes:
- section_id: sec-nav-tabs
  section_name: 6-tab deck navigation strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: comparison
  relative_position: top-band
  section_purpose: Orients the audience within the deck flow, highlighting the active
    section.
  expected_content_type: 6-tab horizontal strip; active tab lighter fill
  visual_priority: 4
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-scenario-network
  section_name: Scenario network configuration
  section_archetype: framework-diagram-zone
  parent_slide_archetype: comparison
  relative_position: left-top
  section_purpose: Introduces this scenario's network structure.
  expected_content_type: icon-flow diagram with facility counts; sometimes a second
    labeled node-link topology diagram
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-cost-visualization
  section_name: Scenario cost/results visualization
  section_archetype: stat-cluster
  parent_slide_archetype: comparison
  relative_position: center-right
  section_purpose: Quantifies this scenario's total cost or key result, broken down
    by category.
  expected_content_type: donut, treemap, or stat badge with a total-value label and
    category breakdown
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - 'Chart type substitutes freely across observations: circular stat badge (p7),
    double-ring donut (p9), treemap/mosaic (p10).'
- section_id: sec-cost-callouts
  section_name: Cost/analysis explanatory callouts
  section_archetype: evidence-block
  parent_slide_archetype: comparison
  relative_position: surrounding-right or bottom-right
  section_purpose: Explains what drives the cost/results figures shown in sec-cost-visualization.
  expected_content_type: 3-6 short text callouts, optionally leader-lined or arrow-connected
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 'OPEN conflict: labeled evidence-block on p7/p9 but annotation-layer on p10 (arrow-connected
    callouts). Recorded as-is, not merged.'
block_schemas:
- blk.chevron-nav-strip.001
- blk.ruled-comparison-table.001
- blk.stat-ring-badge.001
- blk.two-by-two-matrix.001
content_fit_rules:
- Exactly one scenario/option per slide, not a side-by-side multi-option matrix
- Requires both a structural network diagram and a quantified cost/results visualization
  per scenario
replication_rules:
- Keep the 6-tab nav strip and pink chassis border on every scenario page for series
  continuity
- Always pair the network diagram with a quantified cost or allocation output -- never
  network-diagram-only
flexible_rules:
- Cost-visualization chart type (donut/treemap/badge) may vary per scenario
- Number, position, and archetype label of explanatory callouts may flex
anti_patterns:
- Do not drop the nav-tab strip on an interior scenario page -- breaks series wayfinding
- Do not treat this as a multi-option side-by-side matrix -- each instance is single-scenario,
  single-slide
downstream_generation_notes: Re-verified against the raw observation records during
  this synthesis pass; content unchanged from the prior draft. No sibling observation
  exists in the current 33-record comparison set -- still genuinely single-source.
  Structurally distinct from ruled-criterion-matrix and scored-heatmap-matrix (one-option-per-slide
  vs. side-by-side matrix) -- do not merge.
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

Each instance is a single "scenario" page inside a larger 6-tab analytical chassis (pink
rounded-rectangle border, purple nav strip). The canvas splits into a left column -- a
network/structure diagram unique to that scenario -- and a right/center zone holding a cost or
results visualization plus short explanatory callouts. What changes page to page is which chart
type carries the cost breakdown and how many sub-zones the right column holds.

## When to use / when not

Use when a deck needs to walk an audience through several structurally distinct network or
strategy options one at a time, each requiring its own diagram plus a quantified cost/results
figure, inside a series sharing consistent nav wayfinding. Do not use for a slide that compares
options side by side on the same canvas -- that calls for `ruled-criterion-matrix` or
`scored-heatmap-matrix`.

## Section composition

Required in all 3 observations: `deck-navigation-tab`, `framework-diagram-zone` (scenario
network), a cost/results visualization realized as `stat-cluster`, and an `evidence-block`/
`annotation-layer` set of explanatory callouts. Observed ordering: nav strip -> left column
(network diagram) -> right/center cost visualization with its callouts.

## Synthesis decisions

- **THIN EVIDENCE:** drawn from 3 pages of one deck's internal repetition, not independent
  cross-deck corroboration. Confidence capped at 0.69 per the confidence rubric.
- **OPEN -- cost-callout archetype label.** Labeled `evidence-block` on p7/p9 but
  `annotation-layer` on p10 (arrow-connected to treemap segments). Not merged.
- No sibling observation found in this pass's real-corpus set; carried forward unchanged in
  substance from the prior draft.

## Source gallery

- `src.test5` p7 -- Scenario 1 (15+8): network + node-link topology, analysis callouts,
  allocation map.
- `src.test5` p9 -- Scenario 2 (17+8): network diagram, donut cost chart, 6 radial callouts.
- `src.test5` p10 -- Scenario 3 (19+8): network diagram, treemap cost chart, 5 arrow-annotated
  callouts.
