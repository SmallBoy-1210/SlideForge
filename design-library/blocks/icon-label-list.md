---
block_id: blk.icon-label-list.001
provenance: corpus
block_name: Icon + label list
block_purpose: Enumerate categories, steps, features, or stakeholders as rows/tiles
typical_section_archetypes:
- supporting-rationale
- implementation-step
- evidence-block
- framework-diagram-zone
anatomy:
- a set of 2-8 parallel items arranged as a row, column, or NxM tile grid, sharing
  identical font treatment, spacing and alignment so they read as one repeated unit
- each item pairs a short marker (icon, pictogram, brand/product logo, or numeral
  badge) with adjacent text; marker sits either left-of-label (row/vertical-list orientation)
  or above-label (tile/grid orientation) — fixed per list, never mixed within one
  instance
- a minority of occurrences drop the per-item marker entirely, presenting a plain
  short-label grid — still this block by virtue of the parallel-item form (see visual_rules
  and the text-only variant)
- item text ranges from a single word/short phrase (the common case) up to a full
  sentence or short paragraph per item (long-form variant, frequently nested inside
  a bordered/shaded card and double-linked with blk.insight-card.001)
content_slots:
- slot_id: items
  content_type: icon+short-label
  constraints: 2-8 parallel items, most commonly 3-5; text ranges from a single word/short
    phrase up to a full sentence or short paragraph in the long-form variant — do
    not treat "≤ 6 words" as a hard ceiling
  required: true
- slot_id: marker
  content_type: icon
  constraints: 'per-item visual marker: generic flat/duotone pictogram (most common),
    numeral badge (circled/ribbon/shield, or plain "1."/"2." text), or a real third-party
    brand/product logo used as a deliberate identification device (e.g. YouTube, Coursera);
    a minority of occurrences carry no per-item marker at all (text-only variant)'
  required: false
- slot_id: numbering
  content_type: number
  constraints: when present, signals either genuine step order OR plain parallel/unordered
    count-reference — presence of a number does not by itself imply sequence; infer
    order from the section's purpose, not from the badge
  required: false
visual_rules:
- Item markers are denotative — tied to that item's own label — never decoration floating
  free of text (corpus-wide rule, tok.iconography).
- 'Marker position is fixed per list: left-of-label in a row/vertical list, or above-label
  in a tile/grid; both are corroborated conventions and are not mixed within one instance.'
- 'Numbered badges do not always imply sequence: the same ribbon/circle-badge convention
  marks genuine ordered steps in some occurrences (e.g. a 3-part deliverables preview
  numbered 1/2/3) and plain parallel/unordered enumeration in others (e.g. a 7-factor
  bottleneck list numbered 1-7) — treat numbering as a marker style, not evidence
  of order, unless the section''s own purpose is sequential (implementation-step,
  phase-row).'
- A minority of occurrences (plain multi-column label grids — e.g. an amenities or
  feature-name list) carry no per-item icon or numeral at all; these still belong
  to this block when the parallel short-label row/grid form is present, per the orchestrator's
  form-over-purpose ruling — treat "icon present" as the common case, not an invariant.
- Markers are sometimes real third-party brand/product logos (not generic pictograms)
  used as a deliberate content-identification device, e.g. naming media channels by
  their actual platform logos — this is corroborated, not decoration creep.
variants:
- vertical list, icon (or brand logo) left of a short label, one row per item (others-rb-global-challenge
  p006 "Key Product Characteristics"; strategy-kotak p005 "ATL" media-channel list)
- horizontal row/tile grid, icon above a short label, 3-6 items (strategy-avalon-suntzu
  p002 "Current Products"/"Challenges"; strategy-lodha p007 "Market Growth Drivers")
- 'numbered-badge variant: ribbon/circle/shield numeral (or plain "1."/"2." text)
  + heading + 1-2 line rationale, used for both ordered steps and unordered parallel
  enumeration (strategy-lodha p003 "Customer Segmentation Approach"; strategy-kotak
  p003 "7-factor bottleneck row"; marketing-drl-ac-dc p004 "Scoring-metric definitions")'
- 'long-form variant: icon + full-sentence/paragraph per item, usually nested inside
  a bordered/shaded card and double-linked with blk.insight-card.001 (strategy-avalon-suntzu
  p004 "Notable Trends"; others-renew-2 p005 "Underlying Technologies"; marketing-drl-ac-dc
  p003 "Current Challenges"/"Benefits of Pushing Specialty Drugs")'
- 'text-only variant: no per-item icon, a plain grid of short labels only (strategy-lodha
  p004 "Common Features Included in our Villas"/"Magnets"; others-renew-2 p003 "Value
  with Sustainability")'
anti_patterns:
- Do not link this block when the marker is a large embedded numeral/statistic meant
  to be read as the content itself (icon + big number + caption) — that is blk.stat-ring-badge.001's
  territory; this block's marker is always a bullet/identifier beside text, never
  the payload.
- Do not assume a numbered badge implies sequence — genuine step order and plain parallel-count
  enumeration both use the same circled/ribbon-numeral convention; check the section's
  purpose before treating item order as meaningful.
- Do not cap item text at "≤6 words" as a hard rule — long-form single-sentence or
  short-paragraph items are corroborated (often nested inside blk.insight-card.001)
  and are a variant, not a violation.
- Do not require a per-item icon — plain short-label grids with no marker at all are
  corroborated and still belong to this block when the parallel-item row/grid form
  is present.
source_references:
- source_id: src.strategy-lodha
  pages:
  - 3
  - 4
  - 7
  - 8
  - 9
  - 10
- source_id: src.others-rb-global-challenge
  pages:
  - 4
  - 5
  - 6
  - 9
  - 10
  - 11
- source_id: src.others-renew-2
  pages:
  - 2
  - 3
  - 5
  - 6
  - 7
  - 8
- source_id: src.strategy-avalon-suntzu
  pages:
  - 2
  - 4
  - 5
  - 10
  - 11
  - 16
- source_id: src.strategy-kotak
  pages:
  - 2
  - 3
  - 5
  - 7
  - 8
  - 16
- source_id: src.marketing-drl-ac-dc
  pages:
  - 2
  - 3
  - 4
  - 6
  - 7
- source_id: src.others-renew
  pages:
  - 6
  - 7
  - 8
  - 9
  - 10
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 2
  - 4
  - 5
  - 11
  - 12
- source_id: src.strategy-accenture-b-school-challenge-2023
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
- source_id: src.strategy-renew-relead-8-0
  pages:
  - 3
  - 9
  - 13
  - 14
  - 21
- source_id: src.strategy-sunpharma
  pages:
  - 2
  - 5
  - 6
  - 7
  - 8
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 2
  - 4
  - 5
  - 6
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 3
  - 8
  - 9
  - 10
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 3
  - 6
  - 8
  - 11
confidence: 0.92
confidence_basis: 23 independent voices (mean 0.82, +0.10)
corpus_evidence:
  occurrences: 147
  decks: 31
  voices: 23
  attaches_to_sections:
    evidence-block: 43
    supporting-rationale: 28
    insight-card: 24
    framework-diagram-zone: 9
    risk-mitigation-box: 8
  parent_archetypes:
    recommendation: 27
    solution-overview: 26
    diagnosis: 25
    go-to-market: 18
    executive-summary: 11
anatomy_verified: 2026-07-28, 18 pages across 6 decks
---

# Block: icon-label-list

Universal micro-pattern, and the widest-spreading block in the library (147 links, 31 decks).
Render-verified against 18 pages across 6 decks on 2026-07-28: the *parallel-item form* (row,
column, or tile grid of same-treatment items) is what's invariant, not the exact anatomy of
each item. Marker position (left-of-label vs above-label), marker type (pictogram, numeral
badge, or real brand logo, or no marker at all), and item text length (single word through
full paragraph) all vary by occurrence — see `variants` and `anti_patterns`. Family variation
also lives in icon style (line vs flat vs duotone) on top of that structural variance.
