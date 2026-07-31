# SlideForge — Slide Design Intelligence Library

A Claude Code-native, project-agnostic design intelligence system. It learns slide design
patterns from sample decks/PDFs, stores them as an archetype-based design library, and serves
design options to downstream slide-generation projects via reusable skills and commands.

Master requirements: [src/SlideForge_PRD.md](src/SlideForge_PRD.md).
Approved build plan: [workflows/planning/build-plan-v1.md](workflows/planning/build-plan-v1.md).

## Non-negotiable principles

1. **Two-level design intelligence.** Every slide is analyzed at two linked levels:
   - **Slide archetype** — the overall purpose of the slide (e.g. `recommendation`).
   - **Section archetype** — the purpose of each major zone inside the slide (e.g. `stat-cluster`).
   A learned spec is incomplete unless both levels are captured (PRD §6, FR-4A/4B).
2. **Orchestrator authority.** This library never finalizes a design decision for a target
   project. Retrieval returns *candidates* with slide-level fit, section-level fit, gaps, and
   warnings. The downstream project's orchestrator makes the final choice (FR-9/9A, PRD §21).
3. **Separated layers** (NFR-5): ingestion → learning → storage → retrieval → generation.
   Raw per-slide *observation records* (`workflows/learning/observations/`) stay separate from
   synthesized library specs (`design-library/`) so new decks can be added incrementally (FR-10).
4. **Traceable and explainable.** Every spec carries `source_references`, `confidence`,
   fixed vs. flexible rules, and `anti_patterns` (NFR-3/4).
5. **Editable-output bias.** Generation contracts favor structured, editable formats
   (slide-spec JSON, PPTX-compatible JSON, VBA, HTML preview) over flattened images (NFR-6).

## Repository map

| Path | Purpose |
|---|---|
| `Case Competition PPT/` | Original source files — **never modify or move**; manifests reference them in place |
| `source-materials/converted/` | Generated PPTX→PDF conversions and renders (gitignored) |
| `source-materials/manifests/` | Per-source YAML manifests + master inventory; `_source-metadata.yaml` holds owner-maintained provenance keyed by sha256 (survives renames) and is merged by `build_manifests.py` |
| `design-library/schemas/` | JSON Schemas every record and spec must validate against |
| `design-library/shared-tokens/` | Level 1: cross-deck color/typography/spacing/icon signals |
| `design-library/archetypes/` | Level 2: one folder per slide archetype |
| `design-library/sections/` | Level 3: reusable section-archetype library |
| `design-library/families/` | Level 4: design-family variants within archetypes |
| `design-library/blocks/` | Level 5: component block schemas — 27 blocks, all `provenance: corpus`, including **6** parametric diagrams (funnel, flywheel, pyramid, issue-tree, 2x2, process-flow). The three formerly-`engineered` diagrams earned corpus evidence and were flipped |
| `design-library/assets/icons/` | **Three MIT icon sets** (Feather at root, Tabler 3.46.0, Phosphor with six weights) forming the `Feather → Tabler → Phosphor` resolution cascade — see `LICENSE.md`, which supersedes the earlier "self-authored" claim. **SVG only — 9.4 MB / 15.6k files** after the 2026-07-31 prune that removed 118.9 MB of unreferenced payload (Tabler's vendored `.github` preview images, Phosphor `PNGs/`, `Fonts/`, `SVGs Flat/`, and Tabler's build tooling); `.gitignore` already excluded all of it. The icon engine parses SVG path data into native editable shapes, so raster and webfont formats can never be used here. The `icon-vocabulary.md` resolution table lives in `shared-tokens/`, not here — every skill and contract resolves it from that path |
| `design-library/indexes/` | JSON indexes: by-archetype, by-section, by-family, by-source |
| `workflows/learning/observations/` | Raw per-slide observation records (pre-synthesis) |
| `workflows/retrieval/` | Fit-scoring rules + `slide-plan.contract.md` — the plan is retrieval's input and the bridge from source compression to design choice |
| `workflows/generation/` | Output contracts + `build_pptx.py`, which turns `pptx-json/v0` into a real editable `.pptx` (native shapes, tables and charts; every shape named for its `section_id`), and `prefit.py`, which tests plan-vs-family feasibility before geometry exists |
| `docs/` | Taxonomies, naming/library conventions, review checklist, confidence rubric |
| `.claude/agents/` | Subagent definitions with model tiers and escalation rules |

## Taxonomies and conventions

- Slide archetypes: [docs/slide-archetype-taxonomy.md](docs/slide-archetype-taxonomy.md)
- Section archetypes: [docs/section-archetype-taxonomy.md](docs/section-archetype-taxonomy.md)
- Naming rules (all IDs kebab-case): [docs/naming-conventions.md](docs/naming-conventions.md)
- Library structure rules: [docs/library-conventions.md](docs/library-conventions.md)
- Confidence rubric (0.70 = usable threshold): [docs/confidence-rubric.md](docs/confidence-rubric.md)
- Review checklist: [docs/review-checklist.md](docs/review-checklist.md)

The taxonomy is **open**: classifiers may emit `candidate:` archetypes but only the
orchestrator promotes them into the canonical taxonomy.

## Subagent tiers and escalation

Delegation: Haiku for inventory/manifests/first-pass classification/validation/indexing;
Sonnet for per-slide observation records, token extraction, family drafting; the orchestrator
(strong model) retains taxonomy design, ambiguity resolution, synthesis, replication rules,
and all review checkpoints. Escalation ladder:

1. Haiku confidence < 0.70 or two passes disagree → re-run at Sonnet.
2. Sonnet confidence < 0.70, hybrid slide, or new `candidate:` archetype → orchestrator.
3. Schema-validation failure after 2 correction attempts → orchestrator.
4. Cross-deck conflicts on families or tokens → orchestrator (never auto-merged).

Deterministic work (page counting, hashing, format conversion, index generation) should use
scripts, not model calls, whenever possible.

## Build phases and status

| Phase | Scope | Status |
|---|---|---|
| 1 | Scaffolding: structure, schemas, taxonomy, conventions, agents | done |
| 2 | Ingestion: PPTX conversion, manifests | done — checkpoint 1 approved |
| 3 | Classification (slide + section, two-pass ladder) | done — checkpoint 2 approved |
| 4 | Extraction (observation records, tokens) | done — 99 records + 9 deck-token reports |
| 5 | Synthesis (families, section library, indexes) — orchestrator-led | done — checkpoint 3 approved |
| 6 | Skills (`learn-slide-design`, `build-design-library`, `retrieve-design-options`, `generate-slide-from-spec`) + commands (`learn-design`, `build-library`, `retrieve-design`, `make-slide`, `ingest-samples`, `rebuild-index`) | done |
| 7 | Validation: retrieval test, generation dry run, gap report ([docs/gap-report-v1.md](docs/gap-report-v1.md)) | done — v1 complete *(v1 = the 9-deck corpus; superseded by Phase 9)* |
| 8 | Icons & infographics extension — parametric diagram blocks, icon vocabulary/assets | done — see [workflows/planning/icons-infographics-extension.md](workflows/planning/icons-infographics-extension.md) |
| 9 | Compendium corpus (89 decks / 857 pages) — ingest, classify, extract, re-synthesise | done — see [checkpoint-7](workflows/planning/checkpoint-7-synthesis-review.md) |
| 10 | Generation: PPTX builder, block re-derivation, render verification | done — the library now produces real `.pptx` files |

**Library state (2026-07-30): the rebuild is complete and the published specs are current.**
37 archetypes · 127 family specs (42 usable) · 33 sections · **27 blocks** · 5 shared-token files.
**0 schema failures, 0 coherence mismatches, 0 integrity issues, 0 specs pending a block choice.**
All five token files and every block are re-derived on the 89-deck corpus; the 82 drafts are merged
and `_drafts/` is gone. Every one of the 127 specs links at least one block.

**What the corpus is, and is not.** 62 of the 75 decks that name an institution are IIM Lucknow
(**83%**), and 14 teams authored more than one deck — one authored eleven. Treat the library as an
**IIM-Lucknow-weighted consulting-deck vocabulary**, and collapse decks by authoring team before
counting cross-deck support for any *visual* token. Content evidence stays independent; design
habits do not.

**Four rules that now govern any further learning:**

1. **Pass-1 classification output is not trustworthy without render verification.** 261 pages
   across 60 of 80 decks needed correction, at high stated confidence and passing schema
   validation. Seven defect classes are catalogued in
   [extraction-progress.md](workflows/learning/extraction-progress.md), including page-index
   shifts and one fabricated record for a page that does not exist.
2. **Never build aggregates from `coarse_sections`** — only from extracted `sections`. Pass-1
   over-counted `key-message-banner` and under-counted `slide-title` by roughly 3:1, and any spec
   built on those counts inherits the inversion into every generated slide header.
3. **Never count mentions as evidence — score polarity per clause.** Agents are asked to
   corroborate *or contradict*, so reports are full of well-written negatives that any keyword
   match also catches. This produced a wrong finding at four separate layers: `donut-as-counter`
   looked supported by 85 of 89 decks and is actually 1 for / 28 against; so-what titles looked
   dominant at 64 of 87 and are a 35/22 split. Report confirm and contradict as separate columns,
   never one number.
4. **Look at the rendered output before calling generation done.** A slide can pass schema
   validation, honour every replication rule, and still be wrong — the failure modes are visual and
   invisible in JSON. Render tests found a bound wrong by a factor of three, a sparse render of the
   corpus's densest family, three silent Office-default overrides, and two diagram recipes that
   specified constructions which do not behave as written. `build_pptx.py` now catches the
   mechanical subset (legibility floor, off-canvas geometry, cross-section overlap); none of that
   replaces opening the file.

## Generation governance (added 2026-07-31)

Four rules bind the serving path, in order:

1. **Plan before retrieval.** A slide plan entry
   ([slide-plan.contract.md](workflows/retrieval/slide-plan.contract.md), schema-validated)
   carries intent, must-include evidence, density target, proof mode, appendix eligibility and
   forbidden simplifications. Retrieval without one cannot certify any candidate as eligible.
2. **Retrieval answers in two tiers** — *eligible* (safe without escalation) and *review*
   (requires written orchestrator rationale). Both tiers always appear; an empty eligible tier
   is a finding, never a reason to relax the test. Rules in
   [fit-scoring.md](workflows/retrieval/fit-scoring.md).
3. **Pre-fit before geometry.** `prefit.py` blocks generation when planned density cannot fit
   the chosen family at the legibility floor. It removes wasted build-render cycles; it does
   **not** remove the obligation to look at the render.
4. **Devices come from the family, never from a copied constant.** Generators build a chassis
   (`workflows/generation/chassis.py`) from the chosen spec's declared devices and render through
   it; `conformance.py` then verifies the built deck actually drew them. The first delivered deck
   retrieved 12 distinct families and rendered them as one look because its helpers held fixed
   fills and borders — 3 of 12 slides drew none of a device their family is named for.
5. **Bounded iteration.** Three build→render→inspect cycles per slide, then the slide is
   `clean`, `accepted-with-waivers` (waivers logged with evidence in the consuming project's
   `design-plan.md`), or `unresolved` and escalated to a human. Legibility, off-canvas
   geometry, replication rules, anti-patterns and the plan's forbidden simplifications are
   never waivable.

## Packaging: installable as a Claude Code plugin (added 2026-07-31)

`.claude-plugin/plugin.json` + `.claude-plugin/marketplace.json` make this repo directly
installable — `/plugin marketplace add <repo>` then `/plugin install slideforge@slideforge`. The
manifest points at the existing `.claude/{skills,commands,agents}/` rather than moving them.

**What actually ships is what git tracks: 17,127 files / 21.1 MB.** The 1.63 GB working tree is
almost entirely gitignored corpus (`Case Competition PPT/` 591 MB, `source-materials/` 959 MB,
`output/`), so a plugin install clones ~21 MB. Of that, 9.4 MB is the icon SVGs and 8.7 MB the
observation records; the design intelligence itself — 127 families, 27 blocks, 33 sections,
indexes, schemas, tokens, contracts, skills — is **2.7 MB**.

**Two path regimes, and only one was ever a problem.** The Python scripts (`build_pptx.py`,
`prefit.py`, `validate_specs.py`) anchor on `Path(__file__).resolve().parents[2]`, so they were
already portable — verified by driving a simulated plugin cache from an unrelated working
directory: 199 shapes built, 150 SVG-derived freeform icons resolved, 0 hardcoded absolute paths.
The **skills and commands are markdown read by the model**, and their ~49 relative paths would
resolve against the *consuming* project's cwd — silently finding nothing rather than erroring.
Every path-bearing skill and command now opens with a path-resolution note fixing the root at
"three levels above this SKILL.md" (two for commands). If you add a skill that references
`design-library/…`, add that note too.

**Re-learning does not travel.** `learn-slide-design` and `build-design-library` ship, but the
source decks they consume are gitignored, so a consumer can extend the library only by supplying
their own corpus. The observation records ship for traceability, not for re-derivation.

## Adopted defaults (from approved plan §9; overridable by owner)

- Web-app docs (`SlideForge_Design_Spec/Tech_Stack/TODO`) are **out of scope**; git index left untouched.
- 0-byte Accenture PDFs excluded from the corpus, flagged in the manifest.
- Publicis near-duplicates hash-checked; both kept until owner decides.
- Problem-statement PDFs included as `source_class: brand-exemplar` (lower priority than solution decks).
- PPTX→PDF via PowerPoint COM automation (verified available on this machine).
- Specs = markdown + YAML frontmatter; indexes/schemas = JSON.
- Institutional brand systems = family-level overrides referencing shared tokens.
- v1 taxonomy optimized for consulting / case-competition decks.
- Originals referenced in place (not moved into `source-materials/`).

## Environment notes

- Windows 11, PowerShell primary. Python 3.13 with `pypdf`, `pyyaml`, `jsonschema`, `pymupdf`.
  PowerPoint COM available.
- **The Read tool cannot render PDFs here** (no poppler/pdftoppm). All visual slide analysis
  uses per-page PNG renders: run `python workflows/ingestion/render_pages.py` (150 dpi,
  idempotent) and Read `source-materials/converted/renders/<source-suffix>/pNNN.png`.
  Text-only PDF reading is not acceptable evidence for section positions or visual tokens.
- **Compendium decks carry a distributor watermark.** The `Compendium - Case Comp PPTs/` decks
  ship with a 45° grey "Crack Tank" mark across the centre of every page — the distributing
  club's provenance mark, not deck design. Run `python workflows/ingestion/dewatermark.py`
  first; it strips the text operator surgically into
  `source-materials/converted/dewatermarked/`, leaving originals untouched, and that copy is
  the source of record for those decks. **If a watermark ever survives into a render, it is
  never design signal:** do not record it as a section (annotation-layer, branding zone), and
  do not let its #808080 enter palette tokens. The same applies to any future source whose
  repeated centre-page element is a distributor mark rather than the deck's own chrome.
