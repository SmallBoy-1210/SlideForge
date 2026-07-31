# Icons & Infographics Extension (Phase 8 — 2026-07-27)

Owner selected all four proposed approaches. Corpus expansion needs real source files and is
prepped but not executable without them; the other three are implemented.

## What was built

1. **Schema**: `design-library/schemas/block-schema.schema.json` gained a required
   `provenance: corpus|engineered` field (conditionally requiring `source_references` for
   corpus blocks, `engineering_rationale` for engineered ones — never blended silently), plus
   optional `parameters`/`construction_notes` for parametric blocks. All 12 pre-existing
   blocks retro-tagged `provenance: corpus`.

2. **Parametric diagram blocks** (`design-library/blocks/`, 5 new, all validate against the
   updated schema):
   - `blk.funnel-diagram.001` — corpus (src.test2 p6), confidence 0.55
   - `blk.flywheel-diagram.001` — corpus (src.test7 p2), confidence 0.55
   - `blk.two-by-two-matrix.001` — engineered, no confidence (rationale in-file)
   - `blk.pyramid-diagram.001` — engineered, no confidence
   - `blk.issue-tree.001` — engineered, no confidence
   Build geometry centralized in `workflows/generation/diagram-construction.md` (shared
   recipes referenced by all five, not duplicated per-block). `framework-diagram-zone`'s
   section-library entry now links all five with a usage-order note (corpus-grounded first).

3. **Icon vocabulary + assets**: 28 original SVG line icons in
   `design-library/assets/icons/` (self-authored, hand-built geometry — no third-party icon
   packs/fonts fetched or redistributed, so no attribution/licensing burden) plus
   `manifest.json` and `LICENSE.md`. `design-library/shared-tokens/icon-vocabulary.md` maps
   ~28 common concepts to an asset (HTML output: inline the SVG) and a native-shape fallback
   (PPTX/VBA output: build from existing shape primitives — never embed the SVG as a
   picture, since PowerPoint's SVG support is inconsistent).

4. **Generation contracts updated**: `pptx-json.contract.md`, `vba.contract.md`,
   `html-preview.contract.md` each gained an "Icons & diagrams" section; the
   `generate-slide-from-spec` and `retrieve-design-options` skills now reference the
   vocabulary/diagram-construction docs directly and require disclosing `engineered`
   provenance whenever such a block is used or recommended.

5. **Indexes rebuilt**: 20 archetypes, 58 families, 29 sections, **17 blocks** (12 corpus +
   5 diagram), 0 schema failures, 0 integrity issues.

## Corpus expansion (selected but not executable yet)

This option needs real sample files — I can't fabricate case-competition decks without
violating the library's core "never fabricate data" / traceability principle. The path is
ready to run the moment source material exists:

**What would help most**, per the gap this extension is trying to close: sample decks that
lean on genuine 2x2 positioning grids, pyramids/hierarchy diagrams, or issue trees (the three
`engineered` blocks above) — consulting-house decks (McKinsey/BCG/Bain-style) tend to use
these more than the case-competition corpus did. Drop files into `Case Competition PPT/`,
optionally add provenance to `source-materials/manifests/_source-metadata.yaml`, then run
`/learn-design` → `/build-library`. Any real occurrence of these shapes will let the
`engineered` blocks earn a real confidence score instead of staying unscored.

## Decision log

- Self-authored icons over fetching a real icon library (e.g. Lucide): avoids network
  dependency and third-party license/attribution management entirely, at the cost of a
  smaller (28 vs. thousands) and less polished icon set. Revisit if visual quality becomes a
  blocker.
- Engineered blocks kept in the same `design-library/blocks/` folder as corpus blocks (not a
  separate directory) — the `provenance` field is the source of truth for the distinction,
  keeping one lookup path for retrieval rather than two.
