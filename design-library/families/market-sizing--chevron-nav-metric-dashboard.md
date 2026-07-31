---
spec_id: spec.market-sizing.chevron-nav-metric-dashboard.001
spec_name: "Market Sizing — Chevron-Nav Metric Dashboard"
slide_archetype: market-sizing
design_family: chevron-nav-metric-dashboard
source_references:
  - source_id: src.marketing-asian-paints-canvas-2021
    pages: [2]
    note: "obs.marketing-asian-paints-canvas-2021.p002 — 12-section TAM dashboard, tri-color red/gold/navy nav."
  - source_id: src.marketing-drl-ac-dc
    pages: [6]
    note: "obs.marketing-drl-ac-dc.p006 — expansion-gap table + methodology/status/stat tri-band, no chart-zone at all."
  - source_id: src.others-renew
    pages: [2]
    note: "obs.others-renew.p002 — Ansoff 2x2 + 2 parallel target-market/outlook column pairs, dark-green nav."
  - source_id: src.strategy-ashok-leyland
    pages: [6, 7]
    note: "obs.strategy-ashok-leyland.p006/p007 — twin domestic/international TAM-buildup pages sharing a scope-toggle banner device; p007 carries a genuine blk.funnel-diagram.001 match."
  - source_id: src.strategy-lodha
    pages: [7]
    note: "obs.strategy-lodha.p007 — donut+stacked-bar age-profile pairs feeding a worked market-size range."
  - source_id: src.strategy-tatasteel
    pages: [3, 4]
    note: "obs.strategy-tatasteel.p003/p004 — same deck, adjacent pages; p004's own family_hint flags a full-bleed-lavender 'different sub-family register' vs p003's white-panel-on-purple-header treatment (see Synthesis decisions)."
  - source_id: src.test1
    pages: [1]
    note: "obs.test1.p001 — 5-tab nav, 3-country comparison cards with circled big-number stats and red-dashed focal-country emphasis; supersedes/absorbs the prior single-source spec.market-sizing.branded-country-comparison-tam.001 as a named variant within this broader family (see Synthesis decisions — OPEN)."
confidence: 0.68
status: review-required
visual_summary: >
  A chevron/pill deck-navigation strip anchors the top-band on every member of this cluster,
  followed by a dense, multi-zone dashboard combining an oversized-numeral stat cluster with
  some mix of chart-zone, table-style evidence-block, and framework-diagram-zone content —
  the exact mix and its zone geometry vary deck-to-deck (see content_fit_rules). Dashed-border
  or solid-color-chip zone grouping recurs across most members as the default way to chunk the
  dense composition. Brand color and specific grid shape are deck-owned (institutional
  overrides); the nav-strip + stat-cluster + dense-evidence-body grammar is the shared
  treatment.
use_cases:
  - "A market-sizing slide embedded inside a chevron-nav case-competition deck template, where the deck's own wayfinding chrome must carry through onto the sizing page"
  - "A dense, single-page TAM/SAM/demand-quantification argument that mixes at least two of {chart, table, framework diagram} as supporting evidence around a headline stat cluster"
canvas:
  aspect_ratio: "16:9"
  grid: "top-band nav strip (+ optional scope/title banner); dense multi-zone body (2-4 columns or stacked row-bands, deck-specific); optional bottom-strip footer (logos/team/source)"
  margins: "Tight, grid-aligned panels with thin rule or dashed borders separating zones; minimal whitespace (density recorded as 'dense' to 'very-dense' on every member)"
layout_zones:
  - zone_id: nav-strip
    position: "top-band"
    section_id: sec-nav-strip
  - zone_id: scope-title
    position: "top-band (below nav)"
    section_id: sec-scope-title
  - zone_id: key-message
    position: "top-band (below nav, alternate to scope-title)"
    section_id: sec-key-message
  - zone_id: stat-headline
    position: "top-band or left-column"
    section_id: sec-stat-cluster
  - zone_id: chart-body
    position: "center (variable columns)"
    section_id: sec-chart-evidence
  - zone_id: table-body
    position: "center (variable columns)"
    section_id: sec-table-evidence
  - zone_id: framework-body
    position: "center (variable columns)"
    section_id: sec-framework-diagram
  - zone_id: comparison-table
    position: "right-half or bottom-left"
    section_id: sec-comparison-table
  - zone_id: rationale-column
    position: "right-third or lower-third"
    section_id: sec-supporting-rationale
  - zone_id: footer-chrome
    position: "bottom-strip"
    section_id: sec-footer-chrome
  - zone_id: source-line
    position: "bottom-strip"
    section_id: sec-source-footnote
reading_flow: >
  Top nav strip first, then an optional scope/title or key-message banner, then a top-down /
  left-to-right sweep across the dense multi-zone body (stat cluster generally leads or anchors
  one column), converging on a bottom-strip of source footnotes, sponsor logos, or team
  attribution when present. Exact sweep direction is deck-specific (2-column, 3-column, or
  stacked-row-band grids all observed).
color_palette:
  note: "Brand color is deck-owned and varies across all 7 contributing decks (purple/lavender, dark-green/sage, navy/gold, red/gold/navy, purple/lavender-lavender). Do not treat any single hex below as canonical for this family — record per-deck as a token_overrides entry at retrieval time."
  example_purple: "#6B2FA0"
  example_green: "#1D6E3F"
  example_navy_gold: "#1F3B57"
typography:
  family: "Sans-serif throughout across all 7 decks; no serif observed"
  weight_contrast: "High — bold oversized stat numerals vs. regular body/caption text; bold white text on solid or dashed accent header chips"
iconography: "Flat or duotone denotative pictograms attached to stat/list items in most members (e.g. gold/olive duotone icons, flag thumbnails, circled-arrow bullets); 2 of 7 members (asian-paints-2021, lodha) are icon-sparse/table-and-chart-led instead"
chart_patterns:
  - "grouped/stacked vertical bar charts with inline or above-bar value labels (asian-paints-2021, others-renew, lodha, ashok-leyland growth chart, test1 country comparison)"
  - "donut/pie charts for share breakdowns (asian-paints-2021 segment donuts, lodha age-profile donuts, tatasteel material-share pie)"
  - "linear arrow-connected calculation-box chains for top-down TAM buildup, distinct from a tapering funnel shape (ashok-leyland p006)"
  - "true tapering funnel diagram for population-to-addressable narrowing (ashok-leyland p007 — genuine blk.funnel-diagram.001 match)"
section_archetypes:
  - section_id: sec-nav-strip
    section_name: "Deck chevron/pill navigation strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: market-sizing
    relative_position: "top-band"
    section_purpose: "Show this slide's position within the deck's named section sequence"
    expected_content_type: "5-10 chevron/rectangular tab segments, one highlighted"
    visual_priority: 4
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Present in all 9 contributing observations (9/9) — the single most consistent structural signal defining this family"
  - section_id: sec-scope-title
    section_name: "Plain topic / scope title"
    section_archetype: slide-title
    parent_slide_archetype: market-sizing
    relative_position: "top-band, below nav"
    section_purpose: "Label the slide's topic or domestic/international scope without a claim sentence"
    expected_content_type: "short bold heading, sometimes paired with a domestic-vs-international scope-toggle banner"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Observed in 3/9 (drl-ac-dc, both ashok-leyland pages); ashok-leyland additionally pairs this with a 2-way scope-toggle banner (blk.section-header-chip.001) distinguishing domestic vs. international coverage across its two-page pair — OPEN, see Synthesis decisions"
  - section_id: sec-key-message
    section_name: "Full-claim key-message banner"
    section_archetype: key-message-banner
    parent_slide_archetype: market-sizing
    relative_position: "top-band, below nav (alternate to sec-scope-title)"
    section_purpose: "State the slide's sizing claim as a complete so-what sentence rather than a bare topic label"
    expected_content_type: "one- to two-line bold claim sentence with an embedded figure"
    visual_priority: 1
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Observed in 4/9 (drl-ac-dc [mid-page arrow band, not top], ashok-leyland scope banners, test1) — this family does not converge on plain-label vs. full-claim header; both conventions recur across different decks (OPEN, see Synthesis decisions)"
  - section_id: sec-stat-cluster
    section_name: "Headline sizing stat cluster"
    section_archetype: stat-cluster
    parent_slide_archetype: market-sizing
    relative_position: "top-band or left-column"
    section_purpose: "Anchor the sizing argument with oversized headline currency/percentage/count figures"
    expected_content_type: "2-4 oversized bold figures, each with a short caption; sometimes a ring/circle-outlined variant (see block note)"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Present in 9/9 observations — the second universal structural signal alongside the nav strip"
      - "test1 uses a bold-numeral-inside-colored-ellipse treatment per country card; tatasteel p003 uses blk.stat-ring-badge.001 for exactly one figure (its other stat-cluster is plain, ring-less) — only a partial, not corpus-wide, match to the ring-badge block within this family"
  - section_id: sec-chart-evidence
    section_name: "Chart-led evidence panels"
    section_archetype: chart-zone
    parent_slide_archetype: market-sizing
    relative_position: "center (variable column count)"
    section_purpose: "Show trend/share/benchmark evidence via a real plotted chart (axes or plotted marks present)"
    expected_content_type: "bar, donut/pie, or area charts, native (not flattened) with value labels"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Present in 6/9 (asian-paints-2021, others-renew, ashok-leyland p006, lodha, tatasteel p003, test1); absent in drl-ac-dc, ashok-leyland p007, tatasteel p004 — those 3 instead lean on sec-table-evidence and/or sec-framework-diagram (see OPEN chart-led-vs-table-led note in Synthesis decisions)"
      - "Do not label a plain data grid as chart-zone — corpus-wide extraction repeatedly corrected this; a chart-zone requires real axes or plotted marks, not just a boxed matrix of values (confirmed by this cluster's own records rejecting blk.two-by-two-matrix.001 and chart-zone mislabels for plain category/value grids)"
  - section_id: sec-table-evidence
    section_name: "Table/list-led evidence panels"
    section_archetype: evidence-block
    parent_slide_archetype: market-sizing
    relative_position: "center (variable column count)"
    section_purpose: "Back the sizing claim with tabular, list, or checklist evidence rather than a plotted chart"
    expected_content_type: "data table, gap-highlighted table, or bulleted fact list"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Present in 6/9 (asian-paints-2021, drl-ac-dc, others-renew, ashok-leyland p007, lodha, tatasteel p004)"
  - section_id: sec-framework-diagram
    section_name: "Sizing framework/calculation diagram"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: market-sizing
    relative_position: "center (variable column count)"
    section_purpose: "Walk a top-down or bottom-up calculation, funnel, or positioning framework behind the sizing figure"
    expected_content_type: "arrow-linked calculation-box chain, tapering funnel, 2x2 matrix, or single-axis maturity spectrum — grammar varies by deck"
    visual_priority: 1
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.funnel-diagram.001", "blk.two-by-two-matrix.001"]
    section_specific_rules:
      - "Present in 6/9 (asian-paints-2021 x3, others-renew, ashok-leyland p006 & p007, tatasteel p003 & p004)"
      - "blk.funnel-diagram.001 is a GENUINE match only for ashok-leyland p007's 3-tier tapering population funnel (solid single-hue-per-tier construction, second corpus occurrence of the block per that record's own note)"
      - "REJECTED for blk.funnel-diagram.001: ashok-leyland p006's linear arrow-connected calculation-box chain (its own record explicitly notes 'no parametric diagram block forced' — it is a left-to-right chain, not a tapering shape); tatasteel p004's assumption/result/probability arrow chains (equal-sized boxes, no taper)"
      - "others-renew's Ansoff 2x2 is a genuine blk.two-by-two-matrix.001 match (conceptual, label-per-quadrant variant); tatasteel p003's maturity-spectrum bar was considered and REJECTED for blk.two-by-two-matrix.001 because it is a single-axis gradient with two pointer labels, not two independent axes forming four quadrants"
  - section_id: sec-comparison-table
    section_name: "Cross-entity or method comparison table"
    section_archetype: comparison-criterion-row
    parent_slide_archetype: market-sizing
    relative_position: "right-half or bottom-left"
    section_purpose: "Compare named entities, methods, or products against the sizing claim's criteria"
    expected_content_type: "criterion-by-criterion table, 2-5 rows"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Present in 3/9 (asian-paints-2021 x2, ashok-leyland p007, tatasteel p003)"
  - section_id: sec-supporting-rationale
    section_name: "Driver / process-note rationale"
    section_archetype: supporting-rationale
    parent_slide_archetype: market-sizing
    relative_position: "right-third or lower-third"
    section_purpose: "Explain the demand drivers or process notes underpinning the headline figure"
    expected_content_type: "short bulleted or numbered reason list"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Present in 2/9 (tatasteel p003 x2, test1)"
  - section_id: sec-footer-chrome
    section_name: "Logo / team-attribution footer"
    section_archetype: logo-strip
    parent_slide_archetype: market-sizing
    relative_position: "bottom-strip or scattered corners"
    section_purpose: "Deck-chrome branding: competitor logos, sponsor logo, or team/institution attribution"
    expected_content_type: "logo row (varies 3-7 logos) or team+institution+sponsor line"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.dual-logo-header.001"]
    section_specific_rules:
      - "Present in 5/9 in some form (others-renew x2 logo-strip, tatasteel p003 logo-strip, ashok-leyland p006/p007 team-attribution footer linked to blk.dual-logo-header.001)"
  - section_id: sec-source-footnote
    section_name: "Source citation line"
    section_archetype: source-footnote-strip
    parent_slide_archetype: market-sizing
    relative_position: "bottom-strip"
    section_purpose: "Cite the external data sources behind the sizing figures"
    expected_content_type: "small italic source line"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Present in 5/9 (asian-paints-2021, others-renew, lodha, tatasteel p003 & p004)"
block_schemas:
  - "blk.chevron-nav-strip.001"
  - "blk.section-header-chip.001"
  - "blk.dual-logo-header.001"
  - "blk.icon-label-list.001"
  - "blk.funnel-diagram.001"
  - "blk.two-by-two-matrix.001"
  - "blk.stat-ring-badge.001"
content_fit_rules:
  - "Fits a market-sizing argument that must live inside a deck-wide chevron-nav content-slide template — this family is defined primarily by that shared chrome, not by a single fixed evidence layout"
  - "Evidence body content_fit is genuinely flexible across THREE registers observed at roughly equal frequency: chart-led (6/9), table-led (6/9), and framework-diagram-led (6/9) — most members mix 2 of the 3, none use all 3, and no dominant combination emerged from this evidence set (see OPEN note in Synthesis decisions)"
  - "Stat-cluster count flexes from 2 (test1's per-country pair) to 6 (drl-ac-dc's paired count x $mn stats)"
replication_rules:
  - "Keep the chevron/pill deck-navigation strip at the top-band — this is the family's one universal, non-negotiable structural anchor (9/9 observations)"
  - "Keep an oversized-numeral stat cluster as the sizing argument's visual anchor, regardless of which evidence register (chart/table/diagram) fills the rest of the canvas"
  - "When a tapering funnel shape is used for population/demand narrowing, keep it a genuine single-hue-per-tier taper (blk.funnel-diagram.001 grammar) rather than a linear box chain or nested-circle device — those are different, non-interchangeable devices within this family's own evidence (see Synthesis decisions)"
flexible_rules:
  - "Brand color, header-chip color, and chart palette are deck-owned and may flex freely (7 different color systems observed across 7 decks) — treat as family-level token_overrides, never as a fixed shared palette"
  - "Presence/absence and position of a plain-label slide-title vs. full-claim key-message-banner both recur across different decks — either convention is acceptable"
  - "Footer chrome (logos, team-attribution, source-footnote) may be present or absent without breaking the family"
  - "Column count / grid shape (2-column, 3-column, or stacked row-bands) may flex per deck"
anti_patterns:
  - "Do not force blk.funnel-diagram.001 onto every tapering-looking market-sizing framework in this family — nested-circle TAM-SAM-SOM diagrams (seen in the sibling logo-header-dense-metric-dashboard family) and linear calculation-box chains (ashok-leyland p006) use a fundamentally different construction grammar and must not be relabeled as funnels"
  - "Do not treat a criterion-by-criterion comparison table as a chart-zone even when it sits beside real charts on the same slide — this corpus repeatedly needed that correction (ashok-leyland p007's 'Similar Solutions' table, corrected from pass-1's chart-zone mislabel)"
  - "Do not assume this family's color scheme is fixed — it is a structural/chrome family spanning 7 independently branded decks, not a single-brand template"
downstream_generation_notes: >
  This is the broadest and most heterogeneous of the four market-sizing families drafted from
  this corpus slice. It is offered as the smallest defensible grouping that keeps
  one-family-per-deck fragmentation from ballooning the family count, but its internal
  evidence-register diversity (chart-led / table-led / framework-diagram-led, roughly even
  thirds) is a genuine unresolved question, not a resolved cosmetic variation. The orchestrator
  should decide whether to (a) accept this family as-is with the flexible content_fit_rules
  above, or (b) split it further along the chart-led-vs-table-led axis flagged in the task
  brief, once more corroborating decks are ingested.
token_overrides:
  note: >
    No single token_overrides block applies — this family spans 7 independently branded
    decks (purple/lavender x3, dark forest green, navy/blue+gold, red/gold/navy, and a
    lavender-full-bleed sub-register within one of the purple decks). Per-deck brand should be
    captured as a per-retrieval override, not baked into this family spec.
---

## Visual description

Every member opens with a chevron or rectangular deck-navigation strip spanning the top-band,
sometimes paired with a plain scope/topic title and sometimes with a full-claim key-message
banner. Below that, an oversized-numeral stat cluster anchors the sizing argument — as a
top-band row, a left-column stack, or embedded per comparison-card. The rest of the canvas is
filled with some combination of real plotted charts, tabular/list evidence, and a
framework-diagram (arrow-chain calculation, tapering funnel, 2x2 matrix, or single-axis
spectrum), arranged in deck-specific 2-4 column grids or stacked row-bands. Dashed-border or
solid-color header-chip grouping recurs as the default way to chunk the dense composition.
A bottom-strip footer of source citations, competitor/sponsor logos, or team attribution closes
roughly half of the observed slides.

## When to use / when not

Use for a market-sizing slide that must sit inside a chevron-nav case-competition deck template
and can afford a dense, multi-zone dashboard combining a headline stat cluster with at least one
of {chart, table, framework diagram}. Do not use when the deck has no persistent nav-strip chrome
(see the `logo-header-dense-metric-dashboard` and `plain-appendix-demand-quantification` sibling
families for standalone-branded and unbranded-appendix registers respectively), and do not use
when the sizing argument is purely a cross-entity country/product comparison built around
repeated circled-stat comparison cards — that specific device (test1) is only partially
corroborated within this family and may warrant its own narrower family once more decks with the
same country-comparison-card device are ingested (see Synthesis decisions).

## Section composition

Universal (9/9): deck-navigation-tab, stat-cluster. Common but not universal (6/9 each,
non-exclusive): chart-zone, evidence-block (table/list), framework-diagram-zone — members
typically carry 2 of these 3 registers, never all 3, with no single combination dominating.
Occasional (2-4/9): plain slide-title OR full-claim key-message-banner (mutually alternate
header conventions), comparison-criterion-row, supporting-rationale, logo-strip/team-attribution
footer, source-footnote-strip. Ordering: nav strip always leads; stat-cluster and the
evidence/framework body follow in a deck-specific sweep; footer chrome, when present, trails at
the bottom.

## Synthesis decisions

- **OPEN — chart-led vs. table-led vs. framework-diagram-led (not resolved, not averaged):**
  Per this task's own steer, table-led vs. chart-led is a plausible family axis for sizing
  content. Within this cluster, 6/9 members are chart-led, 6/9 are table/list-led, and 6/9 use a
  framework diagram, with substantial overlap and no clean partition. Three members (drl-ac-dc,
  ashok-leyland p007, tatasteel p004) have ZERO chart-zone at all. Rather than force a split on
  incomplete evidence, this family keeps all three registers as flexible content_fit_rules and
  flags the open question for the orchestrator: should this become 2-3 narrower families once
  more decks are ingested?
- **OPEN — header convention (title vs. claim), not averaged:** 3/9 members use a bare
  slide-title; 4/9 use a full-claim key-message-banner; 2/9 (asian-paints-2021, others-renew)
  use neither as a distinct top-band element. Both readings are kept as alternate optional
  sections rather than picking one as canonical.
- **OPEN — test1's country-comparison-card device, not merged away:** test1 (formerly the sole
  member of `spec.market-sizing.branded-country-comparison-tam.001`) contributes a distinctive
  repeated-card device (3 country cards, each pairing a chart with a circled big-number stat,
  one card singled out with a red dashed border) that does NOT recur in any other member of this
  cluster. It is retained here because test1 shares this family's universal signals (nav strip +
  stat cluster + chart evidence), but the orchestrator should weigh whether the
  country-comparison-card device is distinctive enough to warrant re-splitting test1 into its
  own narrow family once a second country-comparison deck is ingested — this draft does not
  silently absorb the old spec's specificity, it flags the merge as provisional.
- **OPEN — tatasteel intra-deck background-fill conflict, not averaged:** tatasteel p004's own
  extraction record explicitly flags its full-bleed solid-lavender background as "a different
  sub-family register" from p003's white-panel-on-purple-header treatment, despite both pages
  sharing the same nav strip, dashed-border sub-boxes, and stat-cluster grammar. Both readings
  are kept; not resolved by picking one as the deck's "true" background.
- **Ashok-leyland's scope-toggle twin-page device:** p006 (domestic) and p007 (international)
  share an unusual 2-way scope-toggle banner not observed in any other member — recorded as an
  optional section rather than spun into its own single-deck family, since it does not
  contradict any other member's evidence, it simply adds one.
- Confidence set to 0.68 (review-required) despite 7 corroborating decks: the base mean of
  contributing observation confidences is ~0.82, but the multiple unresolved OPEN structural
  questions above (not merely cosmetic color differences) pull this below the mean rather than
  earning the rubric's ≥3-source bonus. The orchestrator should revisit once the chart/table/
  framework-diagram split question is resolved one way or the other.
- Confirmed NOT merged with `logo-header-dense-metric-dashboard` (no persistent nav-strip chrome
  there) or `plain-appendix-demand-quantification` (unbranded, no nav strip, native/unedited
  chart-tool styling there) — those remain structurally distinct on the nav-strip signal alone.

## Source gallery

- src.marketing-asian-paints-canvas-2021, page 2 (obs.marketing-asian-paints-canvas-2021.p002)
- src.marketing-drl-ac-dc, page 6 (obs.marketing-drl-ac-dc.p006)
- src.others-renew, page 2 (obs.others-renew.p002)
- src.strategy-ashok-leyland, pages 6-7 (obs.strategy-ashok-leyland.p006, p007)
- src.strategy-lodha, page 7 (obs.strategy-lodha.p007)
- src.strategy-tatasteel, pages 3-4 (obs.strategy-tatasteel.p003, p004)
- src.test1, page 1 (obs.test1.p001) — formerly the sole source of `branded-country-comparison-tam`
