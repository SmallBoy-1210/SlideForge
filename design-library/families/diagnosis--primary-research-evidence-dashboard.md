---
spec_id: spec.diagnosis.primary-research-evidence-dashboard.001
spec_name: Primary-Research Evidence Dashboard
slide_archetype: diagnosis
design_family: primary-research-evidence-dashboard
source_references:
- source_id: src.marketing-samsung-submission
  pages:
  - 2
  note: Purple key-message banner + 3 dashed-container evidence panels (research/product/social-media),
    each ending in an orange takeaway strip, closing in a full-width buying-journey
    diagram.
- source_id: src.strategy-sunpharma
  pages:
  - 3
  note: Terracotta key-message banner + industry stats + 3 insight cards + a 4-row
    consumer-persona table + a 5-stage journey/fallout-mitigation matrix.
- source_id: src.finance-idfc
  pages:
  - 2
  note: Maroon key-message banner + dashed-grid research dashboard (stat-clusters,
    quote-block, personas, framework diagram).
- source_id: src.finance-idfc-submission
  pages:
  - 2
  note: Same team's near-duplicate submission of src.finance-idfc p002 (identical
    maroon dashed-grid dashboard, personas, petal diagram) — draft/final pair, not
    independent corroboration."
- source_id: src.others-mv-cityspace
  pages:
  - 3
  note: Purple ring-badge stat-cluster + EV-registration chart + competitive-benchmark
    table + a dashed-border persona/quote column.
confidence: 0.72
status: usable
visual_summary: 'No chevron/breadcrumb deck-navigation strip appears anywhere in this
  cluster. Instead, a single full-width key-message-banner (claim sentence, brand
  color varies) sits above 3-5 parallel evidence panels mixing stat-cluster figures,
  persona/quote cards (photo or icon avatar + attribution + first-person text), and
  at least one chart or comparison table. A framework or journey diagram (buying-journey
  flow, fallout-mitigation matrix, value-net petal diagram) typically closes the slide,
  synthesizing the research into a structured takeaway. Every member is a "research
  dashboard" reading as parallel evidence tracks rather than a single linear argument;
  density is dense to very-dense throughout.

  '
use_cases:
- Consumer/customer-research diagnosis slides that need to combine quantified stats,
  named-persona quotes, and a closing framework diagram, without a deck-wide nav-strip
  chassis.
- Slides introducing a research-backed diagnosis early in a deck (page 2-3) before
  any nav-strip wayfinding device has been established.
canvas:
  aspect_ratio: '16:9'
  margins: Full-width banner with minimal margin; 3-5 evidence panels tiled with thin
    gutters or dashed-border separators beneath it.
layout_zones:
- zone_id: zone-key-message
  position: top-band
  approx_size: full-width, ~10-12% height
  section_id: sec-key-message
- zone_id: zone-evidence-panels
  position: center
  approx_size: ~55-65% of canvas
  section_id: sec-evidence-panel
- zone_id: zone-persona
  position: varies (column or panel)
  approx_size: ~15-25% of canvas
  section_id: sec-persona-quotes
- zone_id: zone-framework
  position: bottom-band
  approx_size: ~20-25% of canvas
  section_id: sec-closing-framework
reading_flow: 'The key-message banner states the claim, then the eye scans left-to-right
  or top-to-bottom across 3-5 parallel evidence panels (stats, personas/quotes, charts),
  closing on a framework or journey diagram that synthesizes the research into a structured
  takeaway.

  '
color_palette:
  note: 'Not unified — each member deck carries its own claim-banner accent: purple
    (#5B2D8E, samsung-submission), terracotta (#C1652C, sunpharma), maroon (#9E1B32,
    finance-idfc/-submission), purple (#4B1E73, mv-cityspace).

    '
typography:
  general: Sans-serif or serif body depending on deck; bold/italic claim-sentence
    banners in every member; inline bold emphasis on key figures is a shared convention.
iconography: Flat silhouette or photographic persona avatars paired with quotes in
  every member; icon style otherwise varies by deck.
chart_patterns:
- Donut/ring stat badges (blk.stat-ring-badge.001) — present in 3 of 5 members
- Comparison/benchmarking tables
- Framework or journey diagrams closing the slide (buying-journey flow, fallout-mitigation
  matrix, value-net petal diagram)
section_archetypes:
- section_id: sec-key-message
  section_name: Research-backed claim banner
  section_archetype: key-message-banner
  parent_slide_archetype: diagnosis
  relative_position: top-band
  section_purpose: States the slide's core research-backed diagnostic claim.
  expected_content_type: full-width bold claim sentence, brand-colored fill
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-evidence-panel
  section_name: Parallel research-evidence panel
  section_archetype: evidence-block
  parent_slide_archetype: diagnosis
  relative_position: center
  section_purpose: Carries one evidentiary track (methodology, product facts, social
    data, market stats) among 3-5 parallel panels.
  expected_content_type: stat rows, bullet facts, or a chart, each with its own boxed
    takeaway line
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-variable
- section_id: sec-persona-quotes
  section_name: Persona / quote cards
  section_archetype: persona-card
  parent_slide_archetype: diagnosis
  relative_position: varies (column or panel)
  section_purpose: Grounds the diagnosis in named or role-based first-person voice-of-customer
    evidence.
  expected_content_type: photo or icon avatar + name/age or role + italic first-person
    quote
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-closing-framework
  section_name: Synthesizing framework / journey diagram
  section_archetype: framework-diagram-zone
  parent_slide_archetype: diagnosis
  relative_position: bottom-band
  section_purpose: Synthesizes the research panels above into one structured diagram
    (journey flow, matrix, petal/value-net) as the slide's closing device.
  expected_content_type: left-to-right icon-node flow, a multi-row matrix, or a radial/petal
    diagram
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
block_schemas:
- blk.stat-ring-badge.001
content_fit_rules:
- Fits an early-deck (page 2-3) research-backed diagnosis that needs stats, persona
  quotes, and a synthesizing framework on one slide before any nav-strip wayfinding
  chassis is established.
replication_rules:
- Every evidence panel needs a distinct boxed takeaway or heading — confirmed across
  every member as the device that keeps 3-5 parallel tracks legible without a nav-strip
  chassis.
- A persona/quote card block must ground at least one evidence panel in first-person
  voice — present on all 5 members.
flexible_rules:
- Panel count (3-5) and specific evidence type (methodology counts, product facts,
  social-media data, competitive benchmarking) flex per deck's topic.
- Closing framework type (buying-journey flow, fallout-mitigation matrix, value-net
  petal diagram) flexes entirely with content.
anti_patterns:
- Do not present persona quotes without an attribution (name/age/role) or without
  a paired icon/photo avatar — every member confirms this pairing.
- Do not omit a closing synthesizing framework — all 5 members end on one rather than
  trailing off after the evidence panels.
downstream_generation_notes: 'Persona/quote cards should preserve the avatar-plus-attribution-plus-quote
  unit as one editable block; closing framework diagrams should be native shapes,
  not flattened images, consistent with every member''s own token_readings.

  '
token_overrides:
  note: 'No shared palette — record each member''s own claim-banner accent (purple/terracotta/maroon)
    as a family-level token_override per source deck rather than forcing one shared
    token.

    '
source_decks: 5
effective_source_decks: 4
lineage_note: 'Deck count overstates independent evidence: idfc (2 decks -> 1 voice).
  These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

A single full-width key-message banner states the slide's research-backed claim.
Beneath it, 3-5 parallel evidence panels — methodology stats, product/context
facts, competitive or social-media data — each end in their own boxed takeaway
line. At least one panel is a persona or quote card grounding the diagnosis in
named or role-based first-person voice. The slide closes on a synthesizing
framework or journey diagram (a buying-journey flow, a fallout-mitigation matrix,
or a radial value-net/petal diagram) that ties the research together. No
chevron/breadcrumb nav strip appears anywhere in this cluster — these are
typically early-deck (page 2-3) slides, before any nav-strip wayfinding device
has been introduced.

## When to use / when not

Use when: a diagnosis needs to present primary/secondary research (stats +
persona quotes + a chart) and close on one synthesizing framework, without
relying on a deck-wide nav-strip chassis.

When not to use: the deck already has an established nav-strip wayfinding
chassis and dense multi-panel treatment — see `diagnosis--chevron-nav-dense-evidence-dashboard`
for that case instead.

## Section composition

Required on all 5 members: `key-message-banner`, `evidence-block` panels (3-5),
`persona-card` (quote/persona grounding), `framework-diagram-zone` (closing
synthesis).

Order: claim banner -> parallel evidence panels -> persona/quote grounding ->
closing framework/journey diagram.

## Synthesis decisions

- `src.finance-idfc` p002 and `src.finance-idfc-submission` p002 are the same
  team's draft and final submission of a near-identical slide (identical maroon
  dashed-grid dashboard, persona pair, petal diagram) — counted as one source of
  corroboration, not two independent decks, when weighing this family's
  confidence.
- No other within-cluster conflicts identified; palette, chart type, and closing
  framework choice all vary by deck and are recorded as `flexible_rules` /
  `token_overrides` rather than disagreements.
- Confidence set at 0.72 (not capped at the single-source 0.69 ceiling) because
  4 genuinely independent decks (`marketing-samsung-submission`,
  `strategy-sunpharma`, `finance-idfc`/-submission as one, `others-mv-cityspace`)
  converge on the same banner-plus-parallel-panels-plus-persona-plus-closing-framework
  skeleton — still `status: review-required` given the overall thinness (5
  observations) and real palette diversity.

## Source gallery

- `src.marketing-samsung-submission`, p.2 — Galaxy Fold Z buying-journey diagnosis.
- `src.strategy-sunpharma`, p.3 — pharma trust-gap consumer research.
- `src.finance-idfc`, p.2 — dairy-sector financial-inclusion research dashboard.
- `src.finance-idfc-submission`, p.2 — near-duplicate of the above.
- `src.others-mv-cityspace`, p.3 — Lucknow EV-infrastructure research dashboard.
