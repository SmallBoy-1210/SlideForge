---
block_id: blk.appendix-badge.001
provenance: corpus
block_name: Appendix badge / annex marker
block_purpose: Mark backup material — a small fixed-position badge or tag identifying
  a slide as appendix content, or cross-referencing to it.
typical_section_archetypes:
- deck-navigation-tab
- annex-reference-tag
anatomy:
- small rounded-rect badge, often dashed-outline, in a fixed corner (usually top-left)
- 'short label: ''Appendix'' / ''Annexure'' / ''refer annexure N'''
content_slots:
- slot_id: label
  content_type: short-label
  constraints: 1-3 words, identical across all appendix pages
  required: true
- slot_id: target
  content_type: short-label
  constraints: annex number/name for cross-reference variant
  required: false
visual_rules:
- Identical wording, position, and style on every appendix page — its value is repetition
  (test2 keeps it across 7 visually unrelated pages).
variants:
- dashed navy corner badge on appendix pages (test2 pp8-14)
- italic red corner cross-reference tag on body slides pointing TO the annex (test6
  pp2-4 — the annex-reference-tag section archetype)
- footnote-style '*refer to annexure' markers (test4)
source_references:
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 9
  - 10
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 13
- source_id: src.strategy-ab-inbev
  pages:
  - 12
confidence: 0.83
confidence_basis: 3 independent voices (mean 0.83, +0.00)
corpus_evidence:
  occurrences: 6
  decks: 3
  voices: 3
  attaches_to_sections:
    evidence-block: 3
    annex-reference-tag: 2
    candidate:annex-reference-tag: 1
  parent_archetypes:
    solution-overview: 3
    comparison: 1
    reference-list: 1
    conclusion: 1
---

# Block: appendix-badge

The one design device that survives into appendix registers. Marker (on appendix pages) and
cross-reference (on body pages) are two directions of the same convention.
