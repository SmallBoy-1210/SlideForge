# Output Contract: PPTX-Compatible JSON (v1 — implemented and render-verified)

A lower-level, geometry-explicit format derived from slide-spec JSON, consumed by
`workflows/generation/build_pptx.py` to produce **editable** PowerPoint shapes (NFR-6: no
flattened images except actual charts/pictures).

**Implemented 2026-07-29.** This contract sat unimplemented from Phase 1 — the library could
describe a slide exactly and could not produce a deck; the only route to a `.pptx` was a VBA macro
someone pasted in by hand. `build_pptx.py` closes it. Verified end to end on three specs covering every
construct the library needs — charts, freeform diagrams with connectors, and native tables. Each
was built, opened by PowerPoint via COM, exported to PDF and visually inspected. Artifacts in
`output/test-generation/slide-{4,7,8}.*`.

**python-pptx, not pptxgenjs.** `diagram-construction.md` specifies the parametric diagram blocks
as *"trapezoids via 4-point freeform, arcs via `MSO_SHAPE.BLOCK_ARC`"*, which needs
`FreeformBuilder` and the full preset-shape set. A builder that cannot express those pushes five
diagram blocks to flattened images, which NFR-6 forbids. pptxgenjs remains the right choice if
generation ever needs to run in a browser — the diagram blocks would then have to be redesigned
around preset shapes.

## Envelope (v0 draft)

```json
{
  "contract": "pptx-json/v0",
  "slide_size": { "width_emu": 12192000, "height_emu": 6858000 },
  "shapes": [
    {
      "shape_type": "textbox | rect | chevron | picture | table | chart",
      "name": "sec-key-message/bg",
      "xywh_pct": [0, 0, 100, 12],
      "fill": "#1A2B3C",
      "line": null,
      "text": {
        "runs": [{ "text": "...", "font": "Calibri", "size_pt": 20, "bold": true, "color": "#FFFFFF" }],
        "align": "left", "v_align": "middle", "wrap": true
      },
      "meta": { "section_id": "sec-key-message", "block": "blk.title-bar.001" }
    }
  ]
}
```

## Rules

- Geometry as percentages of slide size (`xywh_pct`); the builder converts to EMU.
- Every shape carries `meta.section_id` so generated decks stay traceable to the design spec.
- Native PPTX constructs preferred (real text boxes, real tables, native charts where feasible).

## Icons & diagrams

- Resolve icon content slots via `design-library/shared-tokens/icon-vocabulary.md`'s
  `native_shape` fallback — build from `rect`/`chevron`/ellipse/freeform primitives above,
  never by embedding the bundled SVG as a `picture` (PowerPoint's SVG support is inconsistent;
  native shapes stay fully editable).
- Build parametric diagram blocks (funnel, flywheel, 2x2, pyramid, issue tree) per
  `workflows/generation/diagram-construction.md`'s per-shape recipes, using the same
  `shape_type` vocabulary (trapezoids via 4-point freeform, arcs via `MSO_SHAPE.BLOCK_ARC`,
  connectors as `line`/elbow-connector shapes) — every generated node still carries
  `meta.section_id` for traceability.

## Open items for Phase 6

- Chart payload sub-format; grouped-shape support; master/layout usage vs per-slide shapes.


## Verified behaviour (2026-07-29)

**The legibility floor becomes a build-time check, not a review finding.** `size_pt` is the literal
rendered size, so `build_pptx.py --min-pt` reports every run below the floor as it builds. On the
first test it correctly flagged all six 10pt nav labels. In the HTML preview the same rule had to
be *inferred* from CSS pixels and a stage width, and was only caught by screenshotting afterwards.

**Traceability survives into the file.** Every shape carries its `section_id` as the PowerPoint
shape name (`sec-chart-primary/chart`), so the selection pane in PowerPoint shows which part of
which spec produced each object.

### Two chart bugs found by looking at the output

Both were invisible in the JSON and in the shape tree — the file was structurally perfect and
visually wrong:

1. **Pie and doughnut take colour per POINT, not per series.** Setting `series.format.fill` works
   for bar and silently does nothing for a donut, which then keeps Office's default blue/red/green
   and discards the deck's palette entirely. Use `point_colors` for those types.
2. **`has_data_labels` does not imply `show_value`.** The donut rendered with no labels at all
   until `data_labels.show_value = True` was set explicitly.

### Corpus fidelity implemented in the builder

`blk.chart-zone.001` records that the corpus labels the marks and strips the furniture — 59 records
carry value labels, only 9 mention axis titles. So when value labels are on, the builder **hides
the value axis and gridlines by default** (`keep_value_axis` overrides). The first build kept a
0-80 axis that duplicated every labelled bar.

The 12-mark budget is enforced too: exceeding it emits a warning naming the block.


## Construct coverage (all render-verified)

| Construct | Test | Result |
|---|---|---|
| Native charts (bar, donut) | `slide-4` | works; 2 bugs found and fixed |
| **Freeform polygons** | `slide-7` funnel | works — per-tier taper computed from `taper_ratio` |
| **Connectors** | `slide-7` 2x2 axes | works |
| Native tables | `slide-8` | works; **4** bugs found and fixed — default style override, cell anchoring (`v_align`), inherited gridlines + antialiasing seams, and rules written to only one of the two cells sharing an edge. Note `slide-8` is the *only* table in the test set, so table coverage rests on one case |
| Dashed borders | `dash-test` | works — 6 dash styles on shape outlines and on table rules, verified round-tripping through the saved file |
| Autoshapes (chevron, rect) | all three | works, including adjustment handles |

**Freeform and connectors working is the load-bearing result.** They are the sole reason
python-pptx was chosen over pptxgenjs, and `diagram-construction.md` specifies four of the five
parametric diagram blocks in terms of them. Had they failed, the library choice would have needed
revisiting; they did not, and the funnel's taper is now genuinely computed per tier rather than
approximated with a preset trapezoid's single adjustment handle.

### A third silent-override bug, same family as the first two

**A new table inherits PowerPoint's default table style**, which paints Office blue row banding
over whatever palette the deck declared. The header fill applied correctly, so the table looked
half-right and was easy to miss. Banding is now opt-in (`banding`), with `zebra_fill`/`body_fill`
carrying the deck's own tint — matching the corpus, where the ruled table's zebra is recorded as
optional and deck-owned.

The pattern across all three: **python-pptx silently supplies an Office default wherever the spec
does not set something explicitly** — per-series colour on a donut, `show_value` on data labels,
table style. None of them raise an error, and none are visible in the JSON or the shape tree. Only
opening the file surfaces them.

### Dashed borders — `line.dash`, and table `rules`

**The corpus's strongest cross-brand device could not be drawn at all.** `colors.md` records the
dashed-border container at 0.85 confidence, 21 decks / 19 independent voices, against 11 decks
using solid borders exclusively — and **75 of 127 family specs (59%) reference it.** Every one of
them rendered silently solid, because the builder had no dash support. This is the same failure
shape as the Office-default family, arriving from the opposite direction: not a default that
overrides the spec, but a spec instruction with nowhere to land.

```json
"line":  { "color": "@navy", "width_pt": 1.5, "dash": "dash" }
"rules": { "horizontal": { "color": "@amber", "width_pt": 1, "dash": "dash" },
           "vertical":   { "color": "@muted", "width_pt": 0.75, "dash": "dot" } }
```

Accepted: `dash` · `dot` · `long-dash` · `dash-dot` · `square-dot` · `solid`. Works on shape
outlines and on table cell rules.

**`dash` is deliberately independent of `color`,** because the token is a *shape*, not a colour:
its hue is never stable across the corpus — orange, green, violet, navy, red, black, cyan, gold
and magenta all appear, sometimes two or three on one page, keyed to meaning rather than brand.

Two defects found while testing, both only visible in a render:

- **A rule must be written to both cells sharing the edge.** Setting only the upper cell's bottom
  let the lower cell's seam-fix border paint its own fill over it — a dashed amber rule under a
  navy header simply vanished.
- **Table cell seams.** Removing the inherited table style killed the white gridlines but left a
  one-pixel lighter seam at every column boundary, measured at 300 dpi as `(76,108,136)` against a
  `(18,60,98)` band. It is not a drawn border — it is two adjacent rectangles meeting on a
  fractional coordinate, each antialiasing against the page, so no border setting removes it.
  Filled cells now take a hairline border in *their own fill colour*, which covers it. Disable
  with `seam_fix: false`.

### One thing deliberately NOT built

Section-header chip widths vary 22.0–32.0 across a six-slide deck for the same role, and a
uniformity check would be easy to add. **`blk.section-header-chip.001` specifies fill, colour
tiers, label length and what is/isn't a chip — and says nothing about width.** Enforcing
uniformity would impose a rule the library never learned from the corpus. Recorded here so the
observation is not lost, and so the next person does not re-derive it and quietly build the check.

### Deck theme — `theme.palette` and `theme.fonts`

Optional top-level object, fully backward-compatible: a doc without `theme` behaves exactly as
before.

```json
{ "contract": "pptx-json/v0",
  "theme": { "palette": { "navy": "#123D63", "ink": "#15202B", "muted": "#5C6B79" },
             "fonts":   { "body": "Aptos", "heading": "Aptos Display" } },
  "slides": [ … ] }
```

Any string value anywhere in the document may be `"@token"`, resolved in a **single pass at load**
rather than at each of the ~24 colour call sites — so a token is already a hex string by the time
any shape is built. An **unknown token is a hard error**, naming the token, its JSON path and the
declared palette; left to reach `RGBColor.from_string` it dies as
`invalid literal for int() with base 16: '@N'` from inside python-pptx, naming neither.

`fonts.body` replaces what were three separate hardcoded `"Calibri"` defaults — the same
silent-Office-default family as the four bugs above. **No test slide declared a font at all**, so
every deck built before this was silently Calibri.

#### Why this exists: `check_palette_drift`

Assembling six previously-single slides into one deck surfaced **15 near-duplicate colour pairs**,
and one slide was off-palette on *every* core colour:

| Role | Five slides | The sixth | Δ /765 |
|---|---|---|---|
| Navy | `#123D63` | `#1B3A5C` | 19 |
| Ink | `#15202B` | `#16202B` | **1** |
| Muted | `#5C6B79` | `#5D6B78` | **2** |
| Cream | `#FDF4E4` | `#FDF3E2` | 3 |

Nobody chooses a one-unit colour difference. That is a model transcribing hex by hand, one slide
at a time, with nothing holding the palette — invisible per slide, and precisely why a correct set
of slides can still feel unfinished. `check_palette_drift` is the mirror of `check_family_variety`:
that one catches too much sameness, this one too little consistency.

Two calibration notes, both learned from false positives on the first run:

- **Rank by outlier shape, not by distance.** Sorting on Δ alone buried the navy (Δ19) below
  deliberately distinct panel tints (Δ8), so the single most consequential drift fell off the end
  of the list.
- **An outlier requires *disjoint* slide sets.** `#E8F0F5` and `#EAF2EC` both appear on slide 2 —
  a blue panel beside a green one, close in RGB and far apart in meaning. Only when the minority
  spelling appears on slides that never use the majority one is it a substitution rather than a
  companion.

Tokenising the deck took all six off-palette warnings to zero and left only the three genuine
same-slide accents.

### Table cell vertical anchoring — `v_align` / `header_v_align`

A fourth defect of the same family, found the same way. Cell anchoring was hardcoded to `TOP`.
PowerPoint distributes the table's declared height across its rows, so a row is almost always
taller than the single line it holds; anchored top, that surplus collects as dead space *below*
every line. On a white table it is invisible. Apply a fill and it is glaring: a navy header row
renders as text pinned to the ceiling above an empty navy band, and zebra rows read as **broken,
uneven row heights when the rows are in fact uniform.**

Both keys live on the `table` object and accept `top | middle | bottom`; unrecognised values fall
back to `middle`:

| Key | Default | Use |
|---|---|---|
| `v_align` | `middle` | Body cells. Set `top` only when cells hold genuinely multi-line content, where ragged vertical centres look worse than a common top edge |
| `header_v_align` | `middle` | Header row, independently — a tall header band with short labels almost always wants `middle` |

The general lesson, now four for four: **a default that is invisible on the simplest case is not a
safe default.** Top anchoring is fine on an unfilled table, which is exactly why it survived
review — the defect only appears once the deck's own palette is applied, which is every real slide.

### Off-canvas geometry is now checked

A 2x2 axis label placed at `x=96.5` with `width=12` ran to 108.5% and was cut off at the slide
edge; PowerPoint rendered it without complaint. The builder now warns on any shape extending past
the canvas or starting at a negative coordinate — a cheap check for a defect that is otherwise
invisible until someone opens the deck.


## Arrowheads (added 2026-07-29)

`line` shapes accept `arrow: "end" | "start" | "both"`. python-pptx does not expose line-end
decoration, so the builder writes the `a:headEnd`/`a:tailEnd` DrawingML directly.

This existed for one reason: `blk.process-flow-diagram.001` makes direction its defining rule — an
undirected node-link picture is a relationship map, not a process flow — so the block was not
buildable until connectors could carry arrowheads. Verified on `slide-10`, which renders a linear
chain and a branched fan-out/fan-in graph.


## Two more silent-defect checks (added 2026-07-29)

Both were added after a render showed a defect the builder had reported as clean.

**Cross-section overlap.** Two diagrams were drawn on top of each other: serpentine nodes sized 27%
wide spanned three-across into the neighbouring panel. Nothing left the canvas, so the bounds check
stayed silent. The builder now warns when shapes from *different* `section_id`s overlap by more
than 25% of the smaller shape. Overlap *within* a section stays unflagged — a header chip on its
own panel is deliberate; two zones colliding is not.

**Connector endpoints.** `line` shapes are given as `from_pct`/`to_pct`, not a box, so the xywh
bounds check never saw them. A feedback loop's closing return path ran to 100.2% and was clipped at
the slide edge — the circuit visibly did not close, with no warning at all. Endpoints are now
bounds-checked like every other shape.

The pattern these share with the three chart/table bugs: **a structurally valid file that is
visually wrong.** Each new check converts one class of "you must open the file to see it" into a
build-time warning; none of them replaces opening the file.


## Icon engine + first-deck lessons (2026-07-30)

**`shape_type: "icon"`** draws any concept from `icon-vocabulary.md` as native editable
primitives (its `native_shape` column, implemented). `{"icon": "team", "color", "badge",
"glyph"}`; box aspect-corrected by the caller (h = w x 16/9). This closed the gap that made the
first real deck generic: the library's icon layer existed but nothing could build it, so
generation defaulted to text boxes — against a corpus whose widest-spread block is the icon+label
row (31 decks).

**Composition patterns that survived render iteration:** corner badge straddling a card's top
edge (never floating over body text); chip icons with indented labels; stat rings as
`donut` + overlaid numeral (`blk.stat-ring-badge.001`); per-column `header_fills` for
jurisdiction/entity-coded tables; categorical accent hues assigned per-slide with local meaning
(`colors.md` accent rule) over ONE deck-level chrome system.

**First-deck builder gaps, all fixed:** multi-slide docs + family-variety check; codec-safe
warning printer (cp1252 crashed after a successful build); `chrome: true` exempts page furniture
from the legibility floor; `underlay: true` exempts full-bleed bands from the overlap check;
text-overflow estimator (calibrated 1.6x on one deck — treat as "go and look").
