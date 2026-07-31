# Retrieval Fit-Scoring Rules — v1

Contract for `retrieve-design-options` (implemented as a skill in Phase 6). Defines how
candidates are found and scored at both levels (FR-9A). The downstream orchestrator always
makes the final choice; retrieval only ranks and explains (FR-9, PRD §21).

## Request shape

A retrieval request carries:
- `slide_intent` — target slide archetype (or free-text purpose mapped to one via the taxonomy)
- `sections_wanted[]` — section archetypes the content brief implies (optional)
- `content_profile` — volumes/shapes: number of stats, options, phases; chart data present?
- `register` — bookend | content | appendix (default: content)
- `style_hints` — optional family/brand preferences

## Candidate generation

1. Exact slide-archetype match via `indexes/by-archetype.json` → all its family specs.
2. Secondary-archetype matches (specs whose source slides carried the intent as
   `secondary_archetype`) → included, marked `match_basis: secondary`.
3. **Section composition fallback** (FR-5A): when < 2 usable full-slide candidates exist,
   assemble composition candidates from `indexes/by-section.json`: for each wanted section,
   the best-evidenced section treatments + linked blocks. Marked `match_basis: composed`.

## Scoring (per candidate)

**Slide-level fit (0-1)** = weighted mean of:
- archetype match: primary 1.0 / secondary 0.7 / composed 0.4 (weight 3)
- spec confidence (weight 2)
- register match (weight 1)
- style/brand-hint match against family `token_overrides` (weight 1)

**Section-level fit (0-1)**: against `sections_wanted` (or the archetype's required sections
when unspecified):
- coverage = |wanted ∩ spec sections| / |wanted|
- required-integrity = share of the spec's own required sections satisfiable by the brief
- content-fit = penalty for violating `content_fit_rules` (e.g. 6 options into a 3-option
  layout) — each violation −0.15, floor 0.
- Report per-section detail: `matched[]`, `missing[]`, `extra_required[]`.

**Overall** = 0.6 × slide-fit + 0.4 × section-fit. Never auto-select: return the top ≤ 5 with
scores, never fewer than 2 when the library has ≥ 2 candidates of any basis.

## Mandatory warnings on every response

- `review-required` status or confidence < 0.70 on any returned spec
- single-source specs (thin evidence)
- brand-scoped `token_overrides` (competition/client palettes that likely must be replaced)
- register mismatch (e.g. asking for appendix treatment on a body slide)
- known anti-patterns triggered by the brief (e.g. per-slide re-coloring of one framework)

## Gap statement

When no candidate reaches overall 0.4, return an explicit gap: nearest archetypes, the
weak-archetype list from `library-index.json`, and the FR-10 suggestion to add sample decks
covering the intent.
