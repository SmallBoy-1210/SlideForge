---
spec_id: spec.diagnosis.green-corporate-banner-dashboard.001
spec_name: "Green Corporate Banner Dashboard"
slide_archetype: diagnosis
design_family: green-corporate-banner-dashboard
source_references:
  - source_id: src.strategy-renew-relead-8-0
    pages: [5, 6, 7, 21]
    note: >-
      4 diagnosis observations: Industry Analysis (p5), Company Analysis / VRIO
      (p6), a literal bordered 2x2 chart-panel grid (p7, a distinct "analytics
      slide" sub-variant within the same deck), and an appendix page (p21) whose
      right half is a third-party infographic explicitly excluded from palette
      evidence per its own quality flag.
  - source_id: src.others-renew-2
    pages: [3]
    note: >-
      Second, independent "ReNew" case-competition deck (different team/round from
      renew-relead-8-0) reusing the same forest-green header-chip + pale-card
      dashboard system and the same blk.flywheel-diagram.001 device.
confidence: 0.72
status: usable
visual_summary: >
  A dark forest-green full-width banner (or section-header chip) introduces the
  slide topic, followed by a claim-bearing italic key-message subtitle. The body
  is organized into dark-green-banner-headed panels — pale-green risk/challenge
  cards, evidence-block fact panels, data tables with color-coded pass/fail cells
  (green/red), and one recurring reinforcing-cycle "flywheel" gear diagram — tiled
  across the canvas with near-zero gutters. A gold/amber accent appears
  specifically on sequential-stage (phase-row) and conclusion content. One member
  page is built instead as four bordered, thin-black-ruled chart panels in a
  literal 2x2 grid — a distinct "analytics slide" sub-variant coexisting with the
  nested-colored-banner dashboard style used elsewhere in the same deck.
use_cases:
  - "Industry- and company-level diagnosis slides for a renewable/green-energy case that need to mix a claim banner, risk/challenge cards, a capability-scoring table, and a value-chain or cyclical framework diagram on one dense canvas."
  - "Slides needing an explicit green=pass/controllable vs. red=fail/uncontrollable color code across a scoring table or risk list."
canvas:
  aspect_ratio: "16:9"
  margins: "Near-zero gutters between dark-green banner-headed panels; the p7 chart-grid sub-variant instead uses thin black-ruled borders around each of 4 equal panels."
layout_zones:
  - zone_id: zone-title
    position: top-left
    approx_size: "left-aligned, thin"
    section_id: sec-title
  - zone_id: zone-key-message
    position: top-band
    approx_size: "full-width, ~10% height"
    section_id: sec-key-message
  - zone_id: zone-panel-grid
    position: center (full-bleed)
    approx_size: "remaining canvas, 2-4 panels"
    section_id: sec-evidence-panel
reading_flow: >
  Title, then the italic claim subtitle, then left-to-right / top-to-bottom
  across the dark-green-banner-headed panels, typically ending on a gold/amber
  closing takeaway banner when a value-chain or sequential-stage device is present.
color_palette:
  banner_green: "#1B5E20 (section banners)"
  pass_green: "#4CAF50 (scoring-table pass cells, Controllable Factors panel)"
  fail_red: "#E53935 (scoring-table fail cells, Uncontrollable Factors panel)"
  gold_accent: "#F5A623 (value-chain stage chips, closing takeaway banner)"
typography:
  general: "Sans-serif throughout; bold white text on dark-green banners; italic reserved specifically for claim/takeaway sentences; inline bold emphasis on key figures/terms is a consistent deck-wide convention in both source decks."
iconography: "Flat colorful pictograms (lightbulb/growth, coins, gears) in others-renew-2; no icons at all in renew-relead-8-0's scoring-table/risk-panel pages — an acknowledged icon-presence split between the two member decks."
chart_patterns:
  - "Colored Yes/No pass-fail scoring table (VRIO-style)"
  - "Combo bar+line dual-axis charts (sales/COGS, EBITDA margin benchmarking)"
  - "Donut charts with segment % labels, no center total"
  - "3-gear reinforcing-cycle 'flywheel' diagram (blk.flywheel-diagram.001), confirmed in both member decks"
  - "Data table with per-cell crown-icon 'market leader' marker"
section_archetypes:
  - section_id: sec-title
    section_name: "Slide topic title"
    section_archetype: slide-title
    parent_slide_archetype: diagnosis
    relative_position: top-left
    section_purpose: "Names the slide's topic (Industry Analysis, Company Analysis)."
    expected_content_type: "short topic label"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-key-message
    section_name: "Italic claim subtitle"
    section_archetype: key-message-banner
    parent_slide_archetype: diagnosis
    relative_position: "top-band, below title"
    section_purpose: "States the slide's so-what as a full italicized claim sentence."
    expected_content_type: "1-2 line italicized sentence with inline bold emphasis"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-evidence-panel
    section_name: "Dark-green-banner evidence panel"
    section_archetype: evidence-block
    parent_slide_archetype: diagnosis
    relative_position: center
    section_purpose: "Carries one distinct evidentiary device per panel: fact list, scoring table, risk cards, or framework diagram."
    expected_content_type: "dark-green banner heading over a table, card row, or diagram"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.insight-card.001", "blk.section-header-chip.001", "blk.flywheel-diagram.001"]
  - section_id: sec-risk-panel
    section_name: "Controllable/Uncontrollable risk panel"
    section_archetype: risk-mitigation-box
    parent_slide_archetype: diagnosis
    relative_position: "right column or dedicated panel"
    section_purpose: "Lists strategy risks, color-coded green (controllable) vs. red (uncontrollable), in the mitigation-less caveat-list variant."
    expected_content_type: "2 colored panels (pale-green, pale-red), 2-3 bold-lead statements each"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
  - section_id: sec-closing-takeaway
    section_name: "Gold conclusion banner"
    section_archetype: executive-takeaway
    parent_slide_archetype: diagnosis
    relative_position: bottom-strip
    section_purpose: "Delivers the slide's final bottom-line conclusion on a solid gold banner, when a value-chain/sequential device is present."
    expected_content_type: "italicized bold 1-2 line sentence"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: unique
block_schemas:
  - "blk.insight-card.001"
  - "blk.section-header-chip.001"
  - "blk.flywheel-diagram.001"
content_fit_rules:
  - "Fits industry/company diagnosis content that mixes qualitative risk lists with a quantitative scoring table (VRIO, capability matrix) and a value-chain or cyclical framework."
replication_rules:
  - "Every evidence panel must sit under its own dark-green banner — confirmed identically in both member decks."
  - "Green = pass/controllable vs. red = fail/uncontrollable color coding must stay consistent wherever a scoring table or risk-split panel appears."
flexible_rules:
  - "One member page (renew-relead-8-0 p7) departs from the nested-colored-banner style into a literal bordered 2x2 chart-panel grid — recorded as a valid within-deck sub-variant, not a contradiction."
  - "Icon presence flexes between the two member decks (others-renew-2 uses flat pictograms; renew-relead-8-0's scoring/risk pages use none)."
anti_patterns:
  - "Do not let a scoring table or risk panel drop its green/red color coding — both member decks confirm this is the primary (often only) visual-encoding device on data-heavy pages."
  - "Do not treat a third-party pasted-in infographic (as on renew-relead-8-0 p21) as this family's own design signal — its branding/colors must be excluded from token evidence, per that observation's own explicit flag."
downstream_generation_notes: >
  Scoring-table color coding (green/red cell fills) should be generated as
  editable cell-fill styling, not a flattened image, consistent with both source
  decks' native-table treatment.
token_overrides:
  note: >
    Dark forest green (#1B5E20) + gold/amber (#F5A623) is confirmed across two
    independent "ReNew" case-competition decks (different teams/rounds), giving
    this family real multi-source (if still thin) corroboration rather than
    single-deck evidence alone.
---

## Visual description

A dark forest-green banner states the slide topic, followed by an italicized
claim subtitle. The body tiles dark-green-banner-headed panels — pale-green
risk/challenge cards, fact lists, and (on data-heavy pages) a color-coded
pass/fail scoring table — with near-zero gutters. A gold/amber accent marks
sequential-stage content (a value-chain phase-row) and the slide's closing
takeaway banner. A 3-gear reinforcing-cycle "flywheel" diagram recurs in both
member decks. One page in the larger source deck instead uses a plainer, literal
bordered 2x2 chart-panel grid — a distinct "analytics slide" sub-variant
coexisting with the nested-banner dashboard style elsewhere in the same deck.

## When to use / when not

Use when: an industry/company diagnosis needs to combine a claim-bearing
subtitle, a risk list split by controllability, a capability-scoring table, and a
value-chain or reinforcing-cycle framework on one dense canvas.

When not to use: the content is a single focused chart or table that would be
overwhelmed by the nested-banner-panel treatment — see the plainer bordered
2x2-grid sub-variant (renew-relead-8-0 p7) for that case instead.

## Section composition

Required on all 5 members: `slide-title`, `key-message-banner` (italic claim
subtitle), `evidence-block` panels. Optional: `risk-mitigation-box`
(controllable/uncontrollable split), `executive-takeaway` (gold closing banner).

Order: title -> italic claim subtitle -> dark-green-banner evidence panels
(count and content flex) -> optional risk-split panel -> optional gold closing
takeaway.

## Synthesis decisions

- **Two independent source decks** (`src.strategy-renew-relead-8-0` and
  `src.others-renew-2`) both use the same "ReNew" case-competition subject but
  are different teams/submission rounds; both share the dark forest-green
  banner system and the flywheel-diagram device, which is why this family is not
  capped at the single-source 0.69 ceiling — set at 0.72 with `status:
  review-required` given the still-thin overall evidence base (5 observations)
  and the internal chassis sub-variant on p7.
- `src.strategy-renew-relead-8-0` p21's right-hand panel is an unmodified
  third-party ("SRIRAM's IAS") infographic explicitly flagged in its own
  observation as not this deck's design signal; excluded from this family's
  color-palette and iconography evidence per that flag — noted here rather than
  silently incorporated.
- No other within-cluster conflicts identified beyond the p7 chassis sub-variant,
  which is recorded as a `flexible_rule`, not treated as a disagreement.

## Source gallery

- `src.strategy-renew-relead-8-0`, p.5 — Industry Analysis (challenges, growth
  drivers, policy push, revenue sources, RE-sources table).
- `src.strategy-renew-relead-8-0`, p.6 — Company Analysis (VRIO table,
  controllable/uncontrollable risk split, value-chain phase-row).
- `src.strategy-renew-relead-8-0`, p.7 — bordered 2x2 chart-panel grid sub-variant.
- `src.strategy-renew-relead-8-0`, p.21 — Current-State-vs-Adani challenges list
  (left, deck-authored) + third-party Green Hydrogen Mission infographic (right,
  excluded from design-signal evidence).
- `src.others-renew-2`, p.3 — Renewable Energy Industry Context (adoption
  evidence, PESTLE drivers, flywheel value cycle).
