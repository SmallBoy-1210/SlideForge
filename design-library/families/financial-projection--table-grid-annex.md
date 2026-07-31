---
block_schemas:
- blk.dual-logo-header.001
- blk.numeric-data-table.001
- blk.section-header-chip.001
spec_id: spec.financial-projection.table-grid-annex.001
spec_name: Financial Projection — Table-Grid Annex
slide_archetype: financial-projection
design_family: table-grid-annex
source_references:
- source_id: src.test4
  pages:
  - 8
  note: Sole contributing observation (obs.test4.p008). Single-source draft — thin
    evidence.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A dense, unadorned 2x2 grid of bordered/zebra-striped financial tables
  (cost breakdown paired with returns/ROI breakdown for two parallel initiatives),
  framed by a short yellow topic banner and a branded footer strip. No charts, no
  icons beyond footer logos — the driest, most tabular financial-projection treatment
  observed.

  '
use_cases:
- Backup-style financial evidence slide summarizing cost + ROI/returns for two or
  more parallel initiatives, each broken into itemized cost tables and funnel-style
  returns tables
- Slides where the numeric payload (costs, ROI, funnel conversion) is the entire content
  and no narrative/executive framing is needed on the same slide
canvas:
  aspect_ratio: '16:9'
  grid: 2x2 grid of financial tables, top-center topic banner, top-left corner tag,
    bottom-strip footer
  margins: Minimal; tables fill nearly the full canvas width with almost no surrounding
    whitespace
layout_zones:
- zone_id: banner
  position: top-center
  approx_size: 40% x 8%
  section_id: sec-financials-banner
- zone_id: sample-tag
  position: top-left (corner)
  approx_size: 10% x 5%
  section_id: sec-sample-size-tag
- zone_id: tvc-cost-table
  position: top-left
  approx_size: 48% x 42%
  section_id: sec-tvc-cost-table
- zone_id: tvc-returns-table
  position: top-right
  approx_size: 48% x 42%
  section_id: sec-tvc-returns-table
- zone_id: playcenter-cost-table
  position: bottom-left
  approx_size: 48% x 42%
  section_id: sec-playcenter-cost-table
- zone_id: playcenter-returns-table
  position: bottom-right
  approx_size: 48% x 42%
  section_id: sec-playcenter-returns-table
- zone_id: footer
  position: bottom-strip
  approx_size: 100% x 6%
  section_id: sec-footer-branding
reading_flow: 'Top-left to top-right, then bottom-left to bottom-right — a Z-pattern
  across the 2x2 table grid, with the top-center banner read first and the footer
  strip last/peripheral.

  '
color_palette:
  navy_table_header: '#16357A (bold navy header rows)'
  zebra_row_light: '#DCE6FA (alternating light row fill)'
  zebra_row_white: '#FFFFFF (alternating white row fill)'
  yellow_banner: '#FFC220 (topic banner fill)'
  orange_footer: '#F2662A (footer strip fill)'
typography:
  body: Bold navy header-row text; bold highlighted total/ROI rows; regular body figures;
    tabular numerals throughout
  weight_contrast: moderate — bold reserved for header rows and total/ROI rows only
iconography: None beyond the footer logo lockup
chart_patterns: []
section_archetypes:
- section_id: sec-financials-banner
  section_name: '"Financials" section banner'
  section_archetype: slide-title
  parent_slide_archetype: financial-projection
  relative_position: top-center
  section_purpose: Labels the slide's topic as a short section heading
  expected_content_type: short bold word on a yellow rounded banner
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-tvc-cost-table
  section_name: TVC campaign cost breakdown
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: top-left
  section_purpose: Itemizes the first initiative's cost build-up by channel
  expected_content_type: 5-row x 5-column cost table with a bold grand-total row
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-playcenter-cost-table
  section_name: Second initiative setup cost
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: mid-left / bottom-left
  section_purpose: Itemizes the second initiative's setup cost and scales it across
    rollout units
  expected_content_type: 2 stacked small cost tables (line-item cost + per-unit rollup)
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-tvc-returns-table
  section_name: First initiative returns
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: top-right
  section_purpose: Projects reach, conversion funnel, and ROI from the first initiative
  expected_content_type: 11-row funnel table with bold highlighted revenue/ROI rows
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-playcenter-returns-table
  section_name: Second initiative returns
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: bottom-right
  section_purpose: Projects conversion-to-revenue from the second initiative
  expected_content_type: 7-row funnel table with a bold highlighted revenue row
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-sample-size-tag
  section_name: Sample size label badge
  section_archetype: annotation-layer
  parent_slide_archetype: financial-projection
  relative_position: top-left (corner)
  section_purpose: Small cross-reference tag linking back to a research/assumptions
    slide
  expected_content_type: single small navy badge, 2-word label
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-footer-branding
  section_name: Deck footer lockup
  section_archetype: logo-strip
  parent_slide_archetype: financial-projection
  relative_position: bottom-strip
  section_purpose: Persistent deck branding
  expected_content_type: logo lockup on a colored bar
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
content_fit_rules:
- Fits campaign/initiative-level cost + returns breakdowns organized as parallel pairs
  (N initiatives x cost/returns = 2N tables, observed N=2)
- Best for dense numeric backup content where the numbers ARE the argument and no
  executive framing is wanted on the same slide
- Requires each table to have a clear bold grand-total or highlighted summary row
  so the density stays scannable
replication_rules:
- Maintain a strict 2x2 grid with consistent navy-header/zebra-striped tables across
  all four cells
- Total/ROI rows are always bold-highlighted (full navy fill, bold white text), matching
  the deck's shared 'financial evidence table' block
- Topic banner stays top-center; footer branding stays bottom-strip; no charts or
  decorative icons introduced
flexible_rules:
- Number of cost/returns table pairs may vary with the number of initiatives being
  compared (only 2 observed)
- Row counts within each table flex with the underlying cost/funnel data
- Banner text and footer logo lockup are swappable per deck/brand
anti_patterns:
- Do not add charts or decorative icons — this family's identity is deliberately unadorned
  and table-only
- Do not use this family where a narrative takeaway or executive-summary framing is
  required; no executive-takeaway section was observed here
- Do not treat the yellow/navy/orange palette as generalizable — it is this competition's
  (Flipkart WIRED) brand kit, not a cross-deck token
downstream_generation_notes: 'Single-source draft. Treat as a backup/annex-style financial
  evidence page rather than a narrative financial-projection page. Reuses the same
  navy-header/zebra-table + bold highlight-row token seen elsewhere in this same source
  deck (per family_hints in obs.test4.p008) — that recurrence is deck-internal corroboration,
  not cross-deck corroboration, and does not lift this out of single-source status.

  '
token_overrides:
  competition: Flipkart WIRED 6.0 Campus Case Challenge (src.test4)
  navy: '#16357A'
  yellow: '#FFC220'
  orange: '#F2662A'
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

A 2x2 grid of bordered, zebra-striped financial tables fills nearly the entire canvas: a
cost-breakdown table paired with a returns/ROI table for each of two initiatives (TV
campaign, offline activation). A short bold word on a yellow rounded banner sits top-center
as the only topic label; a small navy corner badge cross-references a research slide; a thin
orange footer strip carries the deck's logo lockup. There are no charts, no decorative icons,
and almost no whitespace — this is the densest, most purely tabular financial-projection
treatment in the corpus sample.

## When to use / when not

Use when the slide's entire job is to present itemized cost and returns/ROI figures for two
or more parallel initiatives, with no accompanying narrative, chart, or executive framing
wanted on the same slide (e.g., a backup/appendix-style financial evidence page inside an
otherwise narrative deck). Do not use when the slide needs to state a bottom-line takeaway,
show a trend over time, or carry any interpretive framing — this family has no
executive-takeaway or chart-zone section at all.

## Section composition

Required, in observed order: topic banner (slide-title) → cost table, initiative 1
(evidence-block) → returns table, initiative 1 (evidence-block) → cost table, initiative 2
(evidence-block) → returns table, initiative 2 (evidence-block). Optional: a small
cross-reference tag (annotation-layer) top-left corner, and a footer branding strip
(logo-strip) bottom-strip. All four evidence-block tables were marked `required` in the
sole observation; because this is a single-source draft, "required" here reflects one
deck's authoring choice, not a corroborated frequency — treat as provisional.

## Synthesis decisions

- **Thin evidence (OPEN):** This family is drawn from exactly one observation
  (obs.test4.p008). Confidence is capped at 0.69 (review-required) per the confidence rubric's
  single-source rule, regardless of the source observation's own 0.85 classification
  confidence.
- **OPEN — no internal conflicts to average:** with only one contributing record there is no
  within-cluster disagreement to reconcile; this note exists to make the absence of
  corroboration explicit rather than implying the section-required/optional flags are
  well-established.
- No cross-archetype merge attempted: this treatment is visually close to the deck's own
  appendix-style pages (see obs.test4's sibling appendix records) but obs.test4.p008 itself
  classifies as `financial-projection` primary with `appendix` secondary — kept in this
  archetype's draft set per the task boundary against merging across archetypes.

## Source gallery

- src.test4, page 8 (obs.test4.p008) — sole source. Flipkart WIRED 6.0 Campus Case Challenge
  deck; 2x2 TVC/playcenter cost-and-returns table grid.
