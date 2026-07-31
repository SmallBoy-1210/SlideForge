---
spec_id: spec.implementation.dashed-panel-network-map.001
spec_name: "Dashed Dual-Panel Production & Distribution Network"
slide_archetype: implementation
design_family: dashed-panel-network-map
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
confidence: 0.55
source_references:
  - source_id: src.test8
    pages: [4]
    note: >
      Sole contributing observation (obs.test8.p004). Single-source, single-observation draft
      — thin evidence. Classification itself is a hybrid (primary `implementation` 0.75,
      `secondary_archetype: competitive-landscape`) and the record's own family_hints flag
      that this page departs from this same deck's other implementation-adjacent pages
      (p002/p003, "dashed-zone infographic" style). Confidence held well below the 0.69
      single-source cap given the compounded hybrid-classification and self-noted
      stylistic-outlier signals.
visual_summary: >
  A dense, dual-panel execution slide with no unifying top-band title — each panel is
  self-labeled instead. A narrower left panel (~35% width) stacks a product/pricing table and
  flavour thumbnails over a horizontal Competitive Price Index bar row, then a separate
  Porter's Five Forces analysis (5 icon-labeled columns with circular directional-arrow
  ratings). A wider right panel (~65% width) holds a small labeled-box supply-chain node-flow
  diagram in its upper corner, overlaid on a large color-coded India distribution map with
  pin markers and a market-tier legend. Both panels sit inside dashed borders within the
  deck's light-blue outer frame.
use_cases:
  - "A production/go-to-market execution slide that must justify a distribution rollout with both competitive context (pricing, Porter's forces) and concrete network geography (factories, redistribution centers, phased map rollout) on one page"
  - "Backup-style execution evidence where self-labeled panels replace a single unifying headline, appropriate when the argument is 'here is the full operational picture' rather than one consulting-style takeaway"
canvas:
  aspect_ratio: "16:9"
  grid: "two dashed-bordered panels side by side (left ~35%, right ~65%) inside a light-blue outer frame; no top-band title"
  margins: "dense, panel-bordered grid with minimal whitespace between sub-elements"
layout_zones:
  - zone_id: pricing-panel
    position: "left-third (upper)"
    approx_size: "35% x 30%"
    section_id: sec-product-pricing-table
  - zone_id: cpi-panel
    position: "left-third (mid)"
    approx_size: "35% x 15%"
    section_id: sec-competitive-price-index
  - zone_id: porters-panel
    position: "left-third (lower) / bottom-strip"
    approx_size: "35% x 35%"
    section_id: sec-porters-five-forces
  - zone_id: supply-chain-flow
    position: "right-two-thirds (upper corner)"
    approx_size: "25% x 20%"
    section_id: sec-supply-chain-flow
  - zone_id: distribution-map
    position: "right-two-thirds"
    approx_size: "65% x 75%"
    section_id: sec-distribution-map
  - zone_id: footnote
    position: bottom-strip
    approx_size: "100% x 4%"
    section_id: sec-source-footnote
reading_flow: >
  Left panel establishes product/pricing facts first, then competitive price positioning, then
  Porter's-forces context; right panel's map dominates by area and closes the argument with
  concrete network geography and phased rollout.
color_palette:
  background: "#FFFFFF"
  outer_border: "#A9C9E8 light-blue — this deck's constant outer frame device (used on every non-bookend slide per _deck-tokens.yaml), not exclusive to this family"
  panel_headers: "#1B4F91 navy — panel headers and table header rows"
  rating_positive: "#4CAF50 green — favorable directional-rating icons"
  rating_negative: "#D32F2F red — unfavorable directional-rating icons"
  body_text: "#1A1A1A black"
typography:
  font_tendencies: "Sans-serif; bold caps panel headers; regular-weight table and map-legend text"
iconography: "Circular up/right/down directional-arrow rating icons for Porter's forces; colored map pin markers by facility type"
chart_patterns:
  - "Simple horizontal bar row for CPI comparison"
  - "India choropleth-style map with pin markers and market-tier shading legend (see blk.pin-marker-map.001, whose own source_references already include this exact page)"
section_archetypes:
  - section_id: sec-product-pricing-table
    section_name: "Product & Pricing table"
    section_archetype: evidence-block
    parent_slide_archetype: implementation
    relative_position: left-third
    section_purpose: "Specify the launch SKUs, flavours, and price/pack sizing for the new product."
    expected_content_type: "3 flavour thumbnail images + a weight/price/dimensions data table"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: []
    section_specific_rules: []
  - section_id: sec-competitive-price-index
    section_name: "Competitive Price Index bars"
    section_archetype: chart-zone
    parent_slide_archetype: implementation
    relative_position: left-third
    section_purpose: "Benchmark the proposed price-per-gram against competitor products."
    expected_content_type: "horizontal bar row comparing CPI (Rs/g) across 5 branded products"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: []
    section_specific_rules: []
  - section_id: sec-porters-five-forces
    section_name: "Porter's Five Forces analysis"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: implementation
    relative_position: bottom-strip
    section_purpose: "Assess competitive intensity/industry attractiveness backing the go/no-go rationale."
    expected_content_type: "5 icon-labeled columns, each with a directional-arrow rating icon and Low/Medium/High label"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: []
    section_specific_rules:
      - "The source observation's own zone_map narrative describes this panel as stacked below the pricing panel *within the left column*, while its relative_position field reads 'bottom-strip' (full-slide bottom edge) — an internal imprecision in the sole observation, not a cross-source conflict (see Synthesis decisions)."
  - section_id: sec-supply-chain-flow
    section_name: "Raw-material to distribution node flow"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: implementation
    relative_position: right-two-thirds
    section_purpose: "Show how raw-material sourcing states feed factories, which feed re-distribution centers, tagged by rollout phase."
    expected_content_type: "labeled boxes (source states, factories F1-F5, redistribution centers D1-D6) connected by arrows, with Phase 1/2/3 tags"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: []
    section_specific_rules: []
  - section_id: sec-distribution-map
    section_name: "India production & distribution map"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: implementation
    relative_position: right-two-thirds
    section_purpose: "Ground the distribution network in concrete geography, showing factory/redistribution-center locations and market-tier shading."
    expected_content_type: "color-coded India map with pin markers for factories/redistribution-centers, primary/secondary/tertiary market shading, and a market-tier legend"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.pin-marker-map.001"]
    section_specific_rules:
      - "Same map convention reused verbatim on p019 of this same deck (as-is vs to-be network states) per blk.pin-marker-map.001's own visual_rules."
  - section_id: sec-source-footnote
    section_name: "Sources citation strip"
    section_archetype: source-footnote-strip
    parent_slide_archetype: implementation
    relative_position: bottom-strip
    section_purpose: "Disclose the data sources backing the pricing/distribution figures."
    expected_content_type: "small italic one-line citation list"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: []
    section_specific_rules: []
block_schemas: ["blk.pin-marker-map.001"]
content_fit_rules:
  - "Fits a production/distribution execution argument that needs competitive-pricing context, an industry-attractiveness framework, and concrete network geography all on one page"
  - "Best where each panel can be self-labeled rather than requiring one unifying key-message headline"
replication_rules:
  - "Keep panels self-labeled with no overarching top-band title — this is the record's own explicit departure from this deck's other implementation-adjacent pages (p002/p003 dashed-zone infographic style, which do use a title band)"
  - "Keep the light-blue outer-frame border, consistent with this deck's constant chrome device"
  - "Reuse the pin-marker-map convention (blk.pin-marker-map.001) rather than inventing a new map treatment, since this deck repeats it verbatim on p019"
flexible_rules:
  - "Left-panel sub-section composition (pricing table + CPI bars + Porter's forces) could plausibly compress or expand with fewer/more competitive dimensions — untested with only one observation"
  - "Right-panel map/flow-diagram proportions may vary with network complexity"
anti_patterns:
  - "Do not assume this panel-self-labeling convention is this deck's default implementation treatment — the record itself flags it as a departure from sibling pages p002/p003"
  - "Do not treat the Porter's Five Forces panel as this archetype's typical framework-diagram-zone use — it is borrowed from competitive-landscape territory, reflected in this slide's secondary_archetype tag"
downstream_generation_notes: >
  Reuses blk.pin-marker-map.001 (confidence 0.70, three-deck evidence) for the distribution-map
  section — that block is comparatively well-evidenced even though this family spec around it
  is not. Orchestrator should weigh whether this family is better read as a
  `implementation`/`competitive-landscape` hybrid template rather than a pure implementation
  family, given the secondary_archetype tag and the Porter's-forces content.
token_overrides:
  outer_border: "#A9C9E8 (this deck's deck-wide frame device, not family-specific)"
---

## Visual description

Two dashed-bordered panels sit side by side inside the deck's light-blue outer frame, with no
unifying top-band title — each panel carries its own header instead. The narrower left panel
stacks a product/pricing table and flavour thumbnails over a horizontal Competitive Price
Index bar row, then a Porter's Five Forces analysis of 5 icon-labeled force categories with
circular directional-arrow ratings. The wider right panel holds a small labeled-box
supply-chain flow diagram in its upper corner, overlaid on a large color-coded India
distribution map with pin markers and a market-tier legend. A small italic source citation
closes the bottom edge.

## When to use / when not

Use where a production/distribution execution argument needs competitive pricing context, an
industry-attractiveness framework, and concrete network geography together on one dense page,
and where self-labeled panels (rather than one consulting-style headline) suit the content.
Do not use where a single unifying takeaway sentence is needed — this family has no
key-message-banner or executive-takeaway section at all, by design. Do not default to this
treatment for typical implementation slides in this same deck: the record itself flags this
page as a stylistic departure from its sibling p002/p003 pages.

## Section composition

Required, in observed order within each panel: left panel — pricing table (`evidence-block`)
-> CPI bars (`chart-zone`, optional) -> Porter's Five Forces (`framework-diagram-zone`); right
panel — supply-chain node flow (`framework-diagram-zone`) -> distribution map
(`framework-diagram-zone`). A source-footnote strip (optional) closes the slide. With only one
observation, "required" here reflects this single deck's authoring choice, not a corroborated
frequency — treat as provisional, per the same caveat used for this archetype's other
single-source drafts.

## Synthesis decisions

- **Thin evidence (OPEN).** Exactly one observation contributes. Confidence set at 0.55,
  meaningfully below the 0.69 single-source ceiling, because of the compounding hybrid-
  classification and self-flagged stylistic-outlier signals below.
- **OPEN — hybrid archetype fit.** The sole observation classifies primary `implementation`
  at only 0.75 confidence (the lowest classification confidence among this archetype's 6
  contributing observations) with `secondary_archetype: competitive-landscape` — the Porter's
  Five Forces panel and Competitive Price Index bars are argument content borrowed from
  competitive-positioning territory, not native implementation content. This dual identity is
  recorded here unreconciled; it is an orchestrator-level call whether this family should be
  cross-referenced under `competitive-landscape` as well (per task boundary, no cross-archetype
  merge is attempted in this draft).
- **OPEN — internal position-label imprecision.** The observation's own `zone_map` narrative
  places the Porter's Five Forces panel stacked *within the left column*, below the pricing
  table, but its `relative_position` field on `sec-porters-five-forces` reads `bottom-strip`
  (which normally denotes a full-slide bottom edge). This is a minor internal inconsistency in
  the sole source record, not a cross-source conflict — flagged rather than silently
  normalized to one reading.
- **Deck-internal signal, not resolved here:** the extracting agent's own family_hints call
  out that this page "departs from p002/p003's dashed-zone infographic style" within the same
  deck — a self-noted stylistic outlier that is one more reason this draft stays well under
  the single-source cap rather than at it.

## Source gallery

- `src.test8` p4 (obs.test8.p004) — sole source. "Over the Wall" (Saffola Super Oats / Marico
  case, JBIMS Mumbai); dual-panel product-pricing + Porter's-forces + supply-chain/distribution-
  map execution slide.
