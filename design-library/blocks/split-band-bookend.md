---
block_id: blk.split-band-bookend.001
provenance: corpus
block_name: Split-band bookend template
block_purpose: Title/divider/closing slide template — a sparse decorated canvas with
typical_section_archetypes:
- slide-title
- logo-strip
- team-attribution
- hero-visual
anatomy:
- a full-bleed (or near-full-bleed) background/chrome treatment reserved for bookend
  beats only — solid color, split color-band pair, gradient, photo, or textured graphic
  — and verified absent from the same deck's ordinary content slides, which use a
  different chrome (e.g. a nav-tab strip)
- 'one shared "master" instance of that background/chrome is authored once per deck
  and reused, structurally identical, across every bookend beat it appears on (open/title,
  divider, close): logo and band positions stay fixed'
- 'a large, prominently placed display-text element: a fuller title/kicker/case-name
  stack on the open beat, shrinking to a single word or short phrase ("Thank You",
  "Appendix") on divider/close beats — the one element that (almost) always changes
  between beats sharing one master'
- at least one institution/competition/sponsor logo mark, persistently positioned
  — frequently a corner-pair (see blk.dual-logo-header.001) but solo-mark variants
  are also corroborated
- 'content density is asymmetric across beats, not fixed: the open/title beat typically
  layers the most additional content onto the shared master (team photos, case subtitle,
  faculty credits, extra client logo); divider/close beats are typically a minimal
  instantiation of the identical shell (logo + centered text only) — a tendency, not
  a rule (see anti_patterns for a corroborated reversal)'
content_slots:
- slot_id: display-title
  content_type: short-label
  constraints: 1-3 lines on the open/title beat (may stack a display name + kicker
    + case-specific subtitle); shrinks to a single word or short phrase on divider/close
    beats — the slot most likely to change between beats sharing one master
  required: true
- slot_id: background-treatment
  content_type: background
  constraints: full-bleed solid color, split color-band pair, gradient, photo, or
    textured graphic; this register is reserved for bookend beats — verified absent
    from the same deck's ordinary content slides
  required: true
- slot_id: logo-lockup
  content_type: image
  constraints: institution/competition/sponsor mark(s); most often a corner-pair (see
    blk.dual-logo-header.001) but solo-mark variants are corroborated
  required: true
- slot_id: subtitle
  content_type: short-label
  constraints: case-specific tagline/kicker line; near-universal on the open/title
    beat, essentially absent from divider/close beats
  required: false
- slot_id: team-credit
  content_type: short-label
  constraints: EITHER a plain-text team/institution line (team-attribution, no portraits)
    OR a photo row (persona-card, 2-3 headshots + names); which beat carries it (open,
    close, or both) is deck-specific — do not assume it is fixed to the open beat
  required: false
visual_rules:
- One master background/chrome instance is authored once per deck and reused, structurally
  identical, across every bookend beat (open/title, divider, close) it appears on
  — the dominant pattern across the corpus.
- 'The dominant tendency is asymmetric reuse: the open/title beat is usually the fullest
  instantiation of the master (team photos, case subtitle, extra credits layered on);
  divider/close beats are usually a stripped-down instantiation of the identical shell
  (logo + centered text only, team content dropped) — treat this as the common case,
  not an absolute (see anti_patterns for a corroborated reversal where a closer beat
  gained a persona-card row the title beat lacked).'
- This is the only register where full-bleed color/photo backgrounds are allowed (tok.colors)
  — and it does not recur on the same deck's ordinary content slides; a persistent
  header/footer band that also appears on content-bearing slides is deck-wide chrome,
  not this block.
- A companion dual-logo lockup (blk.dual-logo-header.001) is frequently co-linked
  but is a separate block — the defining trait of this block is the full-bleed background
  register itself, not the logo positions.
variants:
- 'thin angled/chevron accent bars top+bottom framing a sparse white canvas (strategy-binance:
  p001 title carries a dual-logo lockup + 3-photo persona row on this frame; p009/p010
  close/divider strip to just a centered logo mark + text)'
- 'thick solid-color horizontal bands top+bottom, reserved for bookend beats only
  — verified absent from the deck''s nav-tab content-slide chrome (marketing-itc-interrobang-2024:
  p012 divider and p022 closer are pixel-identical, differing only in center text)'
- 'full-bleed single accent-color canvas with a radial/circular icon-collage hero
  graphic, reused near-verbatim across beats, single-logo variant (others-renew-2:
  p001 title and p012 appendix-divider share the same background and hero graphic)'
- 'split top/bottom composition: full-bleed color hero block (wordmarks + icon collage)
  over a white content strip (team credit + persona row) on the open beat; close beat
  sheds the hero block entirely, keeping only a thin accent-bar frame (others-renew:
  p001 title vs. p011 closer)'
- 'full-bleed duotone photograph + diagonal ribbon-cut graphic + scatter-dot texture;
  the graphic asset itself (not just the palette) is reused verbatim — here mirrored
  — across beats, and content can redistribute rather than only shrink (prod-analytics-product-decipher-iim-sambalpur-2024:
  p011 closer gained a 3-up persona-card photo row that the p001 title beat did not
  have, which used text-only team-attribution instead)'
- 'full-bleed solid dark-color canvas + shield/crest emblem + thin accent footer band,
  persistent dual-logo header carried through; closer drops the case title and persona-card
  pair, keeping only the shell (prod-analytics-winzoboss5-national-2: p001 title vs.
  p013 closer)'
anti_patterns:
- Do not assume the open/title beat is always the fuller instantiation and the close/divider
  beat always the stripped one — prod-analytics-product-decipher-iim-sambalpur-2024's
  closer (p011) added a 3-up persona-card photo row that its own title beat (p001)
  lacked (text-only team-attribution there instead); the direction of "what gets added
  vs. dropped" is deck-specific.
- 'Do not treat a persistent header/footer band that also appears on the deck''s ordinary
  content slides as this block — a genuine instance is a register reserved for open/divider/close
  beats only (verified negative case: marketing-itc-interrobang-2024''s content slides
  use a chevron-nav strip, not the orange bookend bands).'
- Do not require every bookend beat in a deck to share pixel-identical background
  assets — others-renew's closer sheds the title beat's full-bleed hero-color block
  entirely, keeping only the thin accent-bar frame; the shared "master" can be a palette/motif
  family rather than one literal reused asset.
- Do not conflate this block with blk.dual-logo-header.001 — the logo lockup is a
  frequent companion, not the defining trait; the background/chrome register is what
  makes an instance this block.
source_references:
- source_id: src.strategy-binance
  pages:
  - 1
  - 9
  - 10
  - 14
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 1
  - 12
  - 22
- source_id: src.others-renew
  pages:
  - 1
  - 11
- source_id: src.others-renew-2
  pages:
  - 1
  - 12
- source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
  pages:
  - 1
  - 11
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 1
  - 13
- source_id: src.prod-analytics-xlri-chi-square-tata-iq-analytics-2024
  pages:
  - 1
  - 11
- source_id: src.strategy-ab-inbev
  pages:
  - 1
  - 12
- source_id: src.strategy-ashok-leyland
  pages:
  - 1
  - 15
- source_id: src.strategy-avalon-suntzu
  pages:
  - 1
  - 17
- source_id: src.strategy-ey-quest
  pages:
  - 1
  - 12
- source_id: src.strategy-rb
  pages:
  - 1
  - 7
- source_id: src.strategy-rb-submission
  pages:
  - 1
  - 7
- source_id: src.strategy-sparsh-iimb-submission
  pages:
  - 1
  - 10
confidence: 0.95
confidence_basis: 20 independent voices (mean 0.93, +0.10)
corpus_evidence:
  occurrences: 86
  decks: 27
  voices: 20
  attaches_to_sections:
    slide-title: 36
    hero-visual: 23
    team-attribution: 11
    logo-strip: 9
    executive-takeaway: 5
  parent_archetypes:
    title: 48
    conclusion: 33
    section-divider: 4
    team-intro: 1
anatomy_verified: 2026-07-28, 15 pages across 6 decks
---

# Block: split-band-bookend

Render-verified against 15 pages across 6 decks on 2026-07-28.

**Open/close verdict.** In the dominant case (4 of 6 decks checked: strategy-binance,
marketing-itc-interrobang-2024, others-renew-2, prod-analytics-winzoboss5-national-2) the open
and close/divider beats share one literal master background/chrome asset, authored once per
deck; the beats differ mainly in how much additional content (team photos, case subtitle,
extra credits) is layered onto that identical shell, with the open/title beat *usually* the
fuller instantiation and divider/close beats stripped to logo + centered text. This is not
universal: others-renew's closer sheds the title beat's hero-color block entirely and falls
back to a thinner accent-bar frame from the same palette family rather than reusing the
literal asset, and prod-analytics-product-decipher-iim-sambalpur-2024's closer gained a
persona-card photo row its own title beat lacked. Replication rule for generation: build the
master once per deck and reuse it for every bookend beat, but do not hard-code which beat
carries the denser content — that direction is deck-specific.
