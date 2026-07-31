---
spec_id: spec.roadmap.phase-lane-matrix.001
spec_name: "Phase-Timeline Lane Matrix"
slide_archetype: roadmap
design_family: phase-lane-matrix
source_references:
  - source_id: src.test1
    pages: [3]
    note: >-
      Single-source spec — thin evidence. obs.test1.p003: a single
      Phase 1/2/3 header row anchored above a segmented 2022-2030 arrow
      timeline, with 7 stacked dimension-evolution lanes below (Customer
      Segments, Business Model, Consumer Personas, Capability Development,
      Power Supply, Location, Energy Portfolio), each lane split into the
      same 3 phase-columns. Only page in the sampled corpus classified to
      `roadmap`.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >
  A 5-tab chevron deck-navigation strip and a two-line bold key-message
  headline sit at the top. Below, 3 bordered "PHASE 1/2/3" labels each span
  3 years and sit directly above a single rightward-arrow timeline divided
  into 9 year segments (2022-2030). Beneath the timeline, 7 full-width
  dimension lanes stack vertically, each opening with a purple label chip on
  the left and then 3 phase-column cells vertically aligned (via dotted
  guide rules) to the timeline above. Cell content type varies row to row —
  an icon trio, plain text, a 2-3 segment inline proportion bar, or a big
  percentage figure — but every lane strictly respects the same 3-column
  phase grid. Alternating light-grey/white row shading aids scanning across
  a dense, table-like composition.
use_cases:
  - "Strategic multi-year roadmaps that must show how several distinct business dimensions evolve in lockstep across the same named phases/horizons."
  - "Decks that already use a 5-tab chevron nav strip and a purple corporate palette and need a roadmap page consistent with that chassis."
canvas:
  aspect_ratio: "16:9 widescreen"
  margins: "Strict grid alignment; every lane cell bound to the same phase-columns as the timeline above, giving a rigid table-like rhythm despite varied cell content types."
layout_zones:
  - zone_id: zone-nav-strip
    position: top-band
    approx_size: "full-width, thin band"
    section_id: sec-nav-tabs
  - zone_id: zone-key-message
    position: top-band
    approx_size: "full-width"
    section_id: sec-key-message
  - zone_id: zone-phase-timeline
    position: "upper-center"
    approx_size: "full-width, ~10% height"
    section_id: sec-phase-headers
  - zone_id: zone-timeline-band
    position: "upper-center (below phase headers)"
    approx_size: "full-width, thin band"
    section_id: sec-year-timeline
  - zone_id: zone-dimension-lanes
    position: "center, full-width (r3-r9)"
    approx_size: "full-width, ~60% height"
    section_id: sec-dimension-lanes
reading_flow: >
  Nav -> headline -> timeline/phase band left-to-right -> down through the 7
  lanes, reading each lane left-to-right across the 3 phases.
color_palette:
  primary: "#6B2FA0 deep purple — nav strip, phase/timeline fills, lane label chips, row borders"
  row_shade: "#E6E6E6 light grey — alternating lane row shading"
  bar_negative: "#7C97B5 muted blue-grey — left/baseline segment of proportion bars"
  bar_positive: "#9BC17C sage green — right/positive segment of proportion bars"
  text: "#231F20 near-black charcoal — headline and lane body text"
typography:
  family: "sans-serif (same corporate sans as preceding pages)"
  weight_contrast: "Bold white phase/lane labels on purple fills vs. regular dark body text in lane cells; large purple figures stand out in stat-bearing lanes."
iconography: "Simple black-outline circular pictograms (e.g. rickshaw, car, bus) used only in one lane; all other lanes are text or bar-based, no icons."
chart_patterns:
  - "inline horizontal proportion/segment bar (2-3 color-coded segments, no axis) used within lane cells to show a qualitative mix shift across phases"
section_archetypes:
  - section_id: sec-nav-tabs
    section_name: "Deck section navigation strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: roadmap
    relative_position: top-band
    section_purpose: "Show where this slide sits in the deck's 5-part narrative arc."
    expected_content_type: "5 short section-name labels in chevron segments, current one highlighted"
    visual_priority: 4
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
  - section_id: sec-key-message
    section_name: "Key message headline"
    section_archetype: key-message-banner
    parent_slide_archetype: roadmap
    relative_position: top-band
    section_purpose: "States the slide's single takeaway — phased evolution of the business model."
    expected_content_type: "two-line bold claim sentence"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-phase-headers
    section_name: "Phase 1/2/3 header row"
    section_archetype: phase-row
    parent_slide_archetype: roadmap
    relative_position: "center (r1, directly above the timeline band)"
    section_purpose: "Groups the year timeline into named strategic phases."
    expected_content_type: "3 bordered phase labels, each spanning 3 years"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.section-header-chip.001"]
  - section_id: sec-year-timeline
    section_name: "Year timeline arrow"
    section_archetype: timeline-band
    parent_slide_archetype: roadmap
    relative_position: "center (r2, full-width arrow band)"
    section_purpose: "Anchors every lane below to a concrete year-by-year horizon."
    expected_content_type: "single rightward arrow shape divided into 9 year segments"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-dimension-lanes
    section_name: "Dimension evolution lanes"
    section_archetype: workstream-lane
    parent_slide_archetype: roadmap
    relative_position: "center (r3-r9, full-width, stacked beneath the timeline)"
    section_purpose: "Shows how multiple business dimensions evolve across the phases."
    expected_content_type: "purple row-label chip (left) + 3 phase-column cells per row; cell content varies by row (icon trio, plain text, proportion bar, or percentage figure)"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.section-header-chip.001"]
    section_specific_rules:
      - "Exactly 7 lanes in this deck; alternating light-grey/white row shading for scan-ability; vertical dotted rules at each phase boundary align every lane to the timeline above."
block_schemas:
  - "blk.chevron-nav-strip.001"
  - "blk.section-header-chip.001"
content_fit_rules:
  - "Fits a fixed 3-phase horizon (here 2022-2030 in 3-year phase blocks) crossed with multiple (here 7) evolving business dimensions — needs enough distinct dimensions to justify a lane-matrix rather than a simple 3-phase timeline."
  - "Individual lane cells must stay short: an icon trio, one short sentence, a 2-3 segment proportion bar, or a single percentage figure — the grid breaks if any cell needs a paragraph."
replication_rules:
  - "Every lane must align to the same 3-column phase grid established by the timeline header — the vertical dotted guide rules are the device that makes 7 heterogeneous lanes read as one coherent matrix."
  - "Phase header row sits directly above the timeline arrow, not detached from it — the two must read as one combined header unit."
  - "CAVEAT: drawn from a single primary source (n=1) — capped at 0.69 confidence per the confidence rubric regardless of the classifier's own 0.92 per-slide score."
flexible_rules:
  - "Lane cell content type (icon trio / text / proportion bar / percentage) may vary freely row to row — this is confirmed intentional variation within the single observed page, not a fixed per-lane rule."
  - "Number of phases (3 observed) and number of lanes (7 observed) are deck-specific counts, not fixed structural constants."
anti_patterns:
  - "Do not force every lane cell into the same content type (e.g. all icons, or all text) — the family's evidence shows deliberate content-type variation row to row, and standardizing it would misrepresent the source."
  - "Do not detach the phase-header row from the timeline arrow below it — they function as a single combined header, not two independent elements."
downstream_generation_notes: >
  The dotted vertical alignment guides linking lane cells to timeline phase
  boundaries should be generated as a shared grid system (not per-lane
  freehand placement) so the 7 lanes stay precisely aligned if content
  volume changes.
token_overrides:
  note: >
    Deep-purple/lavender palette is this deck's own corporate theme
    (consistency_score 0.85 across the whole deck per its deck-tokens
    record) — not verified against other decks' roadmap treatments.
---

## Visual description

A 5-tab chevron nav strip and a two-line bold headline sit at the top. Below,
3 bordered "PHASE 1/2/3" labels span the 2022-2030 horizon in 3-year blocks,
sitting directly above a single rightward-arrow timeline divided into 9 year
segments. Beneath the timeline, 7 full-width dimension lanes stack
vertically — Customer Segments, Business Model, Consumer Personas, Capability
Development, Power Supply, Location, Energy Portfolio — each opening with a
purple label chip and then 3 phase-column cells vertically aligned to the
timeline above via dotted guide rules. Cell content varies deliberately by
row: an icon trio for Customer Segments, plain text for some rows, a 2-3
segment inline proportion bar for others, and large purple percentage
figures for Capability Development. Alternating grey/white row shading keeps
the dense, table-like composition scannable.

## When to use / when not

Use when: a roadmap must show several distinct business dimensions evolving
in lockstep across the same named strategic phases, and the deck already
uses a persistent chevron nav strip and corporate purple palette.

When not to use: the roadmap only needs a single evolving thread (in which
case a simpler `timeline-band` + `phase-row` pairing without the full lane
matrix would be lower-overhead) or when horizon/phase count exceeds what can
fit as bordered header labels above a single arrow.

## Section composition

Required: `deck-navigation-tab` (nav strip), `key-message-banner`
(headline), `phase-row` (3 phase headers), `timeline-band` (year arrow),
`workstream-lane` (7 dimension lanes).

Order: nav strip -> headline -> phase headers + year timeline (combined
header unit) -> dimension lanes (top to bottom, each read left to right).

## Synthesis decisions

- No within-cluster conflicts to reconcile — this is a single-observation
  cluster (n=1 page, n=1 source). Flagged as thin evidence instead: every
  rule above rests on one slide.
- Per the confidence rubric, single-source specs are capped at 0.69
  regardless of the classifier's own high per-slide confidence (0.92 here,
  from a Sonnet-pass2 re-run). Set to exactly 0.69, `status:
  review-required`.

## Source gallery

- `src.test1`, p.3 — roadmap (primary and only member).
