---
block_id: blk.chart-zone.001
provenance: corpus
block_name: Native plotted chart zone
block_purpose: Carry a quantitative claim as a native, editable plotted chart — bar,
  line, donut, scatter or combination — labelled directly on the marks rather than
  read off axes.
typical_section_archetypes:
- chart-zone
- evidence-block
- stat-cluster
- annotation-layer
anatomy:
- a single plotted chart occupying its own zone, most often a third-width column or
  a bottom quadrant rather than the full canvas
- direct value labels on the marks — inside or above each bar, at each line vertex,
  inside each donut arc
- a short claim-style zone heading (frequently a section-header-chip) stating the
  so-what, not the chart's mechanical title
- recessive or absent gridlines and axis titles; the labels carry the numbers
- 'optional annotation layer over the plot: a diagonal growth arrow, a highlighted
  bar, a callout box tied to one mark'
- optional source line beneath the plot
content_slots:
- slot_id: chart-type
  content_type: short-label
  constraints: bar | line | donut | pie | scatter | stacked-bar | waterfall | area
    | radar | gauge
  required: true
- slot_id: series
  content_type: number
  constraints: 1-4 series, BUT series x categories <= 12 when every mark is labelled
    (see the mark-budget rule); beyond that, facet into small multiples
  required: true
- slot_id: categories
  content_type: short-label
  constraints: 3-8 categories, subject to the same series x categories <= 12 mark
    budget for a panel-width chart
  required: true
- slot_id: value-labels
  content_type: number
  constraints: one per mark while within the mark budget; past it, label the series
    endpoints or the single series the claim rests on
  required: true
- slot_id: claim-heading
  content_type: sentence
  constraints: the so-what, not 'Revenue by year'
  required: false
- slot_id: annotation
  content_type: short-label
  constraints: optional arrow/callout tied to a specific mark
  required: false
- slot_id: source-line
  content_type: sentence
  constraints: optional provenance line
  required: false
visual_rules:
- Label the marks, not the axes. 59 records specify value labels on bars while only
  9 mention axis titles — the corpus consistently strips chart furniture and puts
  the number on the mark.
- 'MARK BUDGET (render-verified 2026-07-29): a panel-width chart carries at most ~12
  labelled marks. Measured, not estimated — on a 16:9 stage of 1180px (13.33in, ~88px/inch),
  a 4-series x 8-category grouped bar forces value labels down to ~6pt, roughly a
  third of the ~14pt floor for projected text. At 3 x 4 = 12 marks the same labels
  sit at ~13pt and read cleanly. Independent ranges on series and categories were
  the error: the constraint is on their PRODUCT, because that is what divides the
  available width.'
- The chart is a supporting zone, not the slide. Dominant positions are left-third,
  right-third and bottom quadrants; a full-canvas chart is rare outside the appendix.
- Charts must be native and editable, never a pasted image — 43 records say so explicitly,
  and NFR-6 requires it. A screenshot of a chart is borrowed collateral, not this
  block.
- Colour is brand-owned and set per deck; this block declares no palette. Assign hues
  by series identity in a fixed order and never recolour survivors when a series is
  filtered out.
- 'Where a chart carries an argument rather than a reading, an annotation layer is
  expected: 27 records carry an arrow, highlighted mark or tied callout. The commonest
  is a diagonal growth arrow labelled with a CAGR.'
- Match the chart's viewBox aspect to the panel it occupies. A 620x250 viewBox in
  a tall panel letterboxed away roughly 40% of the available height while the chart
  itself stayed cramped — the chart looked small and the panel looked empty, from
  one mismatched ratio.
variants:
- bar / column with value labels inside each bar — the corpus default (60 decks)
- donut or pie showing a genuine proportion split (52 and 28 decks)
- line or trend chart, often with a single highlighted vertex (31 decks)
- scatter / bubble positioning plot (20 decks) — see blk.two-by-two-matrix.001 when
  axes are conceptual poles rather than scales
- stacked bar for composition over time (12 decks)
- waterfall bridge (8 decks), gauge (8), radar (5), area (4)
anti_patterns:
- Do not paste a chart as an image. It defeats editability, and financial figures
  are the content most likely to need late correction.
- 'Do not use a donut as a labelled counter — a big number in a ring that encodes
  no proportion. Tested across the corpus and decisively rejected: 1 deck supports
  it against 28 that use genuine proportion donuts.'
- Do not add a chart to a family whose treatment forbids one. `executive-summary--dense-panel-compression-grid`
  carries zero axis charts in 8 of its 9 members, communicating quantities through
  oversized numerals instead; `financial-projection--native-table-financial-model`
  forbids plotted charts outright as its boundary against the chart-led sibling.
- Do not cycle categorical hues past the palette's length. A 9th series folds into
  'Other' or becomes small multiples; a generated hue is never the answer.
- Do not put a number on every point of a dense line series — the corpus's label-every-mark
  habit comes from bar charts with 4-8 marks and does not survive a 40-point line.
- Do not assume equal `visual_priority` produces equal visual weight. Two chart-zone
  panels at vp=1 rendered side by side gave a donut in a 5-column panel far more presence
  than a dense grouped bar in a 7-column panel — a simple shape reads bigger than
  a complex one at the same area. Give the chart carrying the argument the wider panel,
  or simplify the other.
source_references:
- source_id: src.finance-exchequer-iima-netmeds
  pages:
  - 4
  - 5
  - 22
  - 24
  - 63
  - 64
- source_id: src.strategy-avalon-suntzu
  pages:
  - 2
  - 6
  - 9
  - 10
  - 11
  - 12
- source_id: src.finance-bikajifoods-stockpitch
  pages:
  - 2
  - 4
  - 5
  - 6
  - 7
  - 8
- source_id: src.prod-analytics-xlri-chi-square-tata-iq-analytics-2024
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.strategy-kotak
  pages:
  - 2
  - 3
  - 4
  - 6
  - 8
  - 10
- source_id: src.finance-hdfc-life-aspire
  pages:
  - 2
  - 4
  - 5
  - 8
  - 10
- source_id: src.marketing-p-g-peakathon
  pages:
  - 3
  - 4
  - 5
  - 6
  - 8
- source_id: src.strategy-sunpharma
  pages:
  - 2
  - 3
  - 4
  - 9
  - 14
- source_id: src.strategy-ab-inbev
  pages:
  - 2
  - 11
  - 14
  - 15
  - 16
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 2
  - 3
  - 5
  - 10
- source_id: src.strategy-ashok-leyland
  pages:
  - 6
  - 10
  - 13
  - 14
- source_id: src.test6
  pages:
  - 4
  - 9
  - 10
  - 11
  - 13
confidence: 0.88
confidence_basis: 283 occurrences across 65 decks; conventions corroborated by record-level
  counts (59 value-labels, 43 native-not-image, 27 annotation)
corpus_evidence:
  occurrences: 283
  decks: 65
  parent_archetypes:
    diagnosis: 82
    appendix: 46
    recommendation: 31
    market-sizing: 24
    financial-projection: 21
    research-methodology: 18
  chart_types_by_deck:
    bar: 60
    donut: 52
    line: 31
    pie: 28
    scatter: 20
    stacked: 12
    combo: 11
    waterfall: 8
    gauge: 8
    radar: 5
    area: 4
render_verified: 2026-07-29 against spec.financial-projection.chart-led-financial-dashboard.001;
  two renders, at the stated maximum and at the corrected bound
---

# Block: chart-zone

**The largest gap in the block layer, now closed.** `chart-zone` is the corpus's most-used
analytical section — **283 occurrences across 65 decks** — and had no block at all. It also unblocks
`financial-projection--chart-led-financial-dashboard` (0.86), one of the two best-evidenced specs
in the library.

## Where corpus practice and general chart craft disagree

This block is corpus-derived, so `anatomy` and `variants` record what the decks actually do. Two
places where that diverges from general data-visualisation guidance are worth stating plainly
rather than silently resolving either way.

**1. Labelling every mark.** Standard guidance says label selectively — never a number on every
point. The corpus labels every bar, in 59 records. **The corpus is right here, for its medium.**
General guidance assumes an interactive surface where a hover tooltip supplies the number on
demand. A slide has no hover: it is static, read at distance, and often printed. The number has to
be on the mark or it is unavailable. The habit is correctly scoped to charts of 4-8 marks, which is
what decks draw — hence the anti-pattern above about dense line series.

**2. Dual-axis charts.** Standard guidance calls two y-scales the single most common chart mistake;
11 corpus decks use one anyway, and one chart-zone record specifies it exactly ("teal bars for GDP
in US$BN on the left axis, grey line for growth rate percent on the right"). **Here the corpus is
not a good model.** Two scales let a reader infer a crossing or a convergence that is an artefact of
the axis choice. Recorded as an observed variant because it is genuinely what 11 decks do, but a
generator should prefer two charts, small multiples, or indexing to a common base — and should say
so when a brief asks for a dual-axis.

The distinction that resolves both: **the corpus is authoritative about the medium** (static,
distance-read, brand-coloured, argument-carrying) **and not authoritative about inference.** Where a
convention exists because a slide is not a dashboard, follow the corpus. Where it exists because
someone reached for a default, do not.

## Palette

This block deliberately declares no colours. Chart colour is brand-owned and varies across all 65
decks, and the family specs that use this block carry their own `token_overrides`. Palette
selection therefore happens at generation time against the deck's brand — and that is the point at
which a categorical palette should be validated for colourblind separation, not here.

## Boundary with neighbouring blocks

- **`blk.two-by-two-matrix.001`** — a scatter whose axes are *conceptual poles* ("high/low effort")
  is that block. A scatter whose axes are *measured scales* is this one.
- **`blk.numeric-data-table.001`** — its family forbids plotted charts outright. That boundary is
  what separates `native-table-financial-model` from `chart-led-financial-dashboard`; crossing it
  means the wrong family was chosen, not that the chart needs restyling.
- **`blk.stat-ring-badge.001`** — a ring carrying one headline figure is that block. A ring encoding
  a proportion split is this one.
