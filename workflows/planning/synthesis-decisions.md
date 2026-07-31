# Orchestrator Synthesis Decisions — Phase 5 (2026-07-17)

Rulings on every OPEN item raised by the family-synthesizer drafts. Per
[docs/library-conventions.md](../../docs/library-conventions.md), decisions that override or
resolve raw evidence are recorded here and referenced from the specs.

## Taxonomy / classification rulings

1. **test5 p001 (title vs agenda)** — the embedded "Contents" box is a real `agenda` signal
   the classifier missed. Ruling: primary stays `title` (the page's dominant purpose is deck
   opener), `secondary_archetype: agenda` added to the observation. `agenda` remains
   evidence-thin (secondary only) in the gap report.
2. **test1 p006 (conclusion vs executive-summary)** — explicit "Conclusion:" label + closing
   position keep primary `conclusion`; `secondary_archetype: executive-summary` added for its
   dense recap composition.
3. **`candidate:annex-reference-tag`** — promoted (2026-07-15) as `annex-reference-tag`;
   drafts normalized.
4. **`candidate:caveats-list`** — not promoted; `risk-mitigation-box` definition broadened
   instead; drafts normalized.

## Family-structure rulings

5. **solution-overview idea-pitch central zone** (table on p2 vs mockup on p5/p7) — ONE
   family with a flexible central-evidence slot (mockup default, comparison-table variant).
   No split: chrome, cost/benefit footer, and composition are otherwise identical.
6. **comparison insight-card-grid (test8 p14/p16 provenance)** — side with the deck-token
   reading: body content is pasted external-tool material. Confidence stays 0.62; spec's
   evidence note stands. The per-slide records' silence on quality_flags is the weaker signal
   (token extractor examined typography specifically).
7. **appendix pasted-asset-dump split proposal** — keep unified as one "treatment mode"
   family at 0.55 for v1; the five sub-treatments remain documented inside the spec. Splits
   can be promoted later when new decks corroborate specific sub-modes (FR-10).
8. **test8 p019 placement** — stays in `appendix--native-styled-data-table` (direct
   inspection + blk.pin-marker-map linkage beat the sibling record's family_hints).
9. **financial-projection unit-economics-policy-hybrid (test1 p5)** — stays under
   financial-projection (primary), cross-referenced from the recommendation archetype README.
10. **customer-persona split** (test2 vs test8) — approved as drafted: two families; the
    shared "dense dashboard" register is not enough to merge structurally different chassis.
11. **process device-mockup-arrow-chain** — ONE family with two documented sub-treatments;
    the section-label disagreement (implementation-step vs product-mockup) resolves to
    `product-mockup` as the zone archetype (the steps are screens), with implementation-step
    reserved for non-mockup step sequences.
12. **research-methodology nav-tab-pill-chassis p4 sub-mode** — no split; p4 documented as
    the "formula-dense" variant of the chassis family.
13. **JBIMS cross-competition template similarity** (test6 vs test8 financial families) —
    noted as a possible author-level style; NOT merged (different competitions, different
    chrome). Revisit if a third JBIMS deck arrives.

## Confidence policy confirmations

- All single-source families stay capped ≤ 0.69 (review-required) — 9-deck corpus makes this
  the honest majority outcome: 52 of 58 families are review-required; 6 are usable
  (appendix--branded-section-divider 0.78, appendix--native-styled-data-table 0.78,
  solution-overview--idea-pitch-cost-benefit 0.78, and the remaining ≥0.70 clusters per index).
- Promotion path: new corroborating decks raise confidence via merge (FR-10), never manual
  bumps without evidence.

## Promotion

All 58 drafts promoted from `families/_drafts/` to `design-library/families/` on 2026-07-17
with statuses as drafted. Checkpoint 3 review (owner) covers the promoted set.
