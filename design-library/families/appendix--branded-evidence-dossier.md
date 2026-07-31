---
spec_id: spec.appendix.branded-evidence-dossier.001
spec_name: "Appendix — Branded Evidence Dossier"
slide_archetype: appendix
design_family: branded-evidence-dossier
source_references:
  - source_id: src.finance-icici-submission
    pages: [7]
    note: >-
      obs.finance-icici-submission.p007 — "Appendix I: Demand that ICICI Neobank can
      cater" — navy-styled title, ICICI + competition-badge logos retained, native
      debt-demand table + bell-curve chart with threshold annotation.
  - source_id: src.finance-idfc-fame-2024
    pages: [11, 12, 13]
    note: >-
      obs.finance-idfc-fame-2024.p011/p012/p013 — 3-page "APPENDIX (n/4)" run on the
      deck's own crimson/maroon banner (identical chrome to body slides); native
      donut/bar research charts, a bank-share bar chart with logo row-labels, and a
      framework-diagram + implementation-step process band.
  - source_id: src.marketing-asian-paints-canvas-2021
    pages: [9]
    note: >-
      obs.marketing-asian-paints-canvas-2021.p009 — full-width red "Appendix – Survey
      Responses" banner (same treatment as the deck's key-message-banners), paired
      survey bar charts + a transparent-formula marketing-cost table.
  - source_id: src.marketing-asian-paints-canvas-2022-submission
    pages: [5]
    note: >-
      obs.marketing-asian-paints-canvas-2022-submission.p005 — "Analysis of Home
      Depot (Appendix)" purple deck-matching title over a 2x2 grid of imported
      (Statista-style) competitor charts with a recurring highlight-star annotation.
  - source_id: src.marketing-asian-paints-canvas-2024
    pages: [25, 26]
    note: >-
      obs.marketing-asian-paints-canvas-2024.p025/p026 — "APPENDIX 3/4" and "APPENDIX
      4/4", full-bleed orange-red banner + matching canvas border on both, a 3-circle
      Venn framework and a 5x7 heatmap matrix.
  - source_id: src.others-rb-global-challenge
    pages: [18, 19, 20]
    note: >-
      obs.others-rb-global-challenge.p018/p019/p020 — "APPENDIX - I/II/III" on the
      identical magenta/purple gradient banner used for the deck's own main-title
      chrome (explicitly confirmed reused verbatim, not a reduced-care variant);
      dense financial workings tables + dashed insight-card side notes.
  - source_id: src.prod-analytics-big-basket-now-2024
    pages: [10]
    note: >-
      obs.prod-analytics-big-basket-now-2024.p010 — "Appendix - 1" title in the
      deck's own rounded display font over a single Fermi/guesstimate calculation
      tree; sparser than its siblings but title chrome is deck-matching, not reduced.
  - source_id: src.strategy-ab-inbev
    pages: [13, 14, 15, 16]
    note: >-
      obs.strategy-ab-inbev.p013-p016 — 4-page "APPENDIX (n/4)" run, identical red
      title banner across all 4 pages; cost tables, stat-cluster totals, a 2x2
      growth-share matrix, a persona-card testimonial table, and flat stat tiles.
  - source_id: src.strategy-avalon-suntzu
    pages: [18, 19, 20, 21, 22, 23]
    note: >-
      obs.strategy-avalon-suntzu.p018-p023 — "APPENDIX A" through "APPENDIX F", the
      single most consistent chrome run observed (identical red banner + Avalon logo
      on all 6 pages regardless of content type), spanning tables, a 3D bubble chart,
      phase columns, an issue-tree, a process+pie combination, and a pie-pair.
  - source_id: src.strategy-tvs
    pages: [4, 5]
    note: >-
      obs.strategy-tvs.p004/p005 — "Appendix 1.1/1.2" and "Appendix 2", steel-blue/
      navy banners matching the deck's own title-banner grammar, TVS Credit logo
      retained; native percentage tables and a genuine 2x2 segmentation matrix.
confidence: 0.83
status: usable
visual_summary: >
  A full-width (or two-tier) title banner, built from the exact same color, gradient,
  logo, and typography the deck uses for its own body-slide titles, is carried onto
  the appendix run unchanged -- only the label text ("Appendix", "APPENDIX (n/N)",
  "APPENDIX A/B/C...") and a topic subtitle change. Beneath that fully-branded
  banner, the page carries genuinely dense, natively-authored backup content --
  tables, charts, framework diagrams, stat tiles, maps, or a persona/testimonial
  table -- built in the deck's own tool rather than pasted from outside. This is
  the archetype's "brand held constant, content flexes" register: 10 decks confirm
  that dropping design care in the appendix does not necessarily mean dropping the
  brand chrome, contradicting a reduced-care-by-default assumption.
use_cases:
  - "Multi-page backup runs (Appendix 1/4, Appendix A-F) where the deck wants every backup page to still read as unmistakably 'this deck', not a foreign insert."
  - "Presenting the detailed math, research charts, or frameworks behind a claim already made in the main body, while preserving reviewer confidence that the material was produced in-house."
  - "Decks whose main-body title banner is itself a strong, simple, reusable device (solid-color or gradient full-width bar) that costs nothing extra to repeat on backup pages."
canvas:
  aspect_ratio: "16:9"
  margins: "Thin outer margin below the banner; evidence content fills most of the remaining canvas with little decorative whitespace."
layout_zones:
  - zone_id: zone-banner
    position: top-band
    approx_size: "100% x 8-16%"
    section_id: sec-branded-title
  - zone_id: zone-logo
    position: "top-right, or top-left/top-right corner pair"
    approx_size: "small, corner-anchored"
    section_id: sec-logo-chrome
  - zone_id: zone-primary-evidence
    position: "center, full-bleed, or left-two-thirds"
    approx_size: "~60-100% width x 60-85% height"
    section_id: sec-native-evidence
  - zone_id: zone-secondary-evidence
    position: "right-third, or bottom-strip"
    approx_size: "~25-40% width/height"
    section_id: sec-secondary-evidence
  - zone_id: zone-footnote
    position: bottom-strip
    approx_size: small
    section_id: sec-source-footnote
reading_flow: >
  Banner first (both as brand confirmation and topic label), then top-to-bottom or
  left-to-right through the dominant native evidence zone(s); a secondary panel
  (companion chart, insight card, or stat column), where present, is read as a
  parallel or drill-down reference rather than a strict next step.
color_palette:
  banner: >
    Identical to the deck's own body-slide title-banner color/gradient (crimson,
    magenta-purple gradient, red, orange-red, steel-blue, navy, purple) -- a
    family-level, deck-specific override, never a shared token.
  evidence_chrome: "Functional header/total-row colors (navy, purple, gold, green) generally reused verbatim from the deck's other data tables and charts."
typography:
  banner_text: "Bold white (or brand-contrast) caps, matching the deck's own body-title type exactly."
  body: "Plain sans-serif table/chart labels; no italics or accent color beyond functional header rows."
iconography: "Sparse to none; where present (star highlight, checkmark, chemical-structure glyph) it is functional annotation, not the deck's decorative icon set."
chart_patterns:
  - "native bar / pie / donut / stacked-column / 3D-bubble charts, deck or default-Office palette"
  - "2x2 conceptual matrices (blk.two-by-two-matrix.001) and issue-tree/decision diagrams (blk.issue-tree.001)"
  - "Fermi/guesstimate calculation trees and framework-diagram funnels"
  - "flat color-block stat tiles and persona/testimonial tables"
section_archetypes:
  - section_id: sec-branded-title
    section_name: "Deck-matching appendix banner"
    section_archetype: slide-title
    parent_slide_archetype: appendix
    relative_position: top-band
    section_purpose: "Labels the page as backup material and its specific topic, using the exact same visual grammar as the deck's own body-slide titles so the appendix reads as continuous with the main narrative."
    expected_content_type: "full-width or two-tier banner: 'Appendix', 'APPENDIX (n/N)', or 'APPENDIX A-F' plus a topic subtitle"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.section-header-chip.001"]
    section_specific_rules:
      - "Never a reduced/plain-text variant within this family by definition -- if the title drops to bare black text, the page belongs in stripped-chrome-workings instead."
      - "Two-tier construction (running section tag + page-specific subtitle) observed in finance-idfc-fame-2024 and others-rb-global-challenge; single-tier in the remaining 8 decks -- both are typical, not a defect."
  - section_id: sec-logo-chrome
    section_name: "Retained brand/sponsor logo"
    section_archetype: logo-strip
    parent_slide_archetype: appendix
    relative_position: "top-left / top-right corner, or corner pair"
    section_purpose: "Confirms the appendix page still belongs to the same deck/competition identity as the body slides."
    expected_content_type: "1-2 small logo marks, fixed corner position"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.dual-logo-header.001"]
    section_specific_rules:
      - "Present in 6 of 10 member decks (icici, avalon-suntzu, tvs, big-basket-now, rb-global-challenge via footer lockup); absent as a separate zone in others where the banner itself is the only branding cue."
  - section_id: sec-native-evidence
    section_name: "Primary native evidence zone"
    section_archetype: evidence-block
    parent_slide_archetype: appendix
    relative_position: "center, full-bleed, or left-two-thirds"
    section_purpose: "Carries the dense backup detail -- a table, chart, or diagram built in the deck's own authoring tool -- that substantiates a claim made earlier."
    expected_content_type: "multi-row/column data table, native chart (bar/pie/donut/stacked/3D-bubble), framework/process diagram, calculation tree, or stat-tile row"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Content TYPE is the family's single most flexible dimension: tables (icici, idfc, ab-inbev, tvs), charts (canvas-2021, canvas-2022, rb-global-challenge), framework diagrams (idfc p013, avalon p021-023), stat tiles (ab-inbev p013/p015), and a persona/testimonial table (ab-inbev p016) are all attested as the dominant evidence type in different members -- treat section_archetype value here as a stand-in for 'whichever native evidence type the content calls for', not a fixed chart-vs-table choice."
      - "Consistently native/editable in every member -- no pasted external screenshots as the DOMINANT content (contrast pasted-screenshot-run); a single embedded screenshot alongside otherwise-native content, as in ab-inbev.p015's one news-article panel, does not disqualify a page from this family."
  - section_id: sec-secondary-evidence
    section_name: "Companion chart, diagram, or side-note panel"
    section_archetype: chart-zone
    parent_slide_archetype: appendix
    relative_position: "right-third, or bottom-strip"
    section_purpose: "Supplies a second, related evidence panel (a companion chart, framework diagram, insight-card side note, or stat column) alongside the primary zone."
    expected_content_type: "second chart/diagram, dashed insight-card note, or stacked stat-tile column"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Present in roughly half of members (idfc p013 two-diagram split, ab-inbev p014/p016 multi-panel pages, avalon p022 process+pie, rb-global-challenge dashed insight-card, icici's annotation+assumption pair); absent where a single evidence zone fills the canvas (canvas-2021, canvas-2024, big-basket-now)."
  - section_id: sec-source-footnote
    section_name: "Source citation strip"
    section_archetype: source-footnote-strip
    parent_slide_archetype: appendix
    relative_position: bottom-strip
    section_purpose: "Attributes the data source for the evidence above."
    expected_content_type: "small citation line, optionally with a report/source name"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Present in finance-idfc-fame-2024.p011, strategy-ab-inbev.p015; absent in most other members."
block_schemas:
  - "blk.section-header-chip.001"
  - "blk.dual-logo-header.001"
  - "blk.two-by-two-matrix.001"
  - "blk.issue-tree.001"
  - "blk.pin-marker-map.001"
content_fit_rules:
  - "Fits any dense, natively-authored backup content (table, chart, diagram, stat row, persona table) for a deck whose own body-slide title banner is a simple, cheap-to-repeat device (solid color or gradient bar)."
  - "Content-zone TYPE flexes completely with what the backup material actually is -- do not treat any single evidence type (table vs chart vs diagram) as canonical for this family."
  - "Tolerates 1-2 evidence panels per page; the 2-panel (primary + companion) split appears in roughly half of the 24 sampled pages."
replication_rules:
  - "Reuse the deck's own body-slide title-banner color, gradient, logo lockup, and type treatment verbatim on every appendix page -- do not invent a separate, lower-key 'appendix' banner style."
  - "Keep all evidence content native/editable (real tables, real chart objects, real shapes) -- pasting a flattened screenshot as the DOMINANT content moves a page into pasted-screenshot-run instead."
  - "When running a numbered or lettered sequence (Appendix 1/4, Appendix A-F), keep the banner pixel-identical across every page in the run and vary only the number/letter and topic subtitle."
flexible_rules:
  - "Number of evidence panels (one full-bleed zone vs. a primary+companion split) may flex; both are commonly attested."
  - "A corner logo/sponsor lockup may be present or absent depending on whether the deck carries one on its body slides at all."
  - "Secondary content-specific archetype tags (process, roadmap, comparison, market-sizing) are expected and normal within this family -- the banner-chrome consistency is the defining trait, not narrative purpose; do not treat a content-specific secondary tag as evidence the page belongs elsewhere."
anti_patterns:
  - "Do not drop the banner to plain/reduced text while keeping this family's label -- that reduced-chrome register belongs to stripped-chrome-workings, a distinct family axis, not a cosmetic variant of this one."
  - "Do not treat a page whose DOMINANT content is a pasted external screenshot as a member here just because its title banner is branded -- see pasted-screenshot-run and the prod-analytics-winzoboss5-national-2 OPEN note below."
  - "Do not force every member's native evidence into one chart type; the family's cohesion is chrome-retention, not a specific chart/table choice."
downstream_generation_notes: >
  Generation should pull the banner treatment directly from whatever title-banner
  family a target deck has already selected for its body slides, and repeat it
  verbatim across the appendix run -- the appendix banner is not an independent
  design decision. The evidence zone(s) beneath it should be generated as native,
  editable shapes/tables/charts matching whatever content type the backup material
  actually requires.
token_overrides:
  note: >
    Banner color/gradient and logo lockup are deck-specific brand values pulled
    directly from each source's own body-slide title-banner family -- score as a
    family-level override keyed to that title-banner family, never as a shared
    token.
---

## Visual description

Every one of the 24 sampled pages across 10 decks opens with a title banner that is
pixel- or near-pixel-identical to the deck's own body-slide title treatment -- the
same fill color or gradient, the same bold-caps type, the same logo lockup -- with
only the label text changed to an appendix marker ("Appendix", "APPENDIX (2/4)",
"APPENDIX C") plus a topic subtitle. Beneath that banner, the canvas is given over
almost entirely to dense, natively-authored evidence: multi-column data tables
(icici, idfc, ab-inbev, tvs, rb-global-challenge), native charts and 3D-rendered
bubble plots (avalon-suntzu, canvas-2021), framework/process diagrams and issue
trees (idfc p013, avalon p021-023), flat color-block stat tiles (ab-inbev), a
persona/testimonial table (ab-inbev p016), or a Fermi-style calculation tree
(big-basket-now). Roughly half of the sampled pages pair a dominant evidence zone
with a smaller companion chart, diagram, or dashed insight-card side note. Chrome
retention is total and consistent; content type is the one dimension that varies
freely from page to page and deck to deck.

## When to use / when not

Use when a deck's own body-slide title banner is a simple, brand-carrying device
(a solid-color or gradient full-width bar, optionally with a corner logo) that
costs nothing to repeat verbatim on backup pages, and the deck wants every
appendix page to still read unmistakably as "this deck" rather than a dropped-care
insert. Do not use when the deck deliberately (or inconsistently) strips its own
banner chrome on backup pages -- see `stripped-chrome-workings`; do not use when
the dominant content is a pasted external screenshot rather than native evidence --
see `pasted-screenshot-run`; do not use for a content-free transition beat -- see
the existing `branded-section-divider` family.

## Section composition

Required across effectively all 24 members: a deck-matching title banner
(`slide-title`) and at least one native evidence zone (`evidence-block`, standing
in for whichever content type -- table, chart, diagram, stat row, persona table --
the backup material actually needs). Optional and roughly evenly split: a
companion/secondary evidence panel (present in ~12 of 24 members) and a corner
logo lockup (present in 6 of 10 decks). Optional and rare: a source-footnote strip
(2 of 10 decks).

Typical order: banner -> primary evidence zone -> optional companion panel ->
optional source footnote.

## Synthesis decisions

- **OPEN — prod-analytics-winzoboss5-national-2.p014 sits on the family
  boundary.** This page keeps the deck's full indigo/gold chrome (institute+sponsor
  logos, gold "Appendix:" heading, navy header bands) -- a strong match for this
  family's chrome-retention criterion -- but its dominant content is 6 pasted
  spreadsheet/pivot-table SCREENSHOTS, not native tables. It is drafted here as a
  boundary case rather than folded silently into either family: chrome-retention
  argues for `branded-evidence-dossier`, dominant-content-type argues for
  `pasted-screenshot-run`. Recorded under that second family's source list as well
  (see `appendix--pasted-screenshot-run.md`); the orchestrator should decide
  whether family membership is keyed to chrome or to content-type when the two
  disagree, since this is the one member where they do.
- **OPEN — this cluster substantially overlaps the existing
  `spec.appendix.native-styled-data-table.001`.** That spec (3 decks, 7
  observations, all from the `test*` placeholder sources) already notes styling
  "ranges from fully retained deck chrome ... down to almost entirely stripped."
  This new 10-deck, 24-observation batch shows that full retention and full
  stripping are not two ends of one soft gradient but two distinct, independently
  well-evidenced treatments (this family vs. `stripped-chrome-workings`), per the
  task brief's explicit steer that progressive chrome-stripping is "likely a
  family axis, not noise." The orchestrator may want to deprecate or narrow
  `native-styled-data-table` in favor of these two better-evidenced successors
  rather than keep three overlapping families active.
- Content-type diversity within the required evidence zone (table vs. chart vs.
  diagram vs. stat-tile vs. persona table) is real and wide, but is treated as a
  flexible dimension rather than a cohesion problem, because the chrome-retention
  trait that actually defines this family is close to 100% consistent across all
  24 sampled pages -- the strongest single-axis consistency found anywhere in the
  appendix archetype's evidence set.
- Confidence (0.83, usable): mean of 24 contributing observation confidences is
  approximately 0.89; adjusted down for the content-type heterogeneity noted above
  and the one open chrome-vs-content boundary case (winzoboss5-national-2), but
  kept well above the review-required threshold given corroboration across 10
  independent decks -- the largest deck count of any newly-drafted appendix family
  in this batch.

## Source gallery

- src.finance-icici-submission, page 7 — neobank demand table + bell-curve chart, navy title, ICICI + badge logos.
- src.finance-idfc-fame-2024, pages 11-13 — 3-page "APPENDIX (n/4)" run, crimson banner, survey donuts, bank-share bar chart, integration framework + NETC diagram.
- src.marketing-asian-paints-canvas-2021, page 9 — red "Appendix – Survey Responses" banner, paired bar charts + transparent-formula cost table.
- src.marketing-asian-paints-canvas-2022-submission, page 5 — purple "Analysis of Home Depot (Appendix)" title, 2x2 imported chart grid.
- src.marketing-asian-paints-canvas-2024, pages 25-26 — orange-red "APPENDIX 3/4"/"4/4" banners, Venn framework + heatmap matrix.
- src.others-rb-global-challenge, pages 18-20 — "APPENDIX - I/II/III" on the deck's own gradient banner, financial workings tables + dashed insight cards.
- src.prod-analytics-big-basket-now-2024, page 10 — "Appendix - 1" title, Fermi calculation tree.
- src.strategy-ab-inbev, pages 13-16 — 4-page "APPENDIX (n/4)" run, red banner, cost table, multi-panel research charts, 2x2 growth matrix, persona testimonial table.
- src.strategy-avalon-suntzu, pages 18-23 — "APPENDIX A-F", identical red banner + Avalon logo across all 6 pages, tables/3D bubble chart/phase columns/issue-tree/process+pie/pie-pair.
- src.strategy-tvs, pages 4-5 — "Appendix 1.1/1.2"/"2", steel-blue/navy banners, TVS logo, percentage tables + genuine 2x2 segmentation matrix.
