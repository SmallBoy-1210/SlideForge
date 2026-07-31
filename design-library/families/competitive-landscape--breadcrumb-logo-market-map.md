---
spec_id: spec.competitive-landscape.breadcrumb-logo-market-map.001
spec_name: Breadcrumb Logo Market Map
slide_archetype: competitive-landscape
design_family: breadcrumb-logo-market-map
source_references:
- source_id: src.finance-exchequer-iima-netmeds
  pages:
  - 54
  - 58
  note: 'Single-source spec (both pages from src.finance-exchequer-iima-netmeds).
    obs...p054: teal-banner title, chevron-breadcrumb + tri-color progress-bar nav,
    5 rounded-bracket category groups each containing a small competitor/adjacent-player
    logo grid — a pure logo-based market map, moderate density. obs...p058: same nav
    and teal-banner chrome, but the body is instead a comparison-criterion-row table
    (3 competitor logos as column headers, 1 populated criterion row) with roughly
    two-thirds of the canvas left blank — its own extraction note flags this as possibly
    "an unfinished template." Structural mismatch between members is significant;
    see Synthesis decisions.'
confidence: 0.55
status: review-required
visual_summary: 'A chevron breadcrumb strip plus a thin tri-color progress bar sits
  at the very top, below a full-width teal, drop-shadowed title banner. The body either
  (a) segments the market into rounded-bracket category groups laid out left to right,
  each capped with a category label and containing a small grid of competitor/adjacent-player
  logos (no charts, no comparison table — pure market cartography), or (b) presents
  a sparse comparison- criterion-row table using competitor logos as column headers,
  with only one criterion row populated and most of the canvas left blank.

  '
use_cases:
- A pure competitor-category market map — segmenting an industry into functional categories
  and populating each with the specific players active there — with no scoring, comparison,
  or positioning claim attached.
- Decks that use a chevron-breadcrumb-plus-progress-bar nav convention (rather than
  a plain chevron strip) and want a competitive-landscape page to match that specific
  wayfinding chrome.
canvas:
  aspect_ratio: '16:9'
  margins: 'p054: even horizontal gutters between 5 category groups, roughly uniform
    logo tile sizing. p058: content confined to the top third, large unused whitespace
    below.'
layout_zones:
- zone_id: zone-nav-breadcrumb
  position: top-band
  approx_size: full-width, thin band + progress bar
  section_id: sec-nav-breadcrumb
- zone_id: zone-title-banner
  position: top-band
  approx_size: full-width, thin teal band
  section_id: sec-title-banner
- zone_id: zone-body
  position: body-full
  approx_size: varies — full-width category groups OR upper-third table
  section_id: sec-body-content
reading_flow: 'p054: left-to-right across the 5 category groups, top-to-bottom within
  each group''s logo grid. p058: top-down through nav/title, then left-to- right across
  the 3 competitor columns of the single populated row.

  '
color_palette:
  banner_teal: '#1E9C98-family (p054) / #1E8F8A-family (p058) — consistent teal-banner
    family across both'
  label_chip: '#DCF3F1-family light-cyan (p058''s row-label chip fill)'
  background: '#FFFFFF'
typography:
  body: Sans-serif category labels in dark grey/black; competitor logo typography
    is each brand's own, not part of the deck's type system.
iconography: Logos only — no custom icon set used on either member.
chart_patterns: []
section_archetypes:
- section_id: sec-nav-breadcrumb
  section_name: Chevron breadcrumb + progress bar
  section_archetype: deck-navigation-tab
  parent_slide_archetype: competitive-landscape
  relative_position: top-band
  section_purpose: Shows deck-wide progress via a chevron breadcrumb strip plus a
    tri-color progress bar beneath it — a two-part nav device distinct from a plain
    chevron strip.
  expected_content_type: chevron strip of 7 section names + tri-color progress bar
    + small corner logo
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: repeated-fixed
- section_id: sec-title-banner
  section_name: Teal drop-shadowed title banner
  section_archetype: slide-title
  parent_slide_archetype: competitive-landscape
  relative_position: top-band
  section_purpose: Names the market or competitor set being mapped.
  expected_content_type: single-line heading text on a full-width solid teal banner
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-body-content
  section_name: Category-bracket logo map or sparse comparison table
  section_archetype: framework-diagram-zone
  parent_slide_archetype: competitive-landscape
  relative_position: body-full
  section_purpose: Carries the slide's competitive-landscape evidence — either as
    a pure category market map or as a scored comparison table.
  expected_content_type: 5 rounded-bracket category groups each with a 2x2-to-2x3
    logo grid, OR a competitor-logo-header comparison table with 1+ criterion rows
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - OPEN — p054's body-content section_archetype is framework-diagram-zone plus a
    separate logo-strip for the logo grids; p058's is comparison-criterion-row. These
    are genuinely different content types, not a cosmetic variant of one device —
    see Synthesis decisions.
  - p058's own extraction note flags roughly two-thirds of its canvas as unpopulated
    whitespace, 'suggesting either a single-criterion focus or an unfinished template'
    — treat this member's evidentiary weight as weaker than p054's.
block_schemas:
- blk.chevron-nav-strip.001
- blk.logo-market-map.001
content_fit_rules:
- p054's category-map form fits a market with enough distinct functional categories
  (5 observed) and 2-5 named players per category to justify a bracket-grouped logo
  grid.
- p058's comparison-table form fits a narrow, single-criterion competitor comparison
  — but its own sparseness raises doubt about whether it is a deliberate design choice
  or an incomplete slide (see Synthesis decisions).
replication_rules:
- The chevron-breadcrumb-plus-progress-bar nav device and the teal drop-shadowed title
  banner are the only two elements confirmed identical across both members — treat
  these, not the body content, as this family's fixed signature.
- 'CAVEAT: single-source (1 deck, 2 pages), and one of the two members carries a real
  completeness risk — confidence intentionally set BELOW the rubric''s single-source
  ceiling of 0.69.'
flexible_rules:
- Body-content form (category-bracket logo map vs. comparison table) is not fixed;
  treat as two distinct realizations of the same header chrome rather than one canonical
  body layout.
anti_patterns:
- Do not treat p058 as a confirmed design pattern on equal footing with p054 — its
  own extraction note raises a genuine possibility that it is an unfinished template
  page, not a deliberate sparse-comparison design choice.
downstream_generation_notes: 'This is the weakest-evidence family in this drafting
  pass. Recommend the orchestrator prioritize confirming whether p058 belongs in the
  design library at all (vs. being excluded as an incomplete slide) before using this
  family as generation evidence.

  '
token_overrides:
  note: 'Teal banner hue is consistent across both members (#1E9C98-family / #1E8F8A-family)
    and is this source''s own brand-adjacent color, not verified as shared with other
    decks.'
block_link_basis: render-verified as a five-bracket category logo map; blk.logo-market-map.001
  authored 2026-07-30 from 16 decks to close it
block_gap_note: 'Confirmed by render -- not a funnel, flywheel, pyramid, issue-tree,
  or 2x2 matrix on either member. p54 is a category-bracket logo market map: 5 equal-weight
  rounded-bracket ("(" shaped) category containers arrayed left-to-right, each capped
  with a category-name label and holding a small ungridded cluster of 3-5 competitor/adjacent-player
  brand logos -- flat categorical grouping with no tiers, no cycle, no hierarchy levels,
  and no two-axis plot. p58 is not a diagram at all: a plain comparison table with
  3 competitor logos as column headers over a light-cyan "Parameter" row-label column
  and one populated text row. No existing block schema covers the category-bracket
  logo-cluster shape seen on p54; would need a new block (working name: bracket-category-logo-map)
  authored from further evidence. p58''s table body is out of scope for the diagram-block
  set entirely (a table primitive, not a framework diagram).'
---

## Visual description

A chevron breadcrumb strip plus a thin tri-color progress bar sits at the
very top of the canvas, below which a full-width teal, drop-shadowed banner
carries the slide's title. On p054, the body segments the market into 5
rounded-bracket category groups laid out left to right across the full
width, each capped with a 1-2 line category label and containing a small
grid of 4-5 competitor or adjacent-player logo tiles — a pure market map
with no comparison scoring. On p058, the same nav and banner chrome instead
frames a comparison-criterion-row table: 3 competitor logos serve as column
headers beside a light-cyan "Parameter" label cell, with a single populated
criterion row of paragraph-length text per competitor — and roughly
two-thirds of the canvas below is left entirely blank.

## When to use / when not

Use when: the goal is a pure competitor-category market map with no scoring
or positioning claim, and the deck uses a chevron-breadcrumb-plus-progress-
bar nav convention rather than a plain chevron strip.

When not to use: as a source for a completed, scored comparison table — the
one member of this family with table content (p058) is flagged in its own
extraction record as possibly incomplete, and should not be treated as
confirmed design evidence without further corroboration.

## Section composition

Required: `deck-navigation-tab` (breadcrumb + progress bar, scored optional
in both source records despite appearing on both), `slide-title` (teal
banner), and one of `framework-diagram-zone`+`logo-strip` (category map) OR
`comparison-criterion-row` (sparse table) for the body.

Order: nav breadcrumb → title banner → body content (category map or
table).

## Synthesis decisions

- **OPEN — the two members' body content is a genuine structural mismatch,
  not a cosmetic variant.** p054 is a pure logo-based market map
  (framework-diagram-zone + logo-strip, no table, no comparison, moderate
  density). p058 is a sparse comparison-criterion-row table with a single
  populated row and roughly two-thirds of the canvas left blank. Both are
  kept as members, following the precedent set by the existing
  `appendix-evidence-gallery` family in this same archetype (which bundled
  two sequential same-deck pages with differing body structure under one
  shared-chrome family) — but this pairing is flagged as WEAKER evidence
  than that precedent, because p058's own extraction note raises real doubt
  about whether its sparseness is a deliberate design choice or an
  unfinished template ("suggesting either a single-criterion focus or an
  unfinished template with room for more rows").
- Single-source (1 deck, 2 pages) — the confidence rubric caps single-
  source specs at 0.69, but given the specific completeness concern on
  p058, this spec sets confidence BELOW that ceiling at 0.55 rather than at
  the ceiling itself. `status: review-required`.
- Recommend this family be reviewed FIRST among the four new competitive-
  landscape drafts, specifically to confirm whether p058 should remain in
  the design library as design evidence, be re-flagged as an incomplete
  slide, or be dropped from this family entirely (leaving p054 as an
  n=1 singleton).

## Source gallery

- `src.finance-exchequer-iima-netmeds`, p.54 (obs.finance-exchequer-iima-netmeds.p054).
- `src.finance-exchequer-iima-netmeds`, p.58 (obs.finance-exchequer-iima-netmeds.p058) — possible incomplete-template risk, see Synthesis decisions.
