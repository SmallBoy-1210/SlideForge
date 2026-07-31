---
name: generate-slide-from-spec
description: Generate an editable slide artifact (slide-spec JSON, PPTX-compatible JSON, PowerPoint VBA, or HTML preview) from a chosen design spec plus content. Use only AFTER a design spec has been selected by the requesting orchestrator - this skill renders, it does not choose designs.
---

# Generate Slide From Spec

Implements the four output contracts in `workflows/generation/`. Input = a chosen
`spec_id` (or a composed section plan from retrieval) + content for the slots. If no spec
was chosen yet, stop and point the requester to `retrieve-design-options` — this skill never
selects designs (FR-9).

## Procedure

1. **Load the spec**: `design-library/families/<file>` for the spec_id (`indexes/by-family.json`
   maps id → file). Read its `layout_zones`, `section_archetypes`, `block_schemas`,
   `content_fit_rules`, `replication_rules`, `anti_patterns`, `token_overrides`.
2. **Resolve tokens**: shared-token guidance + the spec's `token_overrides`, flattened to
   concrete values. Warn when overrides are competition/client brands the requester likely
   must replace with their own (offer neutral defaults).
3. **Fit the content**: map supplied content into block `content_slots`
   (`design-library/blocks/*.md`). Enforce `content_fit_rules` — report violations
   (e.g. 6 options into a 3-option grid) and propose the documented flex behavior instead of
   silently cramming. Required sections missing content → ask or use labeled placeholders.
   - **Icon slots**: resolve via `design-library/shared-tokens/icon-vocabulary.md` (concept →
     bundled SVG asset for HTML, native-shape recipe for PPTX/VBA). Never invent ad hoc icon
     sourcing per slide.
   - **Diagram blocks** (`blk.funnel-diagram.001`, `blk.flywheel-diagram.001`,
     `blk.two-by-two-matrix.001`, `blk.pyramid-diagram.001`, `blk.issue-tree.001`): build per
     `workflows/generation/diagram-construction.md`. Check each block's `provenance` —
     `engineered` blocks (2x2, pyramid, issue tree) carry no corpus confidence; say so when
     presenting the result, same as any other review-required candidate.
4. **Emit `slide-spec-json/v0`** first (contract: `workflows/generation/slide-spec-json.contract.md`)
   — it is the source of truth the other formats derive from. Honor `replication_rules`
   (fixed) vs `flexible_rules`; never violate a listed anti_pattern.
5. **Derive the requested format(s)**:
   - **PPTX JSON** per `pptx-json.contract.md` — percent geometry, every shape carries
     `meta.section_id`, native constructs (real text boxes/tables/charts). **Then build the actual
     file**: `python workflows/generation/build_pptx.py <slide>.pptx.json -o <slide>.pptx`. This is
     the deliverable format; HTML is only a preview. Pass `--min-pt` to enforce the legibility
     floor at build time — it reports every text run below it, which is stronger than catching it
     in a screenshot afterwards.
   - **VBA** per `vba.contract.md` — self-contained Sub, token color Consts, shape names
     `<section_id>/<part>`, PowerPoint 2016+ safe.
   - **HTML preview** per `html-preview.contract.md` — single self-contained file, CSS Grid
     from layout_zones, tokens as CSS custom properties, caption bar with spec metadata.
6. **Write outputs.** When generating for a downstream/consuming project (the common case),
   write into *that project's own workspace* — e.g. `<project>/slideforge/design-plan.md` +
   `<project>/slideforge/specs/slide-N.json` — not only under SlideForge's own `output/`.
   This is the audit trail that lets anyone verify the library was actually used rather than
   consulted in passing and then abandoned for a generic template. Report: files, token
   substitutions made, content-fit warnings, and traceability line (spec_id, library
   version/timestamp from `indexes/library-index.json`).
7. **Look at what you generated (mandatory for any visual format).** A slide can pass schema
   validation, honor every `replication_rule`, and still be wrong — the failure modes are visual
   and invisible in JSON. Render and inspect before reporting done:
   ```
   chrome --headless --disable-gpu --screenshot=<out>.png --window-size=1280,860 --hide-scrollbars <file>.html
   ```
   (Chrome and Edge are both present on this machine. Write the PNG to the scratchpad, not into
   the repo — headless Chrome is denied write access to some project paths.) Then **Read the PNG**
   and check for:
   - **Sparseness against the family's intent.** A dense family rendered with thin content gives
     tall half-empty panels. This is the defect a real test hit: 3 body panels in
     `dense-panel-compression-grid` produced exactly the sparse look that family's `anti_patterns`
     forbid. Fix by supplying the content the family needs or by changing family — never by
     stretching a few panels to fill the canvas.
   - **Collisions and overlap.** Grid row/column reassignments silently overlap when one section
     is moved and a sibling still claims the old track.
   - **Overflow**, clipped text, and rows that escape the 16:9 stage.

   **For PPTX, inspect the real file, not the HTML preview.** A structurally perfect `.pptx` can
   still be visually wrong, and two chart bugs were found exactly this way:
   ```
   powershell -c "$p=New-Object -ComObject PowerPoint.Application; \
     $d=$p.Presentations.Open('<abs>.pptx',$true,$false,$false); \
     $d.SaveAs('<abs>.pdf',32); $d.Close(); $p.Quit()"
   python -c "import fitz; fitz.open('<abs>.pdf')[0].get_pixmap(dpi=110).save('<png>')"
   ```
   PowerPoint opening the file at all is itself a validation — a malformed deck fails here.

   Iterate render → inspect → fix until the slide is right. Report what the first render got wrong;
   that record is how the library improves.

8. **Multi-slide verification (mandatory, do not skip):** before declaring a multi-slide
   generation done, list the archetype/family chosen per slide. If the same family repeats
   across slides whose content briefs were actually different in purpose, stop — that is the
   "one uniform template for every slide" anti-pattern, and it is a generation failure, not an
   acceptable simplification, regardless of what the calling project's own instructions say.
   Re-run retrieval for the slides that were shortcut.

## Rules
- Editable-output bias (NFR-6): real text/shapes/tables; images only for actual pictures.
- Everything generated must trace back: section_ids from the spec appear in the artifact
  (JSON meta, VBA shape names, HTML data attributes).
- Never silently fall back to a bespoke non-SlideForge layout because "no spec fit perfectly."
  Composed section-level candidates (from `retrieve-design-options`) exist precisely for that
  case — use them, and report the fallback as `match_basis: composed`, not as an unlogged
  ad hoc design.
