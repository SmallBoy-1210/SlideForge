---
block_id: blk.persona-card.001
provenance: corpus
block_name: Person card (persona or team member)
block_purpose: Present one named human — a customer persona or a team member — as a card pairing a portrait or avatar with an identity line and a short attribute stack, deployed in parallel rows.
typical_section_archetypes: [persona-card, team-attribution, evidence-block]
anatomy:
  - "a portrait: photograph, illustrated avatar, or a flat icon silhouette — all three are corroborated, and the choice is a deck trait rather than a block variant"
  - "an identity line: name, plus age/role/location for a persona, or institution/role for a team member"
  - "an attribute stack of 2-5 short lines — goals, pain points, behaviours for a persona; credentials for a team member"
  - "an optional quote in the person's own voice, frequently in a speech bubble"
  - "cards deploy in a parallel row of 2-4 with equal sizes and aligned edges"
  - "optional per-card header band or name banner in the deck's accent hue"
content_slots:
  - { slot_id: portrait, content_type: image, constraints: "photo, illustrated avatar, or icon silhouette; keep one sourcing style across the row", required: true }
  - { slot_id: identity, content_type: short-label, constraints: "name + age/role/location (persona) or name + institution (team)", required: true }
  - { slot_id: attributes, content_type: sentence, constraints: "2-5 short lines; keep parallel across cards in the row", required: true }
  - { slot_id: quote, content_type: sentence, constraints: "optional first-person line, often in a speech bubble", required: false }
  - { slot_id: label-band, content_type: short-label, constraints: "optional segment/role banner", required: false }
visual_rules:
  - "Cards in a row are structurally identical and differ only in content — an unequal card reads as more important, which is almost never intended."
  - "Portrait sourcing must be consistent across the row. One deck mixes a colour studio shot with two greyscale headshots in a three-card row, and the inconsistency reads as an error rather than a style."
  - "Card count usually tracks a real set: three team cards matching the three names on the title slide, or one card per segment named in the analysis."
  - "When the card carries a quote, the quote is the emphasis and the attribute stack shrinks; do not run a full attribute stack and a quote at equal weight."
variants:
  - "customer persona: photo/avatar + name/age/location + goals & pain points (parent archetype customer-persona, 32 occurrences)"
  - "team member card on a title or closing bookend: portrait + name + institution (parent archetype title, 36 occurrences — the single most common use)"
  - "team-intro roster page: a fuller row with roles and credentials (7 occurrences)"
  - "icon-silhouette persona where no photograph is used — the avatar is a flat pictogram in the deck's accent hue"
  - "speech-bubble persona pairing a portrait with a first-person quote"
anti_patterns:
  - "Do not treat this block as customer-personas only. Its most frequent parent archetype is `title` — team-member cards on the cover bookend are the same anatomy serving a different purpose, and a retrieval that misses that returns nothing for half the corpus evidence."
  - "Do not mix portrait sourcing styles within one row."
  - "Do not deploy a single card. One person card alone is a callout or a quote block, not this block, whose grammar is the parallel row."
  - "Do not invent demographic precision that the analysis does not support — a persona card's authority comes from the research behind it, and a fabricated age/income reads as filler."
source_references:
  - { source_id: src.marketing-asian-paints-canvas-2024, pages: [1, 3, 6, 9] }
  - { source_id: src.marketing-itc-interrobang-2024, pages: [1, 2, 3, 6] }
  - { source_id: src.strategy-ab-inbev, pages: [1, 4, 7, 16] }
  - { source_id: src.marketing-colgate-transcend-2025, pages: [1, 3, 4] }
  - { source_id: src.strategy-renew-relead-8-0, pages: [1, 16] }
  - { source_id: src.marketing-p-g-peakathon, pages: [2, 4] }
confidence: 0.88
confidence_basis: "116 occurrences across 66 decks — the widest deck spread of any people-carrying pattern in the corpus"
corpus_evidence:
  occurrences: 116
  decks: 66
  parent_archetypes: { title: 36, customer-persona: 32, diagnosis: 8, team-intro: 7 }
---

# Block: persona-card

**116 occurrences across 66 decks — three-quarters of the corpus — and it had no block.** It unblocks
`customer-persona--icon-avatar-persona-grid` (0.78) and supports the team-credit slot on the four
title/conclusion bookend specs.

## The finding that shapes this block

Its most common parent archetype is **`title` (36), not `customer-persona` (32)**. The same anatomy
— portrait, identity line, short attribute stack, deployed in a parallel row — serves two different
jobs: a *customer persona* mid-deck and a *team member card* on the cover bookend. Purpose differs;
form does not.

That is the same form-vs-purpose split already ruled on for `blk.icon-label-list.001`: the block
describes the shape, the section archetype carries the intent. A block authored only from the
`customer-persona` slides would have missed the larger half of its own evidence, and retrieval for a
title-slide team row would have found nothing.

## Boundary with `blk.split-band-bookend.001`

The bookend block owns the *slide*: background treatment, display title, logo lockup. Its
`team-credit` slot may be a plain text line **or** a photo row — when it is a photo row, that row is
this block. Bookend supplies the canvas; persona-card supplies the people on it.
