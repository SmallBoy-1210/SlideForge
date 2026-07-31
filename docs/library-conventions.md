# Library Conventions

Rules governing the design library's structure and lifecycle. See
[naming-conventions.md](naming-conventions.md) for ID/file formats and
[confidence-rubric.md](confidence-rubric.md) for scoring.

## Layer separation (NFR-5)

1. **Observations are immutable inputs.** Files under `workflows/learning/observations/` are
   written during extraction and never edited during synthesis. Corrections happen by
   re-running extraction for that slide, not by hand-editing synthesized values back in.
2. **The library is derived.** Everything under `design-library/` (except `schemas/`) must be
   reconstructible from observations + orchestrator decisions. Orchestrator decisions that
   override raw evidence are recorded in the spec body under a `## Synthesis decisions` heading.
3. **Indexes are generated.** Never hand-edit `design-library/indexes/*.json`; rebuild via the
   index-builder agent / `rebuild-index` command.

## Spec files

- Frontmatter must validate against the matching schema in `design-library/schemas/`.
- Body sections (in order): `## Visual description`, `## When to use / when not`,
  `## Section composition` (ordering + required/optional narrative), `## Synthesis decisions`,
  `## Source gallery` (source refs with page pointers).
- Every spec keeps `status`: `usable` (confidence ≥ 0.70), `review-required`, or `deprecated`.
  Deprecated specs stay in place with a pointer to their replacement — IDs are never reused.

## Levels and their homes

| Level | Content | Home |
|---|---|---|
| 1 | Shared tokens (cross-deck signals) | `shared-tokens/` — one doc per domain (colors, typography, spacing, iconography, charts) |
| 2 | Slide archetype overview: definition, learned section composition stats, family list | `archetypes/<archetype>/README.md` |
| 3 | Section archetype library: purpose, treatments per family, linked blocks | `sections/<archetype>.md` |
| 4 | Family specs (the full PRD §15 design specs) | `families/<archetype>--<family>.md` |
| 5 | Block schemas | `blocks/` |

Brand/institution styles are **family-level `token_overrides`** referencing shared-token IDs —
never forked token sets.

## Incremental learning (FR-10)

Adding a new source deck touches, in order: manifest → observations → (possible) new candidate
archetypes/families → spec merges or new variants → index rebuild. Merging evidence into an
existing spec requires: append the new `source_references`, re-evaluate confidence, and note
the merge under `## Synthesis decisions`. Conflicts between decks are orchestrator-only calls.

## Retrieval contract (FR-9/9A)

Retrieval responses always contain ≥ 1 candidate (or an explicit gap statement) and, per
candidate: `spec_id`, slide-archetype fit, section-structure fit (matched / missing / extra
sections vs. the request), confidence, warnings. Retrieval never returns a single "chosen"
design — choice belongs to the downstream orchestrator.
