---
spec_id: spec.recommendation.multi-panel-grid.001
spec_name: "Multi-Panel Recommendation Grid"
slide_archetype: recommendation
design_family: multi-panel-grid
source_references:
  - source_id: src.finance-exchequer-iima-netmeds
    pages: [60]
    note: "2x2 ERRC (Eliminate/Raise/Reduce/Create) grid of 4 matched panels -- the cleanest grid-geometry example."
  - source_id: src.finance-hdfc-life-aspire
    pages: [8, 9]
    note: "p008 is a 2x2 grid (chart quadrant + 3 strategy panels); p009 is 2 panels interspersed with rationale/evidence rather than a clean side-by-side split."
  - source_id: src.marketing-airtelicreate
    pages: [6]
    note: "3 panels arranged around a large central 2x2 framework diagram, not side-by-side or grid -- a third geometry variant."
  - source_id: src.marketing-asian-paints-canvas-2018
    pages: [3]
    note: "2 side-by-side panels (short-term / long-term), each itself dense with nested sub-panels, logos and a diagram."
  - source_id: src.marketing-asian-paints-canvas-2020
    pages: [4, 6]
    note: "p004 and p006 both pair a short/medium-term panel with a long-term context->action->impact panel -- consistent 2-panel horizon-split pattern within this one deck."
  - source_id: src.others-renew
    pages: [6]
    note: "Cleanest 2-panel side-by-side split: no evidence/chart at all, just two matched goal+action panels."
  - source_id: src.marketing-rebel-foods
    pages: [5]
    note: "2 panels plus one evidence-block."
  - source_id: src.strategy-sunpharma
    pages: [6]
    note: "3 recommendation-panels embedded in an otherwise dense evidence/framework/mockup body -- a hybrid case, denser than the rest of this family."
  - source_id: src.strategy-lodha
    pages: [9]
    note: "Structurally different: ONE top-level recommendation-panel section that itself contains an internal 2x3 grid of 6 amenity sub-panels, plus a Gantt band. Grid geometry achieved inside a single section rather than via multiple top-level sections -- see Synthesis decisions."
confidence: 0.73
status: usable
visual_summary: >
  The recommendation is carried by 2-4 (one member: 6, nested) parallel, visually matched
  `recommendation-panel` blocks rather than by a single embedded panel or by pure prose
  argument. Each panel is a self-contained option, time-horizon, or strategic aim, usually
  with its own header chip/bar and a short internal bullet/icon list. Supporting evidence
  (a chart, a framework diagram, a logo strip) is present in about half the members but is
  always secondary to the panels, never the dominant element. The panels' geometric
  arrangement is NOT consistent across members -- see the OPEN conflict below -- and this
  is the family's central unresolved question.
use_cases:
  - "Presenting 2 parallel strategic options (e.g. short-term vs. long-term, medium-term
     vs. long-term) as matched boxed panels."
  - "A 4-Action (ERRC) or similar MECE framework rendered as a 2x2 grid of labeled
     recommendation panels."
  - "3+ matched strategic aims or channel-strategies shown as parallel panels, optionally
     flanking or surrounding a central supporting diagram."
canvas:
  aspect_ratio: "16:9"
  margins: "Deck-specific chrome (nav strip, logo, footer) frames the panel grid in most members; the panel grid itself typically fills 60-90% of body height."
layout_zones:
  - zone_id: zone-nav
    position: top-band
    approx_size: "full-width, thin"
    section_id: sec-nav
  - zone_id: zone-header
    position: top-band
    approx_size: "full-width"
    section_id: sec-header
  - zone_id: zone-panel-grid
    position: center
    approx_size: "60-90% of body"
    section_id: sec-panel-grid
  - zone_id: zone-support
    position: "flanking or beneath the panel grid"
    approx_size: "variable"
    section_id: sec-support-evidence
reading_flow: >
  Header claim first, then across the panel grid -- left-to-right for side-by-side duos,
  reading-order (top-left, top-right, bottom-left, bottom-right) for 2x2 grids, or
  left-panel / center-diagram / right-panel for the 3-flanking-a-diagram variant. Flanking
  support evidence (chart/logo) is read last where present.
color_palette:
  note: >
    Deck-specific. Panel header devices seen: solid pill/chip header (finance-exchequer-iima-netmeds,
    marketing-airtelicreate), dashed-border rounded panel with an overlapping pill or solid-bar
    title label (finance-hdfc-life-aspire), plain bold all-caps panel title with no chip
    (marketing-asian-paints-canvas-2020), dark-green header chip (others-renew). Record per
    deck under token_overrides.
typography:
  header: "Bold panel-title device (chip, pill, solid bar, or plain all-caps text depending on deck) -- consistent within a deck, inconsistent across decks."
  body: "Bold goal/lead sentence followed by regular-weight bulleted or numbered action items within each panel; icon-per-item is common but not universal."
iconography: "Flat duotone/line icons attached one-per-action-item in most members (others-renew, marketing-asian-paints-canvas-2018); finance-exchequer-iima-netmeds uses square bullet markers with no icons instead."
chart_patterns:
  - "Supporting revenue/mix bar chart flanking the panel grid (marketing-asian-paints-canvas-2018, finance-hdfc-life-aspire p008)"
  - "2x2 competitive/targeting positioning diagram as the visual anchor the panels flank (marketing-airtelicreate)"
section_archetypes:
  - section_id: sec-nav
    section_name: "Deck navigation strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: recommendation
    relative_position: top-band
    section_purpose: "Deck wayfinding chrome, present on about half the members."
    expected_content_type: "chevron/tab strip"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
  - section_id: sec-header
    section_name: "Header claim"
    section_archetype: key-message-banner
    parent_slide_archetype: recommendation
    relative_position: top-band
    section_purpose: "States the overarching recommendation/topic the panel grid then details, when present."
    expected_content_type: "short topic label or one-sentence claim"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Absent entirely on `others-renew` p006 -- the panel grid follows the nav strip directly with no intervening claim."
  - section_id: sec-panel-grid
    section_name: "Matched recommendation panels"
    section_archetype: recommendation-panel
    parent_slide_archetype: recommendation
    relative_position: center
    section_purpose: "Each panel states one parallel option, time-horizon, or strategic aim as a self-contained boxed unit."
    expected_content_type: "2-4 (one case: 6, nested) matched panels, each with a header device (chip/pill/bar/plain-bold) + goal sentence + bulleted/numbered/icon-paired action list"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.icon-label-list.001", "blk.section-header-chip.001"]
    section_specific_rules:
      - "OPEN CONFLICT -- panel geometry is not settled: side-by-side duo (others-renew p6, marketing-asian-paints-canvas-2018 p3, marketing-asian-paints-canvas-2020 p4/p6, marketing-rebel-foods p5), 2x2 grid (finance-exchequer-iima-netmeds p60, finance-hdfc-life-aspire p8), 3 panels flanking a central diagram (marketing-airtelicreate p6), 3 panels within an otherwise dense body (strategy-sunpharma p6), and one case (strategy-lodha p9) where a SINGLE top-level recommendation-panel section wraps an internal 6-panel sub-grid rather than exposing 6 separate top-level sections. Not resolved -- see Synthesis decisions."
  - section_id: sec-support-evidence
    section_name: "Flanking supporting evidence"
    section_archetype: evidence-block
    parent_slide_archetype: recommendation
    relative_position: "flanking or beneath the panel grid"
    section_purpose: "Optional chart, diagram, or logo strip backing the panel grid without displacing it as the focal element."
    expected_content_type: "chart-zone, framework-diagram-zone, or logo-strip"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-variable
block_schemas:
  - "blk.icon-label-list.001"
  - "blk.section-header-chip.001"
  - "blk.two-by-two-matrix.001"
content_fit_rules:
  - "Fits 2-4 genuinely parallel options/horizons/aims that can each be described in a short goal sentence plus 2-4 action items."
  - "Does not fit a single dominant recommendation (that belongs in argument-chassis) or content that needs more than ~4 top-level parallel panels without nesting (strategy-lodha p9's 6-panel case required internal nesting inside one section, not a clean 6-panel top-level grid)."
replication_rules:
  - "2 or more visually matched recommendation-panel blocks, sharing one header-device convention within a given instance, is the one constant across all members."
  - "Panels are always the visual_priority=1 focal element -- supporting evidence never outweighs them."
flexible_rules:
  - "Panel count (2-4, or nested 6) and geometric arrangement (duo / 2x2 grid / N-flanking-a-diagram) flex per instance -- treat as an open per-slide choice, not a family default."
  - "Presence of flanking chart/diagram/logo-strip evidence is optional."
  - "Panel header device (chip/pill/solid-bar/plain-bold-text) is a token_overrides-level choice."
anti_patterns:
  - "Do not assume a specific panel count or arrangement (duo vs. grid vs. flanking) is standard for this family -- the corpus shows all three with no majority large enough to declare a default."
  - "Do not let flanking evidence (chart/diagram/logo) grow to dominate the slide -- once evidence out-weighs the panels visually, the slide belongs in argument-chassis instead."
downstream_generation_notes: >
  A generator targeting this family needs a panel-count and panel-arrangement parameter
  exposed explicitly (duo / 2x2-grid / N-flanking-a-diagram / nested-grid-in-one-section)
  rather than a single fixed template, because the corpus does not support one geometry as
  standard.
token_overrides:
  note: >
    Panel header device varies by deck: solid teal pill (finance-exchequer-iima-netmeds),
    dashed-border panel with overlapping pill/bar label (finance-hdfc-life-aspire), dark-red/
    rose banner with bold white caps (marketing-airtelicreate), dark-green header chip
    (others-renew), navy panel headers with teal accents (marketing-asian-paints-canvas-2018),
    two-tone purple+orange all-caps titles (marketing-asian-paints-canvas-2020). Record per
    deck at the point of use.
---

## Visual description

Two to four (occasionally six, nested within one section) visually matched
recommendation-panel blocks carry the slide's argument, each stating one parallel
option/horizon/aim as a self-contained bordered or chip-headed unit with its own short
goal statement and bulleted or icon-paired action list. Geometric arrangement varies
sharply across members: a clean side-by-side duo split down the middle of the canvas
(`others-renew` p6, `marketing-asian-paints-canvas-2018` p3), a 2x2 grid of 4 matched
panels (`finance-exchequer-iima-netmeds` p60's ERRC framework, `finance-hdfc-life-aspire`
p8's channel-strategy grid), 3 panels arranged around a large central 2x2 positioning
diagram (`marketing-airtelicreate` p6), or a single wrapping section containing an
internal 2-row x 3-column sub-grid of 6 amenity panels (`strategy-lodha` p9). Supporting
evidence -- a bar chart, a logo strip, a framework diagram -- appears in roughly half the
members but always stays secondary to the panels.

## When to use / when not

Use when: the recommendation is inherently a set of 2 or more parallel, matched options,
time-horizons, or strategic aims that each deserve equal visual weight as a boxed unit.

Do not use when: there is one dominant recommendation supported by evidence (that is
`argument-chassis`), or when the "panels" are actually annotated product-mockup screens
(that is `mockup-solution-stack`).

## Section composition

Required: header claim (optional in 1 of 11 members) + 2 or more matched
recommendation-panel blocks (required, repeated-variable, geometry unresolved).

Optional: deck-navigation-tab (top), flanking evidence-block/chart-zone/framework-diagram-zone/logo-strip.

Order: nav (if present) -> header claim (if present) -> panel grid -> flanking evidence
(if present, position varies: beside, above, or below the grid).

## Synthesis decisions

- **OPEN CONFLICT -- panel geometry is not settled.** Four distinct arrangements are
  observed with no majority: side-by-side duo (5 members), 2x2 grid (2 members), 3 panels
  flanking a central diagram (1 member), 3 panels within a dense body (1 member), and one
  single-section-wraps-a-6-panel-nested-grid case (`strategy-lodha` p9). Both the
  "top-level repeated sections" reading and the "one section, internal sub-grid" reading
  are kept rather than normalized into a single geometry rule. The orchestrator may want
  to split this family by geometry once more examples of each arrangement accumulate; at
  current volume (11 observations, 10 decks) that split would leave several sub-families
  below single-digit evidence.
- **OPEN -- header claim optionality.** `others-renew` p006 has no key-message-banner or
  slide-title at all; the panel grid follows the nav strip directly. All other members
  carry some form of header claim. Kept as optional rather than forcing a header onto
  every instance.
- Confidence set to 0.73: mean member confidence is solid (~0.80 across 10 decks, which
  would normally support a small upward adjustment), but the unresolved geometry conflict
  and the structurally distinct `strategy-lodha` p9 nested-grid case warrant a downward
  adjustment. Multi-source (10 decks), so not capped at the single-source 0.69 ceiling, but
  `status: review-required` pending the orchestrator's call on whether to split by
  geometry.

## Source gallery

- `src.finance-exchequer-iima-netmeds` p.60 -- 2x2 ERRC grid, 4 panels, cleanest grid example.
- `src.finance-hdfc-life-aspire` pp.8,9 -- p8 is a 2x2 grid; p9 is 2 panels interspersed with evidence.
- `src.marketing-airtelicreate` p.6 -- 3 panels flanking a central 2x2 diagram.
- `src.marketing-asian-paints-canvas-2018` p.3 -- side-by-side duo (short-term/long-term).
- `src.marketing-asian-paints-canvas-2020` pp.4,6 -- both pages pair a near-term panel with a long-term context->action->impact panel.
- `src.others-renew` p.6 -- cleanest duo, no evidence at all.
- `src.marketing-rebel-foods` p.5 -- 2 panels + one evidence-block.
- `src.strategy-sunpharma` p.6 -- 3 panels within a dense evidence/framework/mockup body.
- `src.strategy-lodha` p.9 -- single section wrapping an internal 6-panel amenity grid + Gantt band.
