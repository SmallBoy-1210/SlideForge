---
spec_id: spec.market-sizing.branded-country-comparison-tam.001
spec_name: Market Sizing — Branded Country-Comparison TAM
slide_archetype: market-sizing
design_family: branded-country-comparison-tam
source_references:
- source_id: src.test1
  pages:
  - 1
  note: 'Sole contributing observation (obs.test1.p001). Single-source draft — thin
    evidence. Part of this deck''s fully-branded, high-consistency content-slide system
    (5-tab nav strip + purple/lavender palette, consistency_score 0.85 per _deck-tokens.yaml)
    — unlike the appendix-style market-sizing pages seen in other decks.

    '
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A 5-tab chevron deck-navigation strip and a bold key-message headline
  top the slide, then a 4-column grid presents 3 country cards (US/China/India, India
  singled out with a red dashed border and pointer arrow) — each a grouped bar chart
  with a hashed projection-year bar over a circled big-number charging-station stat
  — beside a right-third numbered demand-driver list. A bottom strip adds an optional
  business-model chevron-tile grid and a competitor logo-strip.

  '
use_cases:
- A market-sizing slide that benchmarks the focal market against 2+ comparator countries/
  entities before stating its own demand-driver rationale
- Deck sections that already use a 5-tab navigation strip and a purple/lavender brand
  system, keeping this slide visually continuous with the deck's other content pages
canvas:
  aspect_ratio: 16:9 widescreen
  grid: top-band nav strip + headline; center 4-col grid (3 country cards + right-third
    driver column), 2 stacked rows (charts, then stats); bottom-strip 2-col (business
    models, competitor logos)
  margins: grid-aligned card columns with consistent internal padding; thin 1-2px
    purple borders on solid boxes, heavier dashed border reserved for the single emphasized
    (India) card
layout_zones:
- zone_id: nav-strip
  position: top-band
  section_id: sec-nav-tabs
- zone_id: headline
  position: top-band
  section_id: sec-key-message
- zone_id: country-charts
  position: center (r2, c1-c3 of a 4-col grid)
  section_id: sec-country-sales-charts
- zone_id: country-stats
  position: center (r3, c1-c3, beneath country-charts)
  section_id: sec-country-station-stats
- zone_id: demand-drivers
  position: right-third
  section_id: sec-demand-drivers
- zone_id: business-models
  position: bottom-strip (left half)
  section_id: sec-business-models
- zone_id: competitor-logos
  position: bottom-strip (right half)
  section_id: sec-competitor-logos
reading_flow: 'Top nav strip -> headline claim -> left-to-right across the country
  cards (charts then circled totals) -> right column numbered demand drivers -> bottom-left
  business models -> bottom-right competitor logos.

  '
color_palette:
  primary_purple: '#6B2FA0'
  lavender_fill: '#EDE6F7'
  india_accent: '#6E8B3D'
  china_accent: '#F2B705'
  us_accent: '#3F4756'
  emphasis_red: '#C0392B'
  text: '#231F20'
typography:
  family: sans-serif (single corporate sans throughout)
  weight_contrast: high — bold black headline (~24-28pt) vs. regular body/caption
    text (~10-12pt) vs. extra-bold oversized circled stat numerals
iconography: No informational icons beyond flag thumbnails; bottom chevron tiles are
  plain text (no icon)
chart_patterns:
- grouped vertical bar chart, 3 solid historical-year bars + 1 hashed/patterned projected-year
  bar per country, value labels above each bar, no gridlines
- circled/oval big-number stat treatment (bold oversized numeral inside a colored-outline
  ellipse) as the signature way to surface headline figures
section_archetypes:
- section_id: sec-nav-tabs
  section_name: Deck section navigation strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: market-sizing
  relative_position: top-band
  section_purpose: Show where this slide sits in the deck's 5-part narrative arc
  expected_content_type: 5 short section-name labels in chevron segments, current
    one highlighted
  visual_priority: 4
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-key-message
  section_name: Key message headline
  section_archetype: key-message-banner
  parent_slide_archetype: market-sizing
  relative_position: top-band
  section_purpose: State the slide's single takeaway — the market-sizing claim
  expected_content_type: one- to two-line bold claim sentence with an embedded figure
    (e.g. USD 5 Bn by 2027)
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Sits directly under the nav strip, full canvas width, underlined by a thin purple
    rule
- section_id: sec-country-sales-charts
  section_name: Country EV-sales comparison charts
  section_archetype: chart-zone
  parent_slide_archetype: market-sizing
  relative_position: center (r2, c1-c3 of an implicit 4-col grid)
  section_purpose: Benchmark the focal country's trajectory against 2 comparator countries
  expected_content_type: grouped vertical bar chart, 3 historical years + 1 hashed/patterned
    projected year, per country
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Always 3 country cards, each with a distinct accent color; the focal country is
    singled out with a red dashed border and pointer arrow
- section_id: sec-country-station-stats
  section_name: Country charging-station totals
  section_archetype: stat-cluster
  parent_slide_archetype: market-sizing
  relative_position: center (r3, c1-c3, directly beneath sec-country-sales-charts)
  section_purpose: Show the current scale gap in infrastructure per country
  expected_content_type: one large circled numeral per country
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-demand-drivers
  section_name: Demand-driver list
  section_archetype: supporting-rationale
  parent_slide_archetype: market-sizing
  relative_position: right-third
  section_purpose: Explain why the focal market will need the stated future capacity
  expected_content_type: 4 short numbered reason labels in a vertical list
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Fed by a purple chevron arrow from the framing statement above the list
- section_id: sec-business-models
  section_name: Global business-model categories
  section_archetype: insight-card
  parent_slide_archetype: market-sizing
  relative_position: bottom-strip (left half)
  section_purpose: Contextualize the range of business models seen globally in this
    category
  expected_content_type: 6 short category labels in chevron-shaped tiles, 2 rows x
    3 cols
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - No icons on these tiles — a lighter-weight variant of the deck's usual icon+text
    insight card
- section_id: sec-competitor-logos
  section_name: Major competitors logo grid
  section_archetype: logo-strip
  parent_slide_archetype: market-sizing
  relative_position: bottom-strip (right half)
  section_purpose: Evidence the current competitive intensity in the focal market
  expected_content_type: aligned grid of 7 competitor logos
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: repeated-variable
block_schemas:
- blk.chart-zone.001
- blk.chevron-nav-strip.001
- blk.insight-card.001
- blk.stat-ring-badge.001
content_fit_rules:
- Fits a 3-entity (self + 2 comparators) sizing argument where both a trend chart
  and a current-scale stat are needed per entity
- Demand-driver list fits ~4 short numbered reasons; more would require restructuring
  the right column
- Bottom-strip context (business models, competitors) is a bonus layer — fits when
  the deck wants a single slide to do double duty as market landscape + sizing
replication_rules:
- Keep the circled/oval big-number stat treatment as the signature headline-figure
  device
- Keep the red dashed-border + pointer-arrow emphasis reserved for exactly one (the
  focal) card among otherwise-parallel comparator cards
- Keep the hashed/diagonal-pattern fill (not a color change) as the device distinguishing
  the projected-year bar from historical bars
flexible_rules:
- Number of comparator countries/entities may flex from the observed 3 (self + 2)
- Bottom-strip business-model and competitor-logo sections may be dropped without
  breaking the family
anti_patterns:
- Do not assign a fixed semantic meaning to the country-accent colors across other
  slides — this deck's own token notes confirm accent color is reassigned per slide
  (e.g. the same green means 'India' here but 'Renewables/positive' elsewhere in this
  deck)
- Do not add a source-footnote-strip by default — this specific page's classifier
  explicitly noted its absence as unusual for the deck, since all cited figures are
  shown inline instead
downstream_generation_notes: 'Single-source draft. The source record carries `secondary_archetype:
  competitive-landscape` for the bottom-strip business-model/competitor content —
  this family spec keeps that content as optional sections within the market-sizing
  slide rather than splitting the page.

  '
token_overrides:
  competition: EV charging case-competition deck (src.test1); anonymized presenting
    entity 'XYZ Ltd'
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

A 5-tab chevron navigation strip tops the page, followed by a full-width bold headline
stating the market-sizing claim, underlined by a thin purple rule. Below, 3 country cards
(US, China, India) each show a grouped bar chart (3 historical bars + 1 hashed projected
bar) over a large circled big-number stat; the India card is singled out with a red dashed
border and pointer arrow. A right-third column lists 4 numbered demand drivers fed by a
purple chevron arrow. A bottom strip optionally adds a 2x3 chevron-tile grid of global
business-model categories and a 7-logo competitor grid.

## When to use / when not

Use for a market-sizing slide that must justify a demand figure by benchmarking the focal
market's trajectory against comparator markets, and that can afford a dense multi-zone page
combining trend charts, current-scale stats, and driver rationale. Do not use for a slide
whose sizing argument is a single top-down/bottom-up calculation chain (population -> segment
-> addressable value) rather than a cross-entity comparison — that is better served by this
archetype's `plain-appendix-demand-quantification` sibling family's TAM-buildup-table
sub-pattern.

## Section composition

Required, in observed order: nav strip (deck-navigation-tab) → headline (key-message-banner)
→ country charts (chart-zone ×3) → country stats (stat-cluster ×3) → demand drivers
(supporting-rationale). Business-model tiles (insight-card) and competitor logos (logo-strip)
are optional bottom-strip additions. All core sections were marked `required` in the sole
observation — treat as provisional pending corroboration.

## Synthesis decisions

- **Thin evidence (OPEN):** Drawn from exactly one observation (obs.test1.p001). Confidence
  capped at 0.69 (review-required) despite the source's own 0.78 classification confidence,
  per the single-source cap rule.
- No conflicts to average — single record.
- Not merged with test6's `plain-appendix-demand-quantification` family: fully-branded,
  nav-strip-integrated, front-matter placement here vs. plain/unbranded appendix placement
  there — a structural (deck-position and design-care) difference, not cosmetic, per this
  task's clustering rule and per CLAUDE.md's boundary against merging across decks.

## Source gallery

- src.test1, page 1 (obs.test1.p001) — sole source. EV-charging case-competition deck
  ("XYZ Ltd"); "EV Charging Industry" market-sizing page opening the deck's content section.
