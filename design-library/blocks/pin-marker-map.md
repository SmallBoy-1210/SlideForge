---
block_id: blk.pin-marker-map.001
provenance: corpus
block_name: Pin-marker geographic map
block_purpose: Show a spatial network or distribution — a country/region outline with
  colored, often numbered, location pins and a category legend.
typical_section_archetypes:
- chart-zone
- framework-diagram-zone
- evidence-block
anatomy:
- geographic outline (India in all observed cases) as the base
- colored pin/dot markers, one color per facility/category type; optionally numbered
- swatch legend mapping colors to categories
- optional numbered-location index table beside the map
content_slots:
- slot_id: base-map
  content_type: image-or-shape
  constraints: region outline; light neutral fill
  required: true
- slot_id: markers
  content_type: data-points
  constraints: color per category; ≤ 6 categories
  required: true
- slot_id: legend
  content_type: short-label
  constraints: one entry per marker color
  required: true
visual_rules:
- Reused verbatim within decks for as-is vs to-be network states (test8 p4 vs p19)
  — pairing current/future views is the block's natural use.
- Heatmap fills (green-yellow-red) substitute for pins when showing continuous demand
  (test5 p2/p14).
variants:
- facility-network pins + legend (test5, test8)
- demand heatmap overlay (test5)
- user-penetration choropleth (test6 p11)
source_references:
- source_id: src.strategy-renew-relead-8-0
  pages:
  - 10
  - 18
  - 23
- source_id: src.strategy-ab-inbev
  pages:
  - 5
  - 6
- source_id: src.strategy-avalon-suntzu
  pages:
  - 6
  - 7
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 3
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 2
- source_id: src.strategy-accenture-b-school-challenge-2023
  pages:
  - 2
- source_id: src.strategy-lodha
  pages:
  - 2
confidence: 0.78
confidence_basis: 5 independent voices (mean 0.78, +0.00)
corpus_evidence:
  occurrences: 12
  decks: 7
  voices: 5
  attaches_to_sections:
    evidence-block: 5
    framework-diagram-zone: 4
    chart-zone: 3
  parent_archetypes:
    appendix: 3
    diagnosis: 2
    research-methodology: 1
    market-sizing: 1
    solution-overview: 1
---

# Block: pin-marker-map

Supply-chain and market-entry cases lean on this block heavily. Generation note: build as
editable shapes over a map image; never flatten pins into the base image.
