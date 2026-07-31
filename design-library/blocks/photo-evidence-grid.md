---
block_id: blk.photo-evidence-grid.001
provenance: corpus
block_name: Photo evidence grid
block_purpose: Present photographs as evidence — field research, product context, team, or campaign imagery — in a grid or row, where the photograph itself is the claim rather than an illustration of one.
typical_section_archetypes: [evidence-block, hero-visual, persona-card, annotation-layer]
anatomy:
  - "2-8 photographs in a grid, row, or staggered collage, sized roughly equally unless one is a hero"
  - "a thin rule, frame, or gutter separating adjacent images; frequently edge-to-edge with no frame at all"
  - "optional per-photo caption naming what it shows or where it was taken"
  - "optional band or chip header labelling the set (\"Field visits\", \"Store audit\", \"Appendix — photos\")"
  - "optional annotation layer over a photo: an arrow, circle, or callout tying a detail to a claim"
content_slots:
  - { slot_id: images, content_type: image, constraints: "2-8; keep aspect ratios consistent across the set", required: true }
  - { slot_id: captions, content_type: short-label, constraints: "optional; one per image, parallel in form", required: false }
  - { slot_id: set-label, content_type: short-label, constraints: "optional header naming the set", required: false }
  - { slot_id: annotations, content_type: short-label, constraints: "optional callouts tying a detail to a claim", required: false }
visual_rules:
  - "Keep aspect ratios consistent across the set. Mixed crops read as an accident rather than a composition, and this is the most common craft failure in the block."
  - "Uncaptioned photographs assert nothing. If the set is evidence, caption what it shows; if it is atmosphere, it belongs on a bookend, not in an evidence zone."
  - "Photographs concentrate at bookends and in the appendix. On a body slide a photo grid must be earning its space against a chart or table — 20 decks reserve imagery for title/divider/closing beats."
  - "Where a photo carries a specific claim, annotate it. An unannotated field photo is provenance, not argument."
variants:
  - "field-research grid: uncaptioned or lightly captioned photos of stores, users, or sites, usually in an appendix register (airtelicreate p013 — 'APPENDIX-III (Photos)')"
  - "hero photograph on a bookend, full-bleed, with the title reversed over it"
  - "team roster photos — see blk.persona-card.001, which owns the person-card form; this block covers the grid they sit in"
  - "product/campaign imagery paired with a caption band"
  - "annotated photo: a single image with arrows or circles tying details to claims"
anti_patterns:
  - "Do not use a photo grid where a chart or table would carry the claim better. Photographs prove that something was observed; they rarely prove how much or how often."
  - "Do not include third-party or stock imagery carrying another organisation's branding as if it were own-work evidence — that is borrowed collateral (see token-synthesis-rules.md)."
  - "Do not mix a hero photo and thumbnail evidence at the same visual weight; decide which is the claim."
  - "Do not let a photo's dominant colour enter the deck's palette — imagery is content, not a token source."
source_references:
  - { source_id: src.marketing-itc-interrobang-2024, pages: [1, 4, 8, 21] }
  - { source_id: src.marketing-airtelicreate, pages: [13] }
  - { source_id: src.marketing-asian-paints-canvas-2024, pages: [1] }
  - { source_id: src.marketing-asian-paints-canvas-2020-3, pages: [12] }
  - { source_id: src.marketing-colgate-transcend-2025, pages: [1] }
  - { source_id: src.finance-bikajifoods-stockpitch, pages: [1] }
  - { source_id: src.marketing-asian-paints-canvas, pages: [1] }
  - { source_id: src.marketing-marico, pages: [1] }
confidence: 0.82
confidence_basis: "21 decks. Capped below 0.85 because the treatment is loose — the corpus shows little agreement on captioning, framing, or grid geometry, so what recurs is the device rather than a convention."
corpus_evidence:
  decks: 21
  note: "Counted from records describing a photo grid, collage, or field-photo set. Not a link count — no records link this block, because it did not exist when extraction ran."
---

# Block: photo-evidence-grid

Authored to close `appendix--field-photo-evidence`, whose evidence zone render-verified as *"a raw,
uncaptioned photo collage — six staggered photographs in a thin black rule frame"* and matched none
of the four container blocks it was offered.

**On the evidence count.** This block was very nearly not written. It sat in a queue of four
"one-off shapes, each too thin to author" — a judgement made by looking at the *four pending specs*
rather than at the corpus. Checked properly, the device appears in **21 decks**. The lesson is the
same one that produced `blk.process-flow-diagram.001`: a gap that shows up once in the spec layer
can be common in the corpus, because the section archetype (`evidence-block`, `hero-visual`) is
shared with everything else that fills the same zone.

## Why the confidence is 0.82 and not higher

Breadth alone would justify more. The cap reflects that the corpus barely agrees on *how* to do it:
captions are present in some decks and absent in others, frames range from a thin rule to nothing at
all, and grid geometry varies from a clean 2×3 to a deliberately staggered collage. **What recurs is
the device, not a treatment** — so the visual rules above are largely craft guidance rather than
observed convention, and they say so.

## Boundary with `blk.persona-card.001`

A grid of *people* with names and attributes is `persona-card` — that block owns the person-card
form and is the more specific match. This block covers photo sets whose subject is a place, product,
artefact or activity, and the grid geometry that a persona-card row sits inside.
