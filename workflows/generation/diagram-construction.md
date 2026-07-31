# Generation Contract: Parametric Diagram Construction

`framework-diagram-zone` (0.85 confidence, 35 occurrences, 9/9 decks — the corpus's most
common infographic section) was previously **descriptive only**: the section library and
early blocks noted that diagrams exist without saying how to build one. This contract gives
`generate-slide-from-spec` (and any downstream renderer) concrete, format-agnostic geometry
recipes for the parametric diagram blocks in `design-library/blocks/`. Read the block's own
file first for content_slots/parameters; this contract explains the shared `<shape>` build
vocabulary each block references in its `construction_notes`.

Applies to: `blk.funnel-diagram.001`, `blk.flywheel-diagram.001`, `blk.two-by-two-matrix.001`,
`blk.pyramid-diagram.001`, `blk.issue-tree.001`.

## Aspect correction (applies to every circular recipe)

Percent-x and percent-y map to different absolute lengths on a 16:9 canvas. A circle therefore
needs `r_y = r_x * 16/9` in percent space. Omitting this was what made the first flywheel render
enormous and elliptical — it is not a rounding detail.

## Shared principles

- **Native shapes only.** Every diagram is built from primitives already in the output
  contracts (`rect`, `chevron`/arrow polygons, ellipse/ring, freeform/arc, connector line) —
  never a flattened image. This preserves the editable-output bias (NFR-6).
- **Parameter-driven, not hand-laid-out.** Each block declares its `parameters` (e.g.
  `stage_count`, `segment_count`); generation computes positions from a formula, so the same
  block handles 3 stages or 6 without a new spec.
- **Label pairing.** Every diagram node/segment/tier gets a label slot; diagrams are argument
  carriers, not decoration (matches tok.charts: "a chart never speaks alone").

## Recipes

### Funnel (`blk.funnel-diagram.001`)
- N trapezoids stacked vertically, full-bleed width at top narrowing to `taper_ratio`
  (default 0.55) of top-width at the bottom tier.
- Each tier height = `canvas_height / N` (equal) unless `stage_weights[]` given.
- Label each tier centered inside; optional right-margin annotation line to a value/percentage.
- PPTX/VBA: `MSO_SHAPE.TRAPEZOID` (or a 4-point freeform per tier for precise taper) stacked
  with zero gap; HTML: `clip-path: polygon(...)` per tier `<div>`.

### Flywheel / cycle (`blk.flywheel-diagram.001`)
- N segments arranged as arcs around a shared center, `360/N` degrees each, in the family's
  accent-color rotation (one hue per segment, per tok.colors "categorical marker" rule).
- Each segment: a curved arrow (arc + arrowhead) plus a label anchored outside the arc at its
  midpoint angle.
- PPTX: **freeform annular sector per segment** — sample the outer arc from `a0` to `a1`, return
  along the inner arc, close. ~14 steps per arc is smooth at slide scale.
  **Not `MSO_SHAPE.BLOCK_ARC`.** Its three adjustments read as `[108, 0, 0.25]` and are *not*
  usable as `(start_deg, end_deg, thickness)`: setting computed 90-degree bounds produced
  overlapping arcs of roughly 150/120/70 degrees (render-verified 2026-07-29, `slide-9` first
  attempt). Freeform is deterministic and needs no reverse-engineering of DrawingML adjustment
  semantics. HTML: SVG `<path>` arcs (`A` command) with `marker-end` arrowheads.
- **Arrowhead is required, not decorative.** The block's own anti-patterns treat a cyclical
  arrangement with no per-segment direction as a static hub-and-spoke — i.e. not a flywheel. Build
  it into the sector path: run the outer arc to `a1 - tip_deg`, flare out one barb, come to a point
  at `a1` on the mid-radius, flare in the other barb, then return along the inner arc. `tip_deg`
  around 9 and a flare of ~2 percent units reads clearly at slide scale.
- Anchor each label **away from** the wheel, not centred on its anchor point: a centred box on a
  right-side anchor extends back over the arc it labels. Offset by side and set the text alignment
  to match.

### 2x2 matrix (`blk.two-by-two-matrix.001`)
- 4 equal quadrant rects in a 2x2 grid, a vertical and horizontal axis line through the
  center, axis-end labels (low/high or named poles) at all 4 outer edges.
- Each quadrant: a short label + optional 1-2 supporting bullets or an icon.
- PPTX/VBA: 4 `rect` shapes + 2 `line` connectors + 4 small textboxes for axis labels; HTML:
  CSS grid 2x2 with a pseudo-element cross-line overlay.

### Pyramid (`blk.pyramid-diagram.001`)
- N trapezoids stacked with the WIDEST at the BASE (bottom) narrowing toward the apex (top)
  — the taper direction is reversed vs. the funnel, same math otherwise
  (`taper_ratio` shrinks each tier going up).
- Tiers typically represent hierarchy/priority (foundational → strategic); label each tier,
  optionally with a supporting caption to its right.
- Same shape primitives as funnel, inverted tier order.

### Process flow / directed graph (`blk.process-flow-diagram.001`)
- N labelled nodes (`rect`/`roundrect`/icon tile) joined by **directed** edges. Direction is the
  content, so every edge carries an arrowhead — an undirected node-link picture is a relationship
  map, not a process flow.
- `layout` selects the topology; all four are built from the same two primitives:
  - `linear` — one column (or row), evenly spaced, straight connectors; optional lateral
    input/output stubs drawn lighter than the trunk
  - `branched` — fan-out/fan-in, routed with explicit two-segment elbows (never a bare
    `MSO_CONNECTOR.ELBOW`; see the issue-tree note — unattached connectors do not route)
  - `serpentine` — nodes on a wrapping path, alternating row direction with turns at the row ends
  - `feedback-loop` — two rows whose ends join into a closed rectilinear circuit
- Keep one dominant reading axis. Colour or shape coding of node types requires a legend.
- PPTX: `rect`/`roundrect` nodes + `line` shapes with `arrow: end`; HTML: absolutely-positioned
  `<div>` nodes + SVG polylines with `marker-end`.

### Issue tree / branching diagram (`blk.issue-tree.001`)
- One root rect (the central question/issue) with `branch_count` child rects connected by
  elbow/orthogonal connector lines; children may recurse one level deep (`sub_branch_count`).
- Root centered top (or left, for horizontal trees); children distributed evenly beneath
  (or to the right), connectors drawn root-center → child-top-center.
- PPTX: `rect`/`roundrect` nodes + the elbow drawn **explicitly as straight segments**
  (root drop -> across -> spine -> one branch per child).
  **Not a bare `MSO_CONNECTOR.ELBOW`.** An unattached connector does not route: it draws a
  straight line between its two endpoints, which on the first render cut through all three child
  boxes (render-verified 2026-07-29). Routing requires binding the connector to shape connection
  sites; drawing the elbow as segments is simpler and fully deterministic.
  HTML: absolutely-positioned `<div>` nodes + SVG polyline connectors.

## Icon integration

Any diagram node/segment/tier may carry an icon per its block's `content_slots`. Resolve
icons via `design-library/shared-tokens/icon-vocabulary.md` — never invent ad hoc icon
sourcing inside a diagram recipe.
