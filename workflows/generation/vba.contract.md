# Output Contract: PowerPoint VBA (stub — finalized in Phase 6)

For users who paste a macro into PowerPoint to build the slide in place — the no-toolchain
path. Derived from the same slide-spec JSON as pptx-json.

## Shape (v0 draft)

- One self-contained `Sub BuildSlide_<SpecIdSlug>()` per slide; no external references.
- Structure mirrors pptx-json shapes: each shape added via `Shapes.AddShape/AddTextbox` with
  position math from slide dimensions (`ActivePresentation.PageSetup`), so any slide size works.
- Colors via `RGB(r, g, b)` constants declared at the top, named after token names
  (`Const COL_ACCENT = ...`), so users can retheme by editing constants.
- Text content isolated in clearly marked assignment lines for easy manual editing.
- Each shape's `.Name` set to `<section_id>/<part>` for traceability (mirrors pptx-json `meta`).

## Rules

- Never use `SendKeys`, file I/O, or anything requiring trust-center changes beyond running a macro.
- Generated code must compile on PowerPoint 2016+ (no late-bound novelties).
- Charts: prefer native `Shapes.AddChart2` with worksheet population; fall back to a placeholder
  rect + TODO comment when data shaping is out of scope.
- Icons: build via `design-library/shared-tokens/icon-vocabulary.md`'s `native_shape` fallback
  using `Shapes.AddShape`/`AddConnector` primitives — never `LoadPicture` on the bundled SVGs
  (VBA's SVG handling is unreliable across PowerPoint versions).
- Parametric diagrams (funnel, flywheel, 2x2, pyramid, issue tree): construct per
  `workflows/generation/diagram-construction.md`, using `msoShapeTrapezoid`/`msoShapeBlockArc`/
  `AddConnector` as appropriate; name every shape `<section_id>/<part>` as usual.

## Open items for Phase 6

- Multi-slide subs; idempotency (rebuild vs append); helper-module vs single-sub packaging.
