---
spec_id: spec.process.staged-swimlane-journey.001
spec_name: Staged Phase-Header Swimlane Journey
slide_archetype: process
design_family: staged-swimlane-journey
status: usable
confidence: 0.78
source_references:
- source_id: src.marketing-asian-paints-canvas-2020-3
  pages:
  - 5
  note: '5-stage chevron phase-row (Need/Awareness->Advocacy) cascading its column
    colors into 3 workstream-lanes (DIY Enthusiast, COVID Inspired Customer, Touch
    Points) + a loyalty-loop diagram. secondary_archetype: comparison.'
- source_id: src.marketing-asian-paints-canvas-2021
  pages:
  - 4
  note: 4-phase header row + nested implementation-step sub-stage grid + trigger-icon
    annotation row + behavioral-driver evidence row, all sharing the phase columns.
- source_id: src.marketing-asian-paints-canvas-2022-submission
  pages:
  - 2
  note: '5-stage orange phase-row over 2 workstream-lanes (Digital/Offline journey)
    with per-step sentiment icons; secondary_archetype: diagnosis (competitor grid
    below).'
- source_id: src.marketing-asian-paints-canvas-2024
  pages:
  - 7
  - 10
  note: 'p007: 5-chevron phase-row over 2 workstream-lanes (digital/physical, icon-node
    style) + implementation-step recap strip; secondary_archetype: roadmap. p010:
    two INDEPENDENT 4-stage phase-rows (online/offline), each with its own vertical
    lane tag, no single shared cascading header -- see Synthesis decisions.

    '
- source_id: src.finance-exchequer-iima-netmeds
  pages:
  - 30
  note: 4-stage progressively-shaded chevron header (implementation-step-labeled)
    over a 2-row x 4-col evidence-block detail grid sharing the same columns.
- source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
  pages:
  - 5
  note: 3 independently-labeled workstream-lanes (PRE/DURING/POST-ORDER), each its
    own chevron chain, no shared phase-header -- second instance of the no-shared-header
    variant.
- source_id: src.test2
  pages:
  - 4
  note: Two-tier 3-phase/6-stage header over a single framework-diagram-zone encompassing
    a 4-row swimlane grid. Placeholder-corpus source; structurally identical to the
    real-corpus members.
confidence_note: '8 observations across 7 decks (6 real corpus + 1 placeholder), with
  the core "colored/shaded stage header cascading into column-aligned lane content"
  grammar corroborated independently by a non-Asian-Paints deck (finance-exchequer-iima-netmeds)
  and a non-consumer-brand deck (prod-analytics-product-decipher). This is strong
  enough for the 0.70-0.89 "solid" band, but held at 0.78 (not higher) because of
  the genuine structural OPEN variant recorded below (shared cascading header vs.
  independent per-lane headers) and because 5 of 8 members share one brand lineage
  (Asian Paints Canvas, different years/teams). This family supersedes the placeholder-only
  `swimlane-journey-matrix` draft (built solely from src.test2 p4) with substantially
  broader real-corpus evidence of the same grammar.

  '
visual_summary: 'A customer-journey or lifecycle mechanism told as a colored stage/phase
  header row (chevrons or flat-color cells naming 3-6 sequential stages) sitting directly
  above one or more full-width "lanes" whose column boundaries align exactly with
  the header''s stage columns. Each lane describes a parallel track through the same
  stage sequence (a customer segment, a channel, an attribute dimension, or a sub-step
  breakdown). Lane content is realized differently across sources: bulleted text cells,
  icon-node clusters connected by short lines, or a nested grid of labeled sub-boxes.
  A minority of instances (2 of 8) use independently-labeled parallel lanes instead
  of one shared cascading-color header -- recorded as an open structural variant,
  not merged into a single canonical reading.

  '
use_cases:
- Mapping a customer/user journey across sequential stages, cross-referenced against
  1-3 parallel tracks (segments, channels, feeling/thought/touchpoint dimensions,
  or sub-steps)
- Explaining any staged mechanism where the same N-stage sequence needs to be read
  against more than one attribute at once
canvas:
  aspect_ratio: '16:9'
  grid: full-width N-column grid (N = 3-6 stages) shared by the phase/stage header
    and every lane beneath it; optional left label column naming each lane
  margins: thin gutters between grid cells; row heights vary with lane content richness
layout_zones:
- zone_id: title-zone
  position: top-band
  approx_size: 100% x ~10%
  section_id: sec-slide-title
- zone_id: stage-header
  position: top-band (below title)
  approx_size: 100% x ~10-15%
  section_id: sec-stage-header
- zone_id: lane-1
  position: center (upper)
  approx_size: 100% x ~20-30%
  section_id: sec-lane-primary
- zone_id: lane-2
  position: center (lower)
  approx_size: 100% x ~20-30%
  section_id: sec-lane-secondary
- zone_id: supporting-zone
  position: bottom-strip or side column
  approx_size: varies
  section_id: sec-supporting-content
reading_flow: 'Title, then left-to-right across the stage header, then top-to-bottom
  through each lane reading left-to-right within it (stage by stage); when lanes are
  independently headered (2024-p010, prod-decipher-p005) the eye instead completes
  one full lane before dropping to the next.

  '
color_palette:
  stage_header_colors: OPEN -- every source uses a different stage-color mapping (5-color
    funnel palette on 2020-3/2022-submission; 4-color phase palette on 2021; maroon/gold
    alternating on 2024-p007; teal shading gradient on netmeds-p030; pale-blue/green/peach
    3-phase grouping on test2). No shared cross-deck stage-color token; do not promote
    any single mapping as canonical.
  background: '#FFFFFF in all observed instances'
typography:
  family: sans-serif in all sources
  weight_contrast: bold white text on colored header cells in every instance; lane
    body text ranges from plain bulleted lists to icon captions, regular weight
iconography: 'Ranges from none (netmeds-p030, test2''s text-only lanes) to dense per-cell
  sentiment/channel icons (2022-submission''s smiley sentiment markers, 2020-3/2024-p007''s
  touchpoint icon clusters) -- not a shared icon set across sources, a flexible rather
  than fixed trait.

  '
chart_patterns:
- None -- this family is a labeled grid/lane framework, never an axis-based chart
section_archetypes:
- section_id: sec-slide-title
  section_name: Journey/mechanism title
  section_archetype: slide-title
  parent_slide_archetype: process
  relative_position: top-band
  section_purpose: Names the mechanism or journey being mapped, sometimes with a persona/scope
    subtitle.
  expected_content_type: short title, occasionally paired with a claim-style key-message-banner
    instead (2021, netmeds context banners use key-message-banner)
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - 'OPEN: title section_archetype varies between slide-title (majority) and key-message-banner
    (2021, parts of 2022-submission) depending on whether the source phrases it as
    a topic label or a claim sentence. Not merged into one label.'
- section_id: sec-stage-header
  section_name: Sequential stage/phase header
  section_archetype: phase-row
  parent_slide_archetype: process
  relative_position: top-band (below title), full width
  section_purpose: Establishes the N sequential stages that every lane beneath is
    organized against.
  expected_content_type: 3-6 colored chevron or flat-fill cells, one per stage, sometimes
    two-tier (phase group over individual stage)
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 'OPEN structural variant: 6 of 8 members use ONE shared header cascading its column
    colors down into every lane below (2020-3, 2021, 2022-submission, 2024-p007, netmeds-p030,
    test2). 2 members (2024-p010, prod-decipher-p005) instead use INDEPENDENT per-lane
    headers with no single shared color-cascade. Both readings are kept; do not treat
    the shared-header variant as the sole canonical form.'
- section_id: sec-lane-primary
  section_name: Primary journey lane
  section_archetype: workstream-lane
  parent_slide_archetype: process
  relative_position: center, full-width row, sharing the stage-header's column grid
  section_purpose: Describes one track (a segment, channel, or sub-step breakdown)
    through the shared stage sequence.
  expected_content_type: N stage-aligned cells of bulleted text, icon-node clusters,
    or nested sub-boxes
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  linked_block_schema_ids: []
  section_specific_rules:
  - Realized as `framework-diagram-zone` instead of `workstream-lane` in test2 and
    2021, where the deck's own extraction treated the whole multi-row lane grid as
    one diagram zone rather than per-lane sections. Both labelings preserved as source-specific,
    not normalized.
- section_id: sec-lane-secondary
  section_name: Secondary journey lane
  section_archetype: workstream-lane
  parent_slide_archetype: process
  relative_position: center, full-width row, directly below the primary lane
  section_purpose: A second parallel track through the same stage sequence, for direct
    row-by-row comparison against the primary lane.
  expected_content_type: same grammar as the primary lane
  visual_priority: 1
  required_or_optional: optional
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Present in 5 of 8 members (2020-3 has 3 lanes total, 2022-submission and 2024-p007
    have 2, netmeds-p030 and 2021 fold secondary content into an evidence-block/implementation-step
    row instead of a second true lane).
- section_id: sec-supporting-content
  section_name: Supporting/optional zone
  section_archetype: evidence-block
  parent_slide_archetype: process
  relative_position: bottom-strip or side column
  section_purpose: 'Carries source-specific supplementary content: behavioral drivers
    (2021), a loyalty-loop diagram (2020-3), a competitor grid (2022-submission),
    a recap strip (2024-p007), or a source-footnote (2020-3).'
  expected_content_type: varies widely by source -- not a fixed grammar element
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: repeated-variable
block_schemas:
- blk.staged-sequence-row.001
content_fit_rules:
- Fits journey/mechanism content structured as N sequential stages (3-6 observed)
  crossed against 1-3 parallel tracks
- Works whether the tracks are customer segments, channels, or attribute dimensions
  -- the grammar does not depend on the specific subject matter
replication_rules:
- Keep the stage/phase header's column grid identical to the lane grid beneath it
  -- this shared-column alignment (whichever header variant is used) is the family's
  defining trait
- Keep each lane as one continuous full-width row rather than breaking it into separate
  per-stage blocks
flexible_rules:
- Header may be one shared cascading-color row (6/8 members) or independent per-lane
  headers (2/8 members) -- both are valid, source-specific choices, not to be silently
  normalized to one
- Lane count may flex from 1 (test2's single framework-diagram-zone) to 3 (2020-3)
- Lane content style (bulleted text, icon nodes, nested sub-box grid) flexes freely
  per source
anti_patterns:
- Do not silently pick one stage-color mapping as the canonical palette for this family
  -- no cross-deck agreement exists (see color_palette)
- Do not force the independent-per-lane-header variant (2024-p010, prod-decipher-p005)
  into the shared-cascading-header reading, or vice versa -- both are recorded as
  OPEN
- Do not add axis-based charts -- this family is a labeled grid/lane framework only
downstream_generation_notes: This family directly supersedes the placeholder-only
  `swimlane-journey-matrix` draft (built solely from src.test2 p4, a 9-deck test-corpus
  source). test2 p4's structure is retained here as one of eight now-corroborating
  members rather than the family's sole evidence base.
---

## Visual description

A colored, N-column stage/phase header row sits above one or more full-width lanes whose column
boundaries align exactly with the header. Six of eight observed instances cascade the header's
per-stage colors down into every lane cell below (a strong, repeated device); two instead use
independent, separately-labeled lanes with no shared color-cascade. Lane content ranges from plain
bulleted text to icon-node clusters to nested sub-box grids, and lane count ranges from one to
three. Supporting zones (loyalty loops, driver rows, competitor grids, recap strips) attach around
the edges of this core grammar but are not part of its defining shape.

## When to use / when not

**Use when:** the content is a journey or staged mechanism that needs to be read against more
than one parallel track at the same stage granularity (segments, channels, dimensions, or
sub-steps), and column-for-column comparison across the stage sequence is the point.

**Avoid when:** the mechanism is strictly linear with no parallel tracks to compare (see the
`chevron-step-sequence` family) or when the content needs a free-form causal network rather than
a stage-aligned grid (see `annotated-node-network`).

## Section composition

Required across all/most members: `slide-title` (or occasionally `key-message-banner`) and the
stage/phase header (`phase-row`). A primary lane is required in every instance, realized as
`workstream-lane` in most sources or folded into one `framework-diagram-zone` in two (test2,
2021's nested grid). A secondary lane is optional (present in 5/8). All other content
(loyalty-loop diagrams, driver rows, competitor grids, recap strips, footnotes) is optional and
source-specific. Observed ordering agrees throughout: title, then stage header, then lane(s)
top-to-bottom, left-to-right within each lane.

## Synthesis decisions

- **OPEN -- shared cascading header vs. independent per-lane headers.** 6/8 members use one
  shared, color-cascading stage header sitting above all lanes (2020-3, 2021, 2022-submission,
  2024-p007, netmeds-p030, test2). 2/8 (2024-p010, prod-decipher-p005) instead give each lane its
  own independent stage header with a vertical lane-name tag, and no shared color-cascade exists
  between lanes. Both readings are recorded as valid variants of this family rather than merged;
  orchestrator should decide whether these deserve a split into two families once more corpus
  evidence accumulates.
- **OPEN -- title section_archetype.** Varies between `slide-title` (topic label) and
  `key-message-banner` (claim sentence) depending on source phrasing; not normalized to one.
- **OPEN -- stage-header color mapping.** No two sources share a stage-color palette; see
  `color_palette` above. Not promoted as a stable cross-deck token.
- 5 of 8 members belong to one brand/competition lineage (Asian Paints Canvas, different
  years/submissions: 2020-3, 2021, 2022-submission, 2024). The remaining 3 (netmeds,
  prod-decipher, test2) are independent decks corroborating the same core grammar, which is why
  this family is not treated as single-source despite the AP-Canvas concentration -- but the
  concentration is a real proportionality caveat, noted here rather than smoothed over.
- Confidence set to 0.78 (solid band, not higher): genuine cross-deck corroboration exists, but
  the unresolved shared-vs-independent-header structural variant and the AP-Canvas concentration
  keep this below the top of the band.

## Source gallery

- `src.marketing-asian-paints-canvas-2020-3` p5 -- 5-stage funnel header, 3 lanes (DIY Enthusiast,
  COVID Inspired Customer, Touch Points), loyalty-loop diagram, source footnote.
- `src.marketing-asian-paints-canvas-2021` p4 -- 4-phase header, nested implementation-step
  sub-stage grid, trigger-icon row, driver evidence row.
- `src.marketing-asian-paints-canvas-2022-submission` p2 -- 5-stage header, 2 lanes
  (Digital/Offline), sentiment icons, competitor grid below.
- `src.marketing-asian-paints-canvas-2024` p7 -- 5-chevron header, 2 icon-node lanes
  (digital/physical), recap strip. p10 -- 2 independent 4-stage headered lanes (online/offline).
- `src.finance-exchequer-iima-netmeds` p30 -- 4-stage shaded chevron header, aligned 2x4 detail
  grid.
- `src.prod-analytics-product-decipher-iim-sambalpur-2024` p5 -- 3 independent chevron lanes
  (PRE/DURING/POST-ORDER).
- `src.test2` p4 -- two-tier 3-phase/6-stage header, single 4-row swimlane framework-diagram-zone.
