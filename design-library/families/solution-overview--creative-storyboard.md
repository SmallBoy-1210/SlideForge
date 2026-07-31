---
spec_id: spec.solution-overview.creative-storyboard.001
spec_name: Narrative Creative-Concept Storyboard
slide_archetype: solution-overview
design_family: creative-storyboard
source_references:
  - source_id: src.test4
    pages: [10]
    note: "THIN EVIDENCE — single observation. Flipkart campaign-creative pitch (TVC 'Darr' story, Hammer Arcade, Then-vs-Now, AR Supercoin Filter), explicitly flagged by the extractor as a distinct family from this same deck's other solution-overview page (p004)."
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >-
  A full-width photo/illustration storyboard sequence (10 panels across 2 rows, connected by
  alternating-direction arrows in a boustrophedon reading path) occupies the top half of the
  slide, narrating a campaign creative concept. The bottom half holds two side-by-side
  bordered idea cards (an offline activation concept and a social-media engagement concept)
  plus a full-width lighter-weight campaign-concept strip, closing on a footer logo lockup.
  Visually and tonally lighter/more narrative than the deck's data-dense feature-pitch pages.
use_cases:
  - "Pitching a marketing/campaign creative concept as part of a broader solution, using photo-led storytelling rather than boxed data"
  - "Presenting multiple lightweight creative-activation ideas (game, social post, AR filter) alongside one anchor narrative"
canvas:
  aspect_ratio: "16:9 widescreen"
  grid: "top half: full-width bordered storyboard frame / bottom half: two side-by-side idea cards / bottom strip: full-width lighter concept callout above footer"
  margins: "consistent bordered-box grouping (thin navy rounded-rect borders)"
layout_zones:
  - zone_id: storyboard-band
    position: "top-band, full-width"
    approx_size: "100% x ~45%"
    section_id: sec-tvc-storyboard-panels
  - zone_id: idea-card-left
    position: "bottom-left"
    approx_size: "~45% x ~30%"
    section_id: sec-hammer-game-card
  - zone_id: idea-card-center
    position: "bottom-center"
    approx_size: "~45% x ~30%"
    section_id: sec-then-vs-now-card
  - zone_id: lightweight-concept-strip
    position: "bottom-band, full-width"
    approx_size: "100% x ~10%"
    section_id: sec-ar-filter-strip
  - zone_id: footer-strip
    position: "bottom-strip"
    approx_size: "100% x ~5%"
    section_id: sec-footer-branding
reading_flow: "Storyboard left-to-right/row-to-row first, then the bottom cards left-to-right, then the full-width concept strip."
color_palette:
  background: "#FFFFFF"
  banner-yellow: "#FFC220 (banner labels)"
  box-border: "navy"
  footer-orange: "#F2662A"
typography:
  family: "bold yellow-banner section labels; regular caption text under storyboard panels; bold numbered list items in the idea card"
  density: "dense"
iconography: >-
  Numbered blue-circle badges (1-4) reused from elsewhere in the deck; blue chevron/arrow
  connectors reused from the deck's process-flow diagrams.
chart_patterns:
  - "None — purely narrative/photographic content"
section_archetypes:
  - section_id: sec-tvc-storyboard-panels
    section_name: "Storyboard sequence"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: solution-overview
    relative_position: "top-band, full-width"
    section_purpose: "Narrate the creative-concept ad idea as a connected sequence of story beats."
    expected_content_type: "photo/illustration + caption panels across 2 rows, linked by directional arrows"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Arrows alternate direction between the two rows (boustrophedon reading path)."
      - "Mixes real photography with a flat illustrated mascot character."
  - section_id: sec-hammer-game-card
    section_name: "Offline-activation idea card"
    section_archetype: insight-card
    parent_slide_archetype: solution-overview
    relative_position: bottom-left
    section_purpose: "Detail one offline activation concept."
    expected_content_type: "bordered box, numbered idea/mechanic list"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.section-header-chip.001"]
  - section_id: sec-then-vs-now-card
    section_name: "Social-concept card"
    section_archetype: insight-card
    parent_slide_archetype: solution-overview
    relative_position: bottom-center
    section_purpose: "Detail a social-media engagement concept."
    expected_content_type: "bordered box, before/after photo pair + paragraph description"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-ar-filter-strip
    section_name: "Lightweight campaign-concept strip"
    section_archetype: insight-card
    parent_slide_archetype: solution-overview
    relative_position: "bottom-band, full-width"
    section_purpose: "Introduce a third, lighter-weight campaign concept."
    expected_content_type: "full-width bordered strip, short label tag + 2-sentence description"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: unique
  - section_id: sec-footer-branding
    section_name: "Footer lockup"
    section_archetype: logo-strip
    parent_slide_archetype: solution-overview
    relative_position: bottom-strip
    section_purpose: "Persistent deck branding."
    expected_content_type: "logo lockup on an orange bar"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.dual-logo-header.001"]
block_schemas:
  - "blk.section-header-chip.001"
  - "blk.dual-logo-header.001"
content_fit_rules:
  - "Storyboard needs an even panel count split across exactly 2 rows to support the boustrophedon arrow pattern (observed at 10 panels/5-per-row)."
  - "Bottom idea cards fit short numbered lists or a photo-pair + short paragraph — not dense multi-bullet text."
replication_rules:
  - "Storyboard band always spans full slide width and always precedes the idea cards in reading order."
  - "Arrow direction alternates row-to-row within the storyboard — a single consistent left-to-right direction across both rows would break the established boustrophedon convention."
flexible_rules:
  - "Number of bottom idea cards may vary (2 observed, plus one optional lighter-weight strip); could plausibly extend to 3 full cards if content allows."
  - "Storyboard panel count flexes with narrative length, provided the 2-row/alternating-arrow structure holds."
anti_patterns:
  - "Do not mix this narrative/photographic register with the deck's dense boxed-data feature-pitch treatment on the same slide — the extractor explicitly notes this page 'reads visually lighter/more narrative' than the deck's other solution-overview page and the two should not be blended."
downstream_generation_notes: >-
  Same source deck (test4) also contributes obs.test4.p004, explicitly flagged by the
  extractor as a distinct family ("feature-pitch") — see
  design-library/families/_drafts/solution-overview--mirrored-pillar-feature-pitch.md. The two
  share deck-level brand tokens (Flipkart blue/yellow/orange) but not visual register; keep
  separate.
token_overrides:
  test4-brand: "Flipkart competition brand kit — yellow/gold #FFC220 banners, orange #F2662A footer — family-level override tied to the 'Flipkart WIRED 6.0' competition template, not a shared token."
---

## Visual description

A photo/illustration-led storyboard sequence (10 panels, 2 rows, alternating-direction arrows)
narrates a campaign creative concept across the top half of the slide. The bottom half presents
two bordered idea cards (an offline game activation and a social-media "then vs. now" concept)
plus a lighter full-width campaign-concept strip, closing on a footer logo lockup. The register
is narrative and photographic rather than boxed-data-dense.

## When to use / when not

**Use when:** the solution includes a marketing/creative-campaign component best told through
sequential photo/illustration storytelling, alongside a couple of lightweight supporting
concept ideas.

**Avoid when:** the content is primarily quantitative or mechanism-driven — this format has no
stat-cluster, chart-zone, or process-diagram equivalent and would strand that kind of content.

## Section composition

Required (single-observation order): framework-diagram-zone (storyboard) -> insight-card
(offline-activation card) -> insight-card (social-concept card). Optional: insight-card
(lightweight AR-filter strip), logo-strip (footer).

## Synthesis decisions

- **THIN EVIDENCE:** single observation; confidence capped at 0.69 per the confidence rubric
  (source classification confidence was 0.75), status `review-required`.
- No conflicting observations exist within this cluster (n=1).
- This family is explicitly distinguished by the extractor's own family_hints from
  `solution-overview--mirrored-pillar-feature-pitch` (the same deck's other solution-overview
  page, p004): "This slide reads visually lighter/more narrative than pp3-5/8 — supports a
  distinct 'creative-storyboard' sub-family." That separation is preserved rather than
  collapsed, per task instruction to keep within-cluster variation cosmetic only.

## Source gallery

- obs.test4.p010 — TVC "Darr" storyboard + Hammer Arcade / Then-vs-Now / AR Supercoin Filter campaign-concept page — the family's sole observation.
