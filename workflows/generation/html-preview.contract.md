# Output Contract: HTML/CSS Preview (v1)

Fast visual previews of a design candidate or generated slide — for orchestrator review and
human checkpoints, **not** a final deliverable format.

Promoted from stub to v1 on 2026-07-28 after a full render test against
`spec.executive-summary.dense-panel-compression-grid.001`. Everything below marked *(proven)* was
established by that render rather than assumed.

## Shape

- One self-contained `.html` file per slide: inline CSS, no external assets (works offline and
  as a Claude Code Artifact).
- Root element: fixed-aspect stage (`aspect-ratio: 16/9`, `width: min(1180px, 96vw)`) with the
  slide rendered inside; page background neutral so the slide edge is visible.
- Layout via CSS Grid mapping the spec's `layout_zones`; each section rendered as a
  `<section data-section-id="sec-..." data-archetype="...">` for inspectability.
- Tokens emitted as CSS custom properties on the stage element (`--accent`, `--ink`, `--gutter`,
  ...) resolved from shared tokens + family overrides.
- Placeholder content style: real content when supplied, otherwise labeled slot placeholders
  (`[stat: max 2 digits]`) so reviewers see content-fit rules.

## Sizing *(proven)*

- Put `container-type: inline-size` on the stage and express **every** font size and icon size in
  `cqw`, not `px` or `rem`. The slide then scales as one unit at any viewport, like a real canvas.
  Mixed `px` type inside a fluid stage reflows differently at different widths and the preview
  stops predicting the PPTX.
- Use a 12-column grid; it divides cleanly into the 2-, 3- and 4-column bodies the corpus uses.
- **Size body rows explicitly** (`1fr 1fr` for a two-row body), and add rows rather than stretching
  panels when content grows. A single `1fr` body row stretches few panels to full height, which
  silently converts a dense family into a sparse one.

### Density is bounded by type size, not by whether the layout fits *(proven — the sharpest of these rules)*

A grid, a chart or a panel row will tessellate at almost any density. Fitting is not the test.
Two renders made this concrete on a 1180px stage representing a 13.33in slide (~88px/inch, so
1pt ≈ 1.23px):

| Built at | Looks like | Measured type | Verdict |
|---|---|---|---|
| 7 stages × 4 lanes | clean, aligned, no collisions | **~7.9pt** | fails projection |
| 5 stages × 3 lanes | comfortable | ~12.5pt | passes |
| 4 series × 8 categories, all labelled | cramped but drawn | **~6pt** | fails badly |
| 3 series × 4 categories | clean | ~13pt | passes |

**Work backwards from the type size.** Decide the floor first — ~14pt equivalent for projected
text, ~12pt for a deck read on screen — then derive how many cells, marks or stages fit. Deriving
the count first and letting type shrink to accommodate it produces a slide that reviews well on a
monitor and fails in the room.

This also catches a second-order bug: **components sized against draft type break when type is
raised.** A lane-label column set at 5.6cqw held its labels at 8pt and overflowed at 12.5pt. Size
label gutters against final type, not the type you happen to be drawing with.

### Fill by equal shares, never by proportional stretch *(proven — this hit both test renders)*

The single most common generation defect so far. A zone has more height than its content needs, and
the naive fixes are both wrong:

| Approach | What happens |
|---|---|
| `height: 100%` alone | Browser distributes slack **in proportion to content**, so the wordiest row/panel balloons and every cell gains dead space under its text |
| Remove the height | Content shrinks to its natural size and strands itself in the top third, so a "dominant" element stops being dominant |

The fix is full height **with explicit equal shares** — `tbody tr { height: 19% }`, or an explicit
`grid-template-rows` — so the element fills the canvas proportion the spec records and no row is
privileged for being wordier. If equal shares still leave large gaps, the content is genuinely too
thin for the family: return more content or change family. Never paper over it by stretching.

## Charts *(proven — render-verified 2026-07-29)*

- **Match the SVG `viewBox` aspect to the panel it sits in.** A 620x250 viewBox inside a tall panel
  letterboxed away ~40% of the available height: the chart looked cramped *and* the panel looked
  empty, from one mismatched ratio. `flex: 1` on the SVG does not fix this — the viewBox governs.
- **Budget the labelled marks against the panel width, not the chart type.** A panel-width chart
  carries ~12 labelled marks. Measured on a 1180px stage (13.33in slide, ~88px/inch): a 4-series x
  8-category grouped bar drives value labels to **~6pt**, against a ~14pt floor for projected text;
  at 3 x 4 = 12 marks the same labels sit at ~13pt and read cleanly. Constrain the **product** of
  series and categories — independent ranges on each multiply into an unreadable chart.
- **Compute chart geometry, don't hand-place it.** These renders were generated from a small script
  so bar positions, label anchors and arc sweeps are derived from the data. Hand-placed coordinates
  drift the moment a value changes.
- Equal `visual_priority` does **not** produce equal visual weight: a donut in a 5-column panel
  outweighed a dense grouped bar in a 7-column panel. Give the chart carrying the argument the
  wider panel, or simplify the other.

## Rules

- Charts rendered as inline SVG placeholders (correct type/shape, dummy data) unless real data
  is provided.
- A small caption bar below the stage lists `spec_id`, archetype, family, confidence — preview
  metadata never renders inside the slide stage itself. Where the family declares no canonical
  palette, the caption must say the colours are placeholders *(proven — this is easy to forget and
  a reviewer will otherwise read a test palette as a learned corpus value)*.

## Verification *(proven — mandatory)*

A preview that was never looked at is not a preview. Screenshot and inspect it:

```
chrome --headless --disable-gpu --screenshot=<out>.png --window-size=1280,860 --hide-scrollbars <file>.html
```

Chrome and Edge are both installed on this machine. Write the PNG to the scratchpad — headless
Chrome is denied write access to some project paths and fails with `Access is denied. (0x5)`.

Two defects found this way on the first test render, neither visible in the JSON:

1. **Sparse render of a dense family.** Three body panels stretched to full height — the exact
   treatment that family's `anti_patterns` forbid. The spec was honored; the result was still
   wrong. This produced the family's new `DENSITY FLOOR` content-fit rule.
2. **Grid collision.** Moving body sections into row 5 left the preview-pill row still claiming
   row 5, and the two drew on top of each other. Renumbering one section requires re-checking
   every sibling's `grid-row`.

## Icons & diagrams

- Resolve any icon content slot via `design-library/shared-tokens/icon-vocabulary.md` and
  inline the SVG markup from `design-library/assets/icons/*.svg` directly in the page (stays
  self-contained; `currentColor` stroke inherits the slide's ink/accent color via CSS).
- Build parametric diagram blocks (funnel, flywheel, 2x2, pyramid, issue tree) as inline SVG
  or absolutely-positioned `<div>`s per `workflows/generation/diagram-construction.md` — never
  as a flattened raster image.

## Open items

- Multi-candidate comparison page (grid of previews for retrieval results); print stylesheet.
- Dark-mode stage variant for reviewing decks whose own palette is dark.
