---
spec_id: spec.customer-persona.infographic-persona-quadrant.001
spec_name: "Infographic Persona Quadrant"
slide_archetype: customer-persona
design_family: infographic-persona-quadrant
source_references:
  - source_id: src.test8
    pages: [2]
    note: >-
      Single-source spec — thin evidence. obs.test8.p002: a 3-band dashed
      sage-green-divided, light-blue-bordered infographic poster where a
      target-group persona trio (bottom-right) is one of six quadrant zones,
      subordinate to a market-opportunity/market-sizing/primary-research
      narrative. Classified customer-persona primary / problem-framing
      secondary (hybrid). Same "dashed-infographic" chassis as this deck's
      p003/p004/p006 per its own family_hints, but this is the only page in
      the sampled corpus classified to `customer-persona` from this source.
confidence: 0.6
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >
  A dense 3-band infographic poster bounded by a light-blue outer frame and
  partitioned by dashed sage-green rules. Band 1 pairs an existing-product
  portfolio row with an "Opportunity + Capability" framework box. Band 2
  pairs navy filled-circle market-sizing stat callouts (with hand-drawn-style
  CAGR arrows) against a stack of primary-research percentage-finding rows.
  Band 3 — the only band carrying actual persona content — pairs irregular
  cartoon speech-bubble pain-point callouts against a trio of named
  target-group persona cards (photo + age range + "Motivation" + "Needs &
  Wants" verbatim quote). Persona content is visually real but subordinate:
  roughly one-sixth of total slide area, framed by and dependent on the
  market-opportunity argument built above it.
use_cases:
  - "Slides that must justify a target-group profile as the payoff of a market-opportunity/capability argument, rather than presenting personas as the slide's sole subject."
  - "Decks whose established chassis is a dense, dashed-band infographic poster reused across multiple analysis/recommendation beats (confirmed elsewhere in this same source's body-slide family)."
canvas:
  aspect_ratio: "16:9"
  margins: "Thick light-blue outer border frame; tight, grid-packed panels within dashed-rule zones; minimal internal whitespace."
layout_zones:
  - zone_id: zone-product-portfolio
    position: top-band
    approx_size: "~75% width, left"
    section_id: sec-product-portfolio
  - zone_id: zone-opportunity-capability
    position: top-right
    approx_size: "~25% width"
    section_id: sec-opportunity-capability
  - zone_id: zone-market-stats
    position: center-left
    approx_size: "~50% width x ~30% height"
    section_id: sec-market-evaluation-stats
  - zone_id: zone-research-stats
    position: center-right
    approx_size: "~50% width x ~30% height"
    section_id: sec-primary-research-stats
  - zone_id: zone-pain-points
    position: bottom-left
    approx_size: "~50% width x ~30% height"
    section_id: sec-pain-points
  - zone_id: zone-target-personas
    position: bottom-right
    approx_size: "~50% width x ~30% height"
    section_id: sec-target-personas
reading_flow: >
  Top band anchors the existing brand portfolio then pivots to an
  opportunity+capability logic; middle band supplies market-size and
  research-validated demand numbers; bottom band grounds the opportunity in
  named personas' pain points and quotes; footer closes with sourcing.
color_palette:
  border: "#A9C9E8 light-blue outer frame"
  divider: "#9DBE8B dashed sage-green zone dividers"
  fill_primary: "#1B4F91 navy-blue filled boxes/circles with white text"
  fill_tint: "#DCEBF9 light-blue tint panels for research stat rows"
  background: "#FFFFFF"
typography:
  headers: "Bold sans-serif caps for section headers ('SAFFOLA NEXT STOP', 'MARKET EVALUATION', 'PAIN POINTS')"
  stats: "Bold numerals for stats; regular weight for supporting text"
iconography: "Flat colored line icons (lightbulb, money bag, muscle/heart, speech-bubble personas) paired 1:1 with each stat/insight block."
chart_patterns:
  - "two proportionally-scaled navy filled circles as a stat-bubble callout for market sizing, with hand-drawn-style CAGR arrow annotations"
section_archetypes:
  - section_id: sec-product-portfolio
    section_name: "Existing-product row"
    section_archetype: logo-strip
    parent_slide_archetype: customer-persona
    relative_position: top-band
    section_purpose: "Establish the existing product portfolio as the brand-extension starting point."
    expected_content_type: "row of product packshot images each with a short label"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: repeated-fixed
  - section_id: sec-opportunity-capability
    section_name: "Opportunity + Capability framing"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: customer-persona
    relative_position: top-right
    section_purpose: "Frame the brand-extension logic as opportunity x capability."
    expected_content_type: "two stacked labeled boxes joined by a plus sign, each with a one-line supporting stat"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-market-evaluation-stats
    section_name: "Market sizing stat circles"
    section_archetype: stat-cluster
    parent_slide_archetype: customer-persona
    relative_position: center-left
    section_purpose: "Quantify the addressable market size and growth rate underpinning the opportunity."
    expected_content_type: "2 large filled circles with currency figures + CAGR% arrow annotations"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.stat-ring-badge.001"]
  - section_id: sec-primary-research-stats
    section_name: "Primary research findings"
    section_archetype: evidence-block
    parent_slide_archetype: customer-persona
    relative_position: center-right
    section_purpose: "Substantiate consumer demand for the new product concept with primary-research percentages."
    expected_content_type: "4 stacked rows, each a bold percentage figure beside a one-line finding"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
  - section_id: sec-pain-points
    section_name: "Consumer pain-point call-outs"
    section_archetype: insight-card
    parent_slide_archetype: customer-persona
    relative_position: bottom-left
    section_purpose: "Ground the market opportunity in specific consumer pain points, each attributed to a named persona."
    expected_content_type: "cartoon speech-bubble pain-point phrase + small persona icon/name caption"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.insight-card.001"]
    section_specific_rules:
      - "4 bubbles at varied heights/sizes around a central label — irregular, not a uniform grid."
  - section_id: sec-target-personas
    section_name: "Target-group persona trio"
    section_archetype: persona-card
    parent_slide_archetype: customer-persona
    relative_position: bottom-right
    section_purpose: "Profile the 3 target-group segments with motivation and a verbatim need/want quote each."
    expected_content_type: "photo + age-range label + 'Motivation' heading + verbatim quote, repeated 3x"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.icon-label-list.001"]
    section_specific_rules:
      - "Header line spans above the trio as shared context ('TARGET GROUP: ...')."
      - "Occupies roughly one-sixth of total slide area — a subordinate zone within a market-opportunity argument, not the slide's dominant subject (contrast with `dashed-outline-persona-dashboard`, where persona cards fill the top two-thirds)."
block_schemas:
  - "blk.stat-ring-badge.001"
  - "blk.insight-card.001"
  - "blk.icon-label-list.001"
content_fit_rules:
  - "Fits exactly 3 named target-group personas paired with a market-sizing + primary-research argument above — the persona zone is not designed to stand alone or expand to fill more of the canvas."
  - "Requires all 6 zones (portfolio, opportunity/capability, market stats, research stats, pain points, personas) to read as a complete argument; dropping the market/research bands would leave the persona content under-justified."
replication_rules:
  - "Persona content must remain the payoff/bottom band of a market-opportunity narrative, not the slide's primary subject — this is the family's defining structural choice."
  - "Dashed sage-green dividers inside a light-blue outer border frame are the chassis signature distinguishing this from the deck's bookend and appendix families (per source family_hints)."
  - "CAVEAT: drawn from a single primary source (n=1), and the classifier scored this slide a hybrid (customer-persona primary 0.72 / problem-framing secondary) — both the single-source cap and the hybrid-signal weakness pull confidence below the rubric's already-low single-source ceiling. Set at 0.60, well under the 0.69 cap."
flexible_rules:
  - "Icon style is opportunistic/stock-sourced per the source deck-tokens record (mismatched stroke weights) — not a fixed icon system to replicate exactly."
  - "Number of primary-research finding rows (4 observed) may flex with available data."
anti_patterns:
  - "Do not treat this family as a general-purpose persona template — it is specifically a market-opportunity justification device with personas as supporting payoff, not a slide whose main job is introducing personas."
  - "Do not merge with `dashed-outline-persona-dashboard` (src.test2 p003) — that family gives persona cards top-two-thirds dominance with an entirely different dashed-black-card/donut-chart grammar; the two are visually and structurally distinct treatments from different sources, kept separate per the orchestrator's cross-deck conflict rule rather than averaged into one hybrid family."
downstream_generation_notes: >
  Because this slide is a genuine primary/secondary hybrid (customer-persona/
  problem-framing), downstream retrieval for a pure "introduce our personas"
  request should treat this family as a weaker match than
  `dashed-outline-persona-dashboard` and prefer it only when the target slide
  also needs to carry a market-sizing argument in the same beat.
token_overrides:
  note: >
    Navy/light-blue/sage-green palette and the outer-border-frame device are
    specific to this source's "dashed-infographic" content-slide family (per
    its own deck-tokens record) — not verified against other decks, treat as
    family-level.
---

## Visual description

A dense 3-band infographic poster inside a thick light-blue outer border,
partitioned by dashed sage-green dividers. The top band pairs an
existing-product portfolio row with a stacked "Opportunity + Capability"
framework box. The middle band pairs two large navy filled-circle
market-sizing stat callouts (with hand-drawn-style CAGR arrows) against four
stacked primary-research percentage-finding rows. The bottom band — the only
band carrying persona content — pairs four irregular cartoon speech-bubble
pain-point callouts against a trio of named target-group persona cards
(photo, age range, "Motivation" heading, verbatim "Needs & Wants" quote). A
small source-citation strip closes the slide at the bottom-left. Persona
content here is real but visually subordinate: roughly one-sixth of the
slide, positioned as the payoff of a market-opportunity argument built above
it rather than as the slide's dominant subject.

## When to use / when not

Use when: named target-group personas need to be justified as the outcome of
a market-sizing and capability argument on the same slide, and the deck's
established chassis is a dense dashed-band infographic poster reused across
analytical beats.

When not to use: personas are the slide's sole subject and should dominate
the canvas — see `dashed-outline-persona-dashboard` (a different source's
treatment) for that case instead. Do not treat the two as interchangeable.

## Section composition

Required: `framework-diagram-zone` (opportunity/capability), `stat-cluster`
(market sizing), `evidence-block` (research findings), `persona-card`
(target-group trio, bottom-right). Optional: `logo-strip` (product
portfolio, top), `insight-card` (pain-point bubbles, bottom-left),
`source-footnote-strip` (bottom).

Order: product portfolio + opportunity/capability -> market stats + research
stats -> pain points + target personas -> source footnote.

## Synthesis decisions

- No within-cluster conflicts to reconcile — single-observation cluster (n=1
  page, n=1 source). Flagged as thin evidence.
- **Cross-deck note (not a merge):** `src.test2` p003 is also classified
  `customer-persona` but gives persona cards top-two-thirds dominance using
  an entirely different dashed-black-card/donut-chart grammar with no
  market-sizing framing at all. These are genuinely different treatments —
  kept as two separate single-source families (`dashed-outline-persona-
  dashboard` and this one) rather than merged, consistent with the
  instruction to check honestly rather than default to either splitting or
  merging. The orchestrator may want to revisit if further examples of
  either pattern surface.
- Confidence set to 0.60, below the rubric's 0.69 single-source ceiling:
  this record's own classification confidence (0.72) already reflects a
  genuine primary/secondary hybrid (customer-persona / problem-framing), and
  the confidence rubric directs an additional downward adjustment for
  single-source specs on top of that hybrid weakness. `status:
  review-required`.

## Source gallery

- `src.test8`, p.2 — customer-persona (primary and only member; hybrid,
  secondary problem-framing).
