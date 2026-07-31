---
spec_id: spec.go-to-market.dashed-card-marketing-mix.001
spec_name: Go-to-Market — Dashed-Card Marketing-Mix Grid
slide_archetype: go-to-market
design_family: dashed-card-marketing-mix
source_references:
- source_id: src.test6
  pages:
  - 3
  note: 'Sole contributing observation (obs.test6.p003). Single-source draft — thin
    evidence. Belongs to test6''s own "branded family" (pp1-5, 15) which reuses the
    same dashed-border-red-header-card block seen elsewhere in that deck (e.g. p002);
    this family entry captures only the go-to-market instantiation of that card system.

    '
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A navy-and-red branded card-grid slide: a small badge-icon + bold
  navy title sits top-band with a red italic annex-link in the top-right corner, and
  the body is a strict 3-column grid of red-pill-headed, dashed-border "insight cards"
  (8 cards total: 3 left / 2 center / 3 right), each pairing an icon-led red header
  with a short bullet or paragraph body. No charts, stats, or timelines — the entire
  go-to-market argument is carried by the card grid alone.

  '
use_cases:
- Marketing-mix (4Ps/STP-style) breakdown where each dimension (value proposition,
  target group, partnerships, promotion, consumer engagement, insurer/partner gains)
  fits a short self-contained card rather than a table or matrix
- Deck sections that already use this same red-header dashed-card block for adjacent
  slides, keeping visual continuity across a multi-slide strategy narrative
canvas:
  aspect_ratio: '16:9'
  grid: Top-band title/annex-link row; 3-column grid below, columns sized roughly
    equal, cards stacked within each column
  margins: Generous inter-column gutters; consistent internal card padding
layout_zones:
- zone_id: title
  position: top-band
  section_id: sec-slide-title
- zone_id: annex-link
  position: top-band (right corner)
  section_id: sec-annex-tag
- zone_id: left-column
  position: left-third
  section_id: sec-left-column-cards
- zone_id: center-column
  position: center
  section_id: sec-center-column-cards
- zone_id: right-column
  position: right-third
  section_id: sec-right-column-cards
reading_flow: 'Top-band title, then left-to-right across the 3 columns, top-to-bottom
  within each column (marketing-mix card grid) — no vertical hierarchy privileges
  one column over another.

  '
color_palette:
  navy: '#16305C'
  red: '#E8262E'
  background: '#FFFFFF'
typography:
  font_tendency: Sans-serif; bold for card headers/keywords, regular weight for body
    text
  weight_contrast: moderate
iconography: Flat white line-icons on solid red rounded badges, one per card header
chart_patterns: []
section_archetypes:
- section_id: sec-slide-title
  section_name: Slide Title
  section_archetype: slide-title
  parent_slide_archetype: go-to-market
  relative_position: top-band
  section_purpose: Name the slide's topic (go-to-market strategy) before the card
    grid
  expected_content_type: Small badge icon + bold navy headline
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Same icon + arrow-rule treatment as sibling branded-family slides in this deck
    (p002/p004)
- section_id: sec-annex-tag
  section_name: Annex Cross-Reference Link
  section_archetype: annex-reference-tag
  parent_slide_archetype: go-to-market
  relative_position: top-right corner
  section_purpose: Point the reader to a related backup/appendix slide (a sample advertisement
    mock-up)
  expected_content_type: Short italic underlined red hyperlink-style phrase
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Identical styling/position to the annex-link on sibling branded-family slides
    in this deck
- section_id: sec-left-column-cards
  section_name: Value Proposition / Target Group / Consumer Gains Cards
  section_archetype: insight-card
  parent_slide_archetype: go-to-market
  relative_position: left-third
  section_purpose: Cover the value proposition, target segment, and consumer-side
    gains of the strategy
  expected_content_type: 3 stacked red-header dashed-border cards, each a short paragraph
    or numbered benefit list
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Icon precedes each header pill
- section_id: sec-center-column-cards
  section_name: Partnerships / Promotion Cards
  section_archetype: insight-card
  parent_slide_archetype: go-to-market
  relative_position: center
  section_purpose: Detail the partner types and promotional channels enabling the
    go-to-market plan
  expected_content_type: '2 stacked red-header cards: one long partner-category bullet
    list, one channel bullet list'
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Center-column cards are taller than the side columns to fit 2 grouped topics instead
    of 3
- section_id: sec-right-column-cards
  section_name: Consumer Connect / Emotional Appeal / Insurer Gains Cards
  section_archetype: insight-card
  parent_slide_archetype: go-to-market
  relative_position: right-third
  section_purpose: Cover consumer engagement mechanics and both-sided value (consumer
    emotional appeal plus insurer gains)
  expected_content_type: 3 stacked red-header dashed-border cards, mixed short-paragraph
    and numbered-list content
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Same card block as the left column; column widths are roughly equal across all
    three columns
block_schemas:
- blk.insight-card.001
content_fit_rules:
- Fits an 8-topic marketing-mix breakdown split evenly across 3 columns (3/2/3), each
  topic short enough for a single dashed card
- Best where no chart or numeric evidence is needed — this family is entirely text/icon-card
  driven
replication_rules:
- Keep the dashed-border, red-pill-header card block identical across all 8 cards
- Keep the icon-led header convention — one icon per card, inside the red pill
- Keep the annex-reference-tag's position/styling consistent with this deck's other
  branded-family slides
flexible_rules:
- Column card-counts may flex from the observed 3/2/3 split as topic count changes
- Card body may be a paragraph or a numbered list depending on topic
anti_patterns:
- Do not introduce charts or stat-clusters into this family — its entire evidentiary
  weight rests on the card text, not on quantified proof
- Do not vary the red-header/dashed-border card styling per column — consistency across
  all 8 cards is this family's signature
downstream_generation_notes: 'Single-source draft drawn from test6''s branded family
  (the same dashed-border-red-header card block recurs on other archetypes within
  this deck, e.g. comparison/financial-projection drafts already in this directory).
  Treat this spec as the go-to-market-specific instantiation of that shared block,
  not as an independently corroborated family.

  '
token_overrides:
  competition: Kotak Life Growth Manager Challenge — House Targaryen, JBIMS (src.test6)
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

A small badge icon and bold navy headline ("Go to Market Strategy") sit top-band, with a
thin arrow-rule and a red italic annex-link ("Sample Advertisement") in the top-right
corner. Below, a strict 3-column grid holds 8 dashed-border cards, each headed by a
white-icon-on-red rounded pill label (Value Proposition, Target Group, Consumer Gains |
Partnerships, Promotion | Consumer Connect, Emotional Appeal, Insurer Gains). Columns are
roughly equal width; the center column's 2 cards are taller to match the 3-card side
columns' total height.

## When to use / when not

Use where a go-to-market plan naturally decomposes into several short, parallel topics
(value proposition, target group, channels, partnerships, engagement mechanics, dual-sided
gains) that read well as brief cards rather than a data matrix — and where the deck already
has an established dashed-card visual language to extend. Do not use where the plan's
substance is numeric (budget splits, channel-mix percentages, phased timelines) — that
content is better served by this archetype's matrix- or timeline-based sibling families.

## Section composition

Required, in observed order: title (slide-title) → 3-column card grid (insight-card ×3,
repeated-fixed within each column: 3/2/3). Annex-reference-tag is optional, present here to
link to a backup ad mock-up. All sections were marked `required` except the annex tag in the
sole observation — treat as provisional pending corroboration.

## Synthesis decisions

- **Thin evidence (OPEN):** Drawn from exactly one observation (obs.test6.p003). Confidence
  capped at 0.69 (review-required) despite the source's own 0.90 classification confidence,
  per the single-source cap rule.
- No conflicts to average — single record, no competing readings within this cluster.
- Not merged with test8, test2, or test4's go-to-market observations: each uses an
  unrelated color system, card/chrome convention, and section composition (matrix-based,
  dual-timeline-based, or financial-hybrid respectively) — differences are structural, not
  cosmetic, so each is kept as its own family per this task's clustering rule.

## Source gallery

- src.test6, page 3 (obs.test6.p003) — sole source. Kotak Life Growth Manager Challenge
  (House Targaryen, JBIMS) deck; "Go to Market Strategy" 3-column card-grid slide.
