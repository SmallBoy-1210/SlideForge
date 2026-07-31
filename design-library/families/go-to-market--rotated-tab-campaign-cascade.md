---
spec_id: spec.go-to-market.rotated-tab-campaign-cascade.001
spec_name: "Go-to-Market — Rotated-Tab Campaign Cascade"
slide_archetype: go-to-market
design_family: rotated-tab-campaign-cascade
source_references:
  - source_id: src.marketing-asian-paints-canvas-2020-2
    pages: [5]
    note: >
      Shares the identical red-vertical-rotated-tab convention (POSITIONING/PLACE/CAMPAIGNS/
      EXTERNAL TRIGGERS/INVESTMENT), light-blue neutral box fill, and dashed-border campaign
      card idiom with src.marketing-asian-paints-canvas-2020-3 below — both decks are
      independent team submissions to the same "Canvas 2020" competition edition and almost
      certainly received the same official template.
  - source_id: src.marketing-asian-paints-canvas-2020-3
    pages: [8, 9]
    note: >
      Same rotated-tab device (POSITIONING/PLACE/CAMPAIGNS on p008; CAMPAIGNS/REPEAT PURCHASE
      on p009), same dashed-border campaign-card idiom, same red/gold/light-blue palette.
confidence: 0.72
status: usable
visual_summary: >
  A deck-navigation chevron strip (5 fixed labels, current step gold) sits top-band, followed
  by a body organized into vertical bands each labeled by a bold red rotated (90-degree)
  vertical side-tab (POSITIONING, PLACE, CAMPAIGNS, EXTERNAL TRIGGERS, INVESTMENT). Each tab
  labels either a stack of light-blue statement boxes, a bulleted channel/tactic list, or a row
  of dashed-border campaign-showcase cards (italic script/hashtag heading + photo/mockup +
  bullets). A vertical flywheel-style execution-step diagram (stacked boxes + one continuous
  connecting arrow) frequently anchors the left column. No numeric charts appear.
use_cases:
  - "A go-to-market slide built around a 4Ps-style (Positioning/Place/Promotion via named
     Campaigns) narrative that wants a clear, repeatable zone-labeling device rather than
     unlabeled boxes"
  - "A deck that already uses this rotated-tab convention on adjacent non-go-to-market slides
     and wants visual continuity for its go-to-market pages"
canvas:
  aspect_ratio: "16:9"
  grid: "Top-band deck-nav chevron; body organized into 2-4 vertical bands, each opened by a
    rotated side-tab; campaign cards arranged in a horizontal dashed-border row where present"
  margins: "Dense; rotated tabs create a hard left edge per band; dashed borders mark
    self-contained content units"
layout_zones:
  - zone_id: deck-nav
    position: "top-band"
    section_id: sec-deck-nav
  - zone_id: strategy-flywheel
    position: "left-third, full-height"
    section_id: sec-core-strategy-flow
  - zone_id: positioning-band
    position: "top-center"
    section_id: sec-positioning-place
  - zone_id: campaigns-band
    position: "center band, full-width"
    section_id: sec-campaign-cards
  - zone_id: closing-tactic-band
    position: "bottom band (left/right pair)"
    section_id: sec-closing-tactics
reading_flow: >
  Deck-nav first; then, in parallel, top-down through the core-strategy flywheel (left column)
  while reading the rotated-tab bands left-to-right/top-to-bottom (Positioning -> Place);
  through the full-width Campaigns divider into the row of campaign cards; ending at the
  bottom-band closing-tactic pair.
color_palette:
  red: "#C0202D / #C0272D (rotated tabs, nav chevrons, dashed-border accents)"
  gold: "#F2B705 (current-step chevron highlight)"
  light_blue: "#C9DCF0 / #BDD7EE (neutral content-box fill)"
  blue: "#1F4FCC / #2E75B6 (inline label emphasis, flywheel connector)"
typography:
  font_tendency: "Sans-serif; bold white on rotated tabs; italic bold script for campaign
    hashtag/tagline headings; regular body bullets"
iconography: "Native full-color social/brand-platform glyphs (Instagram, Facebook, Google,
  Twitter, Snapchat) inlined in bullet text; minimal generic line-icon use"
chart_patterns:
  - "None — the only 'diagram' is the vertical flywheel (stacked boxes + one continuous arrow)"
section_archetypes:
  - section_id: sec-deck-nav
    section_name: "Deck progress chevron strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: go-to-market
    relative_position: top-band
    section_purpose: "Shows deck progress with the current section gold-highlighted."
    expected_content_type: "5 fixed chevron labels, one highlighted"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
  - section_id: sec-core-strategy-flow
    section_name: "Core-strategy execution flywheel"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: go-to-market
    relative_position: "left-third, full-height"
    section_purpose: "Frames the plan as a sequential loop from strategy pillars through
      campaigns to reinforced repeat purchase."
    expected_content_type: "bullet list + 5 stacked rounded boxes joined by one continuous
      downward arrow"
    visual_priority: 1
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Present on canvas-2020-2 p005 and canvas-2020-3 p008 (as an 'execution step flow');
         both decks render it as a single continuous visual flow, not discrete bullets."
  - section_id: sec-positioning-place
    section_name: "Positioning / Place rotated-tab bands"
    section_archetype: insight-card
    parent_slide_archetype: go-to-market
    relative_position: "center column"
    section_purpose: "States brand positioning statements and the channel/place mix."
    expected_content_type: "red rotated vertical tab beside 2-3 stacked light-blue statement or
      bullet boxes"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
  - section_id: sec-campaign-cards
    section_name: "Named-campaign showcase cards"
    section_archetype: insight-card
    parent_slide_archetype: go-to-market
    relative_position: "center band, full-width row"
    section_purpose: "Grounds the strategy in 2-3 concrete named campaigns with their own
      hashtag/creative concept."
    expected_content_type: "dashed-border box: italic/script campaign name + photo or social
      mockup + 2-column or bulleted tactic list"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "3 cards on canvas-2020-2 p005; 1 card on canvas-2020-3 p008; 2 cards on canvas-2020-3
         p009 — count flexes with how many named campaigns the plan wants to showcase."
  - section_id: sec-closing-tactics
    section_name: "External Triggers / Investment (or Repeat Purchase) closing pair"
    section_archetype: next-step-callout
    parent_slide_archetype: go-to-market
    relative_position: "bottom band, left/right pair"
    section_purpose: "Closes the argument with the mechanism sustaining post-campaign
      engagement/repeat purchase."
    expected_content_type: "rotated tab + dashed-border box pair, each with a nested blue
      inner label"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-fixed
block_schemas: ["blk.chevron-nav-strip.001"]
content_fit_rules:
  - "Fits a 4Ps-flavored go-to-market narrative (positioning, place/channel, named campaigns,
     repeat-purchase mechanics) that benefits from a repeatable zone-labeling device"
  - "Campaign-card count flexes from 1 to 3 depending on how many concrete campaigns the plan
     showcases"
replication_rules:
  - "Keep the red rotated (90-degree) vertical side-tab as the zone-labeling device for every
     major band — this is the family's structural signature, confirmed identically across 2
     independent deck sources"
  - "Keep dashed borders as the default self-contained-content-unit container"
flexible_rules:
  - "Presence and exact position of the core-strategy flywheel diagram may flex"
  - "Number of campaign cards and closing-tactic pairs flexes per page"
anti_patterns:
  - "Do not replace the rotated vertical tab with a plain horizontal header bar — the rotation
     is confirmed identically across both contributing decks and is this family's
     distinguishing trait versus this archetype's other, horizontally-labeled families"
downstream_generation_notes: >
  Both contributing decks are independent team submissions to the same competition edition
  ("Canvas 2020"); the near-identical chrome strongly suggests a shared official template
  rather than coincidental convergent design. Orchestrator should verify against the original
  competition template if available, since that would raise this from "two independent decks"
  to "one shared template, two instantiations" for confidence-scoring purposes.
token_overrides:
  competition_brand: "Asian Paints Canvas 2020 edition template — red/gold/light-blue
    (src.marketing-asian-paints-canvas-2020-2, src.marketing-asian-paints-canvas-2020-3)"
---

## Visual description

A 5-step deck-navigation chevron (current step gold) opens the page. The body is organized
into vertical bands, each labeled by a bold red rotated vertical side-tab (POSITIONING, PLACE,
CAMPAIGNS, EXTERNAL TRIGGERS/INVESTMENT or REPEAT PURCHASE). A left-column vertical flywheel
diagram — stacked light-blue rounded boxes joined by one continuous downward arrow — often
frames the overall strategy loop. A full-width "CAMPAIGNS" divider introduces 1-3 dashed-
border campaign-showcase cards, each pairing an italic script/hashtag campaign name with a
photo or social-post mockup and a tactic bullet list. A closing left/right pair of rotated-tab
boxes (External Triggers + Investment, or Campaigns + Repeat Purchase) ties the argument to a
repeat-purchase mechanism.

## When to use / when not

Use for a 4Ps-style go-to-market slide (positioning, place, named campaigns, repeat-purchase
mechanics) in a deck that already uses this rotated-tab zone-labeling convention elsewhere and
wants visual continuity. Do not use where the plan has no distinct named campaigns to showcase
— the dashed-border campaign-card row is a required, not optional, element of this family.

## Section composition

Required, in observed order: deck-nav chevron -> Positioning/Place rotated-tab bands
(insight-card) -> full-width Campaigns divider -> campaign showcase cards (repeated-fixed,
1-3 depending on page) -> closing tactic pair (optional). The core-strategy flywheel diagram
is optional and was observed on 2 of 3 pages.

## Synthesis decisions

- **Cross-deck corroboration, not single-source.** Unlike most go-to-market families in this
  batch, this pattern is confirmed identically across 2 independent deck sources
  (marketing-asian-paints-canvas-2020-2 and -2020-3) — both from the same competition edition
  ("Canvas 2020"), which is the most likely explanation for the near-exact chrome match rather
  than independent convergent design. Confidence set at 0.72, above the single-source 0.69 cap,
  but still `review-required` given only 3 total observations and the possibility that this is
  really "one shared template, two teams" rather than two independently-designed decks.
- **OPEN — shared-template question.** If the 2020 competition organizers issued this exact
  template, the "family" is really a template instantiation, not an emergent design pattern —
  an orchestrator call, not resolved here.
- No section-ordering or zone-geometry conflicts between the 3 contributing pages; all three
  agree on the rotated-tab device and dashed-border card idiom. Only the flywheel diagram's
  presence and campaign-card count vary, which is treated as `flexible_rules`.

## Source gallery

- src.marketing-asian-paints-canvas-2020-2, page 5 — Core strategy, Positioning/Place,
  3 campaign cards, External Triggers/Investment close.
- src.marketing-asian-paints-canvas-2020-3, page 8 — Core strategy flow, Positioning/Place,
  1 campaign showcase card ("Har ghar Rangeen").
- src.marketing-asian-paints-canvas-2020-3, page 9 — 2 campaign showcase cards
  (#PaintYourImaginationAtHome, Khushiyon ke rang), Repeat Purchase close.
