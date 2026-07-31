# Library Gap Report — v1 (2026-07-17)

Formal Phase 7 output (PRD Stage 8, §17 metrics). Regenerate after each new learning cycle;
machine-readable weak-archetype list lives in `design-library/indexes/library-index.json`.

## Success metrics achieved (v1, 9 decks / 99 pages)

| Metric | Value |
|---|---|
| Source slides classified into archetypes | 99/99 (100%) |
| Slides with section archetypes identified | 99/99 (432 section entries) |
| Reusable archetype specs (families) | 58 across 20 archetypes |
| Family specs ≥ 0.70 confidence | 3 (5%) — capped by single-source rule |
| Section-library entries ≥ 0.70 | 19 of 29 (66%) |
| Block schemas (≥ 0.70) | 8 of 12 |
| Retrieval test (slide + section + composed paths) | PASSED (`examples/retrieval-example-recommendation.md`) |
| Generation dry run (spec JSON + HTML preview) | PASSED (`output/dry-run-idea-pitch/`) |

## Gap tiers — what new sample decks should target

### Tier 1 — archetypes with ZERO primary observations
`timeline`, `org-structure`, `financial-waterfall`, `quote-callout`, `risk-mitigation`
(slide-level; the section exists), `agenda` and `kpi-dashboard` (secondary-only evidence).
One deck each with strong examples would seed first families.

### Tier 2 — single-observation archetypes (1 family, heavily capped)
`roadmap`, `problem-framing`, `reference-list`, `team-intro`, `executive-summary`.
Any corroborating deck lifts these toward usable.

### Tier 3 — multi-family archetypes needing cross-deck corroboration
Nearly all families are single-source. Highest-value corroborations:
- `recommendation` / `implementation` — core consulting beats with weak coverage.
- `title`/`conclusion` bookends — 2-source families exist (photo-hero pair); a third source
  could push the first bookend family past 0.70.
- Section-level thin spots: `next-step-callout` (1x), `workstream-lane` (1x),
  `quote-block` (1x), `option-column` (never labeled — comparison decks used tables/cards).

### Structural gaps (not archetype counts)
- **Action-title culture**: only test1 uses full-sentence "so-what" titles; decks from
  consulting firms (vs. student competitions) would balance the label-title skew.
- **Native charts**: 3 of 9 decks had none; chart-treatment tokens lean on 4 decks.
- **Non-16:9 canvases and non-Indian-market decks**: zero representation.

## How to close gaps
Drop new files into `Case Competition PPT/`, add provenance to
`source-materials/manifests/_source-metadata.yaml`, then `/learn-design` → `/build-library`.
Confidence lifts happen through evidence merges only (see docs/confidence-rubric.md).
