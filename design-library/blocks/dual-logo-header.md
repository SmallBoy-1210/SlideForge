---
block_id: blk.dual-logo-header.001
provenance: corpus
block_name: Dual-logo header lockup
block_purpose: Brand a competition-submission slide with institution + sponsor/competition
  identity in fixed corner positions.
typical_section_archetypes:
- logo-strip
anatomy:
- institution logo/crest anchored to one top corner (usually top-left)
- sponsor/competition wordmark anchored to the opposite top corner
- optional thin header band or rule containing both
content_slots:
- slot_id: institution-logo
  content_type: image
  constraints: small scale; native branding untouched
  required: true
- slot_id: sponsor-logo
  content_type: image
  constraints: small scale; native branding untouched
  required: true
- slot_id: program-badge
  content_type: image
  constraints: optional third mark (program/event badge)
  required: false
visual_rules:
- Positions are pixel-stable across every slide that carries the block — it is deck
  chrome, not content.
- In several decks the block appears only on bookend slides (test8), in others on
  every content slide (test3, test4-footer variant).
variants:
- corner pair (test2, test5, test6, test8)
- 'footer-strip lockup (test4: orange footer + logo cluster bottom-right)'
- 'tri-logo band (test6: crest + competition mark + sponsor in a bordered header band)'
source_references:
- source_id: src.strategy-ey-quest
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 1
  - 12
  - 13
  - 14
  - 15
  - 16
- source_id: src.strategy-ashok-leyland
  pages:
  - 1
  - 2
  - 4
  - 5
  - 6
  - 7
- source_id: src.others-renew
  pages:
  - 1
  - 2
  - 3
  - 4
  - 5
  - 6
- source_id: src.prod-analytics-xlri-chi-square-tata-iq-analytics-2024
  pages:
  - 1
  - 2
  - 3
  - 4
  - 5
  - 6
- source_id: src.marketing-drl-ac-dc
  pages:
  - 1
  - 2
  - 3
  - 4
  - 5
  - 6
- source_id: src.strategy-tvs
  pages:
  - 1
  - 2
  - 3
  - 4
  - 5
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 1
  - 13
  - 14
  - 15
- source_id: src.prod-analytics-winzo-boss-2024
  pages:
  - 1
  - 7
- source_id: src.strategy-avalon-suntzu
  pages:
  - 1
  - 17
- source_id: src.strategy-rb-submission
  pages:
  - 1
  - 7
- source_id: src.others-rb-global-challenge
  pages:
  - 17
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 1
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 1
confidence: 0.94
confidence_basis: 15 independent voices (mean 0.87, +0.07)
corpus_evidence:
  occurrences: 91
  decks: 19
  voices: 15
  attaches_to_sections:
    logo-strip: 59
    team-attribution: 12
    slide-title: 11
    deck-navigation-tab: 9
  parent_archetypes:
    title: 19
    diagnosis: 12
    conclusion: 7
    ui-wireframe: 6
    appendix: 6
---

# Block: dual-logo-header

The most reliable piece of competition-deck furniture in the corpus: 7 of 9 decks carry a
fixed institution+sponsor logo lockup. Downstream generation should treat placement scope
(bookends-only vs. every slide) as a family-level decision and never restyle the logos.
