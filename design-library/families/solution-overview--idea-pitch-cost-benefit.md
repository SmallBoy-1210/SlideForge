---
spec_id: spec.solution-overview.idea-pitch-cost-benefit.001
spec_name: Idea-Pitch with Cost/Benefit Footer
slide_archetype: solution-overview
design_family: idea-pitch-cost-benefit
source_references:
  - source_id: src.test9
    pages: [2, 5, 7]
    note: >-
      THIN EVIDENCE — single source deck. Three consecutive "IDEA n" pitch pages (Myntra
      E-Wardrobe / MYRA AI influencer / AR virtual-makeup) sharing an explicit recurring
      template per the extractor's family_hints. Re-confirmed against the full 91-observation
      corpus: no additional deck reproduces this specific purple/pink pill-title +
      down-arrow-connected feature-box + cost/benefit-circle-cluster skeleton.
confidence: 0.69
status: review-required
visual_summary: >-
  A purple/pink branded idea-pitch page: a rounded purple pill title banner (flanked by a
  category tag and problem-reference pills) sits above a row of 3-4 purple-outline
  feature-highlight boxes connected to the title by short down-arrows. Below that, a central
  "supporting evidence" zone substantiates the idea (a comparison table or a chained
  phone-mockup walkthrough). A bottom strip carries a fixed pink-circle "Cost"/"Benefit" pair
  with dashed branch lines to sourced figures, closing on a tiny numbered footnote.
use_cases:
  - "Pitching one of several parallel proposed ideas/features in a multi-idea case (idea 1 of N, idea 2 of N, ...)"
  - "Naming a product/feature concept and immediately grounding it in a cost/benefit close before moving to the next idea"
  - "Client- or institution-branded decks needing a repeatable single-idea pitch template across several slides"
canvas:
  aspect_ratio: "16:9"
  grid: "top-band (title + 3-4 feature boxes) / center evidence zone / bottom-strip (cost-benefit + footnote)"
  margins: "moderate outer margins; feature boxes evenly gapped in a single row"
layout_zones:
  - zone_id: title-banner
    position: "top-band"
    approx_size: "100% x ~10%"
    section_id: sec-slide-title
  - zone_id: feature-highlights
    position: "top-band, lower row"
    approx_size: "100% x ~15%"
    section_id: sec-feature-highlights
  - zone_id: center-evidence
    position: "center"
    approx_size: "100% x ~45%"
    section_id: sec-center-evidence
  - zone_id: cost-benefit-strip
    position: "bottom-strip"
    approx_size: "100% x ~20%"
    section_id: sec-cost-benefit-cluster
  - zone_id: footnote
    position: "bottom-strip (corner)"
    approx_size: "small"
    section_id: sec-footnote
reading_flow: >-
  Title pill -> 3-4 feature boxes left-to-right (each linked to the title by a down-arrow) ->
  down into the center evidence zone -> bottom cost/benefit figure clusters -> tiny footnote.
color_palette:
  purple: "#5B2C8C (title banner, box outlines, header/stage-label tabs)"
  pink-magenta: "#EC1279 (category tags, cost/benefit circles, arrow connectors)"
  white: "#FFFFFF (canvas)"
  near-black: "#1A1A1A (body text)"
typography:
  family: "geometric/humanist sans-serif"
  title_style: "white bold centered text inside a filled purple rounded pill"
iconography: >-
  Small flat brand/competitor logo marks used as decorative competitive-evidence inside the
  last feature box; real in-app UI iconography inside product-mockup screens where used.
chart_patterns:
  - "No native axis-based charts; comparison is via an unruled two-column table (p2 variant) or via chained phone-mockup screens (p5/p7 variants)"
section_archetypes:
  - section_id: sec-slide-title
    section_name: "Idea title banner"
    section_archetype: slide-title
    parent_slide_archetype: solution-overview
    relative_position: top-band
    section_purpose: "Name the pitched idea, flanked by a category tag and problem-reference pills."
    expected_content_type: "short title phrase or full-sentence fragment in a purple pill"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.section-header-chip.001"]
  - section_id: sec-feature-highlights
    section_name: "Feature-highlight boxes"
    section_archetype: insight-card
    parent_slide_archetype: solution-overview
    relative_position: "top-band, lower row"
    section_purpose: "Pitch the idea's core capabilities directly beneath the title."
    expected_content_type: "purple-outline rounded box, 1-3 lines of bolded-keyword prose"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "4 boxes on p2/p5; exactly 3 on p7 — count flexes with idea complexity."
  - section_id: sec-center-evidence
    section_name: "Central supporting-evidence zone"
    section_archetype: comparison-criterion-row
    parent_slide_archetype: solution-overview
    relative_position: center
    section_purpose: "Substantiate the pitch with the idea's strongest evidence device."
    expected_content_type: "two-column comparison table (p2) OR chained phone-mockup product-mockup flow (p5, p7)"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "OPEN: recorded here as comparison-criterion-row from p2's instance, but 2/3 observations (p5, p7) use product-mockup instead."
  - section_id: sec-cost-benefit-cluster
    section_name: "Cost / Benefit figure cluster"
    section_archetype: stat-cluster
    parent_slide_archetype: solution-overview
    relative_position: bottom-strip
    section_purpose: "Quantify the idea's cost breakdown and projected benefit to close the pitch."
    expected_content_type: "pink circle label (Cost/Benefit) + branching dashed-line list of figures"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Fixed at exactly 2 clusters (Cost, Benefit) across all 3 observations."
  - section_id: sec-footnote
    section_name: "Appendix reference footnote"
    section_archetype: source-footnote-strip
    parent_slide_archetype: solution-overview
    relative_position: bottom-strip
    section_purpose: "Point to backup detail for the cost figures."
    expected_content_type: "tiny numbered footnote text"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
block_schemas:
  - "blk.section-header-chip.001"
content_fit_rules:
  - "Feature-highlight prose must stay short enough (1-3 lines) to fit 3-4 boxes in one row without wrapping."
  - "Cost/Benefit cluster is always exactly 2 labeled groups; more than 2 breaks the anchor-and-branch geometry."
replication_rules:
  - "Title banner is always a solid purple rounded pill with white bold centered text."
  - "Every feature box connects to the title via a short down-arrow."
  - "Cost/Benefit block is always a pink circular anchor with dashed leader lines, never a bar/column chart."
flexible_rules:
  - "Feature-box count flexes 3-4 depending on idea complexity."
  - "Central evidence zone content type flexes between a comparison table and a product-mockup flow."
anti_patterns:
  - "Do not substitute a native axis chart for the cost/benefit cluster."
  - "Do not let the feature-highlight row exceed 4 boxes."
downstream_generation_notes: >-
  Strong candidate for a repeatable "idea N of N" template generator: swap title/feature-box
  copy and the center-zone content type per idea while holding the title-banner,
  feature-box-connector, and cost/benefit-anchor blocks fixed.
token_overrides:
  brand: "Myntra (host-company) purple/pink palette — family-scoped, not a shared token."
---

## Visual description

A purple-and-pink branded "idea pitch" page built around a five-band vertical rhythm: title
pill (with category/problem tags) -> a row of 3-4 down-arrow-connected feature boxes -> a
central evidence zone (comparison table or chained phone-mockup walkthrough) -> a fixed
two-node "Cost / Benefit" circular cluster -> a tiny footnote.

## When to use / when not

**Use when:** the deck pitches several parallel "big ideas" in sequence and needs a scannable,
repeatable single-idea template that always closes on a cost/benefit justification.

**Avoid when:** the idea needs more than ~5 evidentiary criteria or more than 4 product-mockup
screens; also avoid if the deck has no natural cost-vs-benefit framing.

## Section composition

Required, in observed order: slide-title -> insight-card (feature highlights) -> center
evidence zone (comparison-criterion-row or product-mockup) -> stat-cluster (cost/benefit).
Optional: source-footnote-strip.

## Synthesis decisions

- **CONFIDENCE CORRECTION vs. the currently-published spec:** the existing
  `spec.solution-overview.idea-pitch-cost-benefit.001` (as found in `design-library/families/`)
  is published at confidence 0.78, `usable`. Per the confidence rubric's single-source cap
  ("cap single-source specs at 0.69... unless the orchestrator explicitly promotes them with a
  noted reason"), and given all 3 observations remain drawn from one deck (src.test9) even after
  checking the full 91-observation corpus for corroboration, this draft records confidence 0.69
  and status `review-required` instead. Flagging this discrepancy explicitly for orchestrator
  resolution rather than silently inheriting the published 0.78.
- **OPEN — center-zone section archetype disagreement (unchanged from prior draft):** p2 uses a
  `comparison-criterion-row`; p5 and p7 both use `product-mockup` instead, with p7 additionally
  prepending a `phase-row` caption strip. 1-vs-2 within a 3-observation cluster, not unanimous.
- No new corroborating source deck was found for this specific skeleton anywhere in the wider
  corpus (56 decks / 91 observations checked).

## Source gallery

- obs.test9.p002 — "IDEA 1: Myntra E-Wardrobe" — comparison-table variant.
- obs.test9.p005 — "IDEA 2: MYRA AI Lifestyle Influencer" — product-mockup variant, 3 phone screens.
- obs.test9.p007 — "IDEA 3: AR virtual-makeup platform" — product-mockup variant + phase-row caption strip, only 3 feature boxes.
