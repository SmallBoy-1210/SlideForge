---
token_set: tok.charts
level: 1
corpus: 89 decks (Phase 9) — supersedes the 9-deck v1 synthesis of 2026-07-15
source_breadth: chart-zone appears 283 times across 65 decks
synthesized_by: orchestrator
date: 2026-07-30
corpus_caveat: >
  62 of the 75 decks that name an institution are IIM Lucknow (83%). These are
  IIM-Lucknow-weighted conventions, not case-competition design in general.
---

# Shared Tokens — Chart & Data Treatment

`chart-zone` is the corpus's most-used analytical section: **283 occurrences across 65 decks**,
appearing under `diagnosis` (82), `appendix` (46), `recommendation` (31), `market-sizing` (24) and
`financial-projection` (21). The component form is `blk.chart-zone.001`.

Counts below are polarity-scored — a record saying "no annotation here" is counted against the
signal, not for it.

## What the corpus actually draws

Chart types, by number of decks using them:

| bar | donut | line | pie | scatter | stacked | combo | waterfall | gauge | radar | area |
|---|---|---|---|---|---|---|---|---|---|---|
| 60 | 52 | 31 | 28 | 20 | 12 | 11 | 8 | 8 | 5 | 4 |

## Signals

### A chart never speaks alone — 0.90 · 138 records for, 41 against
Every deck pairs exhibits with interpretation: a bolded one-line takeaway beside or below the plot,
callout bullets with leader lines, annotation arrows, "Key Insights" boxes. **A chart zone implies
an adjacent takeaway or annotation slot**; 27 records specifically carry an arrow, highlighted mark
or tied callout over the plot itself.

### Label the marks, not the axes — 0.88 · 59 records specify value labels, 9 mention axis titles
The corpus strips chart furniture and puts the number on the mark. `build_pptx.py` implements this:
when value labels are on, it hides the value axis and gridlines by default.

**This is right for the medium, and the reasoning matters.** General data-visualisation practice
says label selectively, never every point — but that assumes an interactive surface where a hover
tooltip supplies the number on demand. A slide has no hover: it is static, read at distance, often
printed. The number must be on the mark or it is unavailable.

### Stat badges substitute for charts in pitch content — 0.85 · 34 records for, 14 against
Ring/circle badges with a bold numeral and caption, stat bubbles, big-number callouts. Some decks
contain **no axis-based charts at all** — quantitative storytelling runs entirely through badges,
tables and diagram devices. Most emphatically, **8 of the 9 members of
`executive-summary--dense-panel-compression-grid` carry zero plotted charts**, using oversized
numerals instead. That family's anti-patterns forbid adding one.

### Non-chart data devices are first-class — 0.85
Colour-coded Gantt tables, maps with pin markers, funnels, flywheels, swimlane journeys,
waterfall bridges, and — the largest of them — **process-flow diagrams at 67 pages across 39
decks**. Six parametric diagram blocks now exist; see `workflows/generation/diagram-construction.md`.

### A financial "bridge" is often tabular, not charted — 0.70
The `financial-waterfall` archetype's bridge logic (chained multiples → DCF → enterprise value →
equity value) frequently appears as tables and chevron diagrams with **no plotted waterfall at all**.
`financial-projection--native-table-financial-model` (0.88, the library's highest-confidence spec)
forbids plotted charts outright, and that boundary is what separates it from its chart-led sibling.

### Semantic data colouring where judgements are shown — 0.70
Green favourable / red unfavourable / amber neutral, reused across chart types. Reliable as a
default for evaluative exhibits; the mapping inverts in some decks, so a legend is required rather
than assumed.

## Corrected from v1

### Tool-default palettes as a polish discriminator — **downgraded 0.75 → 0.35**
v1 proposed that Excel/Google-default chart colours reliably mark "imported analytical evidence"
versus designed content, and offered it as a family-assignment discriminator. **Across 89 decks,
exactly one record mentions default tool colours.** The signal is real when present but far too
rare to discriminate anything. Do not use it for family assignment.

### Hatch fill for projections — still single-source, unchanged at 0.40
One deck distinguishes projected periods by diagonal hatch rather than colour. No corroboration
appeared in 80 further decks. Distinctive and reusable, but review-required.

## Refuted

**Ring/donut as a labelled counter** — a big number in a ring encoding no proportion.
**1 deck for, 28 against.** Genuine proportion donuts are the norm. This looked like a strong
candidate under raw mention counts and collapsed once mentions were scored for polarity.

## Where the corpus is NOT a good model

**Dual-axis charts.** Eleven decks use two y-scales, and one record specifies it exactly ("teal bars
for GDP on the left axis, grey line for growth rate on the right"). Two scales let a reader infer a
crossing or convergence that is an artefact of the axis choice. Recorded as an observed variant
because eleven decks genuinely do it — but generation should prefer two charts, small multiples, or
indexing to a common base, and say so when a brief asks for one.

The distinction that resolves this and the direct-labelling rule above: **the corpus is
authoritative about the medium — static, distance-read, brand-coloured — and not authoritative
about inference.**

## Mark budget — render-measured 2026-07-29

**A panel-width chart carries at most ~12 labelled marks.** Measured on a 16:9 stage of 1180px
(13.33in, ~88px/inch): a 4-series × 8-category grouped bar drives value labels to **~6pt** against a
~14pt projection floor; at 3 × 4 = 12 marks the same labels sit at ~13pt and read cleanly.

Constrain the **product** of series and categories. Independent ranges on each multiply into an
unreadable chart — which is exactly the defect this rule was written from.

## Anti-patterns observed
- Re-colouring one conceptual framework differently on each slide.
- Unstyled tool screenshots on body slides (acceptable only in the appendix register).
- Pasting a chart as an image: it defeats editability, and financial figures are the content most
  likely to need late correction.
- Adding a chart to a family whose treatment forbids one.
