---
spec_id: spec.process.swimlane-journey-matrix.001
spec_name: Two-Tier Phase-Header Swimlane Journey Matrix
slide_archetype: process
design_family: swimlane-journey-matrix
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
confidence: 0.69
source_references:
- source_id: src.test2
  pages:
  - 4
  note: 'THIN EVIDENCE — single observation. "Customer Journey Map" for health-conscious
    families (25-60), part of this deck''s dense dashboard-infographic body family
    (pp2-6 per src.test2 _deck-tokens.yaml).

    '
visual_summary: 'A dense, full-width labeled-grid framework: a centered bold title
  with an italic persona subtitle sits above a two-tier phase/stage header (3 colored
  phase-group cells — Awareness/Consideration/Conversion — over 6 individually colored
  stage-name cells), which in turn sits above a 4-row x 6-column swimlane grid (Concerns/Thinking/Touchpoints/Opportunity)
  sharing the same 6-column structure. Three of the four rows are plain grey text
  cells; the Touchpoints row breaks from that convention and instead renders as a
  connected pill-node mini-flow diagram. A left-edge label column names each row.

  '
use_cases:
- Mapping a named persona's journey through sequential stages (feelings/thoughts/touchpoints/opportunities)
  as a canonical consulting customer-journey-map framework
- Cross-referencing an N-stage sequence against M attribute rows on one shared grid,
  where most rows are plain-text but one row needs to show a connected sub-flow (e.g.
  channel touchpoints)
canvas:
  aspect_ratio: '16:9'
  grid: full-width 6-column grid shared by the phase/stage header and every swimlane
    row beneath it; a left label column names each row
  margins: thin white gutters between grid cells; row heights vary (touchpoints row
    taller to fit its node diagram)
layout_zones:
- zone_id: title-zone
  position: top-band
  approx_size: 100% x ~10%
  section_id: sec-slide-title
- zone_id: stage-header
  position: top-band (below title)
  approx_size: 100% x ~12%
  section_id: sec-stage-header
- zone_id: journey-grid
  position: center (full-bleed body)
  approx_size: 100% x ~65%
  section_id: sec-journey-grid
reading_flow: Top title -> left-to-right across the 6 stages -> top-to-bottom through
  the 4 swimlane rows for each stage.
color_palette:
  awareness-phase: '#ADE0EA pale blue'
  consideration-phase: '#C9E4C5 pale green'
  conversion-phase: '#F6D9B6 peach'
  exploration-stage: '#00A99D teal'
  compare-stage: '#4472C4 blue'
  text-cell-fill: '#6C6C6C grey'
  palette_caveat: 'OPEN — this deck''s own _deck-tokens.yaml documents a confirmed
    funnel_palette_inconsistency: the Awareness/Consideration/Conversion concept is
    restated on 4 separate pages (p004, p005, p006, p010) with 4 different, non-corroborating
    color mappings and, on p010, even a different third-stage label ("Retargeting"
    vs "Conversion"). The phase-header hues recorded above are this page''s own reading
    only; do NOT treat them as a stable deck-wide or cross-deck "funnel-stage color
    token" during any future synthesis.

    '
typography:
  fonts: Bold black sans-serif title; italic grey subtitle; white bold caps on colored
    stage headers; standard-weight body sans-serif in grid cells
iconography: None in header/text rows; the Touchpoints row uses rounded pill 'chips'
  rather than icons to represent channels
chart_patterns:
- None — this is a framework/labeled-grid diagram, not an axis-based chart
section_archetypes:
- section_id: sec-slide-title
  section_name: '''Customer Journey Map'' headline + persona subtitle'
  section_archetype: slide-title
  parent_slide_archetype: process
  relative_position: top-band
  section_purpose: Names the framework shown and scopes it to a specific target persona.
  expected_content_type: bold centered title + italic centered subtitle line naming
    the persona
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-stage-header
  section_name: Phase + 6-stage header
  section_archetype: phase-row
  parent_slide_archetype: process
  relative_position: top-band
  section_purpose: Establishes the sequential journey stages that structure the rest
    of the slide.
  expected_content_type: 3 colored phase-group header cells over 6 individually colored
    stage-name cells
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 'Two-tier header: outer row groups stages into 3 funnel phases, inner row names
    the 6 individual stages — both rows share the same column grid as the swimlanes
    below.'
- section_id: sec-journey-grid
  section_name: Concerns / Thinking / Touchpoints / Opportunity swimlanes
  section_archetype: framework-diagram-zone
  parent_slide_archetype: process
  relative_position: center
  section_purpose: Maps what the customer feels, thinks, touches, and where the brand
    can intervene at each stage of the journey.
  expected_content_type: '4 row x 6 column grid: 3 rows of grey text cells + 1 row
    of a connected touchpoint-bubble diagram'
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Row labels sit in a left-edge label column, consistent with a swimlane/workstream-lane
    convention even though the content is a consulting framework rather than a project
    plan.
  - 'The Touchpoints row breaks from the plain-text-cell pattern of the other 3 rows:
    it renders as pill-shaped node labels connected by dashed lines/arrows, forming
    a mini flow diagram within the row.'
  - The 'Thinking' row uses quotation-mark-styled first-person text to represent voice-of-customer.
block_schemas:
- blk.staged-sequence-row.001
content_fit_rules:
- Fits journey/process content structured as N sequential stages crossed with M attribute
  rows (e.g. concerns/thinking/touchpoints/opportunities)
- Needs roughly 4-8 stages to keep column width legible on a 16:9 canvas
replication_rules:
- Keep the two-tier phase-over-stage header sharing the same column grid as the swimlane
  rows beneath it — do not flatten into a single header row
- Keep the left-edge row-label column
- Keep exactly one row breaking from plain-text into a connected node/mini-diagram
  treatment (observed as Touchpoints) to avoid a monotonous all-text grid
flexible_rules:
- Number of swimlane rows may flex beyond the observed 4
- Which row breaks into a mini-diagram may change (not necessarily 'touchpoints')
  depending on content
anti_patterns:
- Do not flatten the two-tier header into one row — the phase-grouping-over-stage-naming
  distinction is structural, not decorative
- Do not use axis-based charts here — this framework is a labeled grid, not chart-based
- Do not promote this page's specific phase-header color mapping as a fixed semantic
  token — the same deck contradicts it on 3 other pages (see color_palette.palette_caveat)
downstream_generation_notes: This page is the deck's clearest instance of a full-width
  labeled-grid framework per its own family_hints, and sits within the same "dense
  dashboard-infographic" visual family as pp2-6 of src.test2 (bold grey condensed-caps
  titles, flat-color header bars, dashed-border cards — per _deck-tokens.yaml structure_split).
  Those sibling pages are not classified `process` and are noted here for traceability
  only, not merged into this archetype's family.
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

A dense, full-width labeled-grid framework. A bold centered title with an italic persona
subtitle sits above a two-tier phase/stage header — three colored phase-group cells
(Awareness/Consideration/Conversion) over six individually colored stage-name cells — which
shares its column grid with a four-row swimlane matrix beneath (Concerns/Thinking/
Touchpoints/Opportunity). Three of the four rows are plain grey text cells; the Touchpoints
row alone breaks the pattern, rendering as a connected pill-node mini-flow diagram. A left-edge
label column names each row.

## When to use / when not

**Use when:** the process being explained is a persona's journey through sequential stages,
and the slide needs to cross-reference that sequence against several attribute dimensions
(feelings, thoughts, touchpoints, opportunities) on one shared grid.

**Avoid when:** the process has no natural "stage x attribute" cross-tabulation, or when a
single linear chain (no matrix) is sufficient — that is better served by this archetype's
simpler flowchart-style sibling families.

## Section composition

Required, in this fixed order: `slide-title` (with persona subtitle) -> `phase-row` (two-tier
stage header) -> `framework-diagram-zone` (the 4-row swimlane grid). No optional sections
observed in this single instance.

## Synthesis decisions

- **THIN EVIDENCE:** this family is drawn from exactly one observation. Confidence is capped
  at 0.69 per the confidence rubric's single-source rule and the spec is marked
  `review-required` regardless of the source observation's own 0.85 classification confidence.
- **OPEN — phase-header color mapping is deck-internally contradicted.** This page's own
  Awareness/Consideration/Conversion color reading (`#ADE0EA` / `#C9E4C5` / `#F6D9B6`) is one of
  four mutually inconsistent colorings of the same concept found across this single deck
  (p004, p005, p006, p010 — confirmed in `src.test2`'s `_deck-tokens.yaml`
  `funnel_palette_inconsistency` note, which additionally flags that p010 relabels the third
  stage "Retargeting" instead of "Conversion"). This spec records the reading observed on p004
  only and explicitly does not promote it as a stable token — see `color_palette.palette_caveat`
  above. This is deck-internal evidence, surfaced for traceability; it is not a cross-family
  conflict within this cluster (n=1) and does not by itself lower this spec's confidence beyond
  the single-source cap already applied.
- No within-cluster section-ordering or composition disagreements exist (n=1).

## Source gallery

- `obs.test2.p004` — "Customer Journey Map" for health-conscious families (25-60): the family's
  sole observation. Two-tier 3-phase/6-stage header, 4-row x 6-column swimlane grid with a
  connected pill-node Touchpoints row.
