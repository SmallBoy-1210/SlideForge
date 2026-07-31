---
token_set: tok.spacing
level: 1
corpus: 89 decks (Phase 9) — supersedes the 9-deck v1 synthesis of 2026-07-15
source_breadth: 87 decks carry a deck-token report; counts below are of those
synthesized_by: orchestrator
date: 2026-07-30
corpus_caveat: >
  62 of the 75 decks that name an institution are IIM Lucknow (83%). These are
  IIM-Lucknow-weighted conventions, not case-competition design in general.
---

# Shared Tokens — Spacing & Structure

Counts are polarity-scored.

## Signals

### The tri-register deck structure — 0.95 · v1-evidenced, corroborated corpus-wide
Every deck splits into three visual registers with different spacing regimes:

1. **Bookends** (title / divider / closer) — sparse, generous whitespace, decorative canvas.
2. **Content body** — dense, low whitespace, packed edge to edge.
3. **Appendix** — reduced design care; pasted material, incidental rather than designed whitespace.

**Still the corpus's strongest structural token.** Retrieval should treat register as a first-class
facet, and generation must never style an appendix like a body slide or the reverse. Corroborated
at component level by `blk.split-band-bookend.001` (27 decks), whose render verification found the
dominant pattern is one master background asset reused across every bookend beat.

### Containment over whitespace — 0.92 · 60 decks for, 2 against
Content is grouped by **bordered boxes, cards, chips and coloured rails**, not by breathing room.
This is the structural counterpart of the dashed-border container in `colors.md` — the corpus's
strongest cross-brand device — and it is what makes the high body density legible.

### Per-slide bespoke grids, internally rigorous — 0.80 · 23 for a repeating grid, 11 against
Each page builds its own column or band structure with high internal alignment, but **no single
grid module repeats deck-wide** in most decks. The split in the counts is itself the finding: a
minority of decks do run a consistent grid, and those are the systematic ones (see the bimodality
below). **The reusable unit is the *zone pattern*** — quadrant, three-column plan, band stack — not
a fixed grid.

### Persistent wayfinding on content slides — 0.88 · `blk.chevron-nav-strip.001`, 152 links / 18 decks
A navigation device recurs on every body slide: chevron or tab strips, appendix badges, kicker
labels, category pills. The block carries 5–10 segments (v1 said 3–6, too narrow) and **bottom
placement is as valid as top** — `salesforce-round2/3` and `binance` all put it at the foot.

**Correction to v1's drop rule.** v1 stated the strip is "universally *dropped on the closing
slide*". It is not universal — it is **conditional on a dedicated closer existing**. Where a deck
fuses its valediction onto the last working content slide, the strip legitimately persists to the
final page because there is no nav-free slide to drop it from. Two decks with true bookend closers
drop it cleanly; one without a dedicated closer does not.

*The general lesson, which applies past this token:* a rule stated unconditionally will eventually
meet a deck where its precondition is absent, and that reads as a violation rather than a missing
case. Prefer "when X, do Y".

### Footer strip and page furniture — 0.80 · 32 decks for, 2 against
A persistent footer carrying page number, team or sponsor lockup. Its presence marks "body slide"
alongside the nav strip.

### Density scaling by register — 0.70 · v1-evidenced
Sections per slide: bookends 2–4, body 5–9, appendix 1–4. Very dense slides stay legible through
strict alignment and containment, never through smaller grids of whitespace.

## Deck consistency is bimodal — new at 89 decks

Consistency scores across 87 decks: **mean 0.77, median 0.82, range 0.40–0.95.** The distribution
has two peaks and a thin middle:

| <0.60 fragmented | 0.60–0.74 loose | 0.75–0.84 consistent | ≥0.85 systematic |
|---|---|---|---|
| 15 | 8 | 21 | **43** |

Half the corpus is systematically templated and a sixth is visually fragmented, with relatively few
decks in between. **"The average deck" is not a real object here** — synthesis should not blend the
two populations, and a retrieval caller asking for "a typical treatment" is asking about a mode, not
a mean.

## Density is bounded by type size, not by whether the layout fits — render-measured

The rule that governs every density signal above, established by building slides rather than reading
them:

| Built at | Looks like | Measured type | Verdict |
|---|---|---|---|
| 7 stages × 4 lanes | clean, no collisions | **~7.9pt** | fails projection |
| 5 × 3 | comfortable | ~12.5pt | passes |

A grid tessellates at almost any density. **Work backwards from the type floor (~14pt projected,
~12pt on screen) to the cell count, never the reverse** — deriving the count first and letting type
shrink produces a slide that reviews well on a monitor and fails in the room.

## Anti-patterns observed
- Appendix pages that abandon the deck's margin and alignment system entirely — tolerated across the
  corpus and scored as reduced care; a designed library should do better.
- Edge-to-edge packing without containment devices.
- Sizing a component against draft type: a label gutter set at 8pt overflowed once type was raised
  to 12.5pt.
- Filling a zone by stretching a few elements rather than by adding the elements the family expects.
