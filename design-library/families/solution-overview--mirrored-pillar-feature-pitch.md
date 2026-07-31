---
spec_id: spec.solution-overview.mirrored-pillar-feature-pitch.001
spec_name: Mirrored Two-Pillar Feature Pitch
slide_archetype: solution-overview
design_family: mirrored-pillar-feature-pitch
source_references:
  - source_id: src.test4
    pages: [4]
    note: "THIN EVIDENCE — single observation. Flipkart 'Friends' + 'Stars' feature pitch, explicitly flagged by the extractor as a distinct family from the deck's other solution-overview page (p010)."
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >-
  A canvas split by a vertical divider into two mirrored pillar halves, each pitching one
  named product feature (Flipkart Friends / Flipkart Stars) with an identical internal stack:
  header banner + tagline -> feature-adoption stat pair -> pain-points/feature breakdown ->
  optional app-screenshot mockup -> optional persona-reaction callouts. One pillar (Stars)
  additionally carries a "how will this work?" process-flow diagram not mirrored on the other
  side — a deliberate structural asymmetry between the two otherwise-parallel halves.
use_cases:
  - "Pitching two (or more) named product features side by side within one slide for direct visual comparison"
  - "Feature pitches needing both adoption-justifying stats and lived-in persona reactions per feature"
  - "Cases where one feature needs deeper mechanism explanation than its sibling — the asymmetric process-flow insert"
canvas:
  aspect_ratio: "16:9 widescreen"
  grid: "vertical divider at midpoint; each half stacks header/stats/features/mockup/persona top-to-bottom"
  margins: "thin blue-bordered boxes throughout; dense layout with minimal whitespace"
layout_zones:
  - zone_id: left-pillar
    position: "left-half"
    approx_size: "50% x ~90%"
    section_id: sec-pillar-header
  - zone_id: right-pillar
    position: "right-half"
    approx_size: "50% x ~90%"
    section_id: sec-pillar-header
  - zone_id: footer-strip
    position: "bottom-strip"
    approx_size: "100% x ~5%"
    section_id: sec-footer-branding
reading_flow: "Top-down within each half; left half (Friends) read before right half (Stars)."
color_palette:
  content-background: "#FFFFFF"
  banner-blue: "#1F3B8C (banner headers & thin box borders)"
  tag-yellow: "#FFC220 (yellow tag badges and 'How will this work?' banner)"
  footer-orange: "#F2662A (footer strip)"
typography:
  family: "bold italic blue product-name headlines; bold caps yellow small tags; regular body text; condensed rotated sidebar labels (FEATURES/IMPACT/SCALABILITY)"
  density: "very-dense"
iconography: >-
  Flat colorful line icons for stats; chevron ('>>>') arrow bullets for feature lists; solid
  blue arrow connectors in the flow diagram; rotated vertical sidebar text as mini category
  tags.
chart_patterns:
  - "None — quantification is via ring-badge stat callouts, not native charts"
section_archetypes:
  - section_id: sec-pillar-header
    section_name: "Pillar name + tagline banner"
    section_archetype: key-message-banner
    parent_slide_archetype: solution-overview
    relative_position: "left-half top / right-half top (mirrored pair)"
    section_purpose: "Introduce each named solution feature with its one-line value proposition."
    expected_content_type: "product name + icon + short descriptor, subtitle bar, feature-tag badge"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.section-header-chip.001"]
  - section_id: sec-pillar-stat-pair
    section_name: "Feature-adoption stat pair"
    section_archetype: stat-cluster
    parent_slide_archetype: solution-overview
    relative_position: "left-half upper / right-half upper"
    section_purpose: "Quantify the user need/behavior that justifies the feature."
    expected_content_type: "2 ring-badge percentage stats with short captions"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.stat-ring-badge.001"]
  - section_id: sec-pillar-feature-list
    section_name: "Pain points & feature breakdown"
    section_archetype: insight-card
    parent_slide_archetype: solution-overview
    relative_position: "left-half center / right-half center"
    section_purpose: "Detail the pain points solved and the concrete feature set/mechanics."
    expected_content_type: "chevron bullet list + labeled feature blocks with icon + bold keyword + description"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Asymmetric between pillars: left column uses a 2x2 icon-labeled feature grid; right column condenses to a single 'Pain Points Addressed' + 'AIM' statement pair — not a fixed parallel structure."
  - section_id: sec-pillar-mockup
    section_name: "App screenshot mockup"
    section_archetype: product-mockup
    parent_slide_archetype: solution-overview
    relative_position: "left-half lower-left / right-half center-left"
    section_purpose: "Show the feature live in the app UI."
    expected_content_type: "phone-frame screenshot, one per column"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-fixed
  - section_id: sec-stars-flow-diagram
    section_name: "'How will this work?' process flow"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: solution-overview
    relative_position: "right-half center"
    section_purpose: "Explain one feature's step-by-step mechanic end to end."
    expected_content_type: "sequential boxed steps connected by downward arrows, each with an icon"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Present only in the right (Stars) pillar; no equivalent zone exists in the left (Friends) pillar — an explicit asymmetry between the two mirrored halves, not an omission."
  - section_id: sec-persona-reaction-strip
    section_name: "Persona reaction callouts"
    section_archetype: persona-card
    parent_slide_archetype: solution-overview
    relative_position: "left-half bottom / right-half bottom"
    section_purpose: "Ground each feature in a named persona's reaction/use case."
    expected_content_type: "small circular persona icon + 1-sentence reaction quote, 2 per column"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-variable
  - section_id: sec-footer-branding
    section_name: "Footer lockup + annexure note"
    section_archetype: source-footnote-strip
    parent_slide_archetype: solution-overview
    relative_position: bottom-strip
    section_purpose: "Persistent branding plus a pointer to backup detail."
    expected_content_type: "italic footnote text + logo lockup"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.dual-logo-header.001"]
block_schemas:
  - "blk.section-header-chip.001"
  - "blk.stat-ring-badge.001"
  - "blk.dual-logo-header.001"
content_fit_rules:
  - "Each pillar needs a self-contained header+stats+features stack that fits half the canvas width without crowding the vertical divider."
  - "Persona reaction quotes must stay to one sentence each to fit 2-per-column within the dense stack."
replication_rules:
  - "The vertical divider always splits the canvas into exactly two pillars — this is a two-feature format, not a general N-column grid."
  - "Each pillar's header banner keeps the mirrored bold-italic product-name treatment."
flexible_rules:
  - "Internal feature-list structure (icon grid vs. condensed pain-points statement) may differ between pillars — mirroring is at the section-type level, not the content-layout level."
  - "The process-flow diagram, app mockup, and persona strip are all optional and may appear in only one pillar."
anti_patterns:
  - "Do not force perfect visual symmetry between pillars when their content genuinely differs in complexity — the source observation shows a deliberate, labeled asymmetry (one pillar gets a process flow, the other does not) rather than a forced mirror."
downstream_generation_notes: >-
  Same source deck (test4) also contributes obs.test4.p010, explicitly flagged by the
  extractor as a distinct family ("creative-storyboard") rather than a variant of this one —
  see design-library/families/_drafts/solution-overview--creative-storyboard.md. Do not merge
  the two despite common deck-level tokens (Flipkart blue/yellow/orange).
token_overrides:
  test4-brand: "Flipkart competition brand kit — deep blue #0F3B96/#1F3B8C, yellow/gold #FFC220, orange #F2662A footer — family-level override tied to the 'Flipkart WIRED 6.0' competition template, not a shared token."
---

## Visual description

A two-pillar, vertically-divided feature pitch: each half names one product feature with a
bold-italic banner, backs it with a pair of ring-badge adoption stats, breaks down its pain
points/mechanics, and (optionally) shows an app screenshot and a persona reaction quote. The
right pillar alone carries an additional boxed step-by-step "how will this work?" process-flow
diagram, making the two otherwise-mirrored halves structurally asymmetric by design.

## When to use / when not

**Use when:** pitching exactly two named features/products side by side for direct visual
comparison, especially when one needs deeper mechanism explanation than the other.

**Avoid when:** there are more than two features to pitch (this format's mirrored-pillar grid
does not generalize past two columns without redesign) or when the features are similar enough
in complexity that an unexplained asymmetry (process-flow diagram in only one column) would
read as an oversight rather than a deliberate choice.

## Section composition

Required (single-observation order, per pillar): key-message-banner (pillar header) ->
stat-cluster (adoption pair) -> insight-card (feature/pain-points breakdown) ->
framework-diagram-zone (process flow, right pillar only). Optional: product-mockup,
persona-card, source-footnote-strip.

## Synthesis decisions

- **THIN EVIDENCE:** single observation; confidence capped at 0.69 per the confidence rubric
  (source classification confidence was 0.85), status `review-required`.
- **Noted internal asymmetry, not a cross-observation conflict:** the left and right pillars
  differ in which sections they carry (feature-grid vs. condensed pain-points statement;
  process-flow present only on the right). This is recorded as an explicit, source-confirmed
  design choice rather than an unresolved disagreement between two sources — flagged for
  awareness, not as an OPEN conflict requiring orchestrator adjudication.
- This family is explicitly distinguished by the extractor's own family_hints from
  `solution-overview--creative-storyboard` (the same deck's other solution-overview page,
  p010): "Two-pillar mirrored comparison layout — likely a distinct 'feature-pitch' family...
  more icon/mockup-heavy than the pure-data family." That separation is preserved here rather
  than collapsed into one family.

## Source gallery

- obs.test4.p004 — "Flipkart Friends" / "Flipkart Stars" mirrored feature pitch — the family's sole observation.
