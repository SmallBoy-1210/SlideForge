---
token_set: tok.colors
level: 1
corpus: 89 decks (Phase 9) — supersedes the 9-deck v1 synthesis of 2026-07-15
source_breadth: 87 decks carry a deck-token report; counts below are of those
synthesized_by: orchestrator
date: 2026-07-30
corpus_caveat: >
  62 of the 75 decks that name an institution are IIM Lucknow (83%). These are
  IIM-Lucknow-weighted conventions, not case-competition design in general.
---

# Shared Tokens — Color

Cross-deck colour *patterns* from 89 decks. The v1 synthesis got its central claim right and it
survives a tenfold corpus expansion intact: **concrete palettes are competition- or
client-imposed and belong in family-level `token_overrides`. What generalises is how colour is
used, not which colours.** Every signal below is about role, never hue.

**Each signal is marked with the evidence behind it.** Signals re-verified on the 89-deck corpus
carry counts; those still resting on the original nine are labelled `v1-evidenced` and should be
read as provisional until re-checked.

## What is NOT a token — read this before adding one

Four sources of colour on a page are not the team's design decision, each found independently
during extraction (see `workflows/learning/token-synthesis-rules.md`):

1. **Distributor watermarks.** A 45° grey "Crack Tank" mark from the club that redistributed the
   compendium decks. It survives de-watermarking as raster on six decks, so a manifest reading
   `watermark-stripped` is **not** evidence a deck is clean.
2. **Borrowed collateral** — pasted screenshots, stock-library attribution marks, and interface
   chrome *inside* a screenshot (the test is whether the mark respects the screenshot's frame).
3. **The analysed company's own brand.** Stock-pitch and company-analysis decks wear their
   subject's identity as the entire deck. That is a family override, not a shared token.
4. **Organizer-supplied templates.** Four competitions hand teams pre-built chrome; RB Global
   Challenge supplies it on *every page*.

The operative question is never "what colours are here" but **"whose brand is this?"**

## Signals

### White or light working canvas — 0.88 · 70 of 86 decks
Content and appendix slides sit on white or near-white.

**v1 recorded this at 0.95 from 9/9 and stated the rule as "never colour-flood a content slide's
background". That is too strong.** Ten of 86 decks run a dark canvas *deck-wide*. The corrected
rule: white is the default, and a dark canvas is a deliberate deck-wide commitment — never a
per-slide variation. A deck that flips between light and dark content slides is the real defect.

### Colour reserved for bookends — 0.85 · 38 decks state it explicitly
Full-bleed colour, gradient or photographic backgrounds concentrate on title / divider / closing
slides. `blk.split-band-bookend.001` (27 decks) is the component form, and its render verification
found the dominant pattern is **one master background asset reused across every bookend beat**.

### Structural chrome and data colour are separate systems — 0.90 · v1-evidenced, corroborated
Each deck designates 1–2 saturated hues for chrome — title bars, section chips, nav strips,
borders — and chooses chart/data colours separately; the two coincide only by accident. Indirectly
corroborated at scale by `blk.section-header-chip.001` (395 links / 30 decks), the most-used
component in the corpus.

### The dashed-border container, decoupled from colour — 0.85 · 21 decks / 19 voices
**The corpus's strongest cross-brand device**, against 11 decks that use solid borders exclusively.
Its border hue is *never stable* — orange, green, violet, navy, red, black, cyan, gold and magenta
all appear, sometimes two or three within one deck and page, keyed to meaning rather than brand.
Model it as a **shape** token; the colour is not part of it. Instantiated by
`blk.ruled-comparison-table.001` and `blk.insight-card.001`.

### Accent colour = categorical marker with local, per-slide meaning — 0.85 · v1-evidenced
Accents are assigned per category within one layout and the same hex is freely reassigned on the
next slide. **Never assume a deck-wide colour legend unless a spec states one.**

### Traffic-light semantics in evaluative exhibits — 0.70 · v1-evidenced
Green favourable, red unfavourable, amber neutral, wherever judgements are colour-coded. Safe
default for evaluative charts only. Note the caution added by
`blk.scored-heatmap-matrix.001`: this convention inverts across cultures and deck palettes, so a
legend is required rather than assumed.

### Pale tinted panel fills for grouping — 0.70 · v1-evidenced
Pale lavender, mint, cream as card/callout fills to group related content, with pale green tending
toward "summary/positive".

### Red as a scarce emphasis device — 0.65 · v1-evidenced
Where red is not a brand colour it is reserved for one-off emphasis — focal borders, negative
values, a single annotation arrow. Scarcity is what preserves its power.

## Two candidates the corpus rejected

Recorded because the negative result is the more useful one, and both looked strong:

- **Ring/donut as a labelled counter** — a big number in a ring encoding no proportion.
  **1 deck for, 28 against.** Refuted; genuine proportion donuts are the norm.
- **Diagonal-arrow-plus-`%CAGR`** annotation — **8 independent voices for, 25 against**, and
  several positives came from a single team. Real, but a minority habit, not a convention.

Both looked like strong candidates under raw mention counts and collapsed once mentions were scored
for polarity. A deck saying "our donuts are genuine proportions" *mentions* donuts.

## Anti-patterns observed
- Re-colouring the same conceptual framework differently on every slide — the corpus's clearest
  consistency failure.
- Letting pasted tool-default charts clash with deck chrome on *content* slides (tolerated in
  appendices, damaging on body slides).
- Encoding by colour alone in a scored matrix; decks are printed and projected, so pair colour with
  a glyph, a fill level or a value.

## Breadth is counted in voices, not decks
Eleven teams authored more than one deck; one authored eleven. A device recurring only across one
team's work is one habit, not eleven corroborations, so every 89-deck count above is
team-collapsed. See `workflows/learning/team_attribution.py`.

## Override guidance
Store per-deck palettes (hex sets, brand lockups) in `design-library/families/` specs as
`token_overrides`, keyed to the competition or client. **Never promote a brand hex into this file.**
