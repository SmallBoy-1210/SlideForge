---
spec_id: spec.process.sparse-vertical-flowchart.001
spec_name: Sparse Vertical Flowchart with Side Branches
slide_archetype: process
design_family: sparse-vertical-flowchart
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
confidence: 0.69
source_references:
- source_id: src.test8
  pages:
  - 17
  note: 'THIN EVIDENCE — single observation. "Quinoa Dehydration Process" mechanism
    slide from the JBIMS/Marico "Over the Wall" deck''s dashed-infographic/appendix-adjacent
    register.

    '
visual_summary: 'A sparse white slide, framed by the deck''s light powder-blue outer
  border, whose entire body is a single vertical chain of solid medium-blue rectangular
  process-step nodes running top-to-bottom down the center of the canvas, connected
  by pale-blue arrows. Two side-branch boxes (one input, one byproduct) punctuate
  the chain at the nodes where they logically enter or exit. An orange speech-bubble
  annotation calls out one standout fact about the process output, pointing at the
  final node. A bold black centered title sits above; no icons, no matrix, no banner
  — the left and right thirds of the canvas are left empty.

  '
use_cases:
- Explaining a strictly linear (with at most 1-2 lateral input/byproduct branches)
  multi-step mechanism where each step names both an action and its operating parameters
- Backup/appendix-adjacent process detail where a plain, low-ornamentation diagram
  is preferred over an icon-heavy pitch-level treatment of the same content
canvas:
  aspect_ratio: '16:9'
  grid: single-column vertical flow flanked by generous empty left/right thirds; two
    lateral branch boxes puncture the column at specific nodes
  margins: wide, deliberate side whitespace; tight vertical spacing between chained
    nodes
layout_zones:
- zone_id: title-band
  position: top-band
  approx_size: 100% x ~10%
  section_id: sec-slide-title
- zone_id: flow-chain
  position: center
  approx_size: ~35% x ~75%
  section_id: sec-process-flow
- zone_id: shelf-life-callout
  position: right-third
  approx_size: small
  section_id: sec-shelf-life-callout
reading_flow: 'Title names the process; the eye follows the vertical arrow-chain top
  to bottom, briefly branching left/right to the input/byproduct boxes, and closes
  on the standout-fact callout beside the final node.

  '
color_palette:
  background: '#FFFFFF'
  outer_border: '#A9C9E8 light-blue — matches this deck''s outer_border_constant used
    on all non-bookend pages (dashed-infographic and plain-appendix families alike,
    per src.test8 _deck-tokens.yaml), so this token reading is corroborated at the
    deck level, not contradicted'
  process-nodes: '#4472C4 medium-blue rectangular step boxes with white text'
  connectors: '#8FAADC pale-blue arrow connectors'
  callout: '#F4B183 orange speech-bubble'
typography:
  family: sans-serif
  weight_contrast: bold black centered title; regular-weight white text within the
    process-step boxes
iconography: None — flow relies entirely on solid-fill boxes and arrow connectors,
  no icon set
chart_patterns:
- None — this is a flow/process diagram, not an axis-based chart
section_archetypes:
- section_id: sec-slide-title
  section_name: Process title
  section_archetype: slide-title
  parent_slide_archetype: process
  relative_position: top-band
  section_purpose: Names the mechanism being explained.
  expected_content_type: short centered bold title
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-process-flow
  section_name: Vertical step-flow diagram
  section_archetype: framework-diagram-zone
  parent_slide_archetype: process
  relative_position: center
  section_purpose: Visualizes the sequential steps, with input/byproduct branches,
    that convert the raw input into the finished output.
  expected_content_type: vertical chain of labeled rectangular process-step nodes
    connected by arrows, with lateral branch boxes for inputs/byproducts
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 'Observed instance: 7 main sequential nodes plus 2 side-branch boxes (1 input,
    1 byproduct output).'
  - Each node states both the action and its operating parameters (temperature/time)
    where relevant.
- section_id: sec-shelf-life-callout
  section_name: Standout-fact speech-bubble callout
  section_archetype: annotation-layer
  parent_slide_archetype: process
  relative_position: right-third
  section_purpose: Surfaces a standout fact about the process output as a visually
    distinct callout.
  expected_content_type: colored speech-bubble shape pointing at the final process
    node, containing a one-line fact
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.process-flow-diagram.001
- blk.section-header-chip.001
content_fit_rules:
- Fits linear multi-step mechanisms with roughly 5-9 sequential steps and 0-2 lateral
  input/byproduct branches
- Fits content where no icon set is desired and generous canvas whitespace is acceptable
  (sparse-density register)
replication_rules:
- Keep the chain single-column and centered, preserving generous empty left/right
  thirds — this whitespace is a deliberate register choice, not incidental
- Attach branch boxes directly to the node they modify (lateral, at that node's height),
  not as a separate row
- No icons anywhere in this family's diagram
flexible_rules:
- Number of main sequential nodes may flex beyond the observed 7
- Number of lateral branch boxes may flex (0-2 observed range)
- The standout-fact callout is optional and may be omitted
anti_patterns:
- Do not add icon ornamentation to the process nodes — per this observation's own
  family_hints, this sparse no-icon treatment is a deliberate contrast against an
  icon-heavy version of similar content elsewhere in the same deck (p003), so mixing
  the two registers within one instance would be inconsistent
- Do not convert this into a grid/table or swimlane treatment — the defining trait
  is a single vertical chain, not a matrix
downstream_generation_notes: This deck's own family_hints flag that the same dehydration
  concept is rendered elsewhere in the deck (p003) as an icon-heavy pot-flow diagram,
  i.e. this deck reuses process content at two different density levels (pitch-level
  icon version vs. appendix-level plain-diagram version). p003 was not part of this
  cluster's evidence (not classified process in the observations reviewed) and is
  noted here for traceability only, not folded into this spec.
block_link_basis: framework-diagram-zone resolved to blk.process-flow-diagram.001,
  authored 2026-07-29 from the render verification that produced this spec's gap note
  (linear chain, 7 stacked nodes with lateral input/output stubs). The zone was previously
  unresolvable because the library had only five parametric diagram blocks and none
  of them was a flowchart.
block_gap_note: 'Confirmed by render on test8 p17 -- not a funnel (no tapering width
  across steps, all nodes are equal-width rectangles), not a flywheel (single open-ended
  top-to-bottom chain, does not close into a loop), not a pyramid (no stacked/widening
  tiers), not an issue-tree (single trunk with two simple one-off lateral input/output
  appendages -- "Water" feeding in and "Saponins" branching out -- not a multi-level
  root-and-branch decomposition), and not a 2x2 matrix (no grid or plotted axes).
  This is a plain single-column sequential flowchart: 7 stacked rectangular process
  nodes joined by straight vertical arrows, with 2 simple lateral branch boxes attached
  at specific nodes. No existing block schema covers this linear-chain-with-branches
  shape; would need a new block (working name: linear-process-chain) authored from
  further evidence.'
---

## Visual description

A sparse, single-diagram process slide: a bold black centered title sits above a single
vertical chain of solid medium-blue rectangular step nodes running down the center of an
otherwise empty white canvas, connected by pale-blue arrows. Two side-branch boxes (an input
and a byproduct) attach laterally to specific nodes in the chain. An orange speech-bubble
callout beside the final node surfaces one standout fact about the output. No icons, no
matrix, no color-blocked banner — the left and right thirds of the canvas are left empty,
producing a notably low-density, minimalist register compared to this archetype's denser
families.

## When to use / when not

**Use when:** the process is fundamentally linear (a single sequential chain, optionally with
1-2 lateral input/byproduct branches) and the desired register is plain/backup-level rather
than pitch-level — no icons, minimal chrome, maximum legibility of the step sequence itself.

**Avoid when:** the mechanism has multiple parallel tracks, requires a matrix/grid
cross-reference (attribute x stage), or needs icon-led visual interest for a front-of-deck
pitch moment — those needs are better served by this archetype's denser sibling families.

## Section composition

Required: `slide-title` and the single `framework-diagram-zone` vertical flow. Optional: an
`annotation-layer` standout-fact callout. Only one ordering observed: title above, diagram
centered below, callout to the side of the diagram's terminal node.

## Synthesis decisions

- **THIN EVIDENCE:** this family is drawn from exactly one observation. Confidence is capped
  at 0.69 per the confidence rubric's single-source rule and the spec is marked
  `review-required` regardless of the source observation's own 0.84 classification confidence.
- No conflicting observations exist yet within this cluster (n=1), so there are no
  within-cluster token/ordering disagreements to record. The deck-level token record
  (`_deck-tokens.yaml` for src.test8) corroborates the observed outer-border color
  (`#A9C9E8`) as a deck-wide constant rather than contradicting it — this is supporting
  evidence, not a conflict.
- A second, differently-styled (icon-heavy) rendering of the same underlying process content
  reportedly exists elsewhere in this deck (p003, per this observation's own family_hints) but
  was not itself classified `process` in the observation set reviewed here, so it is noted for
  traceability only and does not affect this family's composition or confidence.

## Source gallery

- `obs.test8.p017` — "Quinoa Dehydration Process": the family's sole observation. 7-node
  vertical chain, 2 lateral branch boxes, orange speech-bubble shelf-life callout.
