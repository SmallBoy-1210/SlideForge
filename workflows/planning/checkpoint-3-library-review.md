# Checkpoint 3 — Library Review (2026-07-17)

Status: **approved by owner (2026-07-17)** — Phase 6 cleared and executed.
Checklist reference: [docs/review-checklist.md](../../docs/review-checklist.md) §Checkpoint 3.
Orchestrator rulings on every synthesis conflict: [synthesis-decisions.md](synthesis-decisions.md).

## What the library now contains

| Level | Content | Count | Where |
|---|---|---|---|
| 1 | Shared token docs (colors, typography, spacing, iconography, charts) | 5 | `design-library/shared-tokens/` |
| 2 | Archetype READMEs (families + learned section composition) | 20 | `design-library/archetypes/<slug>/` |
| 3 | Section-archetype library entries | 29 | `design-library/sections/` |
| 4 | Family specs (full PRD §15 frontmatter, schema-validated) | 58 | `design-library/families/` |
| 5 | Block schemas | 12 | `design-library/blocks/` |
| — | Indexes (by-archetype/family/section/source + master) | 5 | `design-library/indexes/` |
| — | Retrieval fit-scoring contract | 1 | `workflows/retrieval/fit-scoring.md` |

All 58 family specs and 12 blocks validate against the JSON schemas (0 failures,
0 cross-reference integrity issues in `library-index.json`).

## Reading the honesty of the numbers

- **3 usable family specs** (≥ 0.70): `appendix--branded-section-divider` (0.78),
  `appendix--native-styled-data-table` (0.78), `solution-overview--idea-pitch-cost-benefit`
  (0.78). **55 are review-required** — the strict single-source cap (≤ 0.69) applied to a
  9-deck corpus where nearly every deck carries its own competition/client brand. This is
  the rubric working as designed, not a failure: the specs are fully usable as *candidates*
  (retrieval always exposes status + warnings), and confidence rises automatically as new
  decks corroborate treatments (FR-10 merge path).
- **Section library is the strong layer**: 12 of 29 section archetypes at 0.85 (up to 64
  occurrences across 8-9 decks). Cross-deck section evidence is much denser than full-slide
  evidence — exactly why FR-5A's composition fallback exists.
- **Blocks**: 6 of 12 at ≥ 0.75 with multi-deck evidence (dual-logo-header,
  split-band-bookend, section-header-chip, stat-ring-badge, insight-card, icon-label-list).
- **19 weak archetypes** (< 2 usable specs) — full list in `library-index.json`. Never
  observed at all: `agenda` (secondary-only), `timeline`, `org-structure`, `kpi-dashboard`
  (secondary-only), `financial-waterfall`, `quote-callout`. These need future sample decks.

## Notable rulings you may want to eyeball (details in synthesis-decisions.md)

1. Two classification corrections applied post-hoc: test5 p1 gained `agenda` as secondary;
   test1 p6 gained `executive-summary` as secondary.
2. `risk-mitigation-box` was broadened (caveat lists without mitigations) instead of
   promoting a new archetype from one occurrence.
3. The appendix "pasted-asset-dump" family deliberately spans 5 sub-treatments at 0.55 —
   splits deferred until corroborated.
4. A possible author-level template signature (JBIMS team across two competitions) was
   noted but not merged.

## Cost/quality notes for the record

- The corpus's per-deck branding means most *color* intelligence lives in family
  `token_overrides`, not shared tokens — as predicted at planning. The shared layer captures
  usage patterns (chrome vs. data color, tri-register structure, chart+takeaway pairing),
  which generalize well.
- Two-level linkage is complete: every family spec carries per-zone section entries; every
  section entry links back to specs and blocks via `by-section.json`.

## What Phase 6 will do once approved

Implement the four skills against the now-stable structure — `learn-slide-design`,
`build-design-library`, `retrieve-design-options` (per `workflows/retrieval/fit-scoring.md`),
`generate-slide-from-spec` (per the four output contracts) — plus commands (`learn-design`,
`build-library`, `retrieve-design`, `make-slide`, `ingest-samples`, `rebuild-index`). Then
Phase 7 validation: retrieval tests, a generation dry run, and the formal gap report.
