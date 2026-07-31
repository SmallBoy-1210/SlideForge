---
block_schemas:
- blk.numeric-data-table.001
spec_id: spec.financial-projection.native-table-financial-model.001
spec_name: Financial Projection — Native-Table Financial Model
slide_archetype: financial-projection
design_family: native-table-financial-model
source_references:
- source_id: src.finance-hul-finace-finals-2024-watermarked
  pages:
  - 8
  - 9
  note: Paired organic/inorganic growth model tables; identical treatment reused across
    both pages (fixed 'financial-model' template).
- source_id: src.finance-sud-life
  pages:
  - 9
  note: Blue-revenue/red-cost two-column table split, zero icons, zero charts.
- source_id: src.marketing-asian-paints-canvas-2020-3
  pages:
  - 12
  note: Product-mix financials table + India/China timing comparison table, rotated
    red side-tabs.
- source_id: src.others-renew-2
  pages:
  - 10
  - 13
  - 14
  note: Deck's explicit table-only convention across three consecutive financial-projection
    pages (deep-green chip system).
- source_id: src.prod-analytics-makemytripyoungturks
  pages:
  - 8
  note: Densest all-table instance; pass-1 guessed chart-zone twice, corrected both
    to evidence-block.
- source_id: src.strategy-accenture-b-school-challenge-2023
  pages:
  - 6
  note: Six distinct tables/lists on one canvas, zero charts, deep-purple/lavender
    chrome.
- source_id: src.strategy-flipkart-wired-7-0-hr-track
  pages:
  - 9
  note: 2x2 grid of per-policy cost tables + blk.stat-ring-badge.001 closing stat
    row.
- source_id: src.strategy-lodha
  pages:
  - 17
  - 18
  note: Two consecutive pure-table P&L pages (per-offering, then consolidated + yearly
    phasing); gold/tan chip system.
- source_id: src.strategy-rb
  pages:
  - 6
  note: Multi-year P&L table plus an unclassified 'equation-chain' diagram (candidate
    block) below it; zero icons.
- source_id: src.strategy-renew-relead-8-0
  pages:
  - 20
  note: Four native tables + a dashed executive-takeaway box; restores the deck's
    green chip convention after several chrome-free appendix pages.
- source_id: src.strategy-tatasteel
  pages:
  - 7
  note: Explicitly notes a deck-level 'native-table bias' overriding the archetype's
    typical chart-zone expectation; vertical rotated rail labels group 3 stacked table
    bands.
- source_id: src.strategy-wipro-round-2
  pages:
  - 6
  - 7
  note: 'p006 pairs a framework-diagram-zone (qualitative growth matrix) with two
    native tables (hybrid secondary: market-sizing); p007 is one giant Worst/Base/Best
    scenario table with traffic-light row coloring.'
- source_id: src.test4
  pages:
  - 8
  note: Formerly spec.financial-projection.table-grid-annex.001 (deprecated draft).
    2x2 grid of cost/returns tables, no charts, no executive framing — the same table-only
    treatment, now corroborated by 12 further decks.
confidence: 0.88
status: usable
visual_summary: 'The dominant financial-projection treatment in the corpus: every
  quantitative claim is carried by one or more native, editable data tables (multi-year
  P&L bridges, cost/revenue breakdowns, scenario matrices) with NO plotted chart objects
  anywhere on the slide. Tables are framed by brand-specific chip/banner header systems
  (color varies by deck) and frequently paired with dashed-border assumption-note
  callouts, stat-cluster summary rows, or an executive-takeaway box. Table count and
  grid arrangement (single wide table, two side-by-side, or a 2x2 grid) flexes with
  content volume.

  '
use_cases:
- Any financial-projection slide where the underlying numbers are the argument and
  a plotted chart would add no clarity over a well-labeled table — cost/revenue/margin
  bridges, multi-year P&L statements, scenario comparisons, itemized cost or ROI tables
- Decks with an explicit or de facto house style of native tables over chart objects
  (multiple contributing decks state this as a deliberate, deck-wide preference)
- Slides needing 2+ parallel tables (e.g. cost vs. returns, or per-offering-type P&L)
  arranged in a grid rather than a single continuous table
canvas:
  aspect_ratio: '16:9'
  grid: Top-band title/nav; body organized as 1-4 table zones (single full-width table,
    two side-by-side, or a 2x2 grid), each table framed by its own chip/banner header;
    optional flanking assumption-note or stat-cluster column
  margins: Tables run edge-to-edge with minimal internal padding; color-chip headers
    substitute for whitespace-based section breaks
layout_zones:
- zone_id: title
  position: top-band
  section_id: sec-title
- zone_id: nav
  position: top-band
  section_id: sec-nav-strip
- zone_id: primary-table
  position: center
  section_id: sec-primary-table
- zone_id: secondary-table
  position: center (right or lower, when present)
  section_id: sec-secondary-table
- zone_id: assumption-zone
  position: left-third or bottom-strip (when present)
  section_id: sec-assumption-note
- zone_id: summary-zone
  position: bottom-strip or side column (when present)
  section_id: sec-summary-callout
reading_flow: 'Title/nav first, then top-to-bottom and left-to-right through the table
  zone(s) in the order they are laid out (single table read row-by-row; grids read
  left-to-right then top-to-bottom); an assumption-note or stat/takeaway callout,
  when present, is read either alongside its table or last as the closing figure.

  '
color_palette:
  background: '#FFFFFF'
  header_chip: 'varies by deck — brand color (e.g. deep green #1B5E36 at others-renew-2/strategy-renew-relead-8-0,
    gold/tan #A9822E at strategy-lodha, deep purple #3B0764 at strategy-accenture,
    navy #16357A-style at several others)'
  row_banding: alternating pale tint of the header-chip hue vs. white, deck-specific
typography:
  body: Sans-serif; bold header-chip/banner text; bold total/highlighted rows; regular
    numeric body cells; occasional italic for assumption/basis notes
iconography: Largely icon-free (several sources note this explicitly as a deliberate
  register shift for financial-model slides); when present, icons are confined to
  a stat-cluster or Excel-model-link affordance, never inside the tables themselves
chart_patterns: []
section_archetypes:
- section_id: sec-title
  section_name: Slide/topic title
  section_archetype: slide-title
  parent_slide_archetype: financial-projection
  relative_position: top-band
  section_purpose: Name the financial content as a plain topic label (not a claim
    sentence in most observed instances)
  expected_content_type: short bold heading, sometimes on a colored chip
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-nav-strip
  section_name: Deck section navigation strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: financial-projection
  relative_position: top-band
  section_purpose: Orient the reader within the deck when the deck uses a persistent
    nav/chevron system
  expected_content_type: row of chevron/tab labels, current one highlighted
  visual_priority: 4
  linked_block_schema_ids:
  - blk.chevron-nav-strip.001
  required_or_optional: optional
  repeat_behavior: repeated-fixed
- section_id: sec-primary-table
  section_name: Primary financial table
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: center
  section_purpose: Carry the slide's core quantitative content as a native, editable
    table — P&L, cost/returns breakdown, or scenario matrix
  expected_content_type: multi-row x multi-column data table, brand-colored header
    row, optional bolded/highlighted total row
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - No plotted chart (axes/bars/lines/pies) ever substitutes for this table in the
    observed cluster — corpus-wide extraction repeatedly corrected pass-1 'chart-zone'
    guesses back to evidence-block here
- section_id: sec-secondary-table
  section_name: Secondary/parallel financial table
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: center (adjacent or below the primary table)
  section_purpose: Present a second, parallel table — a paired initiative, a second
    scenario, or a supporting breakdown
  expected_content_type: table matching the primary table's column/row grammar
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
- section_id: sec-assumption-note
  section_name: Assumption / basis note
  section_archetype: assumption-note
  parent_slide_archetype: financial-projection
  relative_position: left-third, or embedded rows/footnote
  section_purpose: Disclose the inputs/assumptions the table figures depend on
  expected_content_type: dashed-border box or italic parenthetical rows
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-summary-callout
  section_name: Stat-cluster / executive-takeaway summary
  section_archetype: stat-cluster
  parent_slide_archetype: financial-projection
  relative_position: bottom-strip or side column
  section_purpose: Distill the table(s) into 1-5 headline figures or a bottom-line
    conclusion
  expected_content_type: ring-badge stats (blk.stat-ring-badge.001) or a boxed takeaway
    paragraph
  visual_priority: 2
  linked_block_schema_ids:
  - blk.stat-ring-badge.001
  required_or_optional: optional
  repeat_behavior: repeated-fixed
content_fit_rules:
- Fits any financial content that is more precisely and credibly shown as exact figures
  than as a chart trend — P&L bridges, multi-scenario comparisons, itemized cost/ROI
  breakdowns
- Scales from a single full-width table to a 2x2 grid of parallel tables as content
  volume/parallel-entity count grows
- Pairs naturally with an assumption-note and/or a closing stat-cluster/executive-takeaway,
  but neither is required
replication_rules:
- No plotted chart objects anywhere on the slide — all quantitative content lives
  in native table cells
- One consistent brand-colored chip/banner system frames every table header on the
  slide
- Highlighted/bolded total or summary rows distinguish roll-up figures from line items
  within the same table
flexible_rules:
- Table count flexes from 1 (single wide table) to 4 (2x2 grid of parallel tables)
- Presence of deck-navigation-tab, assumption-note, and summary-callout sections all
  flex independently with deck convention
- 'Header-chip color is a family-level brand override, not a fixed token (observed:
  deep green, gold/tan, deep purple, navy, maroon across contributing decks)'
anti_patterns:
- Do not introduce a plotted chart (bar/line/pie/donut/waterfall) into this family
  — that is the defining boundary against the sibling chart-led-financial-dashboard
  family
- Do not force a single fixed table-grid geometry; the corpus shows single-table,
  two-table, and 2x2-grid variants all under one consistent no-chart, chip-header
  treatment
anti_patterns_note: 'Boundary is deliberately drawn on chart presence/absence per
  the corpus-wide finding that extraction repeatedly corrected mislabeled ''chart-zone''
  calls back to native tables; this is the single most corroborated visual-treatment
  split in the financial-projection archetype.

  '
downstream_generation_notes: 'Strongest financial-projection family by cross-deck
  corroboration (13 decks / 18 observations). Absorbs the former single-source draft
  spec.financial-projection.table-grid-annex.001 (src.test4, p008), which showed the
  identical no-chart, multi-table-grid treatment on a single placeholder deck; that
  evidence is now one of 13 corroborating sources rather than a stand-alone thin spec.

  '
token_overrides:
  header_chip_color_by_deck:
    finance-hul-finace-finals-2024-watermarked: '#1B4F72 (navy badges) / red-to-green
      heat-map financial rows'
    finance-sud-life: 'blue #4472C4 (revenue) / red #C0392B (cost)'
    others-renew-2: '#1c5e37 (deep forest green)'
    strategy-lodha: '#A9822E (gold/tan)'
    strategy-accenture-b-school-challenge-2023: '#3B0764 (deep purple)'
    strategy-flipkart-wired-7-0-hr-track: '#D4A017 (gold header) / #7CB342 (green
      total row)'
    strategy-renew-relead-8-0: '#1B5E36 (dark green)'
    strategy-tatasteel: '#5B2C8C (purple)'
    strategy-wipro-round-2: purple highlight rows on white
    test4: '#16357A (navy) / #FFC220 (yellow banner) / #F2662A (orange footer)'
---

## Visual description

A financial-projection slide whose entire quantitative payload lives in one or more native,
ruled data tables — never in a plotted chart. Tables carry brand-specific colored header
chips/banners (hue varies by deck) with bolded or shaded total/summary rows. Depending on
content volume, the body holds a single full-width table, two tables side by side, or a 2x2
grid of parallel tables (e.g. cost + returns for two initiatives, or per-offering-type P&L
columns). A dashed-border assumption-note box and/or a closing stat-cluster or
executive-takeaway frequently flank or follow the table(s), but the table itself is always
the dominant, visual-priority-1 element.

## When to use / when not

Use whenever the financial content is best trusted as exact figures rather than a visual
trend — P&L bridges, multi-year cost/revenue breakdowns, scenario comparison matrices,
itemized cost/ROI tables. This is the default, highest-confidence financial-projection
treatment in the corpus (13 corroborating decks). Do not use when the slide's point is a
*trend* or *composition* that a chart would show more immediately (year-over-year growth
shape, cost-category share) — see the sibling `chart-led-financial-dashboard` family for that
register instead.

## Section composition

Required, in observed order: title/topic label (slide-title) → one or more financial tables
(evidence-block, repeated-variable). Optional and present in a majority but not all
observations: deck-navigation-tab (top-band, when the deck uses a persistent nav system),
assumption-note (dashed box or embedded footnote rows), and a closing stat-cluster or
executive-takeaway summary. No source in this cluster carries a plotted chart-zone.

## Synthesis decisions

- **Cross-deck corroboration is strong (13 decks, 18 observations)** — the highest-confidence
  cluster drafted for this archetype. Confidence set at 0.88 (mean observation confidence
  ~0.87, +bonus for ≥3 consistent sources, moderated down from a raw ~0.95 to account for the
  real diversity in table-grid geometry across sources).
- **OPEN — table-grid geometry varies (not averaged):** single wide table (strategy-tatasteel
  p007, strategy-wipro-round-2 p007), two side-by-side tables (strategy-lodha p017/p018,
  strategy-renew-relead-8-0 p020), and 2x2 grids (test4 p008, strategy-flipkart-wired p009)
  all appear. Recorded as flexible content-volume variation per `flexible_rules` rather than
  three separate families, since the no-chart / chip-header treatment is identical across all
  three geometries — but the orchestrator should confirm this lumping is acceptable rather
  than a forced merge.
- **OPEN — strategy-wipro-round-2 p006 is a confirmed hybrid** (financial-projection primary
  0.75 / market-sizing secondary) whose left half is a framework-diagram-zone (qualitative
  growth matrix), not a table. Included here because its right-half quantitative core matches
  this family's table treatment, but the framework-diagram left half is not represented in
  this family's required section list — flagged for orchestrator awareness rather than
  resolved.
- **Consolidation of a former placeholder-corpus draft:** absorbs
  `spec.financial-projection.table-grid-annex.001` (src.test4, single-source, capped at 0.69)
  — the same no-chart 2x2 table-grid treatment, now corroborated by 12 additional decks. The
  orchestrator should deprecate the old spec with a pointer to this one.
- **No color token was generalized.** Header-chip hue is recorded per-deck in
  `token_overrides` rather than as one shared token, since at least 6 distinct hues are
  observed with no evidence of a cross-deck standard.

## Source gallery

- src.finance-hul-finace-finals-2024-watermarked, pages 8, 9 — paired organic/inorganic
  growth-model tables with red-to-green heat-map fill and circled-numeral annotations.
- src.finance-sud-life, page 9 — blue-revenue/red-cost two-column split, zero icons, zero charts.
- src.marketing-asian-paints-canvas-2020-3, page 12 — product-mix financials + timing
  comparison tables, rotated red side-tabs.
- src.others-renew-2, pages 10, 13, 14 — three consecutive all-table pages, deep-green chip
  system, explicit "no charts anywhere in the deck" family_hint.
- src.prod-analytics-makemytripyoungturks, page 8 — densest all-table instance observed.
- src.strategy-accenture-b-school-challenge-2023, page 6 — six tables/lists, zero charts.
- src.strategy-flipkart-wired-7-0-hr-track, page 9 — 2x2 cost-table grid + stat-ring-badge row.
- src.strategy-lodha, pages 17, 18 — consecutive pure-table P&L pages.
- src.strategy-rb, page 6 — P&L table + unclassified equation-chain diagram.
- src.strategy-renew-relead-8-0, page 20 — four tables + dashed executive-takeaway box.
- src.strategy-tatasteel, page 7 — explicit "native-table bias" family_hint, 3 stacked table bands.
- src.strategy-wipro-round-2, pages 6, 7 — hybrid framework+table page, and one giant
  Worst/Base/Best scenario table.
- src.test4, page 8 — formerly the sole source of `table-grid-annex`; now folded in as
  additional corroboration.
