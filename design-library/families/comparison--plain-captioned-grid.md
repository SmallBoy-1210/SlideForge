---
spec_id: spec.comparison.plain-captioned-grid.001
spec_name: Plain Captioned Comparison Grid
slide_archetype: comparison
design_family: plain-captioned-grid
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
confidence: 0.69
source_references:
- source_id: src.test8
  pages:
  - 11
  - 12
  - 13
  note: '"Why Quinoa?: Quinoa vs Millets" 3-page series (Table 1 macronutrients, Table
    2 minerals, Table 3 vitamins). All 3 observations are the same fixed template
    instantiated 3 times within one deck (src.test8) — thin evidence for cross-deck
    generalization even though internal consistency is near-total. Confidence capped
    at 0.69 per confidence-rubric.md single-source rule.

    '
visual_summary: 'A plain white slide with no chassis, border-chrome, nav strip, or
  icons: a centered bold series title, a small gray "Table N: ..." caption, and one
  full-width bordered data grid (grain/option row labels x nutrient/criterion column
  headers) occupying the upper-middle band, leaving roughly the bottom third of the
  canvas deliberately empty.

  '
use_cases:
- Presenting a fixed set of comparison entities (e.g. an ingredient vs. several alternatives)
  against the same criteria set across a short multi-page series, one data table per
  page
- Backup/appendix-style specification or nutrient comparison where density should
  stay moderate rather than infographic-dense
canvas:
  aspect_ratio: '16:9'
  grid: 'single column: title band, caption+table band, empty lower band'
  margins: generous; roughly 35% of canvas height left blank below the table on every
    observed page
layout_zones:
- zone_id: series-title
  position: top-band
  approx_size: 100% x 12%
  section_id: sec-slide-title
- zone_id: table-caption-grid
  position: center (upper-middle)
  approx_size: 100% x ~45%
  section_id: sec-nutrient-comparison-table
- zone_id: whitespace-footer
  position: bottom-strip
  approx_size: 100% x ~35%
reading_flow: Title establishes the comparison subject; small gray caption names the
  specific table; grid delivers row-by-row data left-to-right, top-to-bottom; bottom
  band intentionally empty.
color_palette:
  background: '#FFFFFF'
  outer_border: '#A9C9E8 — light-blue outer border, consistent with this deck''s outer_border_constant
    used deck-wide'
  table_text: '#1A1A1A black table text/rules'
  caption_text: '#6E6E6E gray caption text'
typography:
  font_tendencies: sans-serif; bold black caps title; bold caps column headers; regular
    numeric data; light gray caption text
iconography: none
chart_patterns:
- plain bordered data grid (not a chart) — row-labeled by option/grain, column-labeled
  by criterion/nutrient
section_archetypes:
- section_id: sec-slide-title
  section_name: Comparison series title
  section_archetype: slide-title
  parent_slide_archetype: comparison
  relative_position: top-band
  section_purpose: Frames the page as one installment of a fixed multi-page comparison
    series.
  expected_content_type: short centered bold title, identical wording across all pages
    in the series
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Wording is identical across all 3 observed pages — functions as a fixed series
    header, not a per-page title.
- section_id: sec-nutrient-comparison-table
  section_name: Captioned comparison data grid
  section_archetype: comparison-criterion-row
  parent_slide_archetype: comparison
  relative_position: full-bleed
  section_purpose: Provides a data-dense reference table comparing the target option
    against several alternatives on one criterion group per page.
  expected_content_type: 'small gray ''Table N: ...'' caption above a full-width bordered
    data grid; option names as row labels, criteria as column headers'
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 5 rows in all 3 observed instances (1 target option + 4 comparators); numeric
    values right-aligned per column.
  - No color-coding or cell highlighting in any of the 3 instances.
  - No source-footnote-strip present on any of the 3 pages — an explicit family rule,
    distinct from the deck's dense infographic family which does carry sourcing.
block_schemas:
- blk.ruled-comparison-table.001
- blk.section-header-chip.001
content_fit_rules:
- Best fit for exactly one data table per page (criterion columns x option rows) with
  no accompanying chart or narrative callouts
- Series title stays constant while table caption/content changes page to page
replication_rules:
- Keep the light-blue outer border consistent with the rest of the deck even though
  internal chassis chrome (nav tabs, pill headers, icons) is dropped
- 'Keep the gray ''Table N: ...'' caption directly above the grid on every page'
- Preserve generous bottom whitespace rather than stretching the table to fill the
  canvas
flexible_rules:
- Number of comparison rows/columns may vary with the criterion set (5 rows x varying
  columns observed here; row count not confirmed fixed beyond this series)
- Table caption wording/number increments per page
anti_patterns:
- Do not add icons, charts, or dashed quadrant chrome — this family's entire distinguishing
  signal is its plainness relative to the deck's dense infographic family (same deck,
  different pages)
- Do not omit the outer light-blue border; that is the one deck-consistency thread
  this family keeps
downstream_generation_notes: All 3 observations come from one repeating template inside
  a single deck (src.test8) — this is effectively n=1 template evidence dressed as
  n=3 pages. Treat as thin evidence; needs corroboration from another deck's plain
  comparison-table treatment before promotion past review-required.
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

Unlike the rest of the deck's dense, icon-heavy "dashed-infographic" family, these three pages
strip everything down to a title, a caption, and a table. No nav chrome, no dashed dividers, no
icons — just a light-blue outer border (shared with every other non-bookend page in the deck)
framing a centered black title and a single bordered grid. The bottom third of the canvas is
left empty on all three pages rather than being used to enlarge the table or add a footnote.

## When to use / when not

Use for a short, fixed-criteria comparison series where the same option set is measured against
different criterion groups page by page (e.g. macronutrients, then minerals, then vitamins) and
the priority is at-a-glance tabular clarity over narrative persuasion. Do not use where the
slide needs to argue a "so what" — this family carries no evidence-block, callout, or takeaway
text at all; it is a pure reference table. For a persuasive nutrient-by-nutrient argument with
prose claims, see the sibling `insight-card-grid` family observed in the same deck.

## Section composition

Both sections are required on every observed page: `slide-title` (fixed wording across the
series) and `comparison-criterion-row` (the captioned data grid, always 5 rows). No optional
sections were observed in this cluster — the family's simplicity is part of its signature, not
an artifact of missing data.

## Synthesis decisions

- No token or structural conflicts were found across the 3 observations — they are visually
  near-identical (same border, same caption style, same row count, same absent footnote). This
  internal agreement is exactly why the cluster is flagged **thin**: 3/3 agreement inside one
  repeating deck template is not the same evidentiary weight as 3 independent decks agreeing.
- Confidence set to the single-source cap (0.69) per confidence-rubric.md, despite a mean
  per-page classification confidence of 0.82, because all evidence is one source deck.
- Open question carried forward rather than resolved: is the fixed 5-row structure a property
  of *this* option set (quinoa + 4 millets) or a stable family rule? Cannot be settled from a
  single series.

## Source gallery

- `src.test8` p11 — Table 1: macronutrient comparison (whole grain, moisture, protein, fat,
  fibre, carbohydrate, energy).
- `src.test8` p12 — Table 2: mineral comparison (calcium, iron, magnesium, phosphorous,
  potassium, zinc).
- `src.test8` p13 — Table 3: vitamin comparison (thiamine, riboflavin, niacin, vitamin B6,
  folate), closing the series.
