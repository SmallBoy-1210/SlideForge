---
spec_id: spec.customer-persona.photo-quote-research-dashboard.001
spec_name: Photo-Quote Research-Backed Persona Dashboard
slide_archetype: customer-persona
design_family: photo-quote-research-dashboard
source_references:
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 4
  note: obs.prod-analytics-winzoboss5-national.p004 — 4-column real-photo persona
    matrix (Aspirational Hustler/Seasonal Fan/Mid-core Challenger/Cautious Wagerer),
    each with a verbatim quote + photo header and 3 labeled attribute rows (gaming
    behaviour, brand awareness, motivations/frictions), sharing the slide with a cohort-definition
    evidence table, an FGD photo-evidence panel, a 6-item friction insight grid, and
    a 3-segment flywheel diagram — research-methodology content occupies roughly half
    the canvas.
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 3
  note: obs.prod-analytics-winzoboss5-national-2.p003 — two tier-coded 2-persona pairs
    (Aarav/Riya = Tier 1, red/maroon fill; Dreamer Varun/Hustler Ravi = Tier 2-5,
    green fill), each a circular real photo + name/location banner + goal + pain-point
    line, sharing the slide with a primary-research demographics panel, an expert-interview
    quote panel, a segmentation tree, and a perception treemap chart.
confidence: 0.65
status: review-required
visual_summary: 'Real-photo persona cards embedded as one zone within a very-dense,
  multi-zone research-methodology-hybrid dashboard: the persona content shares the
  canvas with cohort/demographic evidence tables, expert or respondent quote panels,
  segmentation diagrams, and (in one member) a chart. Persona cards are tier- or archetype-coded
  by fill color and carry a quote or a short goal/pain-point line rather than the
  multi-row attribute template seen in the illustrated-avatar family. The overall
  slide functions as an evidence backbone that happens to close in named personas,
  not a slide whose sole job is introducing personas.

  '
use_cases:
- Synthesizing primary research (interviews, surveys, sentiment analysis) directly
  into named personas on one dense dashboard slide, without a separate research-methodology
  slide.
- Case-competition decks that want to show the research trail (cohort definitions,
  expert quotes, segmentation logic) immediately alongside the personas it produced.
canvas:
  aspect_ratio: '16:9'
  margins: Thin, consistent outer margins; near-zero internal breathing room across
    many small sub-panels.
layout_zones:
- zone_id: zone-nav
  position: top-band
  approx_size: full-width, thin band
  section_id: sec-nav
- zone_id: zone-research-evidence
  position: left-third or upper-third
  approx_size: ~25-33% of canvas
  section_id: sec-research-evidence
- zone_id: zone-persona-zone
  position: center or lower two-thirds
  approx_size: ~40-60% of canvas
  section_id: sec-persona-zone
- zone_id: zone-supporting-diagram
  position: right-third or lower-right
  approx_size: ~25-33% of canvas
  section_id: sec-supporting-diagram
reading_flow: 'Nav strip, then left-to-right/top-to-bottom across research-evidence
  panels (cohort tables, quotes, demographics), converging on the persona zone (read
  left-to-right across tiers/archetypes), with a supporting diagram or chart read
  last.

  '
color_palette:
  note: 'Both contributing observations share a deep purple/orange-red two-tone accent
    system (~#3D1152 / #F0592B-#FBB040) plus tier-coded persona fills (red/maroon
    = higher tier, green = lower tier in one member). Treat as family-level, tied
    to this one team''s two competition-round submissions, per token_overrides.

    '
typography:
  body: Bold sans-serif for header chips and persona names; italic/bold for verbatim
    quotes inside speech bubbles; regular sans-serif for table and card body text.
iconography: 'Duotone purple line icons for matrix row categories (person, controller,
  coin/clock); real photographic headshots or interview stills for every persona (never
  illustrated); flat line-icons (people silhouette, lightbulb) for the surrounding
  evidence panels.

  '
chart_patterns:
- proportional treemap (perception-driver comparison), one member only
section_archetypes:
- section_id: sec-nav
  section_name: Deck section chevron navigation
  section_archetype: deck-navigation-tab
  parent_slide_archetype: customer-persona
  relative_position: top-band
  section_purpose: Orients the reader within the deck's fixed section flow.
  expected_content_type: chevron strip, current section highlighted
  visual_priority: 4
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-research-evidence
  section_name: Cohort / demographic / expert-interview evidence
  section_archetype: evidence-block
  parent_slide_archetype: customer-persona
  relative_position: left-third or upper-third
  section_purpose: Grounds the persona content in an explicit research trail (cohort
    definitions, survey demographics, sampling methodology) on the same slide.
  expected_content_type: data table or stat panel + quote-block, adjacent to the persona
    zone
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  linked_block_schema_ids: ["blk.ruled-comparison-table.001"]
  section_specific_rules:
  - "Render-verified 2026-07-29: national p004 shows a gridlined Cohorts/Definition/Cities
    table (ruled rows and columns of descriptive fragments); national-2 p003 embeds
    a miniature ruled spreadsheet screenshot within its demographics panel. Both
    pages' clearest block-schema match is blk.ruled-comparison-table.001; the
    surrounding stat pills, photo panel, and quote panel in this bundled
    evidence-block zone are not separately block-linked."
- section_id: sec-persona-zone
  section_name: Real-photo, tier/archetype-coded persona set
  section_archetype: persona-card
  parent_slide_archetype: customer-persona
  relative_position: center or lower two-thirds
  section_purpose: Profiles 2-4 named or archetypal segments with real photos, each
    carrying a quote or short goal/pain-point line rather than a multi-row attribute
    template.
  expected_content_type: real photo + name/archetype label + quote OR goal+pain-point
    line, color-coded by tier/archetype, repeated 2-4 times
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids: []
  section_specific_rules:
  - 'OPEN: one member (national p004) uses a 4-column quote+photo-header table with
    3 labeled attribute rows per persona; the other (national-2 p003) uses simpler
    photo+goal+pain-point cards with tier-color fills — not the same internal anatomy,
    kept as an attested range rather than one template.'
  - Tier/segment color-coding (e.g. red/maroon = higher-value tier, green = lower
    tier) is present in national-2 but not attested in national p004; treat as an
    optional device, not required.
- section_id: sec-supporting-diagram
  section_name: Segmentation tree / flywheel / treemap
  section_archetype: framework-diagram-zone
  parent_slide_archetype: customer-persona
  relative_position: right-third or lower-right
  section_purpose: Closes the research-to-persona argument with a structural diagram
    (segmentation tree, reinforcing-cycle flywheel) or a comparative chart (perception
    treemap).
  expected_content_type: 'varies: root/branch/leaf tree, 3-segment ring diagram, or
    proportional treemap'
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  linked_block_schema_ids: ["blk.flywheel-diagram.001", "blk.issue-tree.001"]
  section_specific_rules:
  - Observed as either a framework-diagram-zone or a chart-zone; recorded as framework-diagram-zone
    because the dominant treatment is structural (segmentation tree, reinforcing-cycle
    flywheel). Treat chart-zone as an accepted variant.
  - "Render-verified 2026-07-29: national p004's 'Holy Trinity' diagram is a genuine
    flywheel (3 labeled nodes -- Trust, Experience, Social -- joined by curved
    directional arrows in a closed loop around a central 'positive rNPS' label),
    matching blk.flywheel-diagram.001. national-2 p003's 'Customer Segmentation'
    diagram is a genuine root-and-branch tree (Age/Behavioral/Psychographic root
    labels branching via dashed lines to leaf segment tags), matching
    blk.issue-tree.001. The two members attest two different diagram types for
    this section -- both linked, neither treated as the sole template. The
    perception-treemap chart on p003 is separate (chart-zone variant, not
    block-linked here)."
block_schemas:
- blk.chevron-nav-strip.001
- blk.persona-card.001
- blk.ruled-comparison-table.001
- blk.flywheel-diagram.001
- blk.issue-tree.001
content_fit_rules:
- Fits a research-methodology-heavy team that wants the evidence trail and the resulting
  personas on one very-dense slide rather than split across two.
- Persona field content stays short (a quote, or a goal+pain-point line) because the
  surrounding evidence panels already claim most of the canvas.
replication_rules:
- Keep the persona zone visually subordinate in area to the surrounding research-evidence
  panels — this family's personas are the payoff of a dashboard, not the slide's sole
  content, distinguishing it from `icon-avatar-persona-grid` and the two photo-pair
  families.
- Keep real photography (never illustration) for every persona in this family.
flexible_rules:
- Persona-card internal anatomy (quote+attribute-table vs. goal+pain-point line) flexes
  between the two contributing observations — not a fixed template.
- Tier/segment color-coding of persona fills is attested once, not required.
anti_patterns:
- Do not let the persona zone dominate the canvas the way it does in `icon-avatar-persona-grid`
  or the two photo-pair families — this family's identity is the research-evidence-plus-personas
  dashboard, not a persona-first slide.
- Do not substitute illustrated avatars — both contributing observations use real
  photography exclusively.
downstream_generation_notes: 'This family sits at the boundary between customer-persona
  and research-methodology; both contributing observations also carry a research-methodology
  secondary_archetype tag. Retrieval for a pure "introduce our personas" request should
  prefer `icon-avatar-persona-grid` or one of the photo-pair families; prefer this
  family only when the target slide must also carry a visible research trail.

  '
token_overrides:
  note: 'Deep purple/orange-red accent system and tier-fill colors are specific to
    this one team''s two "WinZo Boss" competition-round submissions — do not promote
    to shared-tokens without independent confirmation from an unrelated source.

    '
source_decks: 2
effective_source_decks: 1
lineage_note: 'Deck count overstates independent evidence: winzoboss5 (2 decks ->
  1 voice). These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
  sec-research-evidence and sec-supporting-diagram render-verified 2026-07-29 against
  prod-analytics-winzoboss5-national p004 and prod-analytics-winzoboss5-national-2
  p003 (see section_specific_rules on each section for what settled it).
---

## Visual description

Two observations, both from the same team's two "WinZo Boss" competition
rounds, embed real-photo persona cards as one zone within a very-dense,
multi-panel research dashboard. In `national` p004, a 4-column persona
matrix (Aspirational Hustler, Seasonal Fan, Mid-core Challenger, Cautious
Wagerer) pairs a verbatim quote with a photo header and three labeled
attribute rows, sharing the canvas with a cohort-definition table, an FGD
photo-evidence panel, a 6-item friction-insight grid, and a 3-segment
flywheel diagram. In `national-2` p003, two tier-coded persona pairs (Tier 1:
red/maroon fill; Tier 2-5: green fill) each show a circular photo, name/
location banner, goal line, and pain-point line, sharing the canvas with a
primary-research demographics panel, an expert-interview quote panel, a
segmentation tree, and a perception treemap chart. In both, the persona
zone reads as the payoff of a visible research trail rather than the
slide's sole subject.

## When to use / when not

Use when: a research-heavy team wants the evidence trail (cohort
definitions, demographics, expert/respondent quotes, segmentation logic)
and the resulting named personas on one dense dashboard slide.

When not to use: personas should be the slide's dominant, sole subject —
see `icon-avatar-persona-grid` or the two photo-pair families instead. Also
compare `spec.customer-persona.infographic-persona-quadrant.001` (an
existing single-source spec with a structurally similar "personas as
payoff of a larger argument" pattern, but built around market-sizing
rather than primary research — not merged here per the cross-deck
boundary rule).

## Section composition

Required in both contributing observations: `deck-navigation-tab`,
`evidence-block` (research trail), `persona-card`, and a closing
`framework-diagram-zone` or `chart-zone`. national p004 additionally
carries 4 `key-message-banner` chip headers, `insight-card`,
`source-footnote-strip`, and `team-attribution`; national-2 additionally
carries `quote-block` and 2 `candidate:legend-key` sections. Neither extra
set is treated as required.

Order: nav strip, then research-evidence panels (left/upper), then the
persona zone (center/lower), then the closing diagram or chart.

## Synthesis decisions

- **THIN EVIDENCE — same-team, multi-round risk.** Both contributing
  observations are two rounds of the same "WinZo Boss" team's submission
  (`src.prod-analytics-winzoboss5-national` and
  `src.prod-analytics-winzoboss5-national-2`). Persona names/framing differ
  between the two rounds (Aspirational Hustler et al. vs. Aarav/Riya/
  Dreamer Varun/Hustler Ravi), which is a real evolution rather than
  literal duplication, but shared-team/shared-template risk remains.
  Confidence set to 0.65 (below usable threshold), moderate rather than
  severe near-duplicate concern given the persona content genuinely
  differs between rounds.
- **OPEN — persona-card internal anatomy differs between the two
  members.** national p004 uses a quote+photo-header+3-attribute-row
  table; national-2 uses a simpler photo+goal+pain-point card with
  tier-color fills. Not averaged into one template.

## Source gallery

- src.prod-analytics-winzoboss5-national, p.4 — 4-column quote+photo
  persona matrix within a cohort-table/FGD/flywheel dashboard.
- src.prod-analytics-winzoboss5-national-2, p.3 — 2 tier-coded photo
  persona pairs within a demographics/expert-quote/segmentation-tree/
  treemap dashboard.
