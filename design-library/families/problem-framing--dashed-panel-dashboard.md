---
spec_id: spec.problem-framing.dashed-panel-dashboard.001
spec_name: "Dashed-Panel Evidence Dashboard"
slide_archetype: problem-framing
design_family: dashed-panel-dashboard
source_references:
  - source_id: src.prod-analytics-publicis-sapient-prod-spotlight
    pages: [2]
    note: >-
      obs.prod-analytics-publicis-sapient-prod-spotlight.p002: 3 side-by-side
      dashed-border panels (industry stats+evidence+footnote / competencies +
      a hard-quadrant BCG 2x2 / assumptions), each topped by a solid teal
      header bar. No nav strip, no claim banner — plain topic-label title
      only. Hybrid (problem-framing primary 0.75 / diagnosis secondary).
  - source_id: src.prod-analytics-salesforce-round1
    pages: [2]
    note: >-
      obs.prod-analytics-salesforce-round1.p002: dashed-border zoning wraps
      every major and most minor content cluster (a looser, more numerous
      version of the panel device than the other 3 members); full-width
      dashed "Overview of the Problem Statement" banner, stat ribbon,
      2-column research zone, pain-point pill grid, bottom 4-tab
      deck-navigation tracker.
  - source_id: src.strategy-flipkart-wired-7-0-hr-track
    pages: [2]
    note: >-
      obs.strategy-flipkart-wired-7-0-hr-track.p002: chevron nav strip +
      dashed-border, pill-header-chip content box (3 instances: pie chart /
      bar chart+CAGR badge / bullets) explicitly called the deck's "recurring
      content-grouping device" in its own record, plus 2 more dashed panels
      below (preference chart, competitor table).
  - source_id: src.strategy-lodha
    pages: [2]
    note: >-
      obs.strategy-lodha.p002: chevron nav strip + a 2x3 grid of 6
      dashed-border gold-header-chip panels, explicitly called the deck's
      "standard body-content container" in its own record. No title/claim
      zone at all — orientation relies solely on the nav strip and per-panel
      chips. Own classification confidence only 0.60 (reclassified away from
      pass-1's mislabeled "agenda", still flagged for orchestrator
      confirmation).
confidence: 0.68
status: review-required
visual_summary: >
  A very-dense canvas organized as a set of rectangular panels, each
  individually outlined with a dashed border and topped by a solid-color
  header chip or bar naming its content. Panels sit side-by-side or in a
  grid (3 to 6 observed) and each packs bullets, an icon list, a chart, or a
  small framework diagram. Two of the four members additionally carry a
  chevron-style deck-navigation strip; the other two rely on the panels
  themselves, or a bottom tab tracker, for orientation. Title-zone treatment
  is inconsistent across members — see Synthesis decisions.
use_cases:
  - "Problem-framing slides that need to present several independently-labeled evidence groups (industry stats, a framework diagram, assumptions, research findings) side by side without one dominant claim statement carrying the whole argument."
  - "Decks whose default body-content container is a dashed-outline, chip-headed panel, reused across many interior slides — this family matches that container to the problem-framing archetype specifically."
canvas:
  aspect_ratio: "16:9"
  margins: "Minimal; panels tile the canvas with thin gutters, no shared outer border."
layout_zones:
  - zone_id: zone-nav-strip
    position: top-band
    approx_size: "full-width, thin band"
    section_id: sec-nav-strip
  - zone_id: zone-title
    position: top-band
    approx_size: "full-width or left-aligned"
    section_id: sec-title-zone
  - zone_id: zone-panel-row
    position: center
    approx_size: "3-6 panels, side-by-side or grid"
    section_id: sec-evidence-panels
  - zone_id: zone-footer
    position: bottom-strip
    approx_size: "full-width, thin band"
    section_id: sec-footer
reading_flow: >
  Nav strip (where present) first, then the title/claim zone (where
  present), then left-to-right and top-to-bottom across the dashed-panel
  grid, each panel read top-down internally (header chip, then its
  bullets/chart/diagram).
color_palette:
  note: >
    Header-chip and dashed-border colors are deck-specific (teal, navy,
    yellow/gold, gold) — no shared hue across members. Record per-deck as
    token_overrides.
typography:
  body: "Sans-serif body text throughout; one member (publicis-sapient) uses a serif display font for the slide title only, unique among the four. Bold header-chip text, regular-weight bullet/paragraph body."
iconography: "Flat, 1-2 tone icons paired with bullet items within panels; icon style is deck-specific (duotone illustrative vs. flat line) and not shared across members."
chart_patterns:
  - "labeled 2x2 growth-share matrix (BCG-style, confirmed hard-quadrant — see Synthesis decisions)"
  - "dumbbell/lollipop two-point comparison chart"
  - "3D-tilted pie chart with leader lines"
  - "flat vertical/horizontal bar charts"
  - "conceptual 2x2 label-per-quadrant matrices (Ansoff-style, consumer-behavior — see Synthesis decisions)"
section_archetypes:
  - section_id: sec-nav-strip
    section_name: "Chevron/tab deck-navigation strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: problem-framing
    relative_position: top-band
    section_purpose: "Orients the reader within the deck's section flow, where present."
    expected_content_type: "chevron or rectangular tab strip, one segment active"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
    section_specific_rules:
      - "Present (top) in flipkart-wired and lodha; absent entirely from publicis-sapient; present as a bottom-strip tab TRACKER (not a chevron) in salesforce-round1 — three distinct realizations of 'navigation chrome', not one fixed device."
  - section_id: sec-title-zone
    section_name: "Title or claim zone"
    section_archetype: slide-title
    parent_slide_archetype: problem-framing
    relative_position: top-band
    section_purpose: "Names or claims the slide's topic, where a dedicated zone exists at all."
    expected_content_type: "plain topic-label headline, OR a dashed-border claim-sentence banner, OR none"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "OPEN — realized 3 different ways across 4 members: plain slide-title (publicis-sapient; salesforce-round1 title+subtitle), a dashed claim-sentence key-message-banner (flipkart-wired), or absent entirely (lodha, whose own record flags quality_flags: sections-uncertain). Do not assume a title zone is structurally required."
  - section_id: sec-evidence-panels
    section_name: "Dashed-border, chip-headed evidence panel row/grid"
    section_archetype: evidence-block
    parent_slide_archetype: problem-framing
    relative_position: center
    section_purpose: "Groups an independent evidence cluster (stats, research findings, a framework diagram, assumptions) behind its own dashed outline and header chip."
    expected_content_type: "3-6 panels, each a solid-color header chip/bar over bulleted text, an icon list, a chart, or a small diagram"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.section-header-chip.001", "blk.insight-card.001"]
    section_specific_rules:
      - "Panel count is fully content-driven: 3 (publicis-sapient, flipkart-wired top row), 6 (lodha), or a looser wrap-every-cluster form with no fixed count (salesforce-round1)."
  - section_id: sec-footer
    section_name: "Source or logo footer"
    section_archetype: source-footnote-strip
    parent_slide_archetype: problem-framing
    relative_position: bottom-strip
    section_purpose: "Cites data sources or carries a persistent sponsor logo."
    expected_content_type: "small citation text or a single logo image"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
block_schemas:
  - "blk.chevron-nav-strip.001"
  - "blk.section-header-chip.001"
  - "blk.insight-card.001"
  - "blk.stat-ring-badge.001"
  - "blk.two-by-two-matrix.001"
  - "blk.pin-marker-map.001"
content_fit_rules:
  - "Fits content that naturally splits into 3+ independent, individually-labelable evidence groups rather than one continuous argument — each group needs its own short header and enough content (a bullet list, chart, or small diagram) to justify its own panel."
  - "Works with or without a persistent chevron-nav strip and with or without a claim-sentence title; downstream generation should not require either."
replication_rules:
  - "Every content group must sit inside its own dashed-outline panel topped by a solid-color header chip or bar — the panel-plus-chip pairing is this family's one truly fixed device, confirmed independently by 3 of the 4 members' own extraction records as their deck's standard content container."
  - "CAVEAT: title-zone treatment (topic label / claim banner / none) and nav-strip presence are NOT fixed — see Synthesis decisions before treating either as a replication rule."
flexible_rules:
  - "Panel count (3-6 observed) and internal panel content (bullets, icon list, chart, or diagram) flex with available evidence."
  - "Header-chip and dashed-border color are deck-specific; record as token_overrides, not shared tokens."
anti_patterns:
  - "Do not merge multiple evidence groups into one un-outlined panel — the family's identity depends on each group having its own dashed border and header chip, not on a shared container."
  - "Do not assume a claim-sentence banner is required at the top — half of the members (publicis-sapient, lodha) carry no claim sentence at all."
downstream_generation_notes: >
  lodha's membership is provisional: its own classification confidence
  (0.60) reflects a genuine reclassification away from pass-1's mislabeled
  "agenda" call, and its own record asks the orchestrator to confirm the
  problem-framing/diagnosis split before treating it as settled evidence.
token_overrides:
  note: >
    Header-chip/dashed-border hues are deck-specific (teal, navy,
    yellow/gold, gold) — none verified as shared across the corpus. Record
    per-deck at generation time.
---

## Visual description

The canvas is organized as a set of rectangular content panels, each
individually outlined with a dashed border and capped by a solid-color
header chip or bar naming its contents. Panels sit side by side in a row (3
observed) or in a grid (up to 6), and each packs its own mix of bulleted
text, an icon-and-caption list, a chart, or a small framework diagram. Two
members additionally carry a chevron/tab navigation strip across the top;
one instead uses a bottom-strip tab tracker; one has no navigation chrome at
all. A title or claim zone, where present, takes three different forms
across the four members (see Synthesis decisions) — it is not a load-bearing
part of this family's identity the way the dashed-panel container is.

## When to use / when not

Use when: the problem-framing content naturally decomposes into 3 or more
independent, individually-nameable evidence groups (industry stats, a
competency framework, assumptions, primary/secondary research, a
comparison) that read better as separate labeled panels than as one
continuous argument; the deck's own body-slide convention already uses a
dashed-outline, chip-headed panel as its standard content container.

When not to use: the slide is carried by a single claim sentence with one
supporting evidence stream — that calls for a sparser problem-framing
treatment, not this multi-panel dashboard. Also avoid forcing this family
onto a deck with no existing dashed-panel convention elsewhere, since panel
count and header-chip styling are meant to match the deck's own established
container.

## Section composition

Required: `evidence-block` (the dashed-panel row/grid itself). Optional
(present in most, not all, members): `deck-navigation-tab`, `slide-title` /
title-claim zone, `source-footnote-strip`. Optional (single-member,
genuinely flexible): `chart-zone`, `framework-diagram-zone`, `stat-cluster`,
`key-message-banner`, `comparison-criterion-row`, `insight-card`,
`risk-mitigation-box`, `annotation-layer`, `assumption-note`, `logo-strip`.

Order: nav strip (if present) → title/claim zone (if present) →
left-to-right, top-to-bottom across the dashed-panel row/grid → optional
footer.

## Synthesis decisions

- **OPEN — title-zone treatment unresolved.** publicis-sapient and
  salesforce-round1 use a plain topic-label `slide-title`; flipkart-wired
  uses a dashed claim-sentence `key-message-banner`; lodha has no dedicated
  title zone at all — its own extraction record flags `sections-uncertain`
  and relies entirely on the nav strip plus per-panel header chips for
  orientation. All three readings kept; a title zone is not assumed
  structurally required for this family.
- **OPEN — navigation chrome presence and form.** deck-navigation-tab
  appears as a top chevron strip (flipkart-wired, lodha), a bottom-strip tab
  tracker (salesforce-round1), or not at all (publicis-sapient). Scored
  optional; three distinct realizations, not one fixed device.
- **OPEN — panel count and wrapping tightness.** publicis-sapient and
  flipkart-wired's top row both use exactly 3 side-by-side panels; lodha
  uses a fixed 2x3 grid of 6; salesforce-round1 wraps dashed borders around
  "every major and most minor content cluster" per its own family_hints,
  with no single fixed panel count. Recorded as fully content-driven.
- Confidence set to 0.68 (below the 0.70 usable threshold), rather than the
  raw 4-source mean of 0.77: lodha's own per-slide confidence (0.60) is a
  genuine, still-unconfirmed reclassification, and the title-zone/nav-strip
  disagreements above represent real structural variation rather than
  cosmetic noise. `status: review-required`.
- **Cross-cutting diagram-block evidence (not authoritative for this
  archetype's own family, offered for the orchestrator's awareness).**
  publicis-sapient's `sec-competency-framework` panel contains a genuine
  hard-quadrant BCG-style 2x2 (Stars / Question marks / Cash cows / Dogs,
  axes Market growth x Market share) — a clean four-discrete-quadrant
  instance, distinct from the scatter/N x N variants under discussion for
  `blk.two-by-two-matrix.001`'s pending re-parameterisation. lodha
  independently contributes TWO more clean conceptual 2x2s (an Ansoff-style
  development-strategy matrix; a consumer-behavior involvement x
  brand-difference matrix), both explicitly linked to
  `blk.two-by-two-matrix.001` in their own extraction record. Flagging both
  as corroborating hard-quadrant evidence, since that block's review was
  scoped to competitive-landscape's own records but the block itself is
  shared across archetypes.

## Source gallery

- `src.prod-analytics-publicis-sapient-prod-spotlight`, p.2 (obs.prod-analytics-publicis-sapient-prod-spotlight.p002).
- `src.prod-analytics-salesforce-round1`, p.2 (obs.prod-analytics-salesforce-round1.p002).
- `src.strategy-flipkart-wired-7-0-hr-track`, p.2 (obs.strategy-flipkart-wired-7-0-hr-track.p002).
- `src.strategy-lodha`, p.2 (obs.strategy-lodha.p002) — low own-confidence (0.60), orchestrator confirmation pending.
