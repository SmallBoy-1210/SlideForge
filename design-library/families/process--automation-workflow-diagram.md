---
spec_id: spec.process.automation-workflow-diagram.001
spec_name: Automation-Tool Workflow Diagram with Capability Strip
slide_archetype: process
design_family: automation-workflow-diagram
status: review-required
confidence: 0.68
source_references:
- source_id: src.prod-analytics-salesforce-round2
  pages:
  - 7
  - 10
  note: 'p007: "Demo Implementation: n8n Agent Workflow" -- a multi-node automation-tool
    canvas mockup (trigger/agent/tool-call/integration/guardrail/response nodes, pastel
    fills, thin gray connectors) + 2 explainer boxes + a 4-column capability strip.
    secondary_archetype: solution-overview. p010: "Compliance and Trust" -- trust/compliance
    insight cards + a serpentine 8-node audit-trail flow diagram. secondary_archetype:
    risk-mitigation.

    '
- source_id: src.prod-analytics-salesforce-round3
  pages:
  - 7
  note: 'Near-identical "n8n agent workflow" diagram (same node categories, same pastel/gray
    styling) + 2 stacked explainer cards + a 4-column capability breakdown -- almost
    certainly the same team/template reused across a later competition round.

    '
confidence_note: '3 observations across 2 decks (prod-analytics-salesforce-round2,
  round3), which are different competition-round submissions but share styling, palette,
  and component conventions (navy/light-blue header system, identical 4-column capability-card
  grammar, identical automation-tool-canvas node styling) so specific it is very likely
  the same authorial team/ template reused across rounds rather than two independently
  converging designs. Held at 0.68, below the usable threshold, given this limited
  generalizability despite technically meeting the "2+ source" bar.

  '
visual_summary: 'A technical "how the demo works" page dominated by a mocked automation-tool
  canvas (mimicking a real workflow-builder UI like n8n): small pastel-filled rounded
  nodes labeled with function-call-style text, connected by thin gray lines rather
  than bold consulting-style arrows, color-coded by functional category (trigger,
  memory/LLM, agent action, integration, guardrail, response). A navy/light-blue "what
  the workflow does" explainer sits beside it, and a full-width 4-column capability-attribution
  strip beneath names which underlying product/platform delivers each capability.
  One page swaps the node-canvas for a serpentine icon-flow audit-trail diagram under
  the same explainer + capability-strip grammar.

  '
use_cases:
- A technical demo/proof-of-concept page that must show an actual automation-workflow-tool
  canvas (not an idealized consulting diagram) and attribute its capabilities to named
  platform products
- Explaining a compliance/audit-trail data flow using the same explainer-card + capability-strip
  page grammar
canvas:
  aspect_ratio: '16:9'
  grid: top header + framing banner; center-left large diagram zone; right column
    of 1-2 explainer cards; bottom full-width 4-column capability strip; footer nav
  margins: loosely scattered node layout inside the diagram zone (mimicking a real
    tool canvas), contrasted with a rigid grid everywhere else on the page
layout_zones:
- zone_id: header
  position: top-band
  approx_size: 100% x ~15%
  section_id: sec-header
- zone_id: diagram-zone
  position: center-left
  approx_size: ~65% x ~50%
  section_id: sec-workflow-diagram
- zone_id: explainer-column
  position: right-third
  approx_size: ~30% x ~50%
  section_id: sec-explainer-cards
- zone_id: capability-strip
  position: bottom-band, full-width
  approx_size: 100% x ~20%
  section_id: sec-capability-strip
- zone_id: nav
  position: bottom-strip
  approx_size: 100% x ~5%
  section_id: sec-nav
reading_flow: 'Header, then framing banner, then the diagram (traced left-to-right/node-by-node),
  then the right-column explainer cards, then down to the bottom capability strip,
  then the footer nav.

  '
color_palette:
  header_azure: '#1E88E5 bold headline'
  framing_navy: '#0B1F4D full-width banner'
  node_fills: mint green / lavender / pale yellow / blue-dashed / orange-dashed, color-coded
    by node function
  capability_header: '#14285F navy / #DCEEFB light-blue body fill'
typography:
  family: sans-serif deck-wide; small monospace-leaning function-name text inside
    diagram nodes (e.g. 'getLabResults()') to signal code/API calls
  weight_contrast: bold product names and node labels; regular explainer bullets
iconography: Small functional icons inside diagram nodes matched to purpose (chat
  bubble, gear, envelope, shield, database); product-brand icons heading each capability
  card
chart_patterns:
- None -- diagram/canvas-mockup only, no axis charts
section_archetypes:
- section_id: sec-header
  section_name: Demo title + framing banner
  section_archetype: slide-title
  parent_slide_archetype: process
  relative_position: top-band
  section_purpose: Names the technical demo/workflow and introduces it with a full-width
    framing banner.
  expected_content_type: bold azure headline + one-line subtitle + full-width navy
    framing banner
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-workflow-diagram
  section_name: Automation-tool workflow canvas
  section_archetype: framework-diagram-zone
  parent_slide_archetype: process
  relative_position: center-left
  section_purpose: Shows concretely how a request flows through the automation-tool
    architecture from intake to secure response.
  expected_content_type: multiple labeled, color-coded node groups connected by thin
    gray lines, mimicking a real workflow-builder canvas screenshot
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - One member (round2 p010) swaps this device for a serpentine 8-node audit-trail
    icon-flow with alternating left/right text labels, connected by a continuous wavy
    ribbon rather than straight arrows -- kept as a variant of the same 'technical
    mechanism diagram' role, not a separate section archetype.
- section_id: sec-explainer-cards
  section_name: Plain-language explainer cards
  section_archetype: insight-card
  parent_slide_archetype: process
  relative_position: right-third
  section_purpose: Translates the technical diagram into plain-language description
    of what it does and what the team built.
  expected_content_type: 1-2 stacked gray/navy cards, each icon + heading + 2-3 bullets
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-capability-strip
  section_name: Platform capability attribution strip
  section_archetype: insight-card
  parent_slide_archetype: process
  relative_position: bottom-band, full-width
  section_purpose: Attributes specific technical capabilities of the demo to each
    underlying named platform/product.
  expected_content_type: 4 columns, each navy header (icon + product name) + 3 bolded-lead-in
    bullets
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-nav
  section_name: Deck progress breadcrumb
  section_archetype: deck-navigation-tab
  parent_slide_archetype: process
  relative_position: bottom-strip
  section_purpose: Shows where this slide sits within the deck's structure.
  expected_content_type: chevron labels with current stage highlighted + page-number
    badge
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: repeated-fixed
block_schemas:
- blk.chevron-nav-strip.001
- blk.insight-card.001
- blk.process-flow-diagram.001
content_fit_rules:
- Fits a technical demo/PoC page needing to show an actual tool-canvas mockup (not
  an idealized diagram) plus attribution of capabilities to named platform products
replication_rules:
- Keep the diagram styled as a realistic tool-canvas mockup (pastel node fills, thin
  gray connectors, function-call-style node text) rather than a bold consulting-style
  diagram
- Keep the 4-column capability strip beneath the diagram, each column headed by a
  product/brand icon
flexible_rules:
- The central diagram may be a node-and-line workflow canvas or a serpentine icon-flow,
  depending on the mechanism being explained
- Explainer card count may flex 1-2
anti_patterns:
- Do not restyle the diagram as a bold consulting-style flowchart -- the deliberately
  tool-authentic (pastel, thin-line, monospace-leaning) styling is this family's signature,
  distinguishing it from annotated-node-network and chevron-step-sequence
downstream_generation_notes: 'Given the strong likelihood that round2 and round3 are
  the same authorial team/template reused across competition rounds, do not treat
  this family''s 2-deck count as equivalent in strength to genuinely independent 2-deck
  corroboration elsewhere in this corpus (e.g. staged-swimlane-journey).

  '
source_decks: 2
effective_source_decks: 1
lineage_note: 'Deck count overstates independent evidence: salesforce (2 decks ->
  1 voice). These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
block_link_basis: framework-diagram-zone resolved to blk.process-flow-diagram.001,
  authored 2026-07-29 from the render verification that produced this spec's gap note
  (workflow-builder canvas + serpentine ribbon variants). The zone was previously
  unresolvable because the library had only five parametric diagram blocks and none
  of them was a flowchart.
block_gap_note: 'Confirmed by render -- not a funnel, flywheel, pyramid, issue-tree,
  or 2x2 matrix. round2 p7 and round3 p7 (same team, two rounds, near-identical) show
  a mocked workflow-builder-tool canvas: 5 loosely-clustered node groups arranged
  left-to-right (Start Here / Agent Force+tool-calls / Appointment Booking+Data Orchestration
  / Apply Safety Guardrails / Deliver Secure Response), joined by thin gray connector
  lines with some cross-cluster links -- a tool-canvas mockup, not a tiered funnel,
  closed cycle, layered pyramid, root-branch tree, or axis grid. round2 p10 (variant
  member) shows a serpentine/zigzag ribbon: 8 circular icon nodes in a boustrophedon
  (snake) path with alternating left/right text labels, running top-to-bottom in one
  direction only -- open-ended, not a closed loop, so distinct from flywheel-diagram
  despite the curved connector. No existing block covers either the tool-canvas-mockup
  or the serpentine-audit-trail shape; both would need new block schemas authored
  from further evidence.'
---

## Visual description

A technical demo page dominated by a mocked automation-tool workflow canvas: small pastel-filled
nodes with function-call-style labels, connected by thin gray lines rather than bold arrows, color-
coded by functional role. A navy-headed plain-language explainer sits to the right, and a full-
width 4-column capability-attribution strip beneath names the specific platform/product behind
each capability. One member swaps the node-canvas for a serpentine audit-trail icon-flow under the
same surrounding grammar.

## When to use / when not

**Use when:** the content is a technical demo/proof-of-concept that must show an authentic
automation-tool canvas mockup and attribute capabilities to named platform products.

**Avoid when:** the mechanism should be shown as an idealized consulting-style diagram rather than
a literal tool-canvas screenshot -- see `annotated-node-network` instead.

## Section composition

Required across all three members: the header/framing banner (`slide-title`), the central
diagram (`framework-diagram-zone`), 1-2 explainer cards (`insight-card`), and the 4-column
capability strip (`insight-card`, repeated). Optional: a deck-navigation footer. Ordering agrees:
header, diagram + explainer cards side by side, capability strip beneath, nav footer.

## Synthesis decisions

- **OPEN -- diagram device variant.** 2/3 members use a node-and-line workflow canvas; 1 (round2
  p010) uses a serpentine icon-flow instead. Recorded as a flexible variant of the same role, not
  a separate section.
- **Limited generalizability caveat.** round2 and round3 are different competition-round decks but
  share styling specific enough (identical capability-card grammar, identical node-canvas
  treatment) to strongly suggest the same authorial team/template. This family's 2-deck count
  should not be weighted as equivalent to genuinely independent cross-deck corroboration.
- Confidence held at 0.68, below the usable threshold, primarily because of the limited-
  generalizability caveat above.

## Source gallery

- `obs.prod-analytics-salesforce-round2.p007` -- n8n agent workflow canvas, 2 explainer boxes,
  4-column capability strip.
- `obs.prod-analytics-salesforce-round2.p010` -- trust/compliance cards + serpentine audit-trail
  flow, same surrounding grammar.
- `obs.prod-analytics-salesforce-round3.p007` -- near-identical n8n agent workflow canvas, 2
  explainer cards, 4-column capability breakdown.
