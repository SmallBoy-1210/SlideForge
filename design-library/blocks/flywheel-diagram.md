---
block_id: blk.flywheel-diagram.001
provenance: corpus
block_name: Flywheel / cycle diagram
block_purpose: Show a self-reinforcing or repeating cycle (not a one-way process)
  as N arc segments arranged around a center, each a labeled stage feeding the next.
typical_section_archetypes:
- framework-diagram-zone
parameters:
  segment_count: 3-5 (4 observed); each segment gets one accent hue from the family's
    categorical rotation
  rotation_direction: clockwise (observed default) or counter-clockwise
construction_notes: 'See workflows/generation/diagram-construction.md "Flywheel /
  cycle" recipe: N curved-arrow arcs at 360/N degrees each around a shared center,
  one categorical hue per segment, label anchored outside each arc at its midpoint
  angle.'
anatomy:
- N nodes arranged radially/circularly around a shared center, connected by curved
  (not straight, not rectilinear) directional arrows that trace a closed loop, with
  arrowheads usually indicating rotation direction.
- 'Node shape varies by family and all four forms are corpus-corroborated: pie-wedge
  arc segments (closest to the original description — strategy-jsw-challenge p003,
  strategy-flipkart-wired-7-0-hr-track p003), full circles/icon-badges (strategy-ab-inbev
  p008), interlocking gear icons (others-renew-2 p003, strategy-accenture-b-school-challenge-2023
  p004), and plain rectangular labeled boxes around a circular hub (strategy-accenture-b-school-challenge-2023
  p005''s "QC Life Cycle").'
- 'The single most important rule, and the one most often violated by decorative reuse
  of the motif: EVERY node/segment must carry its own individual, adjacent label.
  A generic bullet list positioned beside an unlabeled circular-arrow or gear icon
  is not this block — see anti_patterns and the risk-mitigation-box note in the prose
  below.'
- One accent hue per node (categorical, not sequential/gradient) is the corpus default
  when nodes are arc wedges or circles; gear-icon and rectangular-box variants instead
  vary fill shade per node while keeping one base hue family.
- Label (+ optional short role tag) per node, anchored on or just outside the node
  itself — never in a list detached from the shape.
- Optional central hub label naming the system, outcome, or capability the cycle sustains
  (e.g. "positive rNPS", "BEST HR POLICIES", "Synnergies", "QC Life Cycle") — present
  in most, though not all, genuine corpus instances.
- 'Optional asymmetric-hub sub-variant: one node enlarged relative to the others to
  read as the central/parent capability while the remaining nodes stay peripheral
  and equal-sized (strategy-accenture-b-school-challenge-2023 p004''s enlarged central
  "Parametric Optimization" gear).'
content_slots:
- slot_id: segments
  content_type: short-label
  constraints: 3-4 nodes corroborated in the corpus (both common; 5 not yet observed
    but retained as the parametric ceiling); label ≤ 4 words + optional role tag (e.g.
    USER/BUSINESS); every node requires its own individual label — a shared list beside
    the icon does not satisfy this slot
  required: true
- slot_id: center-label
  content_type: short-label
  constraints: optional hub label naming the system the cycle sustains; when present,
    it is usually a short noun phrase, not a sentence
  required: false
visual_rules:
- Reserve this block for genuinely cyclical/reinforcing logic — a one-way sequence
  belongs in blk.funnel-diagram.001 or a chevron/phase-row, not here.
- Role-tag pairing (e.g. USER action vs BUSINESS action per segment) is a strong content-fit
  pattern when the cycle spans two actors.
- A claim of cyclical/reinforcing logic in the surrounding text or title is not sufficient
  on its own — the shape itself must be arc/radial or use curved connectors. Rectilinear
  flowcharts, S-shaped box chains, and straight-line meshes are rejected even when
  the accompanying text asserts feedback or reinforcement (see anti_patterns).
- Node shape (arc, circle, gear, or box) is a family trait, not a defining feature
  — pick one per instance and hold it constant across all nodes, with the single exception
  of the asymmetric-hub sub-variant (one enlarged central node).
variants:
- 4-directional reuse-model flywheel with USER/BUSINESS role tags per segment (src.test7
  p2)
- 3-wedge pie/arc-segment cycle with rotation arrows and a center hub label (strategy-jsw-challenge
  p003 "brand extension" strategy wheel; strategy-flipkart-wired-7-0-hr-track p003
  "BEST HR POLICIES" wheel) — the closest corpus match to the block's original literal
  anatomy.
- 4-node full-circle icon loop connected by numbered arrows, center hub label (strategy-ab-inbev
  p008 "Synnergies" loyalty loop).
- 3-segment arc/arrow loop with a center hub label, each segment paired with its own
  adjacent descriptive text block (prod-analytics-winzoboss5-national p004 "Trust-Experience-Social"
  cycle).
- interlocking gear-icon variant, 3 or 4 gears each individually labeled, connected
  by curved arrows; may include one enlarged central hub gear among otherwise-equal
  peripheral gears (others-renew-2 p003; strategy-accenture-b-school-challenge-2023
  p004).
- 'rectangular labeled-box hub-and-spoke variant: a central circular hub label surrounded
  by plain rectangular stage boxes joined by curved directional arrows, no arc/gear/circle
  imagery at all (strategy-accenture-b-school-challenge-2023 p005 "QC Life Cycle").'
source_references:
- source_id: src.others-renew-2
  pages:
  - 3
  - 7
- source_id: src.strategy-accenture-b-school-challenge-2023
  pages:
  - 4
  - 5
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 4
- source_id: src.strategy-ab-inbev
  pages:
  - 8
- source_id: src.strategy-flipkart-wired-7-0-hr-track
  pages:
  - 3
- source_id: src.strategy-jsw-challenge
  pages:
  - 3
- source_id: src.strategy-lodha
  pages:
  - 4
- source_id: src.strategy-sparsh-iimb-submission
  pages:
  - 3
confidence: 0.84
confidence_basis: 8 independent voices (mean 0.80, +0.04)
corpus_evidence:
  occurrences: 9
  decks: 8
  voices: 8
  attaches_to_sections:
    framework-diagram-zone: 9
  parent_archetypes:
    diagnosis: 2
    solution-overview: 2
    customer-persona: 1
    go-to-market: 1
    process: 1
  note: 'One further link (others-renew-2 p007) was removed after render verification:
    decorative reuse of the cyclical icon with no per-node labels. Counts here are
    post-correction.'
anti_patterns:
- Do not link this block when a cyclical-arrow or gear icon is used purely as a decorative
  bullet marker beside a generic categorical list. others-renew-2 p007's "External
  Uncertainties" and "Legal Risks" risk cells reuse the identical 3-arc and 3-gear
  icon that p003 uses genuinely elsewhere in the same deck, but list all their items
  together outside the icon rather than labeling each arc/gear individually — see
  the standing note in the prose below on that specific link.
- A rectangular or S-shaped box-and-arrow flow is not this block even when its content
  is explicitly cyclical (a final step's output feeding back into the first step)
  — the shape must be arc/radial, not rectilinear. strategy-ab-inbev p006's rectangular
  4-node "Delivery Service Provider -> Customer -> Budweiser App -> Local Shop" loop
  and prod-analytics-winzo-boss-2024-2 p008's S-shaped box chain were both correctly
  declined in favor of a free-text candidate, in deliberate contrast with ab-inbev's
  own genuine arc-based match two pages later on p008.
- A static hub-and-spoke with straight connectors and no arrowheads or curvature is
  not this block — no rotation or flow is implied. others-renew-2 p006's "CEMS" hub
  with 4 plain rectangular capability boxes has no connecting lines at all between
  hub and boxes; p009's 5-node network uses straight mesh lines, not curved arcs.
- 'Radial lobes/petals around a hub are not automatically a flywheel: if the lobes
  are independent, non-sequential categories rather than stages that feed one another,
  and the connectors carry no directional arrowheads, this is a different "hub cluster"
  pattern — strategy-rb p002''s 4 green lobes (Problem Statement / Focus Areas / Need
  of Proposition / social-impact framing) are joined to a center by solid teardrop
  petals with no arrowheads and no implied sequence.'
- A linear chain of overlapping numbered circles read left-to-right is a step sequence,
  not this block, regardless of the circular badge shape (others-renew p007's 4 overlapping
  numbered module badges).
anatomy_verified: 2026-07-28, 11 pages across 7 decks (includes 3 render-confirmed
  rejection cases — strategy-ab-inbev p006, strategy-rb p002, others-renew-2 p006
  — plus the p007 decorative-reuse case discussed below, used to set the per-node-label
  and radial/curved-connector boundaries above)
---

# Block: flywheel-diagram

Grew from a single instance (test7's 4-cycle reuse model) to 10 linked occurrences across 8
corpus decks; checked render-by-render against a sample spanning 6 of those decks, plus three
adjacent rejection cases used to sharpen the boundary.

**Confirmed as originally written:** N curved segments arranged in a closed circle around a
shared center, one direction of rotation, one label per segment, an optional center hub
label — all hold up, and the pie-wedge/arc-segment form (strategy-jsw-challenge p003,
strategy-flipkart-wired-7-0-hr-track p003) matches the original description almost exactly.
Categorical (non-sequential) per-segment hue also holds for the arc/circle forms.

**Contradicted or incomplete in the original:** the anatomy assumed arc segments were the
only node shape; the corpus shows full-circle icon badges, interlocking gears, and even plain
rectangular boxes around a hub are equally common, corpus-corroborated renderings of the same
semantic. The original description also did not anticipate the block's biggest real risk:
decks reuse the cyclical-arrow/gear icon *decoratively*, as a bullet marker for an unrelated
categorical list, without individually labeling each node — visually similar to a genuine
flywheel at a glance but structurally not one.

**On the risk-mitigation-box link (others-renew-2 p007):** render-checked, and this is a
decorative reuse, not a real instance of the block — the section-archetype classification
itself (risk-mitigation-box) is correct, since the zone genuinely is a 6-cell risk list. What
is wrong is the block link: two of the six cells ("External Uncertainties", "Legal Risks")
carry a 3-arc or 3-gear cyclical icon with no individual label on any single arc or gear, and
instead list their 2-3 risk items together as ordinary bullet text beside the icon. Contrast
this with the same deck's own p003 (also render-checked), where three gears are each
individually labeled ("Growth", "Returns", "Risk Managing") directly on the gear — a genuine
flywheel two pages earlier in the same source, using the identical icon style. The p007 link
should not be counted as clean corpus evidence for this block at synthesis; it is recorded
here as the clearest real example of the false-positive pattern the anti_patterns above now
guard against.
