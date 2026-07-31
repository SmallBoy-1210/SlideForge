# Worked Retrieval Example — "recommendation" brief (Phase 7 validation, 2026-07-17)

**Brief (as a downstream orchestrator would send it):** "A slide recommending one of three
delivery-network options, with the rationale, supporting cost evidence, and next steps."

**Parsed request** (per `workflows/retrieval/fit-scoring.md`):
- slide_intent: `recommendation` · register: content
- sections_wanted: `recommendation-panel`, `supporting-rationale`, `evidence-block`,
  `next-step-callout`
- content_profile: 3 options, cost figures present, next-step list

## Candidates returned (ranked)

### 1. `spec.recommendation.scenario-results-chassis.001` — overall 0.72
[families/recommendation--scenario-results-chassis.md](../design-library/families/recommendation--scenario-results-chassis.md)
- slide-fit 0.83 (primary archetype; confidence 0.65; register ✓) · section-fit 0.56
- sections: **matched** recommendation-panel, evidence-block, supporting-rationale ·
  **missing** next-step-callout · extra_required: scenario comparison table
- fit notes: purpose-built for exactly this "compare scenarios → recommend" argument; its
  comparison table wants your 3 options as columns/rows. No next-step zone — add one from
  the section library (next-step-callout, 0.40 evidence) or fold next steps into the panel.
- ⚠ review-required (0.65) · single-source (src.test5) · OPEN sub-treatment split (p8 vs
  p11 chassis density) · chassis colors are that deck's template, replace via token_overrides.

### 2. `spec.comparison.quadrant-scenario-chassis.001` — overall 0.61 (match_basis: secondary)
- slide-fit 0.66 (secondary: its source slides carry `recommendation` as secondary) ·
  section-fit 0.54
- fit notes: same source chassis as #1 but framed as evaluation, not verdict — use when the
  slide should weigh options and let the verdict live elsewhere.
- ⚠ review-required (0.69) · single-source · same brand-token caveat.

### 3. Composed candidate — overall 0.49 (match_basis: composed)
- recipe from `by-section.json`: `key-message-banner` (0.85) + `option-column` treatment via
  `blk.insight-card.001` grid (0.80) + `recommendation-panel` (0.65) +
  `blk.stat-ring-badge.001` cost stats (0.85) + `next-step-callout` (0.40)
- fit notes: highest section coverage (4/4) but no observed full-slide precedent — layout
  composition is on you. Use if the two chassis candidates' single-deck styling is
  unacceptable.
- ⚠ composed candidates carry no slide-level replication rules; validate density against
  tok.spacing (containment over whitespace; 5-9 zones typical for dense content slides).

## Gap note

`recommendation` is a **weak archetype** (1 family, 0 usable). `next-step-callout` has
single-occurrence evidence corpus-wide. Adding sample decks with strong recommendation
closers would materially improve this retrieval (FR-10).

**The choice among these candidates belongs to the requesting project's orchestrator.**

---
*Validation outcome: primary, secondary, and composed paths all produced candidates; scoring,
warnings, and the gap statement behaved per contract. Retrieval test PASSED.*
