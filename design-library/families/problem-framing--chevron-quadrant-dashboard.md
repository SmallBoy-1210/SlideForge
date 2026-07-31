---
spec_id: spec.problem-framing.chevron-quadrant-dashboard.001
spec_name: Chevron Quadrant Dashboard
slide_archetype: problem-framing
design_family: chevron-quadrant-dashboard
source_references:
- source_id: src.prod-analytics-winzo-boss-2024
  pages:
  - 2
  note: 'obs.prod-analytics-winzo-boss-2024.p002: chevron nav (5 segments, maroon
    active/gold inactive) over a dense 4-quadrant grid — market-size + revenue-mix
    charts and a competitor donut+logo row on the left, "About WinZo" tan/orange stat
    badges and a gameplay-mechanism icon-label grid on the right, closing with a bezel-less
    product-mockup screenshot filmstrip and a rewards-structure text block along the
    bottom. Confident hybrid (problem-framing primary 0.74 / competitive-landscape
    secondary).'
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 3
  note: 'obs.prod-analytics-winzo-boss-2024-2.p003: same chevron-nav + tan/orange
    stat-badge + icon-label-list + bezel-less product-mockup vocabulary as the p002
    member above, from a different deck (same case competition, different submission).
    Genuine hybrid at sub-threshold confidence (0.55, problem-framing primary / research-methodology
    secondary); pass-1 disagreement (solution-overview) unresolved per its own quality_flags
    (hybrid-escalate-to-orchestrator).'
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 2
  note: 'obs.prod-analytics-winzoboss5-national.p002: same chevron-nav + section-header-chip
    zone-labeling convention, but the quadrant content diverges (funnel pair + a logo-marker
    scatter + a comparison table instead of the other two members'' stat-badge/icon-grid/mockup
    mix). Three-way hybrid at sub-threshold confidence (0.55); its own record flags
    a schema gap (only one secondary_archetype field, but three co-dominant purposes)
    and asks the orchestrator to rule on it (quality_flags: hybrid-escalation).'
confidence: 0.58
status: review-required
visual_summary: 'A persistent chevron/tab navigation strip runs across the top of
  every member (5-8 segments, one darkened/highlighted as active). Below it, the canvas
  is divided edge-to-edge into a very-dense quadrant grid — thin rule lines or dashed
  dividers separate the zones — mixing rectangular stat badges (numeral above a small
  icon), icon-and-caption evidence grids (2x3 or 3x2), charts or diagrams, and closing
  with either a screenshot filmstrip or a comparison table. Solid-fill rounded header
  chips (blk.section-header-chip.001) label individual zones in two of the three members.
  Palette and exact quadrant contents are deck-specific and not treated as fixed.

  '
use_cases:
- Problem-framing slides that teardown an existing product/market as background before
  a later diagnosis or recommendation, packing several distinct evidence types (stats,
  icon-grid explainers, screenshots, charts) onto one very-dense canvas under a persistent
  section-navigation strip.
- Decks that already use a chevron/tab wayfinding strip as their default chrome and
  want the problem-framing page to visually match their other section-teardown pages.
canvas:
  aspect_ratio: '16:9'
  margins: Edge-to-edge tiling; thin rule or dashed lines divide the canvas into 4+
    zones with minimal whitespace.
layout_zones:
- zone_id: zone-nav-strip
  position: top-band
  approx_size: full-width, thin band
  section_id: sec-nav-strip
- zone_id: zone-left-context
  position: left-third
  approx_size: ~25-45% width, upper-to-mid height
  section_id: sec-scale-context
- zone_id: zone-current-state-evidence
  position: center
  approx_size: varies
  section_id: sec-current-state-evidence
- zone_id: zone-market-diagram
  position: center-right
  approx_size: varies
  section_id: sec-market-diagram
- zone_id: zone-bottom-evidence
  position: bottom-strip
  approx_size: full-width, lower band
  section_id: sec-bottom-evidence
reading_flow: 'Nav strip scanned first for orientation, then roughly left-to-right
  across the upper quadrants (scale/context stats, then market data or diagrams),
  then left-to-right across a lower band of product evidence or a comparison table.
  Exact order is quadrant-dependent, not a strict Z- or F-pattern.

  '
color_palette:
  note: 'No fixed cross-member palette — each source deck applies its own accent system
    (maroon/gold in one member, purple/orange-red gradient in another). Treat as family-level
    token_overrides, not shared tokens.

    '
typography:
  body: Bold sans-serif for headers/chips/stat values; regular-weight sans for captions
    and body descriptions; heavy reliance on bold-vs-regular weight contrast rather
    than font-family switching.
iconography: Small flat black or colored line-art glyphs, one per stat/mechanic/evidence
  row; competitor or own-brand logos substituted for icons where identity matters
  (market-share donuts, portfolio grids).
chart_patterns:
- vertical and stacked bar charts with inline value labels
- categorical donut chart with legend
- tapering population funnel, single or paired side-by-side
- continuous 2-axis scatter using brand logos as markers (contested — see Synthesis
  decisions)
section_archetypes:
- section_id: sec-nav-strip
  section_name: Persistent chevron/tab section navigator
  section_archetype: deck-navigation-tab
  parent_slide_archetype: problem-framing
  relative_position: top-band
  section_purpose: Orients the reader within the deck's section structure and marks
    the current beat (e.g. 'Product Teardown', 'Market Analysis').
  expected_content_type: 5-8 chevron or tab segments, one visually distinct as active
  visual_priority: 4
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids:
  - blk.chevron-nav-strip.001
  section_specific_rules:
  - Segment count (5/7/8 observed) and active-state color pairing flex per deck; not
    fixed.
- section_id: sec-scale-context
  section_name: Own-brand scale stat cluster
  section_archetype: stat-cluster
  parent_slide_archetype: problem-framing
  relative_position: left-third or top-right (upper)
  section_purpose: Establishes the subject's own current scale (users, revenue, valuation)
    as a baseline before the rest of the teardown.
  expected_content_type: 2-3 oversized stat values, each on a rectangular badge with
    a small icon
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Present in 2 of 3 members (winzo-boss-2024, winzo-boss-2024-2); absent from winzoboss5-national,
    which opens with a claim banner instead — see Synthesis decisions.
- section_id: sec-current-state-evidence
  section_name: Current-state icon/evidence grid
  section_archetype: evidence-block
  parent_slide_archetype: problem-framing
  relative_position: center or left-third (lower)
  section_purpose: Documents how the existing product/portfolio/market works today
    as background fact, not argument.
  expected_content_type: 3x2 or 2x2 grid of icon + bold-label + 1-2 line description,
    or a labeled category icon-grid
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids:
  - blk.icon-label-list.001
- section_id: sec-market-diagram
  section_name: Market/competitive quantification
  section_archetype: chart-zone
  parent_slide_archetype: problem-framing
  relative_position: center-right or right-half
  section_purpose: Quantifies market scale, growth, or competitive position feeding
    the case's later analysis.
  expected_content_type: bar/stacked-bar chart, funnel pair, donut, or a logo-marker
    positioning scatter
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  linked_block_schema_ids:
  - blk.funnel-diagram.001
  section_specific_rules:
  - One member (winzoboss5-national) links a monetisation-model scatter to blk.two-by-two-matrix.001
    as PARTIAL/contested evidence only — it is a continuous 2-axis plot with brand
    logos as markers, not a hard 4-quadrant grid. Not treated as confirmed block evidence
    here; see Synthesis decisions.
- section_id: sec-bottom-evidence
  section_name: Closing product/comparison evidence
  section_archetype: product-mockup
  parent_slide_archetype: problem-framing
  relative_position: bottom-strip
  section_purpose: Grounds the teardown in either the actual current-product UI or
    a head-to-head competitor comparison table, as a closing evidentiary row.
  expected_content_type: row of 5 bezel-less UI screenshots with captions, OR a comparison-criterion-row
    table
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  linked_block_schema_ids:
  - blk.product-mockup-flow.001
  section_specific_rules:
  - Screenshot-filmstrip form observed in 2 of 3 members; the third (winzoboss5-national)
    substitutes a 7-criteria x 3-competitor comparison table in the equivalent zone
    instead — both forms kept, not merged.
block_schemas:
- blk.chevron-nav-strip.001
- blk.icon-label-list.001
- blk.product-mockup-flow.001
- blk.section-header-chip.001
- blk.funnel-diagram.001
content_fit_rules:
- Fits a subject with enough current-state material (own scale stats, an existing
  product/portfolio to document, and at least one market or competitive data visual)
  to fill 4+ dense quadrants without padding.
- Needs a deck that already commits to a persistent chevron/tab nav strip elsewhere,
  since that chrome is the family's most consistent identifying feature.
replication_rules:
- Persistent chevron/tab nav strip at the top, with one segment visually marked active,
  must be present and must match the strip used on the deck's other section-teardown
  pages.
- Canvas must be divided into 4+ distinct zones by thin rule or dashed dividers —
  a single unified panel breaks the family's 'quadrant dashboard' identity.
- 'CAVEAT: 2 of the 3 members carry unresolved hybrid/escalation flags at sub-threshold
  confidence (0.55) — this family''s evidence base is provisional pending orchestrator
  review of those classifications.'
flexible_rules:
- Exact quadrant content (stat badges vs. claim banner vs. funnel pair vs. scatter
  vs. comparison table) flexes with the available evidence; only the nav-strip + dense-quadrant-grid
  gestalt is fixed.
- Divider style (thin solid rule vs. dashed) is not settled as a fixed choice across
  members — see Synthesis decisions.
- Palette is entirely deck-specific; record per-deck accents as token_overrides.
anti_patterns:
- Do not drop the chevron/tab nav strip to gain canvas space — it is the family's
  most consistent cross-deck signal and its absence would make this indistinguishable
  from the corpus's plainer problem-framing pages.
- Do not force a claim-sentence key-message-banner into every member — 2 of 3 open
  with a bare stat cluster instead, no claim sentence at all.
downstream_generation_notes: 'Treat this as a lower-confidence, provisional family:
  2 of its 3 source observations carry unresolved hybrid classifications (sub-threshold
  confidence, orchestrator escalation flags already raised in their own extraction
  records). Retrieval should surface it with an explicit confidence caveat rather
  than as a clean-cut match.

  '
token_overrides:
  note: 'Each member deck uses its own accent system (maroon/gold; purple/orange-red
    gradient; tan/orange stat-badge fill) — none verified as a shared or fixed palette.
    Record per-deck at generation time.

    '
source_decks: 3
effective_source_decks: 2
lineage_note: 'Deck count overstates independent evidence: winzo-boss-2024 (2 decks
  -> 1 voice). These are rounds or draft/final versions of a single submission, not
  independent design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

A chevron or tab navigation strip spans the top of the canvas, one segment
darkened or brightened to mark the current section. Below it, the slide is
tiled edge-to-edge into a dense grid of 4 or more zones, separated by thin
rule lines or dashed dividers, with almost no unused whitespace. Zones mix
rectangular stat badges (an oversized numeral over a small icon), 2x3 or 3x2
icon-and-caption evidence grids explaining how an existing product/market
works today, a market or competitive-quantification visual (bar chart,
funnel pair, donut, or a logo-marker scatter), and a closing row of either a
bezel-less product-screenshot filmstrip or a head-to-head comparison table.
Two of the three members use solid-fill rounded header chips
(blk.section-header-chip.001) to label individual zones; the third relies on
thin divider lines alone.

## When to use / when not

Use when: the case brief asks the team to establish "how things stand today"
for an existing product, platform, or market before diagnosis, and there is
enough material (own-brand scale stats, a current-product/portfolio
explainer, and at least one market-quantification visual) to fill a
multi-zone dense dashboard; the deck already commits to a persistent
chevron/tab nav strip as its wayfinding convention.

When not to use: the slide has a single unifying claim and one or two
evidence types only — this family's identity depends on the multi-zone,
edge-to-edge tiling; a sparser problem-framing page should look elsewhere in
this archetype. Also avoid if the deck has no persistent nav-strip
convention elsewhere, since the strip is this family's most load-bearing
cross-member signal.

## Section composition

Required: `deck-navigation-tab` (nav strip), `evidence-block` (current-state
icon/evidence grid). Optional (2 of 3 members): `stat-cluster` (own-brand
scale badges), `chart-zone` / market-diagram content, `product-mockup` /
closing comparison evidence. Optional (1 of 3 members, genuinely flexible):
`key-message-banner`, `comparison-criterion-row`, `supporting-rationale`,
`source-footnote-strip`, `team-attribution`.

Order: nav strip first, then roughly left-to-right across the upper
quadrants (scale/context, then market data), then a lower band of product or
comparison evidence. Precise column arrangement is quadrant-content-driven,
not fixed — see Synthesis decisions.

## Synthesis decisions

- **OPEN — quadrant divider style unresolved.** winzo-boss-2024 (p002) uses
  plain thin rule lines between its four quadrants; winzo-boss-2024-2 (p003)
  uses dashed vertical dividers for the same role; winzoboss5-national (p002)
  describes "thin rules/dashed dividers" ambiguously. Both readings kept;
  divider style is recorded as flexible, not a fixed replication rule.
- **OPEN — own-brand stat-cluster presence.** Present as a dedicated zone in
  2 of 3 members (winzo-boss-2024, winzo-boss-2024-2); winzoboss5-national
  opens instead with a `key-message-banner` claim box. Scored optional
  rather than required.
- **OPEN — contested diagram-block evidence.** winzoboss5-national's
  monetisation-model plot is linked in its own extraction record to
  `blk.two-by-two-matrix.001`, but that record explicitly flags it as a
  continuous 2-axis scatter using brand logos as markers, NOT a hard
  4-quadrant grid — "orchestrator should judge whether a logo-marker scatter
  counts as grounding evidence for that block." Not included in this spec's
  authoritative `block_schemas` list; recorded here as evidence for the
  pending `blk.two-by-two-matrix.001` N x N re-parameterisation (this
  observation's primary archetype is problem-framing, so it is offered as
  cross-archetype corroboration, not as competitive-landscape evidence
  proper).
- **OPEN — classification stability.** 2 of 3 members carry unresolved
  hybrid/escalation flags at sub-threshold confidence (0.55 each):
  winzo-boss-2024-2 p003 disagrees with its own pass-1 (solution-overview vs.
  problem-framing) and is flagged `hybrid-escalate-to-orchestrator`;
  winzoboss5-national p002 is a three-way tie (problem-framing /
  market-sizing / competitive-landscape) that its own record says the schema
  cannot fully capture and asks the orchestrator to rule on. This family's
  membership — and therefore its confidence — is provisional pending those
  rulings.
- Confidence set to 0.58: mean of the three member confidences (0.74, 0.55,
  0.55 = 0.613) adjusted down slightly for the unresolved
  hybrid/escalation status of two of the three members, rather than up for
  the nominal 3-source count. `status: review-required`.

## Source gallery

- `src.prod-analytics-winzo-boss-2024`, p.2 (obs.prod-analytics-winzo-boss-2024.p002).
- `src.prod-analytics-winzo-boss-2024-2`, p.3 (obs.prod-analytics-winzo-boss-2024-2.p003) — hybrid, escalation flagged.
- `src.prod-analytics-winzoboss5-national`, p.2 (obs.prod-analytics-winzoboss5-national.p002) — three-way hybrid, escalation flagged.
