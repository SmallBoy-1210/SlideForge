---
spec_id: spec.process.annotated-basemap-explainer-sequence.001
spec_name: Step-Index + Annotated-Basemap Technical Explainer Sequence
slide_archetype: process
design_family: annotated-basemap-explainer-sequence
status: review-required
confidence: 0.69
source_references:
- source_id: src.strategy-ey-quest
  pages:
  - 4
  - 5
  - 6
  - 7
  - 8
  note: 'THIN EVIDENCE -- single deck, 5-page internal repeating template ("How The
    App Will work at Backend Using Satellite Images"). p004: 2x2 grid of 4 numbered
    implementation-step quadrants, indexed by a left-column vertical step list. p005-p008:
    4 pages each pairing the identical top-down road-grid base-map illustration with
    a progressively denser data overlay (red bounding boxes -> solid color blocks
    -> full coverage -> final routes), each with a right-side icon/color legend.

    '
confidence_note: 'Single-source spec (one deck); capped at 0.69 per the confidence
  rubric''s single-source rule. All 5 pages share identical title text, logo chrome,
  and yellow chevron-header styling per their own family_hints, giving very high internal
  consistency, but internal consistency within one deck is not cross-deck corroboration.

  '
visual_summary: 'A 5-page technical mechanism explainer that opens with an index/overview
  page (a 2x2 grid of numbered step quadrants, each with its own icon, description,
  and source callouts, indexed by a left-column vertical step list) and then spends
  one page per step on a "deep dive": the identical base illustration (a stylized
  top-down road-grid map) reused across all four deep-dive pages, each overlaying
  a different, progressively denser data treatment (individual bounding-box detections,
  solid color-block density, full-coverage superimposition, and finally discrete finished
  route lines) alongside a small right-side icon-and-color legend mapping categories
  to colors.

  '
use_cases:
- A multi-page technical walkthrough where step 1 is an overview/index and steps 2-N
  are single-focus deep-dive pages sharing one reused base illustration with a changing
  overlay
- Explaining a data-pipeline mechanism (raw detection -> aggregation -> finished output)
  as a visual progression over several annotation-density levels on the same base
  image
canvas:
  aspect_ratio: '16:9'
  grid: 'overview page: left vertical step-index column + 2x2 body quadrant grid.
    deep-dive pages: left-two-thirds base map, right-third legend.'
  margins: consistent title band across all 5 pages; deep-dive pages keep identical
    map proportions page to page
layout_zones:
- zone_id: title-zone
  position: top-band
  approx_size: 100% x ~10%
  section_id: sec-slide-title
- zone_id: step-index
  position: left-column
  approx_size: ~15% x ~80%
  section_id: sec-step-index
- zone_id: step-quadrants
  position: center (2x2 grid)
  approx_size: ~80% x ~80%
  section_id: sec-step-quadrants
- zone_id: base-map
  position: left-two-thirds
  approx_size: ~65% x ~80%
  section_id: sec-base-map-overlay
- zone_id: legend
  position: right-third
  approx_size: ~30% x ~50%
  section_id: sec-legend
reading_flow: 'Overview page: title, then the left step-index (orientation), then
  the 2x2 quadrant grid left-to-right/top-to-bottom. Deep-dive pages: title, then
  the dominant left map, cross-referenced against the right-hand legend.

  '
color_palette:
  overview_page: '#FFC72C yellow chevron step headers / #2E7D32 green STEPS chip and
    connecting arrows / #ED1C24 red emphasis banner'
  deep_dive_pages: '#7FBF3F cartoon road-grid green space / #ED1C24 Auto / #6A3FA0
    Bus / #29ABE2 E-Rickshaw / #CDEFF5 Van (consistent category-color legend across
    all 4 deep-dive pages)'
typography:
  family: sans-serif throughout all 5 pages
  weight_contrast: bold headers on colored chevrons/chips; regular body/caption text
iconography: Small line-art satellite icon (overview); flat top-down vector vehicle
  icons reused identically across all 4 deep-dive pages' legends
chart_patterns:
- None -- flowchart/annotated-illustration only, no axis-based charts
section_archetypes:
- section_id: sec-slide-title
  section_name: Shared sub-sequence title
  section_archetype: slide-title
  parent_slide_archetype: process
  relative_position: top-band
  section_purpose: Names the mechanism; identical wording verbatim across all 5 pages.
  expected_content_type: topic-label headline, unchanged across the sequence
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-step-index
  section_name: Step index column
  section_archetype: phase-row
  parent_slide_archetype: process
  relative_position: left-column
  section_purpose: Serves as a mini table-of-contents for the 4 quadrant steps on
    the overview page.
  expected_content_type: green 'STEPS' chip header + 4 rounded-rect stage-name blocks
    chained by down-arrows
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present on the overview page (p004) only.
- section_id: sec-step-quadrants
  section_name: Numbered step-detail quadrants
  section_archetype: implementation-step
  parent_slide_archetype: process
  relative_position: center, 2x2 grid
  section_purpose: Details each of the 4 mechanism steps with its own icon, description,
    and supporting callouts.
  expected_content_type: '4 quadrants, each: yellow chevron-arrow header + icon +
    description + supporting callout box(es), separated by dashed borders'
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present on the overview page (p004) only.
- section_id: sec-base-map-overlay
  section_name: Annotated base-map overlay
  section_archetype: annotation-layer
  parent_slide_archetype: process
  relative_position: left-two-thirds
  section_purpose: Shows the shared base illustration with a progressively denser
    data overlay specific to each deep-dive page.
  expected_content_type: identical top-down road-grid map, overlaid with bounding
    boxes (p005), solid color blocks (p006), full coverage (p007), or finished route
    lines + a callout (p008)
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Present on the 4 deep-dive pages (p005-p008) only; the specific overlay treatment
    changes page to page while the base map stays pixel-identical.
- section_id: sec-legend
  section_name: Category legend
  section_archetype: candidate:legend-key
  parent_slide_archetype: process
  relative_position: right-third
  section_purpose: Maps each vehicle/category icon to its overlay color, consistently
    across all 4 deep-dive pages.
  expected_content_type: 4-6 row icon + color-swatch legend
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Present on the 4 deep-dive pages (p005-p008) only; identical color-to-category
    mapping across all 4.
block_schemas:
- blk.staged-sequence-row.001
content_fit_rules:
- Fits a technical mechanism that benefits from one overview page plus several single-focus
  deep-dive pages sharing a reused base illustration
- Needs a mechanism whose progression can be shown as increasing annotation density
  on one unchanging base image
replication_rules:
- Keep the title text and header chrome pixel-identical across every page in the sub-sequence
  -- this shared-title convention is the family's structural glue
- Keep the base illustration unchanged across all deep-dive pages; vary only the overlay
- Keep the legend's color-to-category mapping identical across all deep-dive pages
flexible_rules:
- Number of deep-dive pages may flex beyond the observed 4
- Overlay density/type (bounding boxes, color blocks, full coverage, final routes)
  is the dimension that changes page to page
anti_patterns:
- Do not vary the title wording page to page within one sub-sequence -- the identical-title
  convention is what signals 'this is one continuing explainer,' not a series of unrelated
  pages
- Do not redraw the base illustration between deep-dive pages -- reuse the identical
  asset so only the overlay changes
downstream_generation_notes: All 5 pages come from one deck's own internal repeating
  technical-explainer convention (src.strategy-ey-quest, confirmed by each page's
  own family_hints cross-referencing the others). Needs corroboration from another
  deck's similarly-structured index+deep-dive technical sequence before promotion
  past review-required.
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

A 5-page technical explainer opens with an overview page (a left step-index column plus a 2x2
grid of numbered, icon-labeled step quadrants) and continues with four single-focus deep-dive
pages, each reusing the identical top-down road-grid base illustration with a progressively denser
data overlay and a matching right-side legend. Title wording and header chrome stay pixel-identical
across all 5 pages.

## When to use / when not

**Use when:** a technical mechanism benefits from a brief overview page followed by several
single-focus deep-dive pages built on one reused base illustration, with the overlay density
itself telling the story of aggregation/refinement.

**Avoid when:** the mechanism has no natural "one illustration, several overlay states"
structure, or when a single page can carry the whole explanation (see `chevron-step-sequence` or
`annotated-node-network`).

## Section composition

Overview page (p004) requires: `slide-title`, `phase-row` (step index), and `implementation-step`
(the 2x2 quadrant grid). Deep-dive pages (p005-p008) require: `slide-title`,
`annotation-layer` (base-map overlay), and `candidate:legend-key`. No optional sections observed
within this tight single-deck cluster.

## Synthesis decisions

- **THIN EVIDENCE:** drawn from 5 pages of one deck's own repeating template. Confidence capped
  at 0.69 per the confidence rubric's single-source rule.
- No within-cluster conflicts: all 5 pages agree completely on title wording, header chrome, and
  (for the 4 deep-dive pages) base-map identity and legend mapping. The only dimension that
  changes is the overlay data density, which is modeled as the family's defining flexible trait
  rather than a conflict.
- The overview page (p004) and the 4 deep-dive pages (p005-p008) have genuinely different section
  compositions (2x2 quadrant grid vs. map+legend) but are kept as one family because they are
  explicitly the same authored sub-sequence (identical title, chrome, and cross-referencing
  family_hints in every page's own record) rather than two unrelated treatments.

## Source gallery

- `obs.strategy-ey-quest.p004` -- overview: step-index column + 2x2 numbered quadrant grid.
- `obs.strategy-ey-quest.p005` -- deep-dive: base map + red bounding-box vehicle-ID annotations.
- `obs.strategy-ey-quest.p006` -- deep-dive: base map + solid color-block density overlay.
- `obs.strategy-ey-quest.p007` -- deep-dive: base map + full-coverage superimposition + thumbnail
  grid.
- `obs.strategy-ey-quest.p008` -- deep-dive: base map + finished route lines + high-density-zone
  callout.
