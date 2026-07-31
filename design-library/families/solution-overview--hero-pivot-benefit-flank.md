---
spec_id: spec.solution-overview.hero-pivot-benefit-flank.001
spec_name: Hero-Logo Pivot with Flanking Benefit Boxes
slide_archetype: solution-overview
design_family: hero-pivot-benefit-flank
source_references:
  - source_id: src.test8
    pages: [3]
    note: "THIN EVIDENCE — single observation. Saffola Super Oats 'OUR BIG IDEA' pitch, Marico case."
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >-
  A light-blue-bordered infographic-poster page organized around a centered product hero-logo
  as the visual pivot, flanked symmetrically by 4 benefit boxes (2 left / 2 right), each
  down-arrow-connected to the hero. Beneath that, a navy formula box states the product's
  composition as a concrete ratio, flanked by green-checkmark rationale bullets. A dashed
  sage-green divider splits the canvas roughly in half; the lower half is itself split by a
  dashed vertical divider into a left column (dehydration-process diagram stacked over a
  sourcing map) and a right column (a stakeholder business-case list).
use_cases:
  - "Naming and branding a physical/consumer product idea with a memorable hero mark before detailing its formulation"
  - "Pitches needing to justify both a technical/sourcing rationale (left) and a business-case payoff for the client/sponsor (right) on one slide"
  - "Product pitches with an exact, quotable composition ratio worth isolating in its own formula panel"
canvas:
  aspect_ratio: "16:9"
  grid: "top half: hero-logo + 4 flanking benefit boxes + formula/checkmark strip / dashed horizontal divider / bottom half: dashed-vertical-divided process+sourcing (left) vs business-case (right)"
  margins: "light-blue outer border frame; generous internal box padding"
layout_zones:
  - zone_id: title-kicker
    position: "top-band"
    approx_size: "100% x ~6%"
    section_id: sec-slide-title
  - zone_id: hero-logo
    position: "top-center"
    approx_size: "~30% x ~25%"
    section_id: sec-product-hero-logo
  - zone_id: benefit-boxes
    position: "top-band"
    approx_size: "flanking hero, 2 left / 2 right"
    section_id: sec-benefit-callouts
  - zone_id: formula-panel
    position: "center"
    approx_size: "~60% x ~10%"
    section_id: sec-formula-box
  - zone_id: process-sourcing-column
    position: "bottom-left"
    approx_size: "50% x ~40%"
    section_id: sec-dehydration-process
  - zone_id: business-case-column
    position: "bottom-right"
    approx_size: "50% x ~40%"
    section_id: sec-marico-business-case
reading_flow: >-
  Title/hero anchor attention center-top -> eye scans out to the 4 flanking benefit claims ->
  drops to the formula statement as the concrete "so what" -> splits bottom-left
  (process/sourcing justification) vs. bottom-right (business-case payoff).
color_palette:
  outer-border: "#A9C9E8 light blue"
  content-box-fill: "#DCEBF9 light blue"
  formula-box: "#1B4F91 navy with white text"
  brand-mark: "#D32F2F / #F4C430 red/gold (product logo colors)"
  checkmarks: "#4CAF50 green"
  body-text: "#1A1A1A black"
typography:
  family: "sans-serif; bold caps for section headers; bold lead-in phrases within paragraphs followed by regular-weight explanation — a recurring inline-emphasis convention across the source deck"
  spacing_rhythm: "tight grid within dashed zone dividers; generous internal box padding"
iconography: >-
  Flat colored icons paired 1:1 with each benefit box (protein jar, grain-seed circle, elderly
  figure, scale/balance); steaming-pot icons in the process flow; watering-can/handshake/
  trophy/growth-arrow icons in the business-case list.
chart_patterns:
  - "None — process flow uses connector arrows/plus/equals operators rather than an axis chart"
section_archetypes:
  - section_id: sec-slide-title
    section_name: "Big-idea kicker"
    section_archetype: slide-title
    parent_slide_archetype: solution-overview
    relative_position: top-band
    section_purpose: "Announce that the slide reveals the team's central proposed solution."
    expected_content_type: "short centered bold caption"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-product-hero-logo
    section_name: "Product hero-logo mark"
    section_archetype: hero-visual
    parent_slide_archetype: solution-overview
    relative_position: top-center
    section_purpose: "Name and brand the proposed product as the visual centerpiece of the pitch."
    expected_content_type: "product logo lockup with product name"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-benefit-callouts
    section_name: "Flanking benefit boxes"
    section_archetype: insight-card
    parent_slide_archetype: solution-overview
    relative_position: top-band
    section_purpose: "State the key benefit claims that justify the big idea."
    expected_content_type: "icon + bold claim heading + 1-2 line supporting text"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.insight-card.001"]
    section_specific_rules:
      - "Exactly 4 boxes, arranged 2-left/2-right, flanking the central hero logo."
  - section_id: sec-formula-box
    section_name: "Composition formula statement"
    section_archetype: recommendation-panel
    parent_slide_archetype: solution-overview
    relative_position: center
    section_purpose: "State the recommended product composition as a concrete ratio."
    expected_content_type: "two boxes joined by a plus sign stating an ingredient/component ratio"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-formula-checkmarks
    section_name: "Formula rationale checklist"
    section_archetype: supporting-rationale
    parent_slide_archetype: solution-overview
    relative_position: center
    section_purpose: "Support the chosen composition with short benefit-restating checkmarked bullets."
    expected_content_type: "green checkmark + short benefit phrase, flanking the formula box"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-fixed
  - section_id: sec-dehydration-process
    section_name: "Process/sourcing rationale diagram"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: solution-overview
    relative_position: bottom-left
    section_purpose: "Explain the technical or sourcing rationale behind a key ingredient/component decision."
    expected_content_type: "sequence of icons each labeled with a value, linked by arrow/plus/equals connectors, plus a map/sourcing note"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-marico-business-case
    section_name: "Sponsor business-case list"
    section_archetype: evidence-block
    parent_slide_archetype: solution-overview
    relative_position: bottom-right
    section_purpose: "Justify the strategic/financial upside of the idea from the sponsor's perspective."
    expected_content_type: "icon + bold-lead-in sentence, stacked list of business-rationale points"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-variable
  - section_id: sec-source-footnote
    section_name: "Source citation strip"
    section_archetype: source-footnote-strip
    parent_slide_archetype: solution-overview
    relative_position: bottom-strip
    section_purpose: "Disclose data/reference sources backing the pitch."
    expected_content_type: "small italic one-line citation list"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
block_schemas:
  - "blk.insight-card.001"
content_fit_rules:
  - "Benefit-box content must fit 4 short (1-2 line) claims to preserve the 2-left/2-right symmetric flank around the hero."
  - "Formula panel is limited to a 2-term ratio statement — more than 2 components would break the plus-sign-join visual grammar."
  - "Bottom-half needs two roughly balanced content loads (process/sourcing vs. business case) to justify the dashed vertical split."
replication_rules:
  - "Hero-logo pivot is always centered and always the top-half's single largest element (visual_priority 1)."
  - "Benefit boxes are always exactly 4, symmetric 2/2 around the hero."
  - "Formula box always uses a two-term plus-sign join, never more than 2 terms."
flexible_rules:
  - "Formula-rationale checkmark strip is optional — can be dropped if the formula is self-evidently justified."
  - "Bottom-left content can be a process diagram, a sourcing map, or both stacked (as observed) depending on how much technical justification the idea needs."
anti_patterns:
  - "Do not break the 4-box symmetric flank (e.g. 3-left/1-right) — no observation supports asymmetric benefit-box counts in this family."
  - "Do not replace the formula's plus-sign two-term join with a longer ingredient list — the block's visual grammar depends on exactly two joined terms."
downstream_generation_notes: >-
  This family's hero-visual + symmetric-flank pattern is distinct enough from every other
  solution-overview cluster in this batch that it likely represents a genuine, separately
  reusable "product hero pitch" pattern — worth watching for in future decks with a
  strong single product/brand to center.
token_overrides:
  test8-branded-family: "light-blue #A9C9E8/#DCEBF9 outer frame + navy #1B4F91 formula box + brand-locked red/gold product-logo colors — scoped to this deck's 'dashed-infographic' family (see deck-tokens families_observed), distinct from its own bookend and appendix families."
---

## Visual description

A light-blue-framed infographic poster pivoting on a centered product hero-logo, flanked
symmetrically by 4 icon-led benefit boxes. Below the hero, a navy two-term formula panel states
the product's composition, flanked by green-checkmark rationale bullets. A dashed sage-green
horizontal rule splits the canvas; the lower half is further split by a dashed vertical rule
into a technical/sourcing-rationale column (left) and a sponsor business-case column (right).

## When to use / when not

**Use when:** the pitch centers on a single, nameable product with a strong hero mark and a
concrete, quotable formulation/ratio, and needs to balance technical justification against
sponsor-facing business rationale on one slide.

**Avoid when:** there is no single unifying hero visual to pivot on, or when the idea has more
than a simple two-term composition (the formula panel's plus-sign grammar does not extend
cleanly to 3+ terms).

## Section composition

Required (single-observation order): slide-title -> hero-visual -> insight-card (4 flanking
benefit boxes) -> recommendation-panel (formula) -> framework-diagram-zone (process/sourcing,
bottom-left) -> evidence-block (business case, bottom-right). Optional: supporting-rationale
(checkmark strip), source-footnote-strip.

## Synthesis decisions

- **THIN EVIDENCE:** single observation; confidence capped at 0.69 per the confidence rubric
  (source classification confidence was 0.88, but the single-source cap applies regardless),
  status `review-required`.
- No conflicting observations exist within this cluster (n=1) — no token or ordering
  disagreements to record. A second corroborating solution-overview slide from a
  product-hero-centric deck would be needed to move this out of `review-required` and validate
  the 4-box-symmetric-flank and 2-term-formula rules as generalizable rather than
  single-slide-specific.

## Source gallery

- obs.test8.p003 — "OUR BIG IDEA" Saffola Super Oats pitch (Marico case) — the family's sole observation.
