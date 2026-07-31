---
spec_id: spec.solution-overview.dense-infographic-summary.001
spec_name: Colored-Header-Bar Dense Infographic Summary
slide_archetype: solution-overview
design_family: dense-infographic-summary
source_references:
  - source_id: src.test7
    pages: [2]
    note: >-
      THIN EVIDENCE — single observation. Owner-confirmed atypical 2-page "summary-format"
      deck (L'Oreal Sustainability Challenge) — explicitly flagged by the extractor as NOT
      representative of typical per-slide density in the corpus. Treat this family as the
      most fragile of the solution-overview clusters.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >-
  An extremely dense, single-canvas "infographic poster" compressing an entire deck's argument
  (segment framing, footprint diagnosis, mechanism rationale, projected impact, product
  prototype, and operating model) into one solution-overview slide. Colored horizontal header
  bars (green/orange) substitute for whitespace as the primary section-separation device
  across 5+ subsections; a full-width framework diagram immediately below the title scopes the
  idea into two segments before the canvas splits into a stacked left-third argument column
  and a center-right product-mockup zone, closing on a full-width 4-panel operating-model
  diagram.
use_cases:
  - "Competition submission formats that mandate a single 'executive-summary-as-solution-overview' page compressing the full argument"
  - "Sponsor/competition-branded decks needing to fit diagnosis + solution + prototype + operating model into one canvas"
canvas:
  aspect_ratio: "16:9"
  grid: "top band (logos + title) / second band (full-width segment-split framework) / left-third stacked stat+rationale+evidence / center-right product-mockup / bottom-strip 4-panel operating model"
  margins: "near-zero; colored header bars substitute for whitespace as the section-separation device"
layout_zones:
  - zone_id: top-band-logos-title
    position: "top-band, full width"
    approx_size: "100% x ~10%"
    section_id: sec-title-banner
  - zone_id: segment-split-framework
    position: "r2, full-width band below title"
    approx_size: "100% x ~15%"
    section_id: sec-focus-framework
  - zone_id: left-argument-column
    position: "left-third"
    approx_size: "33% x ~55%"
    section_id: sec-carbon-footprint-stats
  - zone_id: product-mockup-zone
    position: "center (spans mid-canvas, full column width)"
    approx_size: "~55% x ~55%"
    section_id: sec-app-prototype-mockup
  - zone_id: operating-model-band
    position: "bottom-strip, full width"
    approx_size: "100% x ~20%"
    section_id: sec-reuse-model-diagram
reading_flow: >-
  Top band establishes brand and named model -> segment-split framework band scopes B2C vs
  B2B -> left column reads top-to-bottom (footprint data, rationale, projected impact) in
  parallel with the center/right app-mockup proof point -> bottom strip closes with the
  4-step operating model.
color_palette:
  green: "#5FB94B mid-green header bars (repeated ~5x as section dividers)"
  orange: "#F0862B orange header bar/accent (value-chain carbon-footprint cluster)"
  navy: "#1F3864 (B2B segment box outline)"
  background: "#FFFFFF with a light-green watercolor wash accent, top-left corner only"
typography:
  family: "sans-serif throughout"
  weight_contrast: "strong — all-caps bold section-header labels (on colored bars or in black) vs. regular-weight body bullets; selective bold+green inline coloring highlights key figures instead of a separate stat-cluster treatment"
iconography: >-
  Thin-line user/business role icons (person, truck, house, storefront) inside the 4
  operating-model cycle diagrams; literal phone-device mockups (real UI screenshots) rather
  than icon abstractions in the prototype zone.
chart_patterns:
  - "Ringed percentage badges (bold numeral inside a ring) in place of true donut charts for the 5-item value-chain sequence"
  - "Circular flywheel/cycle diagrams (not axis-based) for the 4-directional operating model"
  - "No bar/line/axis charts present"
section_archetypes:
  - section_id: sec-challenge-logo
    section_name: "Sponsor/competition badge logo"
    section_archetype: logo-strip
    parent_slide_archetype: solution-overview
    relative_position: r1c1
    section_purpose: "Anchor sponsor/competition branding, consistent with the deck's cover page."
    expected_content_type: "single program badge logo"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.dual-logo-header.001"]
  - section_id: sec-title-banner
    section_name: "Named-model title + descriptor"
    section_archetype: key-message-banner
    parent_slide_archetype: solution-overview
    relative_position: top-band
    section_purpose: "State the named solution concept and its one-line value proposition."
    expected_content_type: "bold centered headline + smaller all-caps descriptor line"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-corp-logo
    section_name: "Corporate sponsor logo"
    section_archetype: logo-strip
    parent_slide_archetype: solution-overview
    relative_position: r1c3
    section_purpose: "Repeat sponsor corporate branding."
    expected_content_type: "single logo lockup image"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.dual-logo-header.001"]
  - section_id: sec-focus-framework
    section_name: "Segment-split framework"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: solution-overview
    relative_position: "r2, full-width band below title"
    section_purpose: "Branch the single idea into the two segments the model addresses, setting scope before the detail sections below."
    expected_content_type: "central label box with downward arrows into bordered segment-description boxes"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
  - section_id: sec-carbon-footprint-stats
    section_name: "Value-chain stat cluster"
    section_archetype: stat-cluster
    parent_slide_archetype: solution-overview
    relative_position: "left-third (upper)"
    section_purpose: "Quantify where the problem concentrates to justify which stage the solution targets."
    expected_content_type: "labeled circular percentage badges in a horizontal row"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.stat-ring-badge.001"]
  - section_id: sec-eco-citizen-rationale
    section_name: "Solution-rationale block"
    section_archetype: supporting-rationale
    parent_slide_archetype: solution-overview
    relative_position: "left-third (middle)"
    section_purpose: "Explain the mechanism behind the solution that justifies the impact claims below."
    expected_content_type: "colored header bar + lettered bullet list, key terms bolded"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-projected-impact-evidence
    section_name: "Projected-impact evidence"
    section_archetype: evidence-block
    parent_slide_archetype: solution-overview
    relative_position: "left-third (lower)"
    section_purpose: "State the projected quantitative outcomes of the model as adoption evidence."
    expected_content_type: "colored header bar + lettered bullet list with bolded figures"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: repeated-variable
  - section_id: sec-app-prototype-mockup
    section_name: "Prototype walkthrough"
    section_archetype: product-mockup
    parent_slide_archetype: solution-overview
    relative_position: "center (spans mid-canvas, full column width)"
    section_purpose: "Demonstrate the proposed app as the tangible artifact of the solution."
    expected_content_type: "phone device frames with UI screenshots, each paired with feature callouts"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
  - section_id: sec-reuse-model-diagram
    section_name: "Operating-model diagram"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: solution-overview
    relative_position: "bottom-strip (full width)"
    section_purpose: "Lay out the core operating model as the structural backbone of the solution."
    expected_content_type: "numbered circular flywheel diagrams in a row, each role-tagged"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
block_schemas:
  - "blk.stat-ring-badge.001"
  - "blk.dual-logo-header.001"
content_fit_rules:
  - "Requires a full deck's worth of argument (framing + evidence + prototype + operating model) to be genuinely compressible into 5-6 header-bar-separated subsections without becoming illegible — this format is only appropriate when content volume matches its extreme density."
  - "Header-bar color must vary enough (green vs orange observed) to visually distinguish adjacent subsections given the near-zero whitespace budget."
replication_rules:
  - "Colored header bars are the section-separation mechanism in place of whitespace — do not add whitespace gutters between bars, as that would break the deck's own within-page conventions and only partially fix the density problem."
  - "The segment-split framework band always sits immediately below the title, before any evidence/stat content."
flexible_rules:
  - "Header-bar hue (green vs orange vs other accent) may vary by subsection to aid scanning."
  - "Left-column stacking order (stat-cluster, rationale, evidence) may reflow depending on argument structure."
anti_patterns:
  - "Do not adopt this density level as a default for solution-overview slides in general — the source explicitly attributes it to an owner-confirmed atypical 2-page competition submission format, not typical per-slide density."
  - "Do not strip the colored header bars without adding compensating whitespace — they are load-bearing for section legibility at this density."
downstream_generation_notes: >-
  Given the single-observation, explicitly-atypical status of this cluster, downstream
  retrieval should surface this family only when a request explicitly asks for a
  compressed/single-page-summary treatment, and should carry a strong warning that it is drawn
  from one non-representative exemplar.
token_overrides:
  test7-competition-kit: "L'Oreal Sustainability Challenge brand kit — green #3CAF50 primary, orange/gold/cyan/navy 4-way accent set, watercolor-wash background — entirely competition-template-derived per the deck's own institution_specific_notes, not team-original."
---

## Visual description

An extremely dense single-canvas infographic compressing a full deck's argument into one
solution-overview slide: sponsor logos and a named-model title top the page, a full-width
framework diagram immediately scopes the idea into two segments, then the canvas splits into a
left column (stat-cluster, rationale, evidence stacked under colored header bars) and a
center-right product-mockup zone, closing with a full-width 4-panel operating-model diagram.
Colored header bars (green/orange) do the section-separation work that whitespace would
normally do.

## When to use / when not

**Use when:** a competition format explicitly mandates a single-page "summary" submission that
must still classify as a solution pitch (names/visualizes the idea before detail) rather than
a full executive-summary slide.

**Avoid when:** the deck has normal per-slide density budgets — this format's near-zero
whitespace and 5+ stacked subsections are explicitly an artifact of an atypical, owner-flagged
submission constraint, not a general-purpose design choice.

## Section composition

Required (single-observation order): logo-strip (x2, optional) -> key-message-banner ->
framework-diagram-zone (segment split) -> stat-cluster -> supporting-rationale ->
evidence-block -> product-mockup -> framework-diagram-zone (operating model).

## Synthesis decisions

- **THIN EVIDENCE, most fragile cluster in this batch:** single observation; confidence capped
  at 0.69 per the confidence rubric (source classification confidence was 0.82), status
  `review-required`. Unlike the other single-observation families in this batch, this one
  carries an *explicit* extractor/owner warning that the source page is atypical even for its
  own deck ("owner-confirmed intentional 2-page 'summary-format' deck... not representative of
  typical per-slide density in this corpus"). Recommend the orchestrator treat this family as
  lower-priority for promotion to `usable` than the other thin clusters, absent corroborating
  decks using the same compressed single-page format.
- The slide's own secondary_archetype is `executive-summary` (confidence 0.82 primary
  solution-overview) — the extractor explicitly notes the slide "functions like an executive
  summary despite the solution-overview title framing." This family should be cross-checked
  against any `executive-summary` family drafts for the same source if/when those are
  synthesized, since the two archetypes may be competing readings of the same underlying page
  rather than genuinely different design intents. That comparison is out of scope for this
  archetype-scoped draft (cross-archetype merges are orchestrator-only) but is flagged here for
  visibility.
- No within-cluster token/ordering conflicts to record (n=1).

## Source gallery

- obs.test7.p002 — "Lakshya's 360° PC (Process to Consumer) Model" — the family's sole observation, explicitly flagged as an atypical density exemplar.
