---
spec_id: spec.ui-wireframe.multi-screen-flow.001
spec_name: Multi-Screen Sequential Flow Wireframe
slide_archetype: ui-wireframe
design_family: multi-screen-flow
status: usable
confidence: 0.78
source_references:
- source_id: src.finance-sud-life
  pages:
  - 4
  note: '6 phone mockups in a row labeled "Wireframes & in-app communication", each
    with 1-3 red/blue leader-line callouts, embedded inside a larger hybrid slide
    that also carries a customer-journey phase strip and a service-blueprint step-flow
    above it. Secondary archetype: process.'
- source_id: src.prod-analytics-big-basket-now-2024
  pages:
  - 6
  - 7
  note: 'Two near-identical "Version 1/Version 2 (Wireframes)" pages: 3 phone mockups
    per row, each with its own caption above and one leader-line callout below/beside.
    No connecting arrows between frames — a "row of independently captioned screens"
    rather than an arrow-chained sequence.'
- source_id: src.prod-analytics-makemytripyoungturks
  pages:
  - 5
  note: 6 numbered phone mockups grouped under a 3-stage phase-row header (Pre-Booking
    / Booking / Post-Booking), unequal column widths, each mockup captioned with a
    bold feature name + benefit line.
- source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
  pages:
  - 9
  note: '5 phone mockups connected by right-pointing arrows, grouped under Version
    1/Version 2 stage labels, with red pointer-line callouts per screen (linked_block_schema_ids:
    blk.product-mockup-flow.001, the "screen-flow chain with arrows + stage labels"
    variant).'
- source_id: src.prod-analytics-salesforce-round2
  pages:
  - 8
  - 9
  note: 4 phone mockups connected by bold directional arrows, a full-width persona/scenario
    banner above ("Andrew's journey for..."), a matching row of arrow-connected narrative
    caption pills below, deck-navigation footer. No per-element pointer-line callouts
    — annotation is narrative captioning, not pointed UI explanation.
- source_id: src.prod-analytics-salesforce-round3
  pages:
  - 8
  - 9
  note: 'Same treatment as round2, independently corroborating it from a second submission
    round of the same team/deck lineage: 4 arrow-connected phone mockups, scenario
    banner, narrative caption-pill row, deck-navigation footer.'
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 8
  note: 'Dense outlier: two separate 5- and 6-screen mockup flows side by side (club-creation
    + club-engagement), plus a framework-diagram-zone, supporting-rationale panels,
    a prototype link, and full deck chrome — 13 sections total vs. the 3-6 typical
    elsewhere in this family.'
- source_id: src.strategy-kotak
  pages:
  - 9
  note: 'Structural outlier: a 2x2 grid of 4 unrelated full product screens (home/login,
    profile form, product/payment, agent dashboard) with NO connecting arrows and
    NO annotation-layer callouts at all — a "screen gallery" rather than a directional
    flow. Secondary archetype: solution-overview.'
confidence_note: 'Mean of 11 contributing observation confidences ≈ 0.86, moderated
  down to 0.78 (rather than bumped further for 8-deck corroboration) because of the
  annotation-style disagreement, the winzoboss density outlier, and the kotak grid
  outlier documented under Synthesis decisions — real structural spread within an
  otherwise well-corroborated core (salesforce round2/round3 + product-decipher +
  makemytrip + big-basket, 8 observations across 6 decks sharing the arrow-or-row-of-screens
  grammar closely).

  '
visual_summary: 'Three or more device mockups are arranged left-to-right across a
  full-width row (or, in one outlier, a grid), most often connected by directional
  arrows or grouped under a shared stage/phase header, depicting a user''s path through
  several app screens rather than one screen in isolation. An optional scenario/persona
  banner names the journey; per-screen annotation is either a narrative caption pill
  (arrow-connected flows) or a pointer-line callout into a specific UI element — the
  two conventions do not merge (see Synthesis decisions).

  '
use_cases:
- Walking an audience through a multi-step app/feature journey (3-6+ screens) where
  the sequence itself, not any single screen, is the evidence.
- Demonstrating breadth of a product's screen coverage across distinct features/personas
  on one slide.
canvas:
  aspect_ratio: '16:9'
  grid: top-band title/banner (+ optional scenario/phase header) + one full-width
    row of 3-6+ device mockups + optional caption/annotation band + optional footer
    chrome
  margins: even horizontal spacing between mockups in a row; generous vertical whitespace
    above/below the row
layout_zones:
- zone_id: title-band
  position: top-band
  approx_size: 100% x ~10%
  section_id: sec-title
- zone_id: scenario-header
  position: top-band (below title)
  approx_size: 100% x ~5-10%
  section_id: sec-scenario-banner
- zone_id: mockup-row
  position: center (full-width row)
  approx_size: 100% x ~40-55%
  section_id: sec-mockup-flow
- zone_id: annotation-band
  position: bottom-band (aligned beneath mockup-row) or overlaid per-screen
  approx_size: 100% x ~10-20%
  section_id: sec-annotation
- zone_id: footer-chrome
  position: bottom-strip
  approx_size: 100% x ~5%
  section_id: sec-nav-footer
reading_flow: 'Title (and optional scenario banner) first, then strict left-to-right
  progression through the device-mockup row, with per-screen captions or callouts
  read in sync immediately below or beside each frame; footer chrome (deck-navigation,
  logo) closes the read.

  '
color_palette:
  salesforce-reading: '#1B9BE0/#1E88E5 cyan title / #0B2E6B navy scenario banner /
    #1E6FE0 user chat bubble / #F1F1F1 agent chat bubble'
  big-basket-reading: '#2C2C2C phone bezel / #8DAE52 green in-app status bar / #8B1E1E
    red leader-line accent / #F5F6F1 near-white canvas'
  product-decipher-reading: '#0B3A40 dark-teal deck background / #D6262A red annotation
    / #F2A93B orange CTA highlight'
  winzoboss-reading: '#4B2E83-#6A3FA0 purple gradient / #F4511E red-orange title chip
    / #DC2626 red pointer-line arrows'
  conflict_note: OPEN — each deck's own brand palette drives the arrow/callout accent
    color; no shared hue across the 8 decks. Treat per-deck, not as one family token.
typography:
  family: sans-serif throughout all 8 decks
  weight_contrast: bold titles/scenario banners; caption weight ranges from bold underlined
    (makemytrip) to regular rounded-pill (salesforce) to none (kotak grid, which has
    no per-screen captions at all)
iconography: 'Realistic in-app UI chrome (nav bars, chat bubbles, status bars, form
  controls) reproduced inside each mockup; deck-level iconography limited to small
  chat/lock/mic glyphs in a few sources. Not the deck''s own decorative icon set.

  '
chart_patterns:
- None as standalone chart zones; winzoboss's framework-diagram-zone and kotak's embedded
  dashboard line-chart are both screenshot/adjacent-diagram content, not slide-level
  charts
section_archetypes:
- section_id: sec-title
  section_name: Flow/feature title
  section_archetype: slide-title
  parent_slide_archetype: ui-wireframe
  relative_position: top-band
  section_purpose: Names the flow, version, or feature set being walked through.
  expected_content_type: short topic/version headline, or (in some members) a claim-style
    sentence
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - 'OPEN — section-archetype label disagreement in the raw evidence: recorded as
    slide-title in big-basket/product-decipher/salesforce, but as key-message-banner
    in sud-life/makemytrip/salesforce-round3-p008/kotak, and as a distinct candidate:scenario-caption-banner
    in salesforce-round2-p009/round3-p009 for what is structurally the same header-zone
    role. Not resolved here — see Synthesis decisions.'
- section_id: sec-scenario-banner
  section_name: Persona/scenario or stage-group header
  section_archetype: phase-row
  parent_slide_archetype: ui-wireframe
  relative_position: top-band, below the title
  section_purpose: Groups or frames the mockup row under a named journey stage, persona
    scenario, or version label.
  expected_content_type: 3-4 stage-name header bars (makemytrip, sud-life), or a single
    full-width persona/scenario line (salesforce, labeled candidate:scenario-caption-banner
    in 2 of those 4 instances), or Version 1/Version 2 group tags (product-decipher)
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present in 5/11 members (sud-life, makemytrip, product-decipher, salesforce-round2-p009,
    salesforce-round3-p009); absent in the other 6 — genuinely optional, not just
    under-observed.
- section_id: sec-mockup-flow
  section_name: Sequential device-mockup row
  section_archetype: product-mockup
  parent_slide_archetype: ui-wireframe
  relative_position: 'center, full-width row (qualifier: or 2x2 grid in the kotak
    outlier)'
  section_purpose: Shows 3 or more app/product screens as a connected or grouped set,
    depicting breadth or sequence rather than one screen in depth.
  expected_content_type: 3-6+ phone-bezel (or, once, quadrant-grid) device frames
    with live-looking UI screenshots
  visual_priority: 1
  linked_block_schema_ids:
  - blk.product-mockup-flow.001
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Frame count ranges 3-6 in the core cluster, and up to ~11 combined across two
    sub-flows in the winzoboss outlier.
  - 'Connection style varies: explicit directional arrows between frames (salesforce
    round2/round3, product-decipher); no arrows, just independently captioned frames
    in a row (big-basket, sud-life); grouped under stage-header columns with no arrows
    (makemytrip); a 2x2 grid with no arrows and no shared narrative (strategy-kotak
    p009, OPEN outlier — see Synthesis decisions).'
- section_id: sec-annotation
  section_name: Per-screen narrative caption or pointer-line callout
  section_archetype: annotation-layer
  parent_slide_archetype: ui-wireframe
  relative_position: bottom-band beneath the mockup row, or overlaid per screen
  section_purpose: Explains what each screen in the sequence represents, either as
    a plain narrative step or as a pointed UI-element explanation.
  expected_content_type: a row of arrow-connected caption pills narrating the flow
    (salesforce), OR a single leader-line callout box per screen pointing at a specific
    element (big-basket, product-decipher, winzoboss, sud-life)
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  section_specific_rules:
  - 'OPEN — two non-interchangeable annotation conventions coexist in this cluster:
    (a) narrative caption-pill rows connected by arrows, describing the user''s action
    at each step (salesforce round2/round3: ''implementation-step'' archetype label);
    (b) pointer-line callouts tied to a specific on-screen element (big-basket, product-decipher,
    sud-life, winzoboss: ''annotation-layer''). These serve different purposes (step
    narration vs. UI-element explanation) and are not merged into one description.
    strategy-kotak p009 has neither (0 callouts on 4 screens).'
- section_id: sec-nav-footer
  section_name: Deck navigation / logo footer
  section_archetype: deck-navigation-tab
  parent_slide_archetype: ui-wireframe
  relative_position: bottom-strip
  section_purpose: Orients the audience within the deck's overall structure, or carries
    persistent brand chrome.
  expected_content_type: chevron breadcrumb with current stage highlighted + page-number
    badge, and/or a small logo mark
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in 5/11 members (product-decipher, salesforce-round2 both pages, salesforce-round3
    both pages, winzoboss); absent elsewhere.
block_schemas:
- blk.product-mockup-flow.001
content_fit_rules:
- Fits a 3-6+ screen user journey where the sequence/breadth across screens is the
  point, not deep annotation of any single screen.
- Does not fit a slide whose entire content is 1-2 screens explained in depth — see
  spec.ui-wireframe.annotated-screen-callout.001 for that case.
replication_rules:
- Keep device mockups as the atomic repeated unit, arranged left-to-right in reading
  order matching the user's actual path through the product.
- When directional arrows are used to connect frames, use exactly one arrow style/color
  per instance — do not mix arrow conventions within a single flow.
- When per-screen annotation is present, keep its vertical alignment locked to the
  mockup directly above/below it.
flexible_rules:
- Frame count may range 3-6 in a single row, or scale up (two parallel flows) in denser
  feature-showcase instances.
- Annotation style may be a narrative caption-pill row (arrow-connected, describing
  user actions) OR a pointer-line callout per screen (explaining a specific UI element)
  — this spec keeps both as valid, non-interchangeable readings rather than picking
  one as canonical.
- An optional scenario/persona banner or stage-grouping header may sit between the
  title and the mockup row.
- Optional deck-navigation or logo footer chrome may close the slide.
anti_patterns:
- Do not use this family for a single hero screen (even with many callouts) — that
  is the annotated-screen-callout family.
- Do not silently merge the two annotation conventions (narrative caption-pill vs.
  pointer-line callout) into one generic 'caption' description — they answer different
  questions (what did the user do vs. what is this control) and downstream generation
  should ask which is intended.
- Do not assume every multi-screen slide in this family uses connecting arrows — several
  corroborating members (big-basket, sud-life, makemytrip) use an unconnected row
  of independently captioned screens instead.
downstream_generation_notes: 'Retrieval requests for a "screen gallery" (several unrelated
  full screens with no shared narrative and no per-screen annotation, matching strategy-kotak
  p009) are a weak fit for this spec as currently scoped — flag this gap to the requester
  rather than forcing a match; see the OPEN item on the kotak outlier below.

  '
source_decks: 8
effective_source_decks: 7
lineage_note: 'Deck count overstates independent evidence: salesforce (2 decks ->
  1 voice). These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

Three or more device mockups run left-to-right across a full-width row (occasionally two
parallel rows/flows, or — in one outlier — a 2x2 grid), depicting a user's path through
several app screens or a set of related feature screens. An optional scenario/persona banner
or stage-grouping header sits above the row; per-screen annotation is either a narrative
caption pill connected by arrows, or a pointer-line callout into a specific UI element.
Optional deck-navigation or logo footer chrome may close the slide. The core of this cluster
(salesforce round2/round3, product-decipher, makemytrip, big-basket — 8 observations, 6 decks)
is tightly consistent on the "row of 3-6 screens depicting a journey" grammar; three members
(sud-life, winzoboss, kotak) are flagged outliers on density or connection style (see
Synthesis decisions).

## When to use / when not

**Use when:** the slide's job is to walk a multi-step journey or showcase breadth across
3 or more screens, where the sequence (or the set) matters more than any single screen's
detail.

**Avoid when:** the slide is really about one or two screens explained in annotated depth —
see `spec.ui-wireframe.annotated-screen-callout.001`. Avoid also forcing a slide with no
shared narrative and no per-screen annotation into this family purely because it shows
multiple screens (see the kotak grid outlier below).

## Section composition

Required across all 11 members: a title/header (`slide-title` or, in several members,
`key-message-banner` — see OPEN item) and a `product-mockup` row of 3+ screens. Optional:
a `phase-row`/scenario-banner header (5/11), per-screen `annotation-layer` (present in most
but split between two distinct conventions — see OPEN item), and a `deck-navigation-tab`
footer (5/11). Typical order: title (+ optional scenario/stage header), then the mockup row,
then optional caption/annotation band, then optional footer.

## Synthesis decisions

- **OPEN — header section-archetype label disagreement.** The same top-band header role is
  labeled `slide-title` in some members, `key-message-banner` in others, and a distinct
  `candidate:scenario-caption-banner` in two salesforce instances. Not resolved into one label
  here; the raw disagreement is preserved for orchestrator review (it mirrors an identical
  naming disagreement already flagged in the `section-divider--bare-label` family for this
  same "header text vs. banner claim" distinction).
- **OPEN — two non-interchangeable annotation conventions.** Narrative caption-pill rows
  connected by arrows (salesforce round2/round3, describing what the user does at each step)
  vs. pointer-line callouts into a specific UI element (big-basket, product-decipher,
  sud-life, winzoboss, explaining what a control is/does). These are different jobs, not
  cosmetic variants of one "caption" idiom — kept distinct rather than merged.
- **OPEN — density/structure outlier: prod-analytics-winzoboss5-national p008.** 13 sections
  on one slide (two parallel 5- and 6-screen flows, a framework-diagram-zone, two
  supporting-rationale panels, a prototype-link reference, full deck chrome) vs. the 3-6
  section norm elsewhere in this family. Kept as a member because it shares the core
  "annotated multi-screen flow" grammar, but flagged for the orchestrator to decide whether
  this warrants its own denser "feature-showcase" sub-family rather than folding into this
  one's confidence score.
- **OPEN — structural outlier: strategy-kotak p009.** A 2x2 grid of 4 unrelated full product
  screens with NO connecting arrows and NO annotation-layer callouts at all — arguably a third
  pattern ("screen gallery," proving product breadth rather than walking a journey or
  explaining a control) rather than a true instance of either ui-wireframe family drafted
  here. Retained as a thin, flagged member rather than silently excluded or force-fit; a sibling
  page in the same deck (p016) belongs instead to `annotated-screen-callout`, meaning this one
  deck alone corroborates both families plus this unresolved third pattern.
- Confidence set to 0.78: the 6-deck, 8-observation core (salesforce x2 rounds, product-decipher,
  makemytrip, big-basket) is strongly consistent and would support a higher score alone, but the
  three flagged outliers above (sud-life's embedded-hybrid framing, winzoboss's density, kotak's
  grid) are real structural spread, not noise, and are weighted down accordingly rather than
  averaged away.

## Source gallery

- `obs.finance-sud-life.p004` — 6-screen mockup row embedded in a larger process/journey
  hybrid slide (secondary: process).
- `obs.prod-analytics-big-basket-now-2024.p006`, `.p007` — 3-screen rows, own caption + one
  leader-line callout per screen, no connecting arrows.
- `obs.prod-analytics-makemytripyoungturks.p005` — 6 numbered screens across a 3-stage
  phase-row header.
- `obs.prod-analytics-product-decipher-iim-sambalpur-2024.p009` — 5 arrow-connected screens,
  Version 1/Version 2 stage labels, pointer-line callouts.
- `obs.prod-analytics-salesforce-round2.p008`, `.p009` — 4 arrow-connected screens, scenario
  banner, narrative caption-pill row, deck-nav footer.
- `obs.prod-analytics-salesforce-round3.p008`, `.p009` — same treatment, independent
  corroborating round/submission.
- `obs.prod-analytics-winzoboss5-national.p008` — dense outlier, two parallel flows + framework
  diagram + full chrome.
- `obs.strategy-kotak.p009` — 2x2 grid outlier, no arrows, no annotation.
