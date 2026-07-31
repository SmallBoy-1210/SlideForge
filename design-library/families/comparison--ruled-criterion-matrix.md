---
spec_id: spec.comparison.ruled-criterion-matrix.001
spec_name: Ruled Criterion-Row x Option-Column Matrix
slide_archetype: comparison
design_family: ruled-criterion-matrix
status: usable
confidence: 0.8
source_references:
- source_id: src.finance-exchequer-iima-netmeds
  pages:
  - 6
  - 15
  - 34
  - 35
  - 55
  - 56
  - 57
  note: '7 pages of the same deck reusing this grammar for different content: p6 (2-option
    retail-vs-epharmacy), p15 (6-column dense scaffolding table), p34/p35 (3-column
    demand/supply, paginated across 2 slides), p55/p56/p57 (3-slide logo-headed competitor
    benchmark series, tinted label column).

    '
- source_id: src.finance-exchequer-iima-pharmeasy
  pages:
  - 2
  - 5
  note: 'p2: 5-column SWOT matrix, icon+dashed-tag row labels. p5: 2-row model-comparison
    table + a 6-logo competitor benchmark table beneath it.'
- source_id: src.marketing-rebel-foods
  pages:
  - 4
  note: 6-criterion x 3-competitor ruled table, logo column headers.
- source_id: src.others-renew
  pages:
  - 5
  note: 4-country x 4-dimension CAGE table, transposed orientation (countries as rows),
    sparsest chrome in this cluster -- nav strip + single table + footnote only.
- source_id: src.strategy-flipkart-wired-7-0-hr-track
  pages:
  - 4
  note: 8-policy x 5-criteria scored table with a total column and Must/Should/Could-have
    checkmark columns -- single dominant native table.
- source_id: src.others-asian-paints-chain-reaction
  pages:
  - 2
  note: 'Existing-vs-Proposed 4-criterion matrix plus a framework-diagram-zone sidebar
    (VMI hierarchy diagram). secondary_archetype: recommendation.'
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 19
  note: 5x3 conjoint-analysis matrix, chip-style criterion labels and dashed-outline
    value cells rather than solid ruled lines -- a chrome variant of the same grammar.
- source_id: src.test8
  pages:
  - 11
  - 12
  - 13
  note: 3-page 'Quinoa vs Millets' series, one nutrient-table criterion set per page.
    Placeholder-corpus source.
confidence_note: '17 observations across 8 decks (7 real corpus + 1 placeholder),
  making this the single most corroborated family drafted in this pass. Held at 0.80
  rather than higher because (a) one deck (finance-exchequer-iima-netmeds) contributes
  7 of the 17 observations -- a real proportionality imbalance even though 6 other
  independent decks corroborate the same core grammar -- and (b) real cosmetic-to-structural
  variation exists in column count (2-8), header style (plain text, logo, icon+dashed-tag,
  chip), and the presence of light scoring touches (flipkart-wired''s checkmark columns)
  layered onto otherwise-plain tables. This family directly supersedes the placeholder-only
  `plain-captioned-grid` draft (built solely from src.test8) with substantially broader
  real-corpus evidence of the same grammar.

  '
visual_summary: 'The canonical comparison-slide grammar: a left-hand column of criterion
  labels (or a top row of entity/option headers, occasionally transposed) crossed
  against 2-8 parallel option/entity columns of descriptive text, in a ruled or lightly-bordered
  table that dominates the slide body. Column headers may be plain text, entity logos,
  or icon-tagged labels; the table is usually framed by persistent deck chrome (nav
  strip + title) but is occasionally presented nearly bare (a single table plus a
  footnote). Content is predominantly qualitative/descriptive text, not color-graded
  or icon-scored -- see the sibling `scored-heatmap-matrix` family for that variant.

  '
use_cases:
- Evaluating 2-8 named options/entities against a shared set of criteria in a single
  dominant table
- A short paginated series comparing the same option set against different criterion
  groups, one table per page
canvas:
  aspect_ratio: '16:9'
  grid: optional top nav+title band; single dominant ruled/bordered table filling
    most of the body; optional bottom footnote strip
  margins: table-edge-to-edge in denser instances; generous surrounding whitespace
    in sparser instances (renew, test8)
layout_zones:
- zone_id: nav-band
  position: top-band
  approx_size: 100% x ~6-10%
  section_id: sec-nav-tabs
- zone_id: title-band
  position: top-band (below nav)
  approx_size: 100% x ~10%
  section_id: sec-slide-title
- zone_id: matrix-body
  position: center, full-width
  approx_size: 100% x ~60-80%
  section_id: sec-criterion-matrix
- zone_id: footnote
  position: bottom-strip
  approx_size: 100% x ~5%
  section_id: sec-footnote
reading_flow: 'Nav/title, then top-to-bottom down the criterion/entity label column,
  reading each row left-to-right across the option columns; transposed instances (renew)
  instead read top-to-bottom down entity rows and left-to-right across criterion columns.

  '
color_palette:
  header_row: OPEN -- dark teal (netmeds), dark navy (netmeds p15), red/dashed (pharmeasy),
    purple (rebel-foods), dark green (renew), deep blue (flipkart-wired), orange (itc-interrobang).
    No shared cross-deck header color.
  body_shading: zebra/alternating white-and-tint row shading in most instances; flat
    white in the sparsest (renew, test8)
typography:
  family: sans-serif in every instance
  weight_contrast: bold white text on colored header cells/rows; regular-weight body
    cell text throughout
iconography: 'Absent in most (plain text cells); present as SWOT concept icons (pharmeasy
  p2), competitor brand logos as column headers (netmeds p55-57, pharmeasy p5, rebel-foods,
  flipkart-wired), or checkmark priority flags (flipkart-wired) -- a flexible, not
  fixed, trait.

  '
chart_patterns:
- None -- this family is a ruled table, never an axis-based chart or color-gradient
  heatmap
section_archetypes:
- section_id: sec-nav-tabs
  section_name: Deck navigation strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: comparison
  relative_position: top-band
  section_purpose: Orients the reader within the deck's overall flow.
  expected_content_type: chevron-tab or breadcrumb strip, one tab highlighted
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: repeated-fixed
- section_id: sec-slide-title
  section_name: Comparison title
  section_archetype: slide-title
  parent_slide_archetype: comparison
  relative_position: top-band
  section_purpose: Names the comparison subject; sometimes a claim-style key-message-banner
    instead.
  expected_content_type: short title, or a two-tone/italic claim sentence
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - 'OPEN: varies between `slide-title` (topic label) and `key-message-banner` (claim
    sentence, e.g. netmeds p6, hul-style claims) depending on source phrasing.'
- section_id: sec-criterion-matrix
  section_name: Criterion label column
  section_archetype: comparison-criterion-row
  parent_slide_archetype: comparison
  relative_position: left column or top row
  section_purpose: Names the criteria (or entities, when transposed) that structure
    every row of the matrix.
  expected_content_type: 2-8 short criterion labels, plain text, icon-tagged, or chip-styled
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 'OPEN: orientation is occasionally transposed (renew''s countries-as-rows, CAGE-dimensions-as-columns)
    rather than the majority criteria-as-rows convention. Both kept, not normalized.'
- section_id: sec-option-columns
  section_name: Option/entity columns
  section_archetype: option-column
  parent_slide_archetype: comparison
  relative_position: center-to-right, N parallel columns
  section_purpose: Presents each option/entity's specific answer for every criterion,
    enabling direct comparison.
  expected_content_type: 2-8 columns, each a header (text, logo, or icon-tag) plus
    stacked text cells
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 'Column count observed range: 2 (netmeds p6, flipkart-wired''s total column aside)
    to 8 (flipkart-wired''s 8 scored policy rows, read as rows not columns in that
    instance -- see transposition note above).'
  - 'Header style flexes freely: plain text, brand logo, or icon+dashed-tag -- a cosmetic,
    not structural, variant.'
- section_id: sec-supporting-evidence
  section_name: Supporting evidence/scaffolding
  section_archetype: evidence-block
  parent_slide_archetype: comparison
  relative_position: beside or below the matrix
  section_purpose: Adds market context (netmeds p6's bullets), analytical scaffolding
    columns (netmeds p15's question/choice/impact columns), or a sidebar diagram (chain-reaction
    p2's VMI hierarchy).
  expected_content_type: varies widely by source
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: repeated-variable
- section_id: sec-footnote
  section_name: Source footnote
  section_archetype: source-footnote-strip
  parent_slide_archetype: comparison
  relative_position: bottom-strip
  section_purpose: Cites the underlying data source.
  expected_content_type: small citation text
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.ruled-comparison-table.001
content_fit_rules:
- Fits 2-8 options/entities evaluated against 2-8 shared criteria in one dominant
  table
- Works whether the table is the slide's sole content or is paired with light supporting
  evidence/context
replication_rules:
- Keep the table as the single dominant visual element of the slide body
- Keep criterion labels and option headers visually distinct (different fill/weight)
  from the data cells
flexible_rules:
- Column/row count flexes 2-8 in either dimension
- Header style (plain text, logo, icon-tag, chip) flexes freely -- cosmetic, not structural
- Chrome density flexes from full nav+title+footnote to a single bare table (renew)
- A short paginated series (2-4 pages) covering the same option set against different
  criterion groups is a valid instantiation of this family, not a separate one
anti_patterns:
- Do not add color-gradient heatmap or continuous scoring to this family's cells --
  that treatment belongs to the sibling scored-heatmap-matrix family
- Do not silently pick one header-color/style as canonical -- no shared cross-deck
  convention exists
downstream_generation_notes: This family directly supersedes the placeholder-only
  `plain-captioned-grid` draft (built solely from src.test8 pp11-13) with 14 additional
  real-corpus observations across 7 decks confirming the same grammar. marketing-itc-interrobang-2024
  p019's conjoint-analysis matrix uses dashed chip-style cells rather than solid ruled
  lines but is included as a cosmetic chrome variant, not a separate family.
---

## Visual description

A left-hand (or top-row) column of criterion or entity labels crosses against 2-8 parallel
option/entity columns of descriptive text, in a ruled or lightly-bordered table dominating the
slide body. Column/row headers vary freely between plain text, brand logos, icon-tagged labels,
and dashed chip styling. The table sits under persistent deck chrome (nav strip + title) in most
instances, or occasionally almost bare (a single table plus a source footnote). Supporting
evidence -- market-context bullets, analytical scaffolding columns, or a small sidebar diagram --
may flank the table but never displaces it as the dominant element.

## When to use / when not

**Use when:** evaluating 2-8 named options/entities against a shared criteria set in one
dominant, primarily-textual table.

**Avoid when:** the comparison needs continuous color-gradient or icon-based scoring per cell
(use `scored-heatmap-matrix`), a per-scenario diagram chassis (use `quadrant-scenario-chassis`),
or a card-based rather than tabular layout (use `insight-card-grid`).

## Section composition

Required across nearly all 17 observations: `slide-title` (or `key-message-banner`), a criterion
label column/row (`comparison-criterion-row`), and 2-8 `option-column` entries. Optional: a
`deck-navigation-tab` (present in most but not all -- absent in renew, test8, itc-interrobang),
supporting `evidence-block` content, and a `source-footnote-strip`. Observed ordering agrees:
nav/title above, table dominant in the center, footnote (when present) at the bottom.

## Synthesis decisions

- **OPEN -- title section_archetype.** Varies between `slide-title` and `key-message-banner`
  depending on source phrasing; not normalized.
- **OPEN -- row/column orientation.** The large majority place criteria as rows and
  options/entities as columns; `others-renew` p5 transposes this (countries as rows, CAGE
  dimensions as columns) while functioning identically as a full options x criteria matrix. Both
  orientations are kept.
- **Proportionality caveat.** `finance-exchequer-iima-netmeds` contributes 7 of 17 observations
  (41%). Six other independent decks corroborate the same grammar, so this is not treated as
  single-source, but the concentration is real and is why confidence sits at 0.80 rather than
  higher in the band.
- **No forced N×N grid linkage.** None of this family's members are literal quadrant/2x2 scored
  matrices (`blk.two-by-two-matrix.001`); that block-schema question is addressed separately in
  the `scored-heatmap-matrix` family and in the unclustered observations reported to the
  orchestrator (see task report). Not conflated here.
- Confidence set to 0.80: strong, genuinely cross-deck corroboration, held back from the top of
  the band only by the netmeds concentration and real header/orientation variation.

## Source gallery

- `src.finance-exchequer-iima-netmeds` p6, p15, p34, p35, p55, p56, p57 -- 7 pages of one deck's
  repeating criterion-matrix template across different content (retail-vs-epharmacy, dense
  6-column scaffolding, demand/supply, 3-slide logo-headed competitor series).
- `src.finance-exchequer-iima-pharmeasy` p2, p5 -- 5-column SWOT matrix; 2-part
  model-comparison + 6-logo competitor benchmark table.
- `src.marketing-rebel-foods` p4 -- 6-criterion x 3-competitor ruled table, logo headers.
- `src.others-renew` p5 -- 4-country x 4-dimension CAGE table, transposed, sparsest chrome.
- `src.strategy-flipkart-wired-7-0-hr-track` p4 -- 8-policy x 5-criteria scored table with
  checkmark priority tiers.
- `src.others-asian-paints-chain-reaction` p2 -- Existing-vs-Proposed matrix + VMI hierarchy
  sidebar.
- `src.marketing-itc-interrobang-2024` p19 -- 5x3 conjoint matrix, chip/dashed-cell styling.
- `src.test8` p11, p12, p13 -- "Quinoa vs Millets" 3-page nutrient-table series.
