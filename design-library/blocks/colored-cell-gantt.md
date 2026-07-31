---
block_id: blk.colored-cell-gantt.001
provenance: corpus
block_name: Colored-cell Gantt table
block_purpose: Communicate an implementation schedule as a table whose cells are shaded
  per phase — a native-table Gantt substitute that stays fully editable.
typical_section_archetypes:
- timeline-band
- phase-row
- workstream-lane
anatomy:
- 'table grid: task/workstream rows x time-period columns'
- contiguous cell runs shaded with a pastel fill per task/phase
- bold header row for time periods; left column for task names
content_slots:
- slot_id: tasks
  content_type: short-label
  constraints: 4-10 rows
  required: true
- slot_id: periods
  content_type: short-label
  constraints: weeks/months/quarters as columns
  required: true
- slot_id: phase-fills
  content_type: data-points
  constraints: one pastel per phase; consistent across mirrored tables
  required: true
visual_rules:
- Pastel phase palette must stay consistent when the block repeats (test4 keeps it
  across two mirrored Gantts).
- No native Gantt chart objects observed anywhere in the corpus — the table idiom
  IS the convention.
variants:
- mirrored twin Gantts for two workstreams (test4 p9)
- phase-rail x column matrix hybrid (test2 p5 media plan)
source_references:
- source_id: src.strategy-ab-inbev
  pages:
  - 7
  - 10
- source_id: src.strategy-lodha
  pages:
  - 9
  - 13
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 11
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 11
- source_id: src.strategy-asianpaintschainreaction
  pages:
  - 7
- source_id: src.strategy-bcg-redeisign
  pages:
  - 3
- source_id: src.strategy-ey-quest
  pages:
  - 11
- source_id: src.strategy-sunpharma
  pages:
  - 10
confidence: 0.9
confidence_basis: 7 independent voices (mean 0.86, +0.04)
corpus_evidence:
  occurrences: 10
  decks: 8
  voices: 7
  attaches_to_sections:
    workstream-lane: 5
    timeline-band: 5
  parent_archetypes:
    implementation: 6
    go-to-market: 2
    solution-overview: 1
    recommendation: 1
---

# Block: colored-cell-gantt

Two-deck evidence — review-required, but the pattern is the corpus's only schedule
visualization and matches the editable-output bias exactly.
