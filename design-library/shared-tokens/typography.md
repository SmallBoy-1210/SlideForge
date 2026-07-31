---
token_set: tok.typography
level: 1
corpus: 89 decks (Phase 9) — supersedes the 9-deck v1 synthesis of 2026-07-15
source_breadth: 87 decks carry a deck-token report; counts below are of those
synthesized_by: orchestrator
date: 2026-07-30
corpus_caveat: >
  62 of the 75 decks that name an institution are IIM Lucknow (83%). These are
  IIM-Lucknow-weighted conventions, not case-competition design in general.
---

# Shared Tokens — Typography

Signals re-verified on the 89-deck corpus carry counts. Those still resting on the original nine
are labelled `v1-evidenced` and should be read as provisional.

## Signals

### One sans-serif family per deck — 1.00 · 87 of 87 decks
**The most universal signal in the corpus.** Every deck runs a single Calibri/Segoe/Arial-class
sans for effectively all text. Serifs appear only as isolated display accents — `samsung-submission`
is the notable outlier, running heavy Times-class serif throughout, and it is *one* deck in 87.
Custom faces exist only inside locked brand wordmarks.

**Generation default: one sans family. Hierarchy is never carried by a font-family change.**

### Three-tier weight/size hierarchy — 0.90 · v1-evidenced, strongly corroborated
1. **Slide title** — bold, largest, top placement.
2. **Section/card header** — bold reversed text on a solid colour chip or bar.
3. **Body** — small regular text with selective bold spans.

Tier 2 is now independently confirmed at scale: `blk.section-header-chip.001` carries **395 links
across 30 decks**, the most-used component in the library. Oversized bold numerals act as a
quasi-fourth tier for stat callouts, and in the densest compression family they *replace* charts
entirely — 8 of 9 members of `executive-summary--dense-panel-compression-grid` carry zero plotted
charts, communicating quantity through numerals alone.

### Inline-bold emphasis is the signature body habit — 0.85 · v1-evidenced
Key figures and phrases bolded inside otherwise regular sentences. This, not colour or italics, is
the default scan-emphasis device.

### Title convention is a genuine FORK, not a dominant pattern — 0.80 · 35 vs 22 decks
**This corrects v1, which recorded label-style titles as dominant (7/9) with full-sentence "so-what"
titles appearing "consistently only in test1".** On the full corpus, of the decks that state a
convention clearly: **35 use argued, full-sentence action titles and 22 use short noun-phrase
labels** (30 are mixed or silent). Action titling is at least as common as labelling.

The nine-deck sample simply under-represented it. Both remain legitimate, but a generator should
treat them as **two family-level choices to be made explicitly**, not as a default plus an
exception. The corpus's best-evidenced specs lean argued: `comparison--ruled-criterion-matrix` and
the dense-panel families title with a claim; `solution-overview--feature-benefit-table-pitch`
requires a bare topic label in all three of its observations.

### Kickers and running labels — 0.65 · v1-evidenced
Secondary running labels near the title provide section context without a full nav strip.

### Density-adaptive contrast — 0.60 · v1-evidenced
Sparse pages run low weight-contrast; dense pages sharply increase bold-vs-regular contrast to stay
scannable.

## The legibility floor — added 2026-07-29, render-measured

Not observed in the corpus but established by building slides and measuring them, and it binds
every signal above:

**Text below ~14pt equivalent fails when projected; ~12pt is the floor for a deck read on screen.**
On a 16:9 stage of 1180px (13.33in, ~88px/inch) a 4-series × 8-category grouped bar drove value
labels to **~6pt**, and a 7×4 swimlane grid drove cell text to **~7.9pt** — both laid out cleanly
and both unreadable in a room.

**Work backwards from type size to cell count, never the reverse.** A grid tessellates at almost
any density; legibility is what actually bounds it. `build_pptx.py --min-pt` enforces this at build
time, and a second-order consequence: components sized against draft type break when type is
raised, so size label gutters against final type.

## Anti-patterns observed
- Letting pasted material keep foreign fonts on *content* slides (appendix tolerance does not
  extend to the body).
- Mixed title alignment or treatment within one deck with no rule — pick one title system per
  family, and per the fork above, pick it deliberately.
- Deriving how many cells fit and letting type shrink to accommodate them.
