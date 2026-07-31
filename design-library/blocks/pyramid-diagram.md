---
block_id: blk.pyramid-diagram.001
provenance: corpus
engineering_rationale: Not observed in this corpus — no source deck used a hierarchy
  pyramid (Maslow-style foundational-to-strategic stacking). Named explicitly as a
  canonical `framework-diagram-zone` shape in docs/section-archetype-taxonomy.md alongside
  funnels and Venn diagrams. Added as a reference construction because it is the funnel's
  structural mirror (same tier-taper math, reversed direction and reversed semantic
  order — base=largest/ foundational, apex=smallest/aspirational) and costs little
  to support once the funnel recipe exists. Re-evaluate once corroborated by a real
  source (FR-10).
block_name: Pyramid / hierarchy diagram
block_purpose: Show a foundational-to-aspirational hierarchy (capability stack, needs
  hierarchy, maturity levels) as tiers widening toward the base.
typical_section_archetypes:
- framework-diagram-zone
parameters:
  tier_count: 3-5
  taper_ratio: 0.55 default, applied tier-by-tier ascending (mirrors blk.funnel-diagram.001,
    inverted)
construction_notes: 'See workflows/generation/diagram-construction.md "Pyramid" recipe:
  same trapezoid-stack math as the funnel block with tier order reversed (widest at
  the base, narrowing to the apex).'
anatomy:
- N stacked trapezoid tiers, widest at the bottom narrowing toward the top apex
- one label per tier, typically foundational concepts at the base and aspirational
  ones at the apex
- optional supporting caption beside each tier
content_slots:
- slot_id: tiers
  content_type: short-label
  constraints: 3-5 tiers, ordered foundational-to-aspirational, label ≤ 4 words
  required: true
- slot_id: tier-captions
  content_type: sentence
  constraints: optional 1-line elaboration per tier
  required: false
visual_rules:
- Tier order is semantically fixed (base = foundational/prerequisite, apex = the end-state)
  — do not use for unordered categories, that's a different block.
variants: []
source_references:
- source_id: src.marketing-drl-ac-dc
  pages:
  - 2
- source_id: src.strategy-binance
  pages:
  - 3
- source_id: src.strategy-sparsh-iimb-submission
  pages:
  - 3
confidence: 0.78
confidence_basis: 3 independent voices (mean 0.78, +0.00)
corpus_evidence:
  occurrences: 3
  decks: 3
  voices: 3
  attaches_to_sections:
    framework-diagram-zone: 3
  parent_archetypes:
    executive-summary: 1
    solution-overview: 1
    diagnosis: 1
provenance_note: Authored as an engineered block with no corpus evidence; the expanded
  corpus supplies 3 decks / 3 independent voices, so it is now corpus-backed. The
  anatomy was written before that evidence existed and should be checked against it.
---

# Block: pyramid-diagram

Engineered — see `engineering_rationale`. Shares construction logic with
`blk.funnel-diagram.001` (inverted taper), so implementation cost was low even without direct
corpus grounding; confidence intentionally left unset rather than guessed.
