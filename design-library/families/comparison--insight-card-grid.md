---
spec_id: spec.comparison.insight-card-grid.001
spec_name: Labeled Insight-Card Comparison Grid
slide_archetype: comparison
design_family: insight-card-grid
status: review-required
confidence: 0.62
source_references:
- source_id: src.test8
  pages:
  - 14
  - 15
  - 16
  note: '"Why Quinoa?: Quinoa vs Chia Seeds" 3-page series. Carried forward from the
    prior draft; no sibling observation found in this pass''s 33-record comparison
    set. Placeholder-corpus source. Confidence held below the 0.69 single-source cap
    because of an unresolved deck-token-vs-observation conflict (see Synthesis decisions).

    '
visual_summary: 'A plain white slide with a centered bold series title over an asymmetric
  grid of thin-bordered "insight cards," each pairing a topic heading with a bold-lead-in
  comparative claim in prose (no icons, no chassis chrome). Cards are grouped into
  labeled bands; later pages embed small 2-column comparison mini-tables inside individual
  cards. Distinguished from the sibling `ruled-criterion-matrix` family by being card/prose-based
  rather than a ruled table, and from `sparsh-iimb`-style unclustered card grids (see
  the process/comparison task report) by its attribute-topic-band organization rather
  than solution-approach columns.

  '
use_cases:
- Prose-driven, attribute-by-attribute comparison of two named alternatives where
  each dimension deserves its own short card rather than one dense matrix
- Backup/detail comparison pages following a higher-level recommendation, broken into
  digestible topic cards across a short page series
canvas:
  aspect_ratio: '16:9'
  grid: title band + 2-3 stacked horizontal card-bands, each band 1-3 cards wide,
    asymmetric sizing by content length
  margins: moderate card padding; noticeable bottom whitespace on the sparsest page,
    near-zero on the densest
layout_zones:
- zone_id: series-title
  position: top-band
  approx_size: 100% x 12%
  section_id: sec-slide-title
- zone_id: card-band-1
  position: upper-middle
  section_id: sec-nutrient-insight-cards
- zone_id: card-band-2
  position: center
  section_id: sec-nutrient-insight-cards
- zone_id: card-band-3
  position: lower-middle
  section_id: sec-nutrient-insight-cards
reading_flow: Title establishes the series subject; bands read top-to-bottom; cards
  within each band read left-to-right by topic.
color_palette:
  background: '#FFFFFF'
  title_text: '#1A1A1A black bold title/lead-in text'
  card_border: '#B0B0B0 thin gray card border'
  standout_value: '#4CAF50 green -- final page only, not all pages'
typography:
  font_tendencies: sans-serif; bold black card headings; bold lead-in clause + regular-weight
    remainder within body sentences
iconography: none -- relies on card borders and bold/regular text-weight contrast
  only
chart_patterns:
- none true chart; several cards embed a small 2-column mini data table
section_archetypes:
- section_id: sec-slide-title
  section_name: Comparison series title
  section_archetype: slide-title
  parent_slide_archetype: comparison
  relative_position: top-band
  section_purpose: Frames the page as one installment of a fixed multi-page prose-comparison
    series.
  expected_content_type: short centered bold title, identical wording across all pages
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-nutrient-insight-cards
  section_name: Topic-labeled comparison cards
  section_archetype: insight-card
  parent_slide_archetype: comparison
  relative_position: full-bleed
  section_purpose: Presents a grid of topic-labeled comparison cards, each covering
    one attribute dimension between the two named alternatives.
  expected_content_type: 'bordered card: category label (optional) + topic heading
    + 2-3 sentence bolded-claim prose; some cards embed a 2-column mini data table'
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - 4-6 cards per page, grouped into 1-3 labeled bands.
  - 'OPEN: green-bolded standout values in embedded mini-tables appear only on the
    final/densest page -- not confirmed whether this is deliberate closing emphasis
    or inconsistent application.'
block_schemas:
- blk.insight-card.001
content_fit_rules:
- Fits a 4-15 dimension attribute comparison split across a short page series
replication_rules:
- Keep the bold-lead-in / regular-weight sentence convention on every card
- Keep thin gray card borders with no icons
flexible_rules:
- Card count and band count per page may vary
- Embedded mini-tables and standout-value highlighting may or may not appear per card
anti_patterns:
- Do not add icons or chassis chrome -- that signature belongs to a different family
  within the same deck's icon-heavy infographic pages, not this one
- Do not assume standout-highlighting is a fixed rule -- it appears on only 1 of 3
  observed pages
downstream_generation_notes: Re-verified against the raw observation records during
  this synthesis pass; content unchanged from the prior draft. No sibling observation
  found in this pass's real-corpus comparison set. strategy-sparsh-iimb-submission
  p6 (3-column x 3-stacked-card solution-approach grid with a misaligned 5-category
  header row) was considered for inclusion given its card-based visual register but
  excluded -- its column organization (solution lenses, not attribute-topic bands)
  and its own quality_flags (sections-uncertain) make it a poor cosmetic match; left
  unclustered and reported separately.
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

Each page opens with a centered bold series title identical across all three pages, then presents
4-6 thin-bordered cards arranged in 1-3 labeled horizontal bands. Every card follows the same
rhetorical pattern: a topic heading, then a sentence whose lead-in clause is bold and whose
remainder is regular weight, stating a comparative claim between the two named alternatives. No
icons anywhere.

## When to use / when not

Use for a prose-first, card-segmented comparison where each attribute deserves a short claim
sentence rather than a table cell, building toward a single conclusion across a short fixed-title
series. Do not use where the priority is scannable numeric density across many rows/columns --
see `ruled-criterion-matrix` or `scored-heatmap-matrix` instead.

## Section composition

Both sections required on every observed page: `slide-title` (fixed wording) and `insight-card`
(the card grid, grouped into labeled bands). Card/band counts flex per page as a content-volume
response, not a conflict.

## Synthesis decisions

- **OPEN -- deck-token vs. per-slide-observation conflict** (carried forward unresolved from the
  prior draft): `src.test8`'s deck-level token file flags pages 14 and 16 as resembling a pasted
  external-tool screenshot with mismatched font/color, recommending exclusion from shared-token
  synthesis. The per-slide observation extraction, however, describes the same features as
  consistent native styling and raises no quality_flags. Both readings recorded, unreconciled;
  this family's confidence is held at 0.62, below the 0.69 single-source cap, pending resolution.
- No sibling observation found in this pass's real-corpus set. sparsh-iimb p6 was considered and
  rejected as a merge candidate -- see `downstream_generation_notes`.

## Source gallery

- `src.test8` p14 -- 4 cards, 2 sub-topic groupings, one embedded mini-table.
- `src.test8` p15 -- 6 cards across 3 labeled bands.
- `src.test8` p16 -- 6 cards across 3 bands, embedded mini-tables, green-bolded standout values,
  closing the series.
