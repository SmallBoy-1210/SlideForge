---
spec_id: spec.solution-overview.hero-anchored-pitch.001
spec_name: Hero-Anchored Product Pitch
slide_archetype: solution-overview
design_family: hero-anchored-pitch
source_references:
  - source_id: src.finance-exchequer-iima-netmeds
    pages: [26]
  - source_id: src.finance-icici-submission
    pages: [2]
  - source_id: src.marketing-asian-paints-canvas
    pages: [4]
  - source_id: src.others-rb-global-challenge
    pages: [7]
  - source_id: src.strategy-ashok-leyland
    pages: [2, 5]
  - source_id: src.strategy-asianpaintschainreaction
    pages: [4]
  - source_id: src.strategy-kotak
    pages: [14, 15, 17]
    note: "Zoomed sequence of full-bleed product screens (login, KYC form, agent dashboard) from the same deck's DigiLife product-mockup section — a minimal, no-flanking-panel variant of this family; see Synthesis decisions."
  - source_id: src.test8
    pages: [3]
    note: "Previously the sole basis for spec.solution-overview.hero-pivot-benefit-flank.001. Folded into this broader cross-deck family — see Synthesis decisions."
confidence: 0.78
status: usable
visual_summary: >-
  A single large visual — a product/app mockup, a physical-product illustration, a brand-logo
  lockup, or an annotated device screen — anchors the slide as its dominant (priority-1)
  element, generally centered or occupying roughly half the canvas. Supporting insight-card
  benefit/feature panels, a before/after or process pairing, and a secondary evidence or
  business-case column arrange themselves around this anchor rather than competing with it as
  co-equal grid panels. Whitespace is more generous around the hero than in the
  dense-panel-grid-pitch family, even when the surrounding content is itself dense.
use_cases:
  - "Pitching a single named, visually memorable product (app, physical device, or branded formulation) where the product itself is the strongest evidence"
  - "Showing a concrete before/after or current-vs-proposed contrast anchored on one hero image or device mockup"
  - "Multi-screen product walkthroughs where each slide shows one full-bleed screen with minimal surrounding chrome (see the strategy-kotak zoomed-sequence variant)"
canvas:
  aspect_ratio: "16:9"
  grid: "title/topic band / hero visual (center or left-anchored, ~30-60% of canvas) / flanking benefit or evidence panels / optional bottom secondary content (business case, process, footer)"
  margins: "more generous around the hero visual than the dense-panel-grid family; flanking panels still tightly packed"
layout_zones:
  - zone_id: title-band
    position: "top-band"
    approx_size: "100% x ~10%"
    section_id: sec-title
  - zone_id: hero-anchor
    position: "center or left-half"
    approx_size: "~30-60% x ~50-70%"
    section_id: sec-hero-visual
  - zone_id: flanking-panels
    position: "surrounding the hero (left/right or top/bottom)"
    approx_size: "remaining ~40-70%"
    section_id: sec-flanking-panels
  - zone_id: secondary-band
    position: "bottom-band"
    approx_size: "100% x ~20-30%"
    section_id: sec-secondary-content
reading_flow: >-
  Title first, then the hero visual as the dominant focal point, then flanking benefit/feature
  panels (left-to-right or top-to-bottom depending on hero placement), then any bottom secondary
  content (business case, process rationale, or footer chrome).
color_palette:
  note: >-
    Family-level override per deck, same as dense-panel-grid-pitch — no fixed hex system.
    Distinguishing trait versus that family is compositional (hero-dominant vs. grid-of-panels),
    not chromatic.
typography:
  family: "generic corporate sans-serif across all members"
  title_style: "short topic/product-name kicker in most members; strategy-ashok-leyland pairs a bold serif small-caps title with the hero illustration"
iconography: >-
  Flat colored icons pair with flanking benefit boxes; the hero itself is photographic,
  illustrated, or a literal device-frame screenshot rather than an icon.
chart_patterns:
  - "Rare in this family — the hero visual itself carries the persuasive weight, not a chart"
section_archetypes:
  - section_id: sec-title
    section_name: "Title or topic kicker"
    section_archetype: slide-title
    parent_slide_archetype: solution-overview
    relative_position: top-band
    section_purpose: "Name the product/concept before the hero visual takes over."
    expected_content_type: "short bold headline or product-name kicker"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-hero-visual
    section_name: "Hero visual anchor"
    section_archetype: hero-visual
    parent_slide_archetype: solution-overview
    parent_slide_archetype_note: "recorded as product-mockup when the hero is a device-frame UI screenshot (finance-exchequer-iima-netmeds, finance-icici-submission, marketing-asian-paints-canvas, strategy-asianpaintschainreaction, strategy-kotak), hero-visual when it is a physical-product illustration or brand-logo lockup (strategy-ashok-leyland, others-rb-global-challenge, test8)"
    relative_position: "center or left-half"
    section_purpose: "Carry the slide's single strongest piece of visual evidence for the concept."
    expected_content_type: "device-frame UI screenshot(s), physical-product illustration/render, or brand-logo lockup"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.product-mockup-flow.001"]
    section_specific_rules:
      - "7/8 sources place this as the single largest visual element on the canvas; the strategy-kotak p014/015/017 sub-variant goes further and makes the hero visual effectively the entire canvas (full-bleed website/app screen with only a title label and footer disclaimer as other content) — see Synthesis decisions."
  - section_id: sec-flanking-panels
    section_name: "Flanking benefit/feature panels"
    section_archetype: insight-card
    parent_slide_archetype: solution-overview
    relative_position: "surrounding the hero"
    section_purpose: "State the concrete benefits, features, or before/after contrast the hero visual demonstrates."
    expected_content_type: "1-4 icon+text benefit boxes, or a paired current-vs-improved insight-card set"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.insight-card.001"]
    section_specific_rules:
      - "Absent in the strategy-kotak p014/015/017 full-bleed variant — see Synthesis decisions on whether that sub-variant should stay in this family."
  - section_id: sec-secondary-content
    section_name: "Secondary supporting content"
    section_archetype: evidence-block
    parent_slide_archetype: solution-overview
    relative_position: "bottom-band"
    section_purpose: "Close the pitch with business-case rationale, a mechanism/process explanation, or persistent footer chrome."
    expected_content_type: "icon+text business-case list, a short process/implementation-step row, or logo-strip/source-footnote-strip footer"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-variable
block_schemas:
  - "blk.product-mockup-flow.001"
  - "blk.insight-card.001"
content_fit_rules:
  - "Hero visual needs to be legible at roughly a third to half of canvas area — do not shrink it to compete with flanking panels for space."
  - "Flanking panels work best as short (1-3 line) benefit statements; a full evidence table or dense multi-row panel breaks this family's more generous whitespace register (use dense-panel-grid-pitch instead for that content volume)."
replication_rules:
  - "The hero visual is always visual_priority 1 and always the single largest element on the canvas."
  - "Flanking panels never form a grid dense enough to rival the hero visually — whitespace around the hero is preserved."
flexible_rules:
  - "Hero visual medium flexes between UI-screenshot device frames, physical-product illustrations, and brand-logo lockups depending on whether the pitch is a digital product, a physical product, or a brand/formulation concept."
  - "The strategy-kotak p014/015/017 full-bleed variant drops flanking panels entirely, letting the hero visual occupy the whole canvas — treat as an acceptable minimal variant, not a different family, pending more corroboration (see Synthesis decisions)."
anti_patterns:
  - "Do not surround the hero visual with a dense multi-column grid of co-equal panels — that collapses this family back into dense-panel-grid-pitch and undercuts the hero's dominance."
  - "Do not use this family when the pitch has no single strong visual artifact to anchor on — forcing a weak/generic image into the hero slot produces a hollow centerpiece."
downstream_generation_notes: >-
  This family supersedes spec.solution-overview.hero-pivot-benefit-flank.001 (previously drawn
  from a single observation, src.test8 p003). With 7 additional corroborating decks found across
  the full corpus, this pattern is confirmed as a genuine, moderately common cross-deck
  treatment rather than a single-source outlier — status raised from `review-required` (0.69) to
  `usable` (0.78).
token_overrides: {}
---

## Visual description

A single dominant hero visual — a product/app mockup, a physical-product illustration, or a
branded logo mark — anchors the slide, generally centered or filling roughly a third to half the
canvas, with flanking insight-card benefit or before/after panels arranged around it and
optional secondary business-case or process content below. Whitespace around the hero is more
generous than in the dense-panel-grid family even when supporting content is itself dense.

## When to use / when not

**Use when:** the solution has one strong, nameable visual artifact (a product, an app, a
formulation) worth making the single focal point of the slide, with benefits/evidence arranged
as secondary support around it.

**Avoid when:** the pitch has several co-equal pillars or evidence points with no single
standout visual — use `dense-panel-grid-pitch` instead; also avoid forcing this pattern onto a
concept with no strong visual (a policy, a pure process, a pure numeric argument).

## Section composition

Required, in observed order: slide-title -> hero-visual/product-mockup (dominant) -> insight-card
(flanking benefits, optional in the full-bleed sub-variant). Optional: evidence-block /
implementation-step / logo-strip (secondary content, bottom band).

## Synthesis decisions

- **Consolidation:** this draft supersedes `spec.solution-overview.hero-pivot-benefit-flank.001`
  (single observation, src.test8 p003, capped 0.69/review-required). Seven additional decks
  across the full 91-observation corpus share the same hero-dominant compositional logic (though
  the hero medium varies: UI screenshot, physical-product render, brand-logo mark). Confidence
  raised to 0.78/usable on the strength of this cross-deck corroboration.
- **OPEN — full-bleed sub-variant (strategy-kotak p014/015/017):** these three observations drop
  the flanking-panel zone entirely, letting the hero (a full website/app screen) occupy nearly
  the whole canvas with only a plain title label and a footer disclaimer as other content. This
  is included here as a minimal variant of the same hero-dominant logic, but the orchestrator
  should note these three records' own classification rationale explicitly weighed and rejected
  `ui-wireframe` as the primary archetype only because no pointer-line annotation or multi-screen
  sequencing appears *within a single page* — a genuinely close call given how UI-centric these
  three pages are. Flagging for orchestrator confirmation rather than silently keeping them here.
- **No cross-source token conflicts recorded** — hero medium (UI vs. physical vs. logo) is
  treated as a flexible content choice, not a disagreement, since no two sources describe the
  same hero medium differently.
- Confidence (0.78): mean of a moderate, genuinely cross-deck (8 sources) cluster, with one open
  scoping question (the full-bleed sub-variant) preventing a higher score.

## Source gallery

- obs.test8.p003 — Saffola Super Oats "OUR BIG IDEA" — hero product-logo pivot, symmetric 4-box benefit flank, formula panel, bottom process/business-case split. (Original sole basis for the now-superseded hero-pivot-benefit-flank draft.)
- obs.finance-exchequer-iima-netmeds.p026 — 3-phone product-mockup cascade + B2C/B2B value-prop flanks.
- obs.finance-icici-submission.p002 — twin annotated app/social mockups + arrow-caption flanks.
- obs.marketing-asian-paints-canvas.p004 — 4-screen app mockup + physical-experience flank + bottom process flow.
- obs.others-rb-global-challenge.p007 — 3D product-render showcase + before/after door demo + brand value-prop panel.
- obs.strategy-ashok-leyland.p002, p005 — illustrated physical-product hero (truck) + customer-segment cloud / annotated floorplan.
- obs.strategy-asianpaintschainreaction.p004 — desktop-mockup hero flanked by red/green before-after cards, 4-stage mechanism row beneath.
- obs.strategy-kotak.p014, p015, p017 — full-bleed DigiLife product screens (login, KYC form, agent dashboard), minimal-flank variant.
