---
name: build-design-library
description: Synthesize or update the design library from observation records - merge new evidence into family specs, refresh the section library, re-evaluate confidence, rebuild archetype READMEs and indexes. Use after learn-slide-design has added new sources, or when specs need re-synthesis.
---

> **Path resolution — `<LIB>` is the SlideForge library root.** Every `<LIB>/design-library/…`,
> `<LIB>/workflows/…` and `<LIB>/docs/…` path below lives under `<LIB>`, which is `${CLAUDE_PLUGIN_ROOT}` when
> SlideForge is installed as a plugin and the repository root when working inside the repo itself.
> Substitute it before running anything. A **bare relative path is always wrong** outside the repo:
> the cwd is the *consuming* project, so it resolves somewhere that simply does not exist and fails
> as "file not found" rather than as a path bug. The bundled Python scripts anchor themselves
> (`Path(__file__).resolve().parents[2]`), so once invoked with a correct `<LIB>` prefix they
> resolve the library from any working directory.

# Build Design Library

Orchestrator-led synthesis (PRD Stage 6). Derives everything under `<LIB>/design-library/` (except
`schemas/`) from `<LIB>/workflows/learning/observations/` + recorded orchestrator decisions.

## Procedure

1. **Refresh aggregates**: `python <LIB>/workflows/learning/aggregate_sections.py`.
2. **Section library**: `python <LIB>/workflows/learning/generate_section_library.py` regenerates
   evidence stats in `<LIB>/design-library/sections/`; review diffs — confidence rises with new
   corroboration per `<LIB>/docs/confidence-rubric.md`.
3. **Families — merge before creating** (per `<LIB>/docs/library-conventions.md`):
   - For each new observation, check existing specs of its slide archetype
     (`indexes/by-archetype.json`). Matching treatment → append `source_references`,
     re-evaluate confidence (multi-source evidence lifts the ≤0.69 single-source cap),
     note the merge under `## Synthesis decisions`.
   - Genuinely new treatment → spawn `family-synthesizer` (Sonnet) for that archetype;
     drafts land in `<LIB>/design-library/families/_drafts/`; the orchestrator resolves every
     OPEN conflict (rulings recorded in `<LIB>/workflows/planning/synthesis-decisions.md`),
     then promotes drafts into `<LIB>/design-library/families/`.
4. **Shared tokens**: update `<LIB>/design-library/shared-tokens/*.md` only for cross-deck
   patterns (≥2 independent sources). Brand palettes stay family `token_overrides`.
   Cross-deck conflicts are orchestrator calls — never auto-merged.
5. **Blocks**: canonize recurring `candidate_block_schemas` (≥2 sources preferred) as
   `<LIB>/design-library/blocks/*.md` per `block-schema.schema.json`.
6. **Validate + index (deterministic)**:
   - `python <LIB>/workflows/learning/validate_specs.py` — must report 0 failures.
   - `python <LIB>/workflows/learning/build_indexes.py` — rebuilds archetype READMEs + all 5
     indexes; must report 0 integrity issues.
7. **Report**: spec/confidence deltas, newly usable specs, remaining weak archetypes
   (`library-index.json`), and any checkpoint-worthy decisions for the owner.

## Rules
- Specs must validate against `<LIB>/design-library/schemas/design-spec.schema.json`.
- Confidence changes require evidence; single-source specs stay ≤ 0.69 (review-required).
- Deprecated specs keep their files and IDs with a pointer to the replacement.
