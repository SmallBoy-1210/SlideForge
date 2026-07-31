---
block_id: blk.insight-card.001
provenance: corpus
block_name: Bordered insight card
block_purpose: Package one self-contained insight/feature/option as a bordered card
  — header chip + optional icon + 2-5 short lines — deployed in parallel grids.
typical_section_archetypes:
- insight-card
- supporting-rationale
- option-column
- risk-mitigation-box
anatomy:
- rectangular card, either bordered (solid or dashed stroke around a light/white fill)
  or fully solid-filled (the color fill itself is the card edge, with no separate
  stroke) — both read as the same block
- 'header: color chip (see blk.section-header-chip.001) or bold heading line, either
  as a discrete element or set directly in bold text inside the card''s own fill'
- optional icon glyph beside or above the heading
- 'body: either 2-5 short bullet-like fragments with inline-bold emphasis, or a single
  1-2 sentence paragraph with an inline-bold lead figure — both forms are corpus-common,
  not just the bulleted one'
- optional small corner status/priority tag badge (flag or speech-bubble shaped, e.g.
  "MUST HAVE"), pinned to the card's top-right corner
content_slots:
- slot_id: heading
  content_type: short-label
  constraints: 1-6 words typically; occasionally a longer qualified phrase up to ~7
    words
  required: true
- slot_id: body-lines
  content_type: sentence
  constraints: either 2-5 bulleted fragments or a single 1-2 sentence paragraph; bold
    key figures/labels inline either way
  required: true
- slot_id: icon
  content_type: icon
  constraints: optional; pack style per family
  required: false
visual_rules:
- Cards deploy as a horizontal grid or a vertical stack of equal-size, aligned-edge
  units ranging from 2 up to 6; a lone card reads as a callout instead. The v1 "2-4"
  ceiling was too narrow — 6-card (3x2) grids are confirmed independently on two separate
  slides in others-renew-2 and again in strategy-lodha; 5-card vertical stacks occur
  in strategy-renew-relead-8-0.
- Border style carries meaning within some families but is not a corpus-wide signal.
  When a deck deliberately varies border style (test1/test2/test6), dashed marks emphasis/exception/assumption
  and solid stays neutral. Other decks instead use dashed border as their single default
  treatment for every card regardless of content (others-renew-2, others-renew, strategy-lodha),
  and strategy-renew-relead-8-0 uses no border at all (fully solid-filled cards).
  Read border style per-deck, not as a fixed rule.
- Layout axis (row/column grid vs. a vertical stack) varies by deck and does not change
  the card's anatomy — both are the same block.
- Body content is either a short bullet list or a single paragraph; require inline-bold
  emphasis on the key figure or label either way, but do not require multiple bullets.
anti_patterns:
- Do not classify an icon/text list item as this block when it has no border, fill,
  or divider separating it from its neighbors — e.g. strategy-lodha's plain colored-caption
  amenity list (p009) and strategy-renew-relead-8-0's plain icon-plus-lead-phrase
  driver list (p005) sit in a similar grid position but carry no container; they are
  a bare icon-statement list, not this block.
- Do not classify a multi-row competitor/comparison table dressed with dashed dividers
  (e.g. marketing-itc-interrobang-2024 p003's 4-column competitor matrix, each column
  stacking 5 unrelated sub-sections) as a set of parallel insight-cards — treat it
  as a comparison-table pattern instead. Insight-card holds one self-contained idea
  per card, not a multi-attribute row stack.
- Do not require a heading chip and a bordered stroke together — a fully solid-filled
  card with no separate border (strategy-renew-relead-8-0) and a chip-less bold-heading
  card with no fill (strategy-lodha p010) are both valid corpus forms on their own.
variants:
- red-chip dashed-border card (test6)
- purple-header rounded-rect panel (test1)
- black dashed rounded card for personas/channels (test2) — also confirmed as a solid-border
  variant (not dashed) in marketing-itc-interrobang-2024's customer-persona cards
- 2x2 icon-arrow grid vs single highlight box (test3 — two forms on one slide)
- fully solid-filled card, no separate border stroke, heading + icon + body all in
  reversed white-on-color text (strategy-renew-relead-8-0 "Key Challenges")
- fully solid-filled card, pastel tint fill, dark text, bold heading line with no
  chip (others-renew "Benefits of Internationalization", "Tech Trends and Innovations")
- 6-card (3x2) grid, chip header + dashed body, confirmed independently in others-renew-2
  (two separate slides) and strategy-lodha
- chip-header pill with no border at all, cards divided from neighbors only by a vertical
  rule (others-renew "Vietnam / Kenya / South Africa / Brazil" 4-column entry-mode
  cards)
- 'compound quote-card: speech-bubble quote + portrait photo, with a nested mini insight-card
  (small chip header + dashed body) beneath it for the "insight" callout (marketing-itc-interrobang-2024
  p004)'
- numbered risk item with no heading and no icon — bold numeral + single paragraph
  only, the block's minimal form, attached to a risk-mitigation-box section (strategy-renew-relead-8-0
  p003)
- small corner status/priority tag badge (e.g. flag-shaped "MUST HAVE") pinned to
  the card's top-right corner (strategy-lodha p010)
source_references:
- source_id: src.others-renew-2
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.strategy-renew-relead-8-0
  pages:
  - 2
  - 3
  - 5
  - 8
  - 9
  - 11
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.others-rb-global-challenge
  pages:
  - 2
  - 3
  - 4
  - 9
  - 16
  - 19
- source_id: src.strategy-lodha
  pages:
  - 2
  - 9
  - 10
  - 11
  - 12
  - 13
- source_id: src.others-renew
  pages:
  - 3
  - 4
  - 7
  - 9
  - 10
- source_id: src.strategy-ab-inbev
  pages:
  - 2
  - 4
  - 5
  - 8
  - 9
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 4
  - 6
  - 7
  - 9
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 6
  - 7
  - 8
  - 11
- source_id: src.strategy-binance
  pages:
  - 2
  - 3
  - 4
  - 7
- source_id: src.strategy-rb
  pages:
  - 2
  - 3
  - 4
  - 5
- source_id: src.strategy-sparsh-iimb-submission
  pages:
  - 2
  - 3
  - 6
  - 7
- source_id: src.marketing-drl-ac-dc
  pages:
  - 2
  - 3
  - 7
- source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
  pages:
  - 2
  - 6
  - 7
confidence: 0.91
confidence_basis: 20 independent voices (mean 0.81, +0.10)
corpus_evidence:
  occurrences: 152
  decks: 28
  voices: 20
  attaches_to_sections:
    insight-card: 75
    evidence-block: 22
    supporting-rationale: 13
    risk-mitigation-box: 8
    executive-takeaway: 6
  parent_archetypes:
    recommendation: 27
    diagnosis: 23
    solution-overview: 23
    go-to-market: 19
    executive-summary: 12
anatomy_verified: 2026-07-28, 15 pages across 5 decks
---

# Block: insight-card

The workhorse container of dense body slides. Content-fit rule: body text beyond ~5 lines
breaks the parallel-grid rhythm — split into more cards or drop to a table.
