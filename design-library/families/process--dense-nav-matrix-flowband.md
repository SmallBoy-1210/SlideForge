---
spec_id: spec.process.dense-nav-matrix-flowband.001
spec_name: "Dense Nav-Strip Matrix with Dashed Flow-Band"
slide_archetype: process
design_family: dense-nav-matrix-flowband
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
confidence: 0.69
source_references:
  - source_id: src.test1
    pages: [4]
    note: >
      THIN EVIDENCE — single observation. EV-charging infrastructure mechanism slide
      ("Communication protocols: Bridge to smart charging") from the purple/lavender
      corporate case-competition deck. Classified with secondary_archetype: diagnosis
      (confidence 0.82 primary) — the "Key challenges" column is a prominent, explicitly
      diagnostic component of every row, a hybrid signal not resolved here.
visual_summary: >
  A very dense purple/lavender corporate page: a 5-tab chevron deck-navigation strip and a
  two-line bold key-message headline sit at the top. The upper two-thirds is a rigid 4-column
  table (Design element / Stakeholders / Key challenges / Solutions) across 3 numbered rows,
  linked by a vertical arrow spine on the far left signalling sequence; each row pairs a named
  infrastructure layer and its stakeholders with a challenge and 1-2 icon-labeled solutions. A
  full-width band at the bottom, set off by a dashed purple border, breaks the table grid for a
  freer boxes-and-arrows flow: 3 named protocol bars feed a relationship icon into a central
  app/dashboard hub box, then an arrow into a 2x3 grid of numbered service tiles.
use_cases:
  - "Explaining a mechanism that must both diagnose per-component challenges/solutions AND show a distinct downstream flow those components enable (e.g. infrastructure layers -> the services their integration unlocks)"
  - "Deck-consistent content pages that must carry persistent nav wayfinding and a full-sentence 'so-what' headline even on a process/mechanism slide"
canvas:
  aspect_ratio: "16:9 widescreen"
  grid: "top nav+message band; upper-two-thirds rigid 4-column table grid (numbered rows linked by a left arrow-spine); bottom full-width dashed-border band breaking the grid for a free-form flow diagram"
  margins: "consistent slim outer margins; rigid table-grid alignment above, freer left-to-right diagram spacing inside the dashed band below"
layout_zones:
  - zone_id: nav-band
    position: "top-band"
    approx_size: "100% x ~6%"
    section_id: sec-nav-tabs
  - zone_id: message-band
    position: "top-band (below nav)"
    approx_size: "100% x ~10%"
    section_id: sec-key-message
  - zone_id: matrix-left
    position: "left-third (upper two-thirds)"
    approx_size: "~25% x ~50%"
    section_id: sec-stakeholder-layers
  - zone_id: matrix-right
    position: "right two-thirds (upper two-thirds)"
    approx_size: "~50% x ~50%"
    section_id: sec-challenge-solution-pairs
  - zone_id: flow-band
    position: "bottom-strip (full-width, dashed border)"
    approx_size: "100% x ~30%"
    section_id: sec-protocol-service-flow
reading_flow: >
  Nav strip -> headline -> down the numbered arrow spine through the 3
  stakeholder/challenge/solution rows -> down into the bottom protocol-to-services flow,
  read left-to-right.
color_palette:
  primary-purple: "#6B2FA0 deep purple — nav strip, column header bar, numbered-circle badges, protocol bars"
  row-shading: "#DCE3F0 pale blue-lavender — matrix row shading"
  text: "#231F20 near-black charcoal — headline and body text, line icons"
typography:
  family: "sans-serif (same corporate sans as prior deck pages)"
  weight_contrast: "moderate — bold purple column-header bar and solution sub-headings vs. regular-weight challenge/stakeholder text"
iconography: >
  Thin monochrome black line-icons throughout (power plant, pylon, charger, solar panel,
  battery, plug types, wifi/chip, cloud) — single consistent stroke weight, no color fills.
chart_patterns:
  - "None — this page is table/diagram-led, no axis-based charts"
section_archetypes:
  - section_id: sec-nav-tabs
    section_name: "Deck section navigation strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: process
    relative_position: top-band
    section_purpose: "Show where this slide sits in the deck's 5-part narrative arc."
    expected_content_type: "5 short section-name labels in chevron segments, current one highlighted"
    visual_priority: 4
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
    section_specific_rules:
      - "'Infrastructure Analysis' tab is highlighted."
  - section_id: sec-key-message
    section_name: "Key message headline"
    section_archetype: key-message-banner
    parent_slide_archetype: process
    relative_position: top-band
    section_purpose: "States the slide's single takeaway — communication protocols address infrastructure bottlenecks."
    expected_content_type: "two-line bold claim sentence"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-stakeholder-layers
    section_name: "Infrastructure layer + stakeholder column"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: process
    relative_position: "left-third (upper two-thirds, 3 stacked rows under 'Design element' / 'Stakeholders' headers)"
    section_purpose: "Identifies the 3 infrastructure layers and who owns each."
    expected_content_type: "numbered circle icon + layer name, paired with a bordered stakeholder box, per row"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "A vertical arrow spine on the far left visually links the 3 numbered layers top-to-bottom, signalling sequence."
  - section_id: sec-challenge-solution-pairs
    section_name: "Key challenges / solutions matrix"
    section_archetype: risk-mitigation-box
    parent_slide_archetype: process
    relative_position: "right two-thirds (upper two-thirds, 3 stacked rows aligned to sec-stakeholder-layers)"
    section_purpose: "Pairs each layer's key challenge with its named solution(s)."
    expected_content_type: "short challenge phrase(s) opposite 1-2 icon-labeled solution groups, per row"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Solutions column often splits into two named sub-solutions per row, each with its own icon+label pair."
      - "This section is the basis of this observation's secondary_archetype: diagnosis classification — its content is explicitly diagnostic (challenge identification), not purely mechanistic."
  - section_id: sec-protocol-service-flow
    section_name: "Communication-protocol-to-services flow"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: process
    relative_position: "bottom-strip (full-width, dashed-border band)"
    section_purpose: "Shows how 3 named protocols bridge infrastructure to consumer-facing services."
    expected_content_type: "3 protocol name-bars -> relationship icon -> central app/dashboard box -> arrow -> 6 numbered service tiles (2x3 grid)"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Whole band is set off with a dashed purple border, distinguishing it from the solid-bordered matrix above."
      - "The 6 numbered service tiles form an internal repeated-fixed sub-grid."
block_schemas:
  - "blk.chevron-nav-strip.001"
content_fit_rules:
  - "Fits mechanism content shaped as a multi-row layer/challenge/solution matrix, capped by a distinct downstream flow that the matrix's components enable"
  - "Needs close to 3 parallel matrix rows to keep the left arrow-spine legible"
  - "Needs a bottom-band mechanism that logically bridges from the matrix (e.g. protocols/services), not an unrelated addendum"
replication_rules:
  - "Keep the vertical arrow-spine linking numbered rows on the left of the matrix"
  - "Keep the dashed purple border as the visual signal that the bottom band is a distinct sub-flow, not another matrix row"
  - "Keep monochrome black line-icons throughout (no color-icon substitution), per this deck's consistent icon style"
  - "Keep the 5-tab chevron nav + rule pairing on this content page, per blk.chevron-nav-strip.001's cross-slide replication rule (dropped only on this deck's closing page)"
flexible_rules:
  - "Solutions column may split into 1 or 2 named sub-solutions per row"
  - "Number of service tiles in the bottom band's sub-grid may flex beyond the observed 2x3"
anti_patterns:
  - "Do not drop the dashed border distinguishing the bottom flow band from the solid-bordered matrix above — conflating them would merge two structurally distinct devices"
  - "Do not omit the nav strip on this content page — per this deck's established convention it is dropped only on the closing page"
  - "Do not treat the challenge/solution matrix as sufficient on its own — this family's defining trait is pairing it with the separate downstream flow band"
downstream_generation_notes: >
  This deck's own _deck-tokens.yaml corroborates every token reading above with no conflicts:
  purple #6B2FA0 as the deck-wide primary, purple-ringed numbered-circle badges reused for
  sequential items elsewhere in the deck (demand drivers on p1), the 5-tab nav strip present on
  pp1-5, and a dashed border used elsewhere as a recurring container device for a distinct
  sub-flow. No cross-evidence conflicts found for this family.
---

## Visual description

A very dense purple/lavender corporate page. A 5-tab chevron navigation strip and a two-line
bold "so-what" headline sit at the top. The upper two-thirds is a rigid 4-column table across 3
numbered rows (Design element / Stakeholders / Key challenges / Solutions), linked by a
vertical arrow spine on the far left. Each row pairs a named infrastructure layer and its
stakeholders with a challenge and 1-2 icon-labeled solutions. A dashed-purple-bordered band
spans the full width at the bottom, breaking the table grid for a freer flow diagram: 3
protocol bars feed a relationship icon into a central app/dashboard hub, then an arrow into a
2x3 grid of numbered service tiles.

## When to use / when not

**Use when:** the mechanism naturally splits into (a) a per-component challenge/solution
matrix and (b) a distinct downstream flow that those components collectively enable, and the
deck maintains persistent nav wayfinding + full-sentence headlines even on process slides.

**Avoid when:** the content is a single linear mechanism with no diagnostic/challenge
dimension, or when persistent nav chrome isn't part of the deck's system — this family's
density and multi-zone composition make it a poor fit for a simpler single-diagram
explanation.

## Section composition

Required, in this order: `deck-navigation-tab` -> `key-message-banner` -> (in parallel)
`framework-diagram-zone` (stakeholder layers, left) + `risk-mitigation-box` (challenge/solution
pairs, right) -> `framework-diagram-zone` (protocol-to-service flow, bottom band). No optional
sections observed in this single instance — every zone present here was scored required.

## Synthesis decisions

- **THIN EVIDENCE:** this family is drawn from exactly one observation. Confidence is capped
  at 0.69 per the confidence rubric's single-source rule and the spec is marked
  `review-required` regardless of the source observation's own 0.82 classification confidence.
- **Hybrid classification signal (not resolved here).** The source observation itself carries
  `secondary_archetype: diagnosis`, with the extracting agent's rationale explicitly noting the
  "Key challenges" column is "a prominent, explicitly diagnostic component of every row." This
  family sits close to the process/diagnosis boundary. Flagged for orchestrator attention if a
  `diagnosis`-side counterpart family is ever drafted from related evidence — cross-archetype
  resolution is out of this task's scope.
- No within-cluster token or ordering disagreements exist (n=1); this deck's own
  `_deck-tokens.yaml` corroborates every token reading in this spec without contradiction (see
  `downstream_generation_notes`).

## Source gallery

- `obs.test1.p004` — "Communication protocols: Bridge to smart charging": the family's sole
  observation. 5-tab nav + headline, 3-row layer/challenge/solution matrix with left
  arrow-spine, dashed-bordered bottom protocol-to-service flow band.
