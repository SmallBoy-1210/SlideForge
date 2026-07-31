---
block_id: blk.staged-sequence-row.001
provenance: corpus
block_name: Staged sequence row
block_purpose: Lay out an ordered set of stages — phases, steps, waves, horizons —
  as a row or rail of 3-6 labelled segments carrying direction, so the reader sees
  both the sequence and its contents at once.
typical_section_archetypes:
- phase-row
- implementation-step
- workstream-lane
- timeline-band
anatomy:
- 3-6 stage segments in a row or a vertical rail, each carrying a stage name and 1-4
  supporting lines (corpus-evidenced range; see the legibility ceiling)
- 'an explicit direction signal: interlocking chevron notches, connecting arrows,
  a timeline spine, or numbered badges'
- stage headers distinguished from body content by fill or weight, commonly a section-header-chip
- optional per-stage icon, owner label, or duration/date
- optional progressive shading across the sequence (darker early to lighter late,
  or the reverse) reinforcing order
variants:
- interlocking chevrons with notched arrow edges (the corpus default for implementation-step)
- timeline spine with boxes alternating above/below or left/right as the sequence
  progresses
- numbered circular badges opening each stage — see the numbered-step-badge convention,
  18 confirming decks
- green circular checkmarks instead of numerals, with dashed dividers carrying the
  sequence signal
- vertical rail with stage labels rotated along the lane edge
- 'swimlane grid: stages across the top, parallel workstream lanes down the side (the
  workstream-lane form, 32 occurrences / 21 decks)'
content_slots:
- slot_id: stages
  content_type: short-label
  constraints: 3-6 stage names, 1-4 words each; keep grammatically parallel. 7 is
    a hard ceiling, not a recommendation — see the legibility rule
  required: true
- slot_id: stage-body
  content_type: sentence
  constraints: 1-4 lines per stage; keep line counts even across stages
  required: true
- slot_id: direction-device
  content_type: short-label
  constraints: chevron | arrow | timeline-spine | numbered-badge
  required: true
- slot_id: lanes
  content_type: short-label
  constraints: optional; 1-3 parallel workstream lanes crossing the stages. Lane labels
    must be <= ~12 characters or the label column overflows
  required: false
- slot_id: timing
  content_type: short-label
  constraints: optional per-stage date, duration or horizon
  required: false
- slot_id: owner
  content_type: short-label
  constraints: optional per-stage owner or team
  required: false
visual_rules:
- 'LEGIBILITY CEILING (render-verified 2026-07-29): the bound on stages x lanes is
  typographic, not geometric. A 7 x 4 grid lays out cleanly with no collisions and
  looks tidy on screen — and its cell text lands at ~7.9pt on a 16:9 stage, half the
  ~14pt floor for projected type. At the corpus range of 5 x 3 the same content sits
  at ~12.5pt and reads comfortably. **A grid ''fits'' at almost any density; legibility
  is what actually bounds it.** Set the cell count from the type size you need, never
  from whether the cells tessellate.'
- Direction must be encoded in the geometry, not left to reading order alone — chevron
  notches, arrows, or a spine. A row of plain equal boxes is a grid of categories,
  not a sequence.
- Keep stage bodies even. An overfull stage beside a one-line stage reads as importance
  rather than as content volume, and the sequence stops being scannable.
- Stage names must be grammatically parallel — all verbs or all nouns. Mixed forms
  are the most common craft failure in this block.
- Progressive shading, when used, runs monotonically across the sequence; a non-monotonic
  ramp implies a meaning that is not there.
- 'When lanes are present the grid is the block: stages own the columns and lanes
  own the rows, and every cell belongs to exactly one of each.'
- Size the lane-label column to its longest label at final type size. A 5.6cqw column
  overflowed on a 12-character label ('Our intervention') once type was raised to
  projection size — the column was sized against the smaller type it was first drawn
  with.
anti_patterns:
- Do not use this block for a deck-level navigation strip. That is blk.chevron-nav-strip.001,
  which shares the chevron anatomy but carries wayfinding rules (segment range, drop-at-close)
  this block does not. Same pixels, different job — classify by whether the row indexes
  the DECK or the CONTENT.
- Do not exceed 6 stages without checking the resulting type size. 7 is drawable but
  lands cell text near 8pt on a 16:9 stage — tidy on a monitor, unreadable projected.
  Split into two rows or roll up.
- Do not imply order where none exists. A set of parallel, unordered items with numbered
  badges attached is an enumerated list wearing a sequence's clothes — one deck's
  7-factor bottleneck row does exactly this, and it misleads.
- Do not carry a full paragraph inside a stage segment; the row's value is comparability
  at a glance.
source_references:
- source_id: src.prod-analytics-xlri-chi-square-tata-iq-analytics-2024
  pages:
  - 2
  - 3
  - 4
  - 5
- source_id: src.marketing-asian-paints-canvas-2024
  pages:
  - 2
  - 7
  - 10
  - 12
- source_id: src.strategy-avalon-suntzu
  pages:
  - 2
  - 13
  - 16
  - 20
- source_id: src.others-rb-global-challenge
  pages:
  - 10
  - 11
  - 12
  - 13
- source_id: src.prod-analytics-makemytripyoungturks
  pages:
  - 5
  - 6
  - 7
  - 12
- source_id: src.prod-analytics-salesforce-round3
  pages:
  - 6
  - 12
  - 14
- source_id: src.marketing-p-g-peakathon
  pages:
  - 2
  - 3
  - 4
  - 5
- source_id: src.strategy-unstop-talent-park
  pages:
  - 3
  - 4
  - 6
- source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
  pages:
  - 5
  - 6
- source_id: src.finance-sud-life
  pages:
  - 8
confidence: 0.88
confidence_basis: phase-row 120 occurrences / 58 decks, implementation-step 79 / 42,
  workstream-lane 32 / 21 — one form serving three section archetypes
corpus_evidence:
  occurrences: 231
  decks: 58
  covers_section_archetypes:
    phase-row: 120
    implementation-step: 79
    workstream-lane: 32
  parent_archetypes:
    implementation: 48
    process: 47
    go-to-market: 16
    roadmap: 12
    recommendation: 16
render_verified: 2026-07-29 against spec.process.staged-swimlane-journey.001; two
  renders, at the block's original 7x4 bound and at the corpus 5x3 range
---

# Block: staged-sequence-row

**One block, three section archetypes.** `phase-row` (120 occurrences / 58 decks),
`implementation-step` (79 / 42) and `workstream-lane` (32 / 21) are the same visual grammar — an
ordered run of labelled segments with a direction signal — serving three different purposes. Their
combined 231 occurrences had between them one partial block (`colored-cell-gantt`, 5 links) and
otherwise nothing.

Authoring three blocks here would have been the mistake. The **block describes form, the section
archetype carries purpose** — the ruling already applied to `blk.icon-label-list.001`, which
likewise serves five section archetypes. A generator asked for an implementation sequence and a
generator asked for a rollout timeline need the same component with different content.

## The boundary that matters most

`blk.chevron-nav-strip.001` shares this anatomy almost exactly, and three of its 152 links are
already recorded against `phase-row`. The distinction is **what the row indexes**:

- indexes the **deck** (sections of the presentation, repeated on every page, current one
  highlighted) → `chevron-nav-strip`
- indexes the **content** (stages of a plan, appearing once, on the slide that discusses them) →
  this block

The nav strip carries rules this block does not — a segment-count range, the conditional
drop-at-close, uniform placement across pages. Misclassifying a content sequence as navigation
would apply all three wrongly.

## Unblocks

`process--staged-swimlane-journey` (0.78), `implementation--phased-timeline-narrative` (0.75),
`process--chevron-step-sequence` (0.76), `implementation--implementation-step-diagram-brief` (0.70).
