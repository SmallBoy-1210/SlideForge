---
block_id: blk.section-header-chip.001
provenance: corpus
block_name: Section header chip/bar
block_purpose: Label a content zone with bold white text on a solid color pill, bar,
  or rounded rectangle — the corpus's standard tier-2 heading device.
typical_section_archetypes:
- slide-title
- key-message-banner
- insight-card
- evidence-block
anatomy:
- solid-fill or two-tone linear-gradient rounded rectangle, pill, bar, or arrow/chevron
  shape in a chrome/accent hue
- bold white (occasionally black) label, centered or left-set
- optional icon glyph as a prefix inside the chip (uncommon in this sample)
- occasional small nested sub-label pill (roughly half the size of a zone-header chip),
  labeling a sub-item inside a card, table column, or quote block rather than a whole
  zone
- occasional small corner status/priority tag badge (flag or speech-bubble shaped),
  pinned to a card corner — a distinct micro-use of the same solid-fill/bold-label
  grammar
- when N chips are arranged into a repeating deck-level wayfinding strip, the STRIP
  is blk.chevron-nav-strip.001 and this block supplies its segments — see composes_into
content_slots:
- slot_id: label
  content_type: short-label
  constraints: 1-6 words, noun phrase, for interior zone headers (most common case);
    when the chip serves as the slide-title/governing-message bar it can instead carry
    a full descriptive sentence, roughly 10-20 words
  required: true
- slot_id: icon
  content_type: icon
  constraints: optional prefix glyph inside the chip
  required: false
visual_rules:
- 'Fill is most often flat solid, but a two-hue linear gradient (e.g. orange-to-red,
  magenta-to-purple) is a common corpus variant, not an exception: 2 of 5 sampled
  decks used gradient fills throughout (prod-analytics-winzoboss5-national, others-rb-global-challenge).'
- 'Chip color usually signals hierarchy tier within a deck rather than one hue for
  the whole deck: top-level zone bars, second-level sub-headers, and a callout column
  (e.g. risks) commonly each get their own hue inside the same slide (strategy-renew-relead-8-0
  p002-p003: dark green / peach / light blue tiers).'
- When the chip functions as the slide title, allow a full-sentence label (~10-20
  words) instead of a short noun phrase; interior zone chips stay at 1-6 words.
- 'Not every deck applies the chip to every zone level: when a deck reserves the solid-fill/gradient
  treatment for the slide title only, interior zone labels fall back to plain bold/colored
  text (often with an underline rule), no fill, no border — confirm chip presence
  per zone rather than assuming deck-wide use (others-rb-global-challenge: gradient
  banner at slide-title level only; every interior zone label in that deck is plain
  text).'
- Table/column headers inside a data-table layout are typically plain bold text in
  a shaded cell, not this block — do not conflate a table header cell with the chip
  (prod-analytics-winzoboss5-national p004, "Typical User Personas" row headers).
- One chip labels one zone; chips are headers, never body containers.
anti_patterns:
- Do not classify a deck's plain bold/colored zone caption (no fill, no border, sometimes
  with an underline rule) as this block just because it sits where a chip would go
  — others-rb-global-challenge uses that treatment for every interior zone label and
  reserves the chip/gradient device for the slide title only.
- Do not conflate a shaded table-header cell (a tinted row or column header inside
  a data table) with a standalone chip — it belongs to the table block, not this one.
- Do not force a 1-6-word constraint onto every chip label — that constraint holds
  for interior zone chips but is regularly broken by slide-title-level chips, which
  carry full-sentence headlines.
- Do not classify a deck-level navigation strip as a row of section-header-chips —
  it is blk.chevron-nav-strip.001. Both readings describe the same pixels; only one
  carries the wayfinding rules.
variants:
- purple header bars/pills (test1)
- vertical color rails with rotated caps labels (test2) — also confirmed in strategy-flipkart-wired-7-0-hr-track
  ("Policy Implementation & Feedback"), strategy-lodha ("Channel focus"), and others-renew
  ("Sensors & IoT" / "Cloud Storage" / "ML & AI" / "Blockchain") — attested across
  4+ decks, not a single-deck quirk
- red rounded chips on dashed-border cards (test6)
- yellow rounded section banners (test4)
- purple pill title banners (test9)
- 'gradient-fill bars in place of flat solid fill (prod-analytics-winzoboss5-national:
  orange-to-red; others-rb-global-challenge: magenta-to-purple)'
- small nested sub-label pill inside a card/column, distinct from the full zone-header
  bar — e.g. the "INSIGHTS" chip inside a quote card and the POLITICAL/ECONOMIC/SOCIAL/
  TECHNOLOGY/LEGAL column pills (marketing-itc-interrobang-2024, others-renew-2, strategy-renew-relead-8-0)
- small corner status/priority tag badge, e.g. a flag-shaped "MUST HAVE" chip pinned
  to a card corner (strategy-lodha)
- 'full-sentence "governing message" chip: same fill/label grammar but carrying a
  complete sentence rather than a short noun phrase, functioning as the slide-title
  bar (prod-analytics-winzoboss5-national, strategy-lodha)'
source_references:
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 8
- source_id: src.strategy-flipkart-wired-7-0-hr-track
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.others-renew-2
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
  - 5
  - 6
  - 7
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 2
  - 4
  - 5
  - 6
  - 7
  - 8
- source_id: src.strategy-ey-quest
  pages:
  - 2
  - 3
  - 4
  - 9
  - 10
  - 11
- source_id: src.strategy-lodha
  pages:
  - 2
  - 3
  - 9
  - 12
  - 13
  - 15
- source_id: src.strategy-unstop-talent-park
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.strategy-avalon-suntzu
  pages:
  - 2
  - 3
  - 9
  - 10
  - 11
  - 20
- source_id: src.strategy-renew-relead-8-0
  pages:
  - 6
  - 8
  - 13
  - 14
  - 20
  - 21
- source_id: src.strategy-sparsh-iimb-submission
  pages:
  - 2
  - 3
  - 5
  - 6
  - 7
  - 8
- source_id: src.strategy-rb
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
- source_id: src.strategy-vodafone-2020
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
confidence: 0.91
confidence_basis: 23 independent voices (mean 0.81, +0.10)
corpus_evidence:
  occurrences: 395
  decks: 30
  voices: 23
  attaches_to_sections:
    slide-title: 91
    evidence-block: 84
    insight-card: 47
    supporting-rationale: 28
    framework-diagram-zone: 27
  parent_archetypes:
    recommendation: 65
    diagnosis: 60
    solution-overview: 60
    implementation: 27
    executive-summary: 26
anatomy_verified: 2026-07-28, 15 pages across 5 decks
composes_into:
- 'blk.chevron-nav-strip.001 — a deck-level nav strip is N of these chips in a row
  with one highlighted, repeated on every page. Classify the strip as the nav block,
  not as N chips: retrieval matching a wayfinding request must reach the block that
  carries the drop-at-close rule and the segment-count range, which live on the nav
  block alone.'
---

# Block: section-header-chip

Six decks use the identical device for zone labeling. The hue, shape (pill vs bar vs arrow),
and casing are family decisions; the grammar (bold light text on solid fill, short noun
label) is corpus-wide.
