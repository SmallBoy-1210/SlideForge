---
name: generate-slide-from-spec
description: Generate an editable slide artifact (slide-spec JSON, PPTX-compatible JSON, PowerPoint VBA, or HTML preview) from a chosen design spec plus content. Use only AFTER a design spec has been selected by the requesting orchestrator - this skill renders, it does not choose designs.
---

> **Path resolution — `<LIB>` is the SlideForge library root.** Every `<LIB>/design-library/…`,
> `<LIB>/workflows/…` and `<LIB>/docs/…` path below lives under `<LIB>`, which is `${CLAUDE_PLUGIN_ROOT}` when
> SlideForge is installed as a plugin and the repository root when working inside the repo itself.
> Substitute it before running anything. A **bare relative path is always wrong** outside the repo:
> the cwd is the *consuming* project, so it resolves somewhere that simply does not exist and fails
> as "file not found" rather than as a path bug. The bundled Python scripts anchor themselves
> (`Path(__file__).resolve().parents[2]`), so once invoked with a correct `<LIB>` prefix they
> resolve the library from any working directory.

# Generate Slide From Spec

Implements the four output contracts in `<LIB>/workflows/generation/`. Input = a chosen
`spec_id` (or a composed section plan from retrieval) + a **slide plan** entry
(`<LIB>/workflows/retrieval/slide-plan.contract.md`) carrying the content, its `density_target`,
`must_include` evidence and `forbidden_simplifications`. If no spec was chosen yet, stop and
point the requester to `retrieve-design-options` — this skill never selects designs (FR-9).

Every slide ends in exactly one of three states — `clean`, `accepted-with-waivers`, or
`unresolved` (step 8). Reporting a deck done without stating the state of each slide is an
incomplete generation.

## Procedure

1. **Load the spec**: `<LIB>/design-library/families/<file>` for the spec_id (`indexes/by-family.json`
   maps id → file). Read its `layout_zones`, `section_archetypes`, `block_schemas`,
   `content_fit_rules`, `replication_rules`, `anti_patterns`, `token_overrides`.
2. **Resolve tokens**: shared-token guidance + the spec's `token_overrides`, flattened to
   concrete values. Warn when overrides are competition/client brands the requester likely
   must replace with their own (offer neutral defaults).
3. **Fit the content**: map supplied content into block `content_slots`
   (`<LIB>/design-library/blocks/*.md`). Enforce `content_fit_rules` — report violations
   (e.g. 6 options into a 3-option grid) and propose the documented flex behavior instead of
   silently cramming. Required sections missing content → ask or use labeled placeholders.
   - **Icon slots**: resolve via `<LIB>/design-library/shared-tokens/icon-vocabulary.md` (concept →
     bundled SVG asset for HTML, native-shape recipe for PPTX/VBA). Never invent ad hoc icon
     sourcing per slide.
   - **Diagram blocks** (`blk.funnel-diagram.001`, `blk.flywheel-diagram.001`,
     `blk.two-by-two-matrix.001`, `blk.pyramid-diagram.001`, `blk.issue-tree.001`): build per
     `<LIB>/workflows/generation/diagram-construction.md`. Check each block's `provenance` —
     `engineered` blocks (2x2, pyramid, issue tree) carry no corpus confidence; say so when
     presenting the result, same as any other review-required candidate.
4. **Pre-fit feasibility — before any geometry exists.** Run
   `python <LIB>/workflows/generation/prefit.py <plan>.json --family <spec_id> [--slide <id>]`.
   It checks the plan entry's `density_target`, `must_include` volume, `proof_mode` and
   `register` against the family's declared zone geometry at the legibility floor, and prints
   the family's prose `content_fit_rules`, its `anti_patterns`, and the plan's
   `forbidden_simplifications` for you to judge — it never guesses at prose.

   **Exit 2 = BLOCK: do not generate.** The finding names the fix — move an
   `appendix_eligible` item, re-plan the slide, or choose a denser family. Generating anyway
   buys a full build-render-inspect cycle to rediscover what the arithmetic already said.
   `CHECK` findings and notes are advisory: decide, and record the decision.

   This does **not** replace looking at the render (step 8) — visual failure modes stay
   invisible to arithmetic. It removes the wasted cycles, not the inspection. Note that ~20%
   of family specs declare no machine-readable zone sizes; against those, pre-fit reports the
   word-budget check as unperformed rather than passing it silently.

5. **Build the chassis before writing any drawing code.** Call
   `chassis.starter_chassis(spec_id)` (`<LIB>/workflows/generation/chassis.py`). It names the structural
   devices the family declares and returns its `visual_summary` / `replication_rules` /
   `token_overrides` for you to read and fill in — frame weight and colour, nav tab count and
   fills, pill shape, connector dash, container style. Then render through the device functions in
   that module, which take the chassis as an argument.

   **Never define drawing constants at the top of a generator.** That is precisely how the first
   delivered deck rendered twelve distinct families as one look: its `card()` drew a roundrect with
   a fixed neutral fill because those constants were copied from the previous deck's script.
   Conformance measured the damage at 3 of 12 slides drawing *none* of a device their family is
   named for. A chassis makes the devices data, so nothing survives being copied.

   `chassis.py` raises rather than falling back when a device is undefined — a house default drawn
   silently is the failure being prevented. Worked examples across three different device
   vocabularies: `examples/spec-conformant-slide.py` and `examples/chassis-two-families.py`.

6. **Emit `slide-spec-json/v0`** first (contract: `<LIB>/workflows/generation/slide-spec-json.contract.md`)
   — it is the source of truth the other formats derive from. Honor `replication_rules`
   (fixed) vs `flexible_rules`; never violate a listed anti_pattern.
7. **Derive the requested format(s)**:
   - **PPTX JSON** per `pptx-json.contract.md` — percent geometry, every shape carries
     `meta.section_id`, native constructs (real text boxes/tables/charts). **Then build the actual
     file**: `python <LIB>/workflows/generation/build_pptx.py <slide>.pptx.json -o <slide>.pptx`. This is
     the deliverable format; HTML is only a preview. Pass `--min-pt` to enforce the legibility
     floor at build time — it reports every text run below it, which is stronger than catching it
     in a screenshot afterwards.
   - **VBA** per `vba.contract.md` — self-contained Sub, token color Consts, shape names
     `<section_id>/<part>`, PowerPoint 2016+ safe.
   - **HTML preview** per `html-preview.contract.md` — single self-contained file, CSS Grid
     from layout_zones, tokens as CSS custom properties, caption bar with spec metadata.
8. **Write outputs.** When generating for a downstream/consuming project (the common case),
   write into *that project's own workspace* — e.g. `<project>/slideforge/design-plan.md` +
   `<project>/slideforge/specs/slide-N.json` — not only under SlideForge's own `output/`.
   This is the audit trail that lets anyone verify the library was actually used rather than
   consulted in passing and then abandoned for a generic template. Report: files, token
   substitutions made, content-fit warnings, and traceability line (spec_id, library
   version/timestamp from `indexes/library-index.json`).
9. **Look at what you generated (mandatory for any visual format).** A slide can pass schema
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

   **Check conformance to the spec you claimed, not just to itself.** Every other check
   validates a slide against its own geometry; none asks whether it drew the family it named.
   Run:
   ```
   python <LIB>/workflows/generation/conformance.py <deck>.pptx.json
   ```
   It tests each slide's built shapes and colours against the defining traits in its family's
   `design_family` slug, and exits 1 on drift. On the first delivered deck this found 3 of 12
   slides that drew *none* of a trait their family is named for — a `chevron-nav` slide with no
   chevron, a `pink-border-pill-quadrant` slide with no pink, a `dashed-outline` slide with no
   dashes. All three passed every other check. A missing trait is not automatically wrong (deck
   brand may legitimately override a family colour) but it always demands an answer: either
   restore the trait, or record why the override is deliberate. Silence here is the renderer
   drawing house style over the library's choice.

   **For PPTX, inspect the real file, not the HTML preview.** A structurally perfect `.pptx` can
   still be visually wrong, and two chart bugs were found exactly this way:
   ```
   powershell -c "$p=New-Object -ComObject PowerPoint.Application; \
     $d=$p.Presentations.Open('<abs>.pptx',$true,$false,$false); \
     $d.SaveAs('<abs>.pdf',32); $d.Close(); $p.Quit()"
   python -c "import fitz; fitz.open('<abs>.pdf')[0].get_pixmap(dpi=110).save('<png>')"
   ```
   PowerPoint opening the file at all is itself a validation — a malformed deck fails here.

   Iterate render → inspect → fix. Report what the first render got wrong; that record is how
   the library improves.

   **Stop rules — the loop is bounded.** "Until it's right" has no terminal state, and on dense
   evidence-heavy slides there may be no perfect fit at any budget. Allow **three** full
   build→render→inspect cycles per slide, then classify the slide as exactly one of:

   - **`clean`** — zero build warnings, and the render shows no defect. Ship it.
   - **`accepted-with-waivers`** — the slide is fit to deliver, but something was consciously
     let through. Each waiver is logged (format below). Legitimate: a text-fit warning the
     render disproves (the estimator over-predicts by design), an advisory `CHECK` from pre-fit,
     a deliberate `flexible_rules` departure. **Never waivable:** anything below the legibility
     floor, off-canvas geometry, a violated `replication_rule` or `anti_pattern`, a broken
     `forbidden_simplifications` entry from the plan, or a factual change to content made to win
     space. Those are re-plan territory, not waivers.
   - **`unresolved`** — three cycles spent and a real defect remains, or a non-waivable rule can
     only be satisfied by breaking another. **Stop and escalate to the human** with: the current
     render, the specific defect, what was tried in each cycle, and the two or three options you
     see (cut content / change family / re-plan the slide / relax a stated constraint). Do not
     silently ship it, and do not keep iterating past the budget hoping it converges.

   A fourth cycle is permitted only when a cycle produced *new information that changes the
   diagnosis* — e.g. the render revealed the defect was a different section than assumed. Say so
   when taking it.

   **Waiver log format.** Waivers live in the consuming project's `design-plan.md` under a
   `## Waivers` heading, one line each, never only in chat:

   ```
   - slide `body-proposal` · text-fit warning on `sec-stat/m2` — estimator projected 12% vs 6%
     box; render at 110dpi shows two clean lines with margin. Accepted 2026-07-31.
   ```

   State: slide, the warning, why it is acceptable, and the evidence that settles it. A waiver
   without evidence is just a warning someone decided to ignore.

10. **Multi-slide verification (mandatory, do not skip):** before declaring a multi-slide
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
