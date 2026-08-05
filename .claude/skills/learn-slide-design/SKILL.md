---
name: learn-slide-design
description: Ingest and learn slide design intelligence from new sample decks/PDFs - manifest, render, classify (two-pass ladder), extract observation records and deck tokens. Use when new files are added to the source folder or when the user asks to learn/analyze sample presentations. Incremental - never rebuilds existing learning.
---

> **Path resolution — `<LIB>` is the SlideForge library root.** Every `<LIB>/design-library/…`,
> `<LIB>/workflows/…` and `<LIB>/docs/…` path below lives under `<LIB>`, which is `${CLAUDE_PLUGIN_ROOT}` when
> SlideForge is installed as a plugin and the repository root when working inside the repo itself.
> Substitute it before running anything. A **bare relative path is always wrong** outside the repo:
> the cwd is the *consuming* project, so it resolves somewhere that simply does not exist and fails
> as "file not found" rather than as a path bug. The bundled Python scripts anchor themselves
> (`Path(__file__).resolve().parents[2]`), so once invoked with a correct `<LIB>` prefix they
> resolve the library from any working directory.

# Learn Slide Design

Runs the learning pipeline (PRD Stages 3-5) for **new** sources only, per FR-10. Existing
observation records are never re-generated unless explicitly asked.

## Inputs
- New PPT/PDF files placed in `Case Competition PPT/` (or a folder the user names).
- Owner-supplied provenance (optional): add entries keyed by sha256 to
  `source-materials/manifests/_source-metadata.yaml` (company, competition, source_class,
  learning_priority, notes).

## Procedure

1. **Ingest (deterministic — scripts, not models)**
   - PPTX present? Convert via PowerPoint COM (pattern in `<LIB>/workflows/ingestion/convert-pptx.ps1`).
   - `python <LIB>/workflows/ingestion/build_manifests.py` — rebuilds manifests + `_inventory.yaml`;
     confirms hashes, page counts, duplicates, exclusions.
   - `python <LIB>/workflows/ingestion/render_pages.py` — idempotent 150-dpi PNG renders. The Read
     tool CANNOT render PDFs in this environment; all visual analysis uses these renders.
   - Report new sources to the user; flag anything `excluded`/`duplicate-suspect`.

2. **Classify (two-pass ladder, per CLAUDE.md)**
   - Spawn `slide-classifier` (Haiku) per new source: renders in, pass-1 records out to
     `<LIB>/workflows/learning/observations/<suffix>/pNNN.yaml`.
   - Escalate: confidence < 0.70 or hybrids → `section-extractor` (Sonnet) re-classification;
     `candidate:` archetype proposals → orchestrator ruling (only the orchestrator may
     promote into `<LIB>/docs/*-taxonomy.md`, with provenance noted).

3. **Extract (Sonnet)**
   - `section-extractor` per source: upgrade records to full observation records (sections,
     layout, token_readings, candidate_block_schemas, family_hints).
   - `token-extractor` per source: `_deck-tokens.yaml` deck profile.

4. **Gate (deterministic)**
   - `python <LIB>/workflows/learning/aggregate_classification.py` — schema-validate all records
     (must be 0 failures; fix mechanical YAML issues via
     `<LIB>/workflows/learning/fix_records.py` pattern), review confidence distribution.
   - `python <LIB>/workflows/learning/aggregate_sections.py` — refresh the section aggregate.

5. **Hand off** — report: pages learned, archetype distribution deltas, new candidates
   ruled/pending, and whether `build-design-library` should now run to merge the new
   evidence into specs.

## Rules
- Originals in the source folder are never modified or moved.
- Observation records are immutable inputs to synthesis — corrections re-run extraction.
- Every escalation and taxonomy ruling is recorded (record rationale/escalation_reason,
  taxonomy provenance lines, `<LIB>/workflows/planning/synthesis-decisions.md`).
