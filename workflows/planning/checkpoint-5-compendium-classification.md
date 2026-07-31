# Checkpoint 5 — Compendium Classification Review (2026-07-26)

**Status:** awaiting owner review.
**Scope:** pass-1 slide-archetype classification of the 86-deck compendium corpus, on top of the
existing 9-deck v1 corpus. Prepared per checkpoint-4 §6.3 (rank is not a signal).

---

## 1. Coverage

| | Decks | Pages |
|---|---|---|
| v1 corpus | 9 | 99 |
| Compendium | 85 ready | 917 |
| **Total classified** | **94** | **1015 / 1016 (99.9%)** |

- Schema validation: **0 failures** across all records.
- Unparseable records: **0**.
- 1 duplicate deck excluded at manifest stage (byte-identical to another file).

**Corpus is now ~10× its v1 size.**

## 2. The weak-archetype gap is largely closed

This was the stated reason for expanding the corpus (checkpoint-2 era finding: several
archetypes had 0–1 examples, capping their confidence permanently). Result:

| Archetype | v1 examples | Compendium examples |
|---|---|---|
| `roadmap` | 1 | 19 |
| `reference-list` | 1 | 19 |
| `problem-framing` | 1 | 18 |
| `risk-mitigation` | **0** | 15 |
| `executive-summary` | 1 | 13 |
| `kpi-dashboard` | **0** | 11 |
| `team-intro` | 1 | 10 |
| `agenda` | **0** | 4 |
| `timeline` | **0** | 1 |
| `financial-waterfall` | **0** | 1 |

Eight of ten weak archetypes now have enough occurrences to support a real family spec rather
than a single-source one capped at ≤0.69. `timeline` and `financial-waterfall` remain thin.

Overall distribution is dominated, as expected for case-competition decks, by
`solution-overview` (119), `diagnosis` (103), `recommendation` (92), `appendix` (87).

## 3. Rulings required — new archetypes

The taxonomy is open: classifiers propose `candidate:`, only the orchestrator promotes
(CLAUDE.md). Two proposals cleared the bar of independent multi-deck convergence.

### 3a. `section-divider` — recommend promotion
**8 pages across 4 decks**, proposed independently by 4 different classifier runs.
Sparse title-only slides marking a section boundary ("INDUSTRY OVERVIEW", "BUSINESS MODEL",
"Q&A with the Jury"). Currently scoring 0.25–0.65 *because nothing fits* — the low confidence
reflects a taxonomy gap, not genuine ambiguity. Promoting it converts 8 forced misfits into
clean classifications and gives generation a real pattern (these slides have a distinct,
highly reproducible layout).

### 3b. `ui-wireframe` — recommend promotion
**9 pages across 6 decks**, all in the Prod-Analytics domain. Mobile/app mockup walkthroughs
with annotated screens and interaction flows.

⚠️ **This one nearly got lost.** Six agents coined six different slugs for it —
`ui-wireframe-prototype`, `ui-wireframe-display`, `ui-prototype-walkthrough`,
`ui-prototype-flow`, `product-mockup-specification`, `ui-wireframe`. Split six ways, every
variant looked like a 1–2 page one-off and would have been discarded as noise. Merged by
`workflows/learning/normalize_candidates.py` (naming merge only, not promotion; the original
slug is preserved in `classification.original_candidate_slug`, so it is reversible).

This also independently corroborates the Case360 finding in the case-method library: wireframes
are a near-universal deliverable in Prod-Analytics decks (`case-method/deck-blueprints.md`,
Blueprint C). Two separate evidence paths agreeing.

### 3c. `competition-brief` — recommend NOT promoting; fix the source class instead
2 pages, 1 deck. `finance-exchequer-iima-round-2-instructions` is **organizer instructions, not
a team submission** — confirmed visually. This is a source-classification error, not a slide
archetype. Action: set `source_class: brand-exemplar` in `_source-metadata.yaml` (keyed by
sha256) and exclude from synthesis.

### 3d. `solution-video-showcase` — recommend holding
1 page, 1 deck. Single occurrence; below any promotion bar. Leave as `candidate:`.

## 4. Escalation ladder — pass-2 queue

**35 pages below the 0.70 usable threshold.** Composition matters here:

| Cause | Pages | Right fix |
|---|---|---|
| No archetype fits (section-divider, ui-wireframe, competition-brief) | 20 | **Promotion, not re-classification.** A Sonnet re-run cannot fix a taxonomy gap. |
| Genuine hybrid / ambiguous purpose | 13 | Sonnet pass-2 |
| Structurally blank pages | 2 | Correctly `unclassified`; no action |

So the real Sonnet pass-2 queue is **13 pages, not 35** — provided the promotions in §3 are
approved. Doing the promotions first avoids re-running 20 pages that would come back with the
same answer.

**201 hybrid slides** carry a recorded `secondary_archetype`. That is 20% of the corpus and is
itself a finding: case-competition slides routinely serve two purposes, which the two-level
design model already anticipates (a hybrid slide is usually one slide archetype composed of
sections belonging to another).

## 5. Data-quality findings carried forward

- **Duplicate content pairs** (will double-count evidence in synthesis if not handled):
  `finance-exchequer-iima-round-1` ≡ `finance-exchequer-iima-submission`;
  `finance-idfc` ≈ `finance-idfc-submission` (first 3 pages);
  `strategy-rb` ≡ `strategy-rb-submission` (identical content, **reordered pages** — confirmed
  by the classifier, which mapped the page correspondence);
  `finance-sud-life` p004 ≡ p005 (duplicate page inside one deck);
  `strategy-ey-quest` p008 ≈ p010.
- **Blank/damaged pages:** `strategy-flipkart-wired-7-0-hr-track` p014, `others-renew` p011.

## 6. Pipeline defects found and fixed during this run

1. **All three extraction agents instructed themselves to read PDFs via the Read tool**, which
   does not work in this environment. This is the exact defect that caused v1 misclassifications;
   the agent files were never updated after that fix. Corrected in `slide-classifier.md`,
   `section-extractor.md`, `token-extractor.md` before dispatch.
2. **65 records written as unparseable YAML** — unquoted `rationale` values containing colons
   and double quotes. These fail silently and are dropped from every aggregate, so the loss is
   invisible. `fix_records.py` generalised from a v1 one-off into a real repair tool; root cause
   fixed in the agent spec and repeated in every batch prompt.
3. **259 malformed `observation_id` values** (`src.` prefix instead of `obs.`, or `-pNNN`
   instead of `.pNNN`). Deterministically derivable from file path; now canonicalised by
   `fix_records.py`.
4. **Agents falsely reporting missing files** (twice). Hence `check_coverage.py`: every number
   in this report is read from disk, not from an agent's self-report.

## 7. Decisions requested

1. Promote **`section-divider`** to the canonical taxonomy? *(recommend yes)*
2. Promote **`ui-wireframe`** to the canonical taxonomy? *(recommend yes)*
3. Reclassify `finance-exchequer-iima-round-2-instructions` as `brand-exemplar` and exclude it
   from synthesis? *(recommend yes)*
4. How should duplicate decks be handled in synthesis — collapse each pair to one source, or
   keep both and let occurrence counts reflect the repetition? *(recommend collapse: two copies
   of one team's deck is one piece of design evidence, not two)*
5. **Extraction scope.** Full per-page observation records at Sonnet across 917 new pages is the
   single largest remaining cost in the pipeline. Options:
   - **(a) Full** — every page, maximum evidence, largest spend.
   - **(b) Targeted** — prioritise pages in the previously-weak archetypes plus the diagram
     shapes the block library is thin on (2×2, pyramid, issue tree, funnel, flywheel). Closes
     the gaps the expansion was *for*, at a fraction of the cost.
   - **(c) Deck-sampled** — full extraction on a representative subset of decks per domain.
   *(recommend (b); it is an evidence-gap criterion, not a rank criterion, so it does not
   conflict with the equal-treatment rule)*
