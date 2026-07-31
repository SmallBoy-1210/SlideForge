# Checkpoint 2 — Classification Review (2026-07-15)

Status: **approved by owner (2026-07-15)** — Phase 4 cleared. Owner note: corpus is final for
v1; more sample decks will be added in the future (weak archetypes to be revisited then).
Checklist reference: [docs/review-checklist.md](../../docs/review-checklist.md) §Checkpoint 2.

## Headline numbers

| Metric | Value | Target |
|---|---|---|
| Pages classified (non-`unclassified`) | **99 / 99 (100%)** | ≥ 90% |
| Schema-valid records | 99 / 99 | 100% |
| Mean confidence | 0.848 | — |
| Pages below 0.70 after full ladder | **0** (min 0.70) | 0 |
| Hybrids with `secondary_archetype` recorded | 29 | all hybrids |
| Unresolved `candidate:` proposals | **0** (5 raised → all adjudicated) | 0 |

## How the ladder ran

1. **Pass 1 (Haiku)**: 9 classifier agents, one per source. Mid-run discovery: this
   environment cannot render PDFs via the Read tool, so pass 1 was largely text-based.
2. **Visual verification (Haiku, all 99 pages)**: all pages rendered to 150-dpi PNGs
   (`workflows/ingestion/render_pages.py`); every record re-verified against the visuals and
   `coarse_sections` rewritten with canonical positions. Outcomes: 4 archetype flips
   (test3 p1, test3 p5, test6 p8, test6 p11→interim, test8 p19), one 0.45→0.82 rescue
   (test5 p14 — a heat map invisible to text extraction), deck-navigation tabs discovered
   across sources, 13 mechanical YAML defects fixed.
3. **Pass 2 (Sonnet)**: 3 residual sub-0.70 pages re-classified — all now ≥ 0.70.
4. **Orchestrator**: adjudicated all 5 candidate proposals after personally inspecting the
   renders (test3 p5, test9 p9, test7 p1, test7 p2).

## Taxonomy changes (orchestrator rulings)

Promoted to canonical, with provenance recorded in the taxonomy docs:

- **Slide archetype `reference-list`** — bibliography/source-directory slides (test3 p5).
- **Section `reference-list`** — source/link list as body content (absorbs test9's
  `reference-link-list`).
- **Section `product-mockup`** — device/app-UI mockup zones with callouts (test7 p2, test9).
- **Section `hero-visual`** — decorative hero image/illustration zones (test7 p1, test3 p1).
- **Section `team-attribution`** — plain-text team/institution lines, no portraits (test7 p1).

Rejected/withdrawn: `candidate:fitness-landscape-analysis` (test6 p11 — visual showed
standard adjacent-market sizing; now `market-sizing` 0.74).

## Archetype distribution (99 pages)

appendix 23 · solution-overview 11 · comparison 9 · title 7 · financial-projection 6 ·
conclusion 6 · implementation 6 · research-methodology 6 · process 5 · go-to-market 4 ·
market-sizing 3 · customer-persona 2 · competitive-landscape 2 · diagnosis 2 ·
recommendation 2 · roadmap 1 · problem-framing 1 · reference-list 1 · team-intro 1 ·
executive-summary 1

## Items for owner attention

1. **Weak archetypes** (0–1 primary examples): `agenda`, `timeline`, `org-structure`,
   `kpi-dashboard`, `financial-waterfall`, `quote-callout`, `risk-mitigation`, `roadmap`,
   `problem-framing`, `executive-summary`, `team-intro`, `reference-list` have thin or no
   slide-level evidence. Several appear as *secondary* archetypes or sections (e.g.
   risk-mitigation boxes inside other slides), so section-level learning still captures them.
   Expect the Phase 7 gap report to recommend more sample decks for these.
3. **Appendix skew**: 23/99 pages are appendix — expected for competition decks (dense backup).
   Appendix pages still carry full section labels, so they contribute section/block learning
   even though the `appendix` slide archetype itself is design-light.
2. **Solution-overview is the modal content archetype** (11 + 6 more as secondary) — v1
   family synthesis will be richest there.

## What Phase 4 will do once approved

`section-extractor` (Sonnet) upgrades all 99 records to full observation records (per-zone
section entries with visual weight, geometry, block candidates, token readings);
`token-extractor` (Sonnet) writes one `_deck-tokens.yaml` per source; `spec-validator` gates
every batch. Then Phase 5 synthesis (orchestrator-led) builds the library.
