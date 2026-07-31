---
block_id: blk.process-flow-diagram.001
provenance: corpus
block_name: Process flow / directed-graph diagram
block_purpose: Show how steps, systems or causes connect — labelled nodes joined by
  directional edges — where the argument is the connection topology rather than a
  taper, a hierarchy, a cycle, or a position on two axes.
typical_section_archetypes:
- framework-diagram-zone
- implementation-step
- phase-row
- evidence-block
anatomy:
- 'labelled nodes: rectangles, rounded rectangles or icon tiles, sized to their label'
- directional edges between nodes — straight, orthogonal/elbowed, or curved — carrying
  arrowheads
- 'a layout that is one of: single-column linear chain, left-to-right chain, branched
  graph with fan-out/fan-in, serpentine ribbon that wraps, or a closed rectilinear
  feedback loop'
- optional lateral input/output stubs entering or leaving the main trunk
- optional legend when node colour or shape encodes type rather than position
- optional swimlane bands grouping nodes by owner — but see the boundary note on staged-sequence-row
content_slots:
- slot_id: nodes
  content_type: short-label
  constraints: 3-12 node labels, 1-5 words each; beyond ~12 the labels stop fitting
  required: true
- slot_id: edges
  content_type: short-label
  constraints: directed pairs; optional edge labels for conditions or volumes
  required: true
- slot_id: layout
  content_type: short-label
  constraints: linear | branched | serpentine | feedback-loop
  required: true
- slot_id: node-types
  content_type: short-label
  constraints: optional; drives colour/shape coding and requires a legend
  required: false
- slot_id: stubs
  content_type: short-label
  constraints: optional lateral inputs/outputs off the trunk
  required: false
visual_rules:
- Every edge carries direction. An undirected node-link picture is a relationship
  map, not a process flow, and the reader cannot tell what causes what.
- When node colour or shape encodes a type, a legend is required — position alone
  cannot carry the encoding.
- Keep one dominant reading axis (top-to-bottom or left-to-right). A graph that reads
  in both directions at once is where these diagrams become unreadable.
- Lateral stubs should be visually lighter than trunk nodes; they are annotations
  on the flow, not stages of it.
variants:
- 'linear chain: single column of stacked nodes, straight arrows, optional input/output
  stubs (test8 p017 — 7 nodes with ''Water in'' / ''Saponins out'')'
- 'branched directed graph: fan-out/fan-in, no single root, orthogonal connectors
  (others-redefine p007; finance-exchequer-iima-netmeds p052)'
- 'workflow-builder canvas: loosely clustered node groups with thin connectors, mimicking
  an automation tool''s UI (prod-analytics-salesforce-round2/3 p007)'
- 'serpentine ribbon: icon nodes on a wrapping path, open-ended (prod-analytics-salesforce-round2
  p010)'
- 'rectilinear feedback loop: two rows whose ends join, forming a closed circuit drawn
  square rather than round (test6 p008)'
anti_patterns:
- 'Do not use for a closed CIRCULAR cycle with per-node labels and radial arrows —
  that is blk.flywheel-diagram.001. The distinction is drawn form, not concept: a
  feedback loop rendered as a rectilinear circuit belongs here, and flywheel''s own
  anti-patterns reject that shape.'
- Do not use for a root-and-branch decomposition — that is blk.issue-tree.001. A single
  trunk with one or two lateral stubs is still a chain, not a tree; a tree has a root
  whose children subdivide it.
- Do not use where stages are ordered and comparable and the point is the sequence
  — that is blk.staged-sequence-row.001. This block is for topology (what connects
  to what); that one is for progression (what comes after what). A swimlane grid of
  stages x lanes is that block, not this one.
- Do not omit arrowheads to make the diagram look cleaner; direction is the content.
source_references:
- source_id: src.finance-idfc-fame-2024
  pages:
  - 3
  - 4
  - 5
  - 8
  - 13
- source_id: src.finance-exchequer-iima-netmeds
  pages:
  - 30
  - 36
  - 52
  - 64
- source_id: src.strategy-kotak
  pages:
  - 4
  - 5
  - 7
  - 11
- source_id: src.strategy-accenture-b-school-challenge-2023
  pages:
  - 3
  - 4
  - 7
- source_id: src.test5
  pages:
  - 2
  - 7
  - 15
- source_id: src.finance-hdfc-life-aspire
  pages:
  - 3
  - 6
- source_id: src.marketing-asian-paints-canvas-2024
  pages:
  - 2
  - 24
- source_id: src.marketing-rebel-foods
  pages:
  - 7
  - 8
- source_id: src.others-redefine
  pages:
  - 4
  - 7
- source_id: src.prod-analytics-salesforce-round2
  pages:
  - 7
  - 10
- source_id: src.prod-analytics-makemytripyoungturks
  pages:
  - 5
  - 12
- source_id: src.test8
  pages:
  - 17
- source_id: src.test6
  pages:
  - 8
confidence: 0.85
confidence_basis: 67 pages across 39 decks. Each of the five layout variants is attested
  on named corpus pages (an observation claim), and all four buildable layouts are
  built and inspected through the PPTX builder (a buildability claim).
corpus_evidence:
  occurrences: 67
  decks: 39
  note: Counted from records describing a flow/network/flowchart/feedback-loop diagram.
    Not a link count — no records link this block, because it did not exist when extraction
    ran.
render_verified: 2026-07-29 through workflows/generation/build_pptx.py — ALL FOUR
  layouts built, opened by PowerPoint, exported and inspected. linear + branched on
  slide-10; serpentine + feedback-loop on slide-11.
---

# Block: process-flow-diagram

**The sixth parametric diagram, and the one the library was missing.** `diagram-construction.md`
records five — funnel, flywheel, pyramid, issue-tree, 2x2 — and a render-verification pass over
every unresolved `framework-diagram-zone` returned **"none of these" on eight of eleven specs**.
What those zones actually contained was overwhelmingly one thing: labelled nodes joined by
directional edges.

**67 pages across 39 decks** — larger than the funnel, flywheel, pyramid and issue-tree blocks
combined. It was invisible because nothing in the pipeline could report it: the section archetype
(`framework-diagram-zone`) is shared by all six, extraction had no block to link, and the automated
linker was forbidden from guessing. Only looking at renders and being allowed to answer *"none of
the above"* surfaced it.

## Why one block and not five

The five layout variants above — linear chain, branched graph, workflow canvas, serpentine ribbon,
rectilinear feedback loop — are one grammar (nodes + directed edges) drawn at different densities.
Authoring five would split 67 pages of evidence into fragments too thin to be usable, and would
leave a generator unable to see that a "process flow" and a "system architecture" want the same
component. Same reasoning as `blk.staged-sequence-row.001`, which covers three section archetypes
for the same reason.

## The boundary that took the longest to settle

Against **`blk.flywheel-diagram.001`**: both can express a feedback loop, and the deciding factor is
**drawn form, not concept**. `test6` p008 is a genuine two-row rectilinear circuit — conceptually a
cycle, drawn square. Flywheel's own anti-patterns reject exactly that shape ("rectilinear,
S-shaped 'cyclical' flows"), so it belongs here. A flywheel is radial with per-node labels and arc
segments; anything drawn with straight or elbowed edges is this block, whatever the content says.

Against **`blk.staged-sequence-row.001`**: that block is for *progression* — ordered, comparable
stages where the point is what comes after what. This one is for *topology* — what connects to
what, including fan-out, fan-in and loops. A swimlane grid of stages against lanes is the sequence
block; a swimlane-shaped flowchart whose arrows cross lanes is this one.

## Known gap

Still unresolved by this block, and left as honest gaps on their specs: a photo collage
(`appendix--field-photo-evidence`), a photo storyboard joined by arrows
(`go-to-market--campaign-launch-financial-hybrid`), a bracket-grouped logo market map
(`competitive-landscape--breadcrumb-logo-market-map`), and nested TAM/SAM/SOM circles
(`market-sizing--logo-header-dense-metric-dashboard`). Each is a different shape again; none has
enough independent evidence yet to author on its own.
