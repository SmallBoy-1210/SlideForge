---
block_id: blk.stat-ring-badge.001
provenance: corpus
block_name: Stat ring/circle badge
block_purpose: Present a single headline figure as a chart substitute — bold numeral
  inside or beside a ring/circle, with a short caption.
typical_section_archetypes:
- stat-cluster
- evidence-block
- kpi-dashboard-zones
anatomy:
- circular or ring outline (brand or accent colored)
- oversized bold numeral (percentage, count, currency) centered
- 1-2 line caption above/below in small regular text
content_slots:
- slot_id: value
  content_type: number
  constraints: ≤ 5 characters incl. unit symbol; bold
  required: true
- slot_id: caption
  content_type: short-label
  constraints: max ~8 words
  required: true
- slot_id: icon
  content_type: icon
  constraints: optional, inside or above the ring
  required: false
visual_rules:
- Almost always deployed in rows/clusters of 2-5 parallel badges, one accent color
  per badge or one shared color.
- Functions as the corpus's default replacement for a chart when there is one number
  per idea (see tok.charts).
variants:
- ring outline + external caption (test4, test7 value-chain sequence)
- filled circle 'stat bubble' (test9)
- colored-outline ellipse around big numeral (test1)
- donut with center total callout — the data-bearing cousin (test5)
source_references:
- source_id: src.strategy-sunpharma
  pages:
  - 2
  - 3
  - 9
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 3
  - 8
- source_id: src.strategy-bcg-redeisign
  pages:
  - 2
  - 4
- source_id: src.strategy-flipkart-wired-7-0-hr-track
  pages:
  - 2
  - 9
- source_id: src.strategy-kotak
  pages:
  - 2
  - 3
- source_id: src.others-renew
  pages:
  - 7
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 8
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 5
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 6
- source_id: src.strategy-binance
  pages:
  - 7
- source_id: src.strategy-renew-relead-8-0
  pages:
  - 14
- source_id: src.strategy-sparsh-iimb-submission
  pages:
  - 7
- source_id: src.strategy-tatasteel
  pages:
  - 3
- source_id: src.strategy-vodafone-2020
  pages:
  - 3
confidence: 0.91
confidence_basis: 13 independent voices (mean 0.84, +0.07)
corpus_evidence:
  occurrences: 22
  decks: 15
  voices: 13
  attaches_to_sections:
    stat-cluster: 11
    evidence-block: 4
    framework-diagram-zone: 3
    chart-zone: 3
    annotation-layer: 1
  parent_archetypes:
    diagnosis: 10
    recommendation: 4
    financial-projection: 2
    solution-overview: 1
    kpi-dashboard: 1
---

# Block: stat-ring-badge

Five decks use some circular big-number badge as their primary stat device. Constraint that
matters for content-fit: the value must stay short enough to remain oversized — long figures
break the block.
