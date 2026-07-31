# Checkpoint 1 — Manifest Review (2026-07-15)

Status: **resolved by owner (2026-07-15)** — see addendum at the bottom. Cleared for Phase 3.
Checklist reference: [docs/review-checklist.md](../../docs/review-checklist.md) §Checkpoint 1.

## Corpus change since planning

The plan (2026-07-15, same day) inventoried **24 files**. At ingestion time the source folder
contained **9 files**: the owner removed the zero-byte Accenture PDFs, the duplicate Publicis
decks, all problem-statement PDFs, and several decks (Diageo, HUL LIME, Lime 13 Battlestars,
Kotak screening round + problem statements, Marico campus round + problem statement, Flipkart
problem statement, one Publicis deck). This resolves plan §9 questions 2-4: the corpus is now
**solution decks only**; the `brand-exemplar` source class is currently unused (kept in the
schema for future sources).

## Inventory (all `status: ready`, all `solution-deck` / priority high)

| source_id | Type | Pages | Size |
|---|---|---:|---:|
| src.accenture-b-school-challenge-national-finalist | pdf | 6 | 3.0 MB |
| src.amazon-advertising-smart-challenge-national-winner | pdf | 14 | 1.9 MB |
| src.asian-paints-screening-round | pptx → pdf | 5 | 2.8 MB |
| src.flipkart-solution | pdf | 12 | 1.0 MB |
| src.itc-team-zeta-bugs-nitie-mumbai-3 | pptx → pdf | 15 | 10.5 MB |
| src.kotak-national-finale-presentation | pdf | 15 | 1.2 MB |
| src.loreal-sustainability-challenge-national-semi-finalist | pdf | 2 | 0.5 MB |
| src.marico-national-semi-finals-presentation | pdf | 21 | 10.2 MB |
| src.myntra-stylbiz-national-semi-finalist | pdf | 9 | 2.6 MB |
| **Total** | | **99** | |

- Both PPTX files converted to PDF via PowerPoint COM (`source-materials/converted/`).
- All 9 manifests validate against `manifest.schema.json` (0 failures).
- No duplicate hashes, no unreadable files, no exclusions.

## Items needing owner attention

1. **Loreal deck is only 2 pages** — plausible for a screening one-pager but worth confirming
   it isn't truncated. If a fuller version exists, drop it in and re-run
   `python workflows/ingestion/build_manifests.py`.
2. **Removed decks**: confirm the 15 removed files are gone intentionally and permanently. If
   any return (e.g. Diageo, HUL), ingestion is a re-run of the two scripts in
   `workflows/ingestion/`.
3. **Auto-derived source_ids** come from filenames (e.g. `src.itc-team-zeta-bugs-nitie-mumbai-3`);
   rename now if you want cleaner IDs — they become immutable once observations reference them.
4. **Corpus size vs taxonomy**: 99 pages across 9 decks is enough for a useful v1 library but
   some archetypes will inevitably be weak (0-1 examples). The Phase 7 gap report will list
   them; adding more decks later is a supported incremental path (FR-10).

## Addendum — owner resolutions (2026-07-15)

1. **Removed decks**: intentional — the removed files did not match the design style targeted
   for learning. Corpus is final at 9 solution decks.
2. **L'Oreal 2-pager**: not truncated — an intentional summary-format presentation. Treated as
   a distinct density/format exemplar (noted in its manifest).
3. **Renames**: owner renamed sources to `Test1.pdf` … `Test9.pdf`. Ingestion re-run:
   source_ids are now `src.test1` … `src.test9`; PPTX (`Test3`, `Test5`) reconverted.
   Provenance (company, competition, former filename) is preserved in
   `source-materials/manifests/_source-metadata.yaml`, keyed by sha256 so it survives future
   renames and is merged into manifests automatically by `build_manifests.py`.

Current mapping: test1=Accenture · test2=Amazon · test3=Asian Paints (pptx) · test4=Flipkart ·
test5=ITC (pptx) · test6=Kotak · test7=L'Oreal (2-page summary) · test8=Marico · test9=Myntra.
All 9 manifests re-validated against the schema: 0 failures. Totals unchanged: 99 pages ready.

## What Phase 3 will do once approved

`slide-classifier` (Haiku) runs over all 99 pages in ≤20-page batches → per-page observation
stubs with archetype + confidence + coarse sections → escalation ladder (Sonnet, then
orchestrator) → Checkpoint 2 (classification review).
