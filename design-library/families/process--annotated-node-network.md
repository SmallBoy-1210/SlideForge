---
spec_id: spec.process.annotated-node-network.001
spec_name: Free-Form Node-and-Arrow Network with Legend
slide_archetype: process
design_family: annotated-node-network
status: review-required
confidence: 0.68
source_references:
- source_id: src.finance-exchequer-iima-netmeds
  pages:
  - 52
  note: 'Choice-Consequence causal model: free-form node-link network chaining ~8
    rounded-rect ''Choice'' boxes to ~9 grey ''Consequence'' ellipses via curved blue
    arrows, funneling into 2-3 hub outcome nodes. Small shape-legend box top-right.'
- source_id: src.others-redefine
  pages:
  - 7
  note: 'LOW CONFIDENCE (0.65) / escalation-flagged in its own record as a true process/implementation
    hybrid with no clean majority signal. Dense ~15-node manufacturing-to-analytics
    network with an embedded sub-diagram box, right-column outcome callouts, and a
    small schematic S-curve chart. The extracting agent explicitly recommended orchestrator
    review of both the archetype call and the section boundaries.

    '
- source_id: src.prod-analytics-makemytripyoungturks
  pages:
  - 12
  note: 'Column-grouped flowchart: 3 dashed-pill phase headers (Pre/During/Post-Booking)
    over a color-coded (reusable/custom/existing) process-box network with cross-column
    links, closed by a 3-item color legend.'
confidence_note: '3 observations across 3 decks share the core "free-form or loosely
  column-grouped node-and-arrow diagram closed by a small legend" grammar, which would
  normally support the 0.70-0.89 band. Held below threshold at 0.68 because one member
  (others-redefine p007) carries only 0.65 classification confidence and was itself
  flagged by the extracting agent as a genuine process/implementation hybrid requiring
  orchestrator review -- its inclusion here is evidence, not a resolved classification,
  and should not be read as raising this family''s reliability.

  '
visual_summary: 'A mechanism explained through a dense node-and-arrow network diagram
  rather than a lane grid or a single linear row: boxes/ellipses of 1-2 distinct types
  (encoding a role via shape and/or color) connected by directional arrows tracing
  causal or system relationships, sometimes loosely grouped into columns under lightweight
  pill headers. A small legend (shape or color key) closes the diagram so the reader
  can decode node types without inline labels. No lane/matrix grid and no single ordered
  row -- the network''s topology itself carries the meaning.

  '
use_cases:
- Explaining causal or systemic relationships (choice->consequence, data flow, component
  reuse) that fan out or converge rather than proceeding in one line
- Technical/system diagrams where node type (not sequence position) is the primary
  semantic dimension, requiring a legend
canvas:
  aspect_ratio: '16:9'
  grid: no fixed grid -- free-form node placement, optionally loosely grouped into
    2-3 columns under pill headers; legend in a corner
  margins: generous whitespace between nodes; legend confined to a small corner box
layout_zones:
- zone_id: title-zone
  position: top-band
  approx_size: 100% x ~10%
  section_id: sec-slide-title
- zone_id: network-diagram
  position: center (full-bleed body)
  approx_size: ~70-100% x ~70%
  section_id: sec-network-diagram
- zone_id: legend
  position: corner (top-right or bottom-right)
  approx_size: small
  section_id: sec-legend
- zone_id: side-callouts
  position: right-third
  approx_size: ~30% x ~60%
  section_id: sec-side-callouts
reading_flow: 'Non-linear -- the eye follows arrows from peripheral/input nodes inward
  toward hub/outcome nodes (netmeds-p052), or scans loosely grouped columns left-to-right
  with occasional cross-links (makemytripyoungturks-p012), or has no single confident
  reading order at all (redefine-p007, flagged as the hardest slide in its source
  deck to sequence).

  '
color_palette:
  node_type_coding: OPEN -- netmeds-p052 codes node type by shape+2-hue fill (mint
    Choice / grey Consequence); makemytripyoungturks-p012 codes by 3-hue fill (green
    reusable / yellow custom / blue existing); redefine-p007 uses fill color inconsistently
    across clusters. No shared cross-deck color convention.
  background: '#FFFFFF in all instances'
typography:
  family: sans-serif
  weight_contrast: centered plain-weight text inside nodes in all three sources; bold
    used only for legend labels and the odd emphasized outcome node
iconography: None -- plain geometric node shapes carry all typing information, no
  icon set
chart_patterns:
- None in the network itself; redefine-p007 additionally carries one small schematic
  (non-data-accurate) S-curve line chart, noted as an outlier addition
section_archetypes:
- section_id: sec-slide-title
  section_name: Mechanism/system title
  section_archetype: slide-title
  parent_slide_archetype: process
  relative_position: top-band
  section_purpose: Names the mechanism, framework, or system the network diagrams.
  expected_content_type: short title, plain topic label
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-network-diagram
  section_name: Node-and-arrow network
  section_archetype: framework-diagram-zone
  parent_slide_archetype: process
  relative_position: center, full-bleed
  section_purpose: Traces causal, systemic, or component relationships via a network
    of typed nodes and directional arrows.
  expected_content_type: 8-15+ typed nodes connected by directional (occasionally
    curved) arrows, optionally grouped into loose columns under pill headers
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - 'OPEN: internal sub-grouping boundaries are not always cleanly separated by rules/borders
    (redefine-p007''s own record flags this as its lowest-confidence section boundary)
    -- treat internal groupings as approximate, not load-bearing.'
- section_id: sec-legend
  section_name: Node-type legend
  section_archetype: candidate:legend-key
  parent_slide_archetype: process
  relative_position: corner
  section_purpose: Defines the shape/color conventions used in the network so it can
    be read without inline labels.
  expected_content_type: small bordered box, 2-3 shape/color swatches + labels
  visual_priority: 5
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-side-callouts
  section_name: Outcome/target callouts
  section_archetype: insight-card
  parent_slide_archetype: process
  relative_position: right-third
  section_purpose: Names specific downstream outcomes or targets the network is meant
    to produce.
  expected_content_type: 2-3 free-floating rounded-rect callout boxes with bullet
    lists
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Present only in redefine-p007.
block_schemas:
- blk.insight-card.001
- blk.process-flow-diagram.001
content_fit_rules:
- Fits causal or systemic content with fan-out/fan-in or converging relationships,
  not a strict single sequence
- Needs a legend when node type (not position) carries meaning
replication_rules:
- Keep node-type encoding (shape and/or color) consistent within one instance and
  always paired with a legend
- Do not impose a lane/matrix grid on this diagram type -- its free-form topology
  is the point
flexible_rules:
- Node count flexes widely (8-15+ observed)
- Loose column grouping under pill headers is optional (present in makemytripyoungturks-p012
  only)
- Side outcome callouts are optional
anti_patterns:
- Do not add a lane/matrix header structure -- that belongs to staged-swimlane-journey,
  a structurally distinct family
- Do not omit the legend when node type is color/shape-coded -- readers cannot decode
  the network without it
downstream_generation_notes: strategy-kotak p004's AI-assisted decision flowchart
  (person icon -> form -> decision diamond -> outputs, with a feedback loop) uses
  a related free-form flowchart device but is embedded in a much denser multi-diagram
  composite page (also carrying a swimlane, a gauge chart, and an evidence grid) --
  excluded from this cluster as a density/composition mismatch and left unclustered;
  noted here for traceability only.
block_link_basis: framework-diagram-zone resolved to blk.process-flow-diagram.001,
  authored 2026-07-29 from the render verification that produced this spec's gap note
  (branched directed graph, fan-out/fan-in, orthogonal connectors). The zone was previously
  unresolvable because the library had only five parametric diagram blocks and none
  of them was a flowchart.
block_gap_note: 'Confirmed by render on all three source pages -- this is not a funnel,
  flywheel, pyramid, issue-tree, or 2x2 matrix. netmeds p52 is a free-form causal
  node-link graph (rounded-rect "Choice" boxes feeding grey "Consequence" ellipses
  via curved arrows, multiple convergent hubs, no tiers/cycle/axes). redefine p7 is
  a dense multi-cluster flowchart of rectangular process boxes joined by orthogonal
  red arrows (not a root-and-branch tree -- multiple boxes have 2+ inbound and 2+
  outbound edges, and there is no single root). makemytripyoungturks p12 is a 3-column
  swimlane-style flowchart of colour-coded process boxes under phase headers with
  top-to-bottom arrows and cross-column links. No existing block schema covers this
  free-form directed-graph/flowchart shape; a new block (working name: annotated-node-flowchart)
  would need author-time evidence review.'
---

## Visual description

A dense node-and-arrow network occupies most of the canvas: typed nodes (boxes and/or ellipses,
distinguished by shape and/or fill color) connected by directional arrows tracing causal or
system relationships, sometimes loosely grouped into columns under lightweight pill headers. A
small corner legend defines the node-type coding. No lane grid, no single ordered row -- the
network's topology carries the meaning, and reading order is often non-linear.

## When to use / when not

**Use when:** the content is fundamentally a causal or systemic network (multiple inputs
converging on shared outcomes, or components with typed relationships) rather than a strict
sequence.

**Avoid when:** the mechanism is linear (see `chevron-step-sequence`) or needs stage-by-track
cross-tabulation (see `staged-swimlane-journey`) -- forcing a network diagram onto either of those
shapes destroys the clarity a grid or row would provide.

## Section composition

Required across all three members: `slide-title`, the network diagram itself
(`framework-diagram-zone`), and a `candidate:legend-key`. Optional: side outcome/target callouts
(`insight-card`, redefine-p007 only). No fixed internal ordering beyond title-then-diagram; reading
flow within the diagram is frequently non-linear.

## Synthesis decisions

- **OPEN -- low-confidence/escalation-flagged member.** others-redefine p007 carries only 0.65
  classification confidence in its own observation record and was explicitly flagged by the
  extracting agent as a genuine process/implementation hybrid with "no clean majority signal,"
  recommending orchestrator review of both the archetype call and its section boundaries before
  this record feeds synthesis. It is included here as the closest structural match to the other
  two members, but its inclusion is evidence pending resolution, not a settled classification.
  Orchestrator should re-evaluate whether this page belongs in `process` at all before promoting
  this family.
- **OPEN -- node-type color coding.** No shared palette across the three sources; see
  `color_palette`. Not promoted as a stable token.
- Confidence held at 0.68 (below the 0.70 usable threshold) specifically because of the escalated
  member above, not because of ordinary cross-source cosmetic variation.

## Source gallery

- `src.finance-exchequer-iima-netmeds` p52 -- Choice-Consequence causal model, ~17 nodes, shape
  legend.
- `src.others-redefine` p7 -- dense ~15-node manufacturing-to-analytics network, embedded
  sub-diagram, outcome callouts, schematic S-curve chart. LOW CONFIDENCE / escalation-flagged.
- `src.prod-analytics-makemytripyoungturks` p12 -- 3-column color-coded process-box network under
  pill headers, cross-column links, 3-item legend.
