---
name: build-design-library
description: Synthesize or update the design library from observation records - merge new evidence into family specs, refresh the section library, re-evaluate confidence, rebuild archetype READMEs and indexes. Use after learn-slide-design has added new sources, or when specs need re-synthesis.
---

# Build Design Library

> **Path resolution.** Every `design-library/…`, `workflows/…` and `docs/…` path below is
> relative to the **SlideForge library root** — the directory three levels above this `SKILL.md`
> (`<root>/.claude/skills/<this-skill>/SKILL.md`). Resolve them against that root, **not** against
> the current working directory. When SlideForge is installed as a plugin the cwd is the
> *consuming* project, so a bare relative path silently resolves to the wrong place — and finds
> nothing, rather than erroring. The bundled Python scripts already anchor themselves this way
> (`Path(__file__).resolve().parents[2]`), so they can be invoked from any directory.

Orchestrator-led synthesis (PRD Stage 6). Derives everything under `design-library/` (except
`schemas/`) from `workflows/learning/observations/` + recorded orchestrator decisions.

## Procedure

1. **Refresh aggregates**: `python workflows/learning/aggregate_sections.py`.
2. **Section library**: `python workflows/learning/generate_section_library.py` regenerates
   evidence stats in `design-library/sections/`; review diffs — confidence rises with new
   corroboration per `docs/confidence-rubric.md`.
3. **Families — merge before creating** (per `docs/library-conventions.md`):
   - For each new observation, check existing specs of its slide archetype
     (`indexes/by-archetype.json`). Matching treatment → append `source_references`,
     re-evaluate confidence (multi-source evidence lifts the ≤0.69 single-source cap),
     note the merge under `## Synthesis decisions`.
   - Genuinely new treatment → spawn `family-synthesizer` (Sonnet) for that archetype;
     drafts land in `design-library/families/_drafts/`; the orchestrator resolves every
     OPEN conflict (rulings recorded in `workflows/planning/synthesis-decisions.md`),
     then promotes drafts into `design-library/families/`.
4. **Shared tokens**: update `design-library/shared-tokens/*.md` only for cross-deck
   patterns (≥2 independent sources). Brand palettes stay family `token_overrides`.
   Cross-deck conflicts are orchestrator calls — never auto-merged.
5. **Blocks**: canonize recurring `candidate_block_schemas` (≥2 sources preferred) as
   `design-library/blocks/*.md` per `block-schema.schema.json`.
6. **Validate + index (deterministic)**:
   - `python workflows/learning/validate_specs.py` — must report 0 failures.
   - `python workflows/learning/build_indexes.py` — rebuilds archetype READMEs + all 5
     indexes; must report 0 integrity issues.
7. **Report**: spec/confidence deltas, newly usable specs, remaining weak archetypes
   (`library-index.json`), and any checkpoint-worthy decisions for the owner.

## Rules
- Specs must validate against `design-library/schemas/design-spec.schema.json`.
- Confidence changes require evidence; single-source specs stay ≤ 0.69 (review-required).
- Deprecated specs keep their files and IDs with a pointer to the replacement.
