---
token_set: tok.iconography
level: 1
corpus: 89 decks (Phase 9) — supersedes the 9-deck v1 synthesis of 2026-07-15
source_breadth: 87 decks carry a deck-token report; counts below are of those
synthesized_by: orchestrator
date: 2026-07-30
corpus_caveat: >
  62 of the 75 decks that name an institution are IIM Lucknow (83%). These are
  IIM-Lucknow-weighted conventions, not case-competition design in general.
---

# Shared Tokens — Iconography

The v1 signals held up unusually well here — this is the token file the corpus expansion changed
least. Counts are polarity-scored.

## Signals

### Stock icon packs, never custom systems — 0.92 · 53 decks for, 5 against
Every deck sources icons from free flat or line packs (Flaticon / Noun Project class). **No deck in
89 runs a custom-drawn icon system.** Within-deck style mixing — line plus flat multicolour on one
slide — is common and tolerated.

Generation guidance is unchanged and worth restating: **one pack-style per family is an
*improvement* on the corpus, not a violation of it.** This is a place where the library should be
better than what it learned from.

*(SlideForge's own bundled icons in `design-library/assets/icons/` are self-authored and
licence-clean — they are not extracted from the corpus and are not evidence of a corpus convention.)*

### Icon + label denotative pairing — 0.85 · 32 decks for, 9 against
Icons sit directly beside a short text label as category, step or entity markers. The component
form is `blk.icon-label-list.001` — **147 links across 31 decks / 23 voices, the widest deck spread
of any block.**

**One v1 statement needs qualifying.** v1 said icons are *never* the sole carrier of meaning, which
remains true. But render verification of the block found the converse also occurs: a genuine
**text-only variant with no per-item marker at all**, in a block whose name implies an icon is
mandatory. The pairing is the dominant form, not a requirement — and the marker may equally be a
numeral badge or a real brand logo rather than a pictogram.

### Numbered badges as the sequence marker — 0.80 · 18 decks for, 6 against, all independent voices
Circled, ribboned or shield numerals opening each item. Every confirming deck is an independent
voice, which is unusual and makes this one of the cleaner signals in the corpus.

**Caveat recorded during block verification:** the same badge convention is used for *unordered*
parallel enumeration in at least one deck — a 7-factor bottleneck row numbered 1–7 with no sequence
implied. A numbered badge does not by itself prove order; infer order from the section's purpose.

### Real third-party brand logos as content — 0.85 · v1-evidenced
Competitor, partner and channel logos pasted in native colours as literal references. **These are
content, not iconography** — they intentionally break icon uniformity, and they must never
contribute to shared-token colour (see `colors.md`, borrowed collateral).

### Photography concentrated at bookends — 0.85 · 20 decks for, 1 against
Photographs appear on title, divider and closing slides far more than on content slides. This is the
same reservation pattern as full-bleed colour, and `blk.split-band-bookend.001` is its component
form.

### Icon roles by register — 0.75 · v1-evidenced
- **Body slides:** functional icons — process nodes, feature markers, stakeholder types.
- **Bookends:** decorative hero usage — icon collages, silhouettes.
- **Appendix:** little to no iconography, one of several "reduced care" signals in that register.

### Header-glyph convention — 0.60 · v1-evidenced
Duotone icons as title-prefix or card-header glyphs. A polished-family marker rather than a corpus
norm.

## Anti-patterns observed
- Mixing stroke weights and fill logics on a single slide — tolerated across the corpus, but the
  polished decks avoid it.
- Icons carrying meaning without labels — never observed; do not generate it.
- Letting a pasted third-party logo set the deck's accent colour.
- Treating a numbered badge as proof of sequence when the content is parallel.
