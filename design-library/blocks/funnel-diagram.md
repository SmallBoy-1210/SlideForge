---
block_id: blk.funnel-diagram.001
provenance: corpus
block_name: Funnel diagram
block_purpose: Show sequential narrowing (a process, market, or customer funnel) as
  a stack of tapering tiers, each labeled with its stage and a supporting figure.
typical_section_archetypes:
- framework-diagram-zone
- chart-zone
parameters:
  stage_count: 3-6 (default derived from content); flexes freely, unlike fixed-count
    blocks
  taper_ratio: 0.55 default — bottom-tier width as a fraction of top-tier width
  stage_weights: optional array to make tiers unequal height (e.g. proportional to
    drop-off size)
construction_notes: 'See workflows/generation/diagram-construction.md "Funnel" recipe:
  N trapezoids stacked vertically, tapering top-to-bottom by taper_ratio; native PPTX
  trapezoid shapes or a 4-point freeform per tier; HTML via clip-path polygons.'
anatomy:
- The one non-negotiable signal is monotonic narrowing from a wide top to a narrow
  bottom (or, in the horizontal-bar variant, wide-to-narrow top-to-bottom by bar
  width) — realized as either (a) N discrete stacked tiers, each strictly narrower
  than the one above, or (b) a single continuous tapering silhouette with no internal
  tier boundaries. A caption or header that says "funnel" is not itself evidence — see
  anti_patterns.
- 'Discrete-tier construction: trapezoid tiers (the default) or solid rectangular bars
  of decreasing width (a corpus-confirmed horizontal-bar-chart rendering of the same
  semantic, strategy-ab-inbev p014) — 3-6 tiers, one solid or gradient fill per tier
  (single-hue-per-tier is the corpus default; a shared warm gradient top-to-bottom and
  per-tier categorical color are both corroborated).'
- 'Continuous-taper construction: a smooth 3D glass/cone icon or a flat solid triangle
  with no visible seams between stages (marketing-itc-interrobang-2024 p003;
  prod-analytics-winzo-boss-2024-2 p009) — used interchangeably with the discrete-tier
  form for the same purpose.'
- 'One label per stage naming the funnel step. Placement is family-dependent and all
  of the following are corroborated: centered inside the tier (most common —
  strategy-ashok-leyland p007, prod-analytics-winzoboss5-national p002/p010), at a
  margin, or fully external to the shape on either side with no leader line,
  associated only by vertical proximity (the continuous-taper variant almost always
  labels this way).'
- One figure per stage (population, currency, or count) is the corpus default
  annotation, and it is normally that tier's own absolute value, not a delta between
  two adjacent tiers.
- Optional separate conversion/drop-off-rate callout (frequently a linked
  blk.stat-ring-badge.001, e.g. "~3%") placed beside — not textually between the tiers
  of — the funnel, summarizing the overall top-to-bottom conversion.
- Optional paired/mirrored twin funnels, segmented by a shared category (e.g. two
  geographies), placed side by side with a divider marker between them
  (prod-analytics-winzoboss5-national p002).
- 'Conceptual sub-variant: an outline/wireframe funnel with labels around the rim
  converging to one named output caption below, and no per-tier figures at all — used
  for narrowing a set of approaches to one outcome rather than a quantified population
  drop-off (strategy-accenture-b-school-challenge-2023 p005).'
content_slots:
- slot_id: tiers
  content_type: short-label+value
  constraints: 3-6 discrete tiers, OR a single continuous tapering silhouette with
    stage labels only and no countable tier boundary; label ≤ 4 words, one figure each
    (the tier's own value, not a delta); label may sit inside, at a margin, or fully
    external with no leader line
  required: true
- slot_id: conversion-callout
  content_type: short-label+value
  constraints: an optional single summary conversion/drop-off percentage placed beside
    (not between the tiers of) the funnel, often rendered as a linked
    blk.stat-ring-badge.001 rather than in-shape text
  required: false
visual_rules:
- Solid single-hue fill per tier (matching family chrome) is the corpus default; per-tier
  color-by-stage is a valid variant when stages are categorically distinct, not sequential;
  a single warm gradient running top-to-bottom across all tiers is also corroborated.
- Never crowd more than 6 tiers — split into two funnels or switch to a table past
  that.
- 'The test for this block is geometric narrowing, not vocabulary or color: a "funnel"
  caption over equal-width boxes/bars, or a fill color deepening top-to-bottom/
  left-to-right with no width change, do not qualify — see anti_patterns.'
- Discrete-trapezoid and continuous-cone/triangle are equally valid corpus renderings
  of the same semantic; do not require internal tier seams when a smooth silhouette is
  used, and do not force a smooth icon into an artificial tier count.
- A horizontal bar-funnel (solid rectangular bars of decreasing width, not trapezoids,
  stacked top-to-bottom) is a legitimate corpus-confirmed rendering of this block.
- Twin/paired funnels segmented by a shared category, placed side by side with a
  divider between them, are one section implementing this block twice, not two
  sections.
variants:
- solid single-color funnel with external stat callouts and curved leader-line annotations
  (src.test2 p6)
- classic solid-fill stacked trapezoids, values centered inside each tier
  (strategy-ashok-leyland p007; prod-analytics-winzoboss5-national p002)
- warm gradient-fill stacked trapezoids reused for an AARRR metrics funnel, each tier
  paired with an adjacent formula callout (prod-analytics-winzoboss5-national p010)
- paired/mirrored twin funnels segmented by geography with a "VS" divider marker
  between them (prod-analytics-winzoboss5-national p002)
- gradient-fill discrete-trapezoid funnel paired with an external "~3%" stat-ring-badge
  conversion callout (marketing-itc-interrobang-2024 p003, competitor-benchmark panel)
- continuous smooth 3D glass/cone icon, no internal tier seams, stage labels placed
  fully external beside implied zones rather than on the shape itself
  (marketing-itc-interrobang-2024 p003, market-overview panel — the same deck uses
  both this and the discrete form on the same page)
- continuous solid triangle taper (no discrete bands), labels floating outside the
  shape on both left (stage name) and right (value) with no leader line
  (prod-analytics-winzo-boss-2024-2 p009)
- 'horizontal bar-funnel: solid rectangular bars of decreasing width rather than
  trapezoids, each internally labeled with category name + percentage
  (strategy-ab-inbev p014)'
- outline/wireframe conceptual funnel, rim labels for 3 converging inputs and one
  named output caption below, no per-tier figures at all
  (strategy-accenture-b-school-challenge-2023 p005)
source_references:
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 2
  - 10
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 3
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 9
- source_id: src.strategy-ab-inbev
  pages:
  - 14
- source_id: src.strategy-accenture-b-school-challenge-2023
  pages:
  - 5
- source_id: src.strategy-ashok-leyland
  pages:
  - 7
- source_id: src.strategy-avalon-suntzu
  pages:
  - 9
- source_id: src.strategy-kotak
  pages:
  - 2
- source_id: src.strategy-lodha
  pages:
  - 3
- source_id: src.strategy-renew-relead-8-0
  pages:
  - 3
confidence: 0.83
confidence_basis: 7 independent voices (mean 0.79, +0.04)
corpus_evidence:
  occurrences: 11
  decks: 10
  voices: 7
  attaches_to_sections:
    framework-diagram-zone: 11
  parent_archetypes:
    diagnosis: 4
    recommendation: 1
    problem-framing: 1
    implementation: 1
    appendix: 1
anti_patterns:
- The word "funnel" in a header or caption is not evidence. strategy-sunpharma p008
  titles a zone "disease-specific funnel by SKU" but draws 3 equal-width stacked boxes
  with no taper anywhere — correctly rejected by the extraction agent, and the
  clearest real instance of this failure mode in the corpus.
- Equal-width, equal-height boxes or chips arranged vertically or joined by arrows do
  not qualify however many there are — see others-renew-2 p005 ("generic layered
  architecture flow") and strategy-renew-relead-8-0 p002/p005/p011 (equal-width
  horizon/policy-cascade sequences), all correctly declined.
- A horizontal sequence of equal-sized boxes or chevrons narrating stages is a
  phase-row, not this block, even when fill color darkens left-to-right — color
  gradient is not taper (strategy-asianpaintschainreaction p002's research-scope
  chevrons).
- Quantities that change unit stage-to-stage (e.g. followers -> view-rate % ->
  currency) are a calculation bridge/waterfall, not a funnel — funnel semantics
  require the same quantity, or a directly comparable population, narrowing at each
  stage (marketing-itc-interrobang-2024 p002/p007, both correctly declined).
- A funnel-shaped silhouette with no tier labels or figures at all is decorative hero
  art, not this block (strategy-lucknownawabs-iimlucknow-cr22-2 p001).
anatomy_verified: "2026-07-28, 8 pages across 7 decks (includes 1 render-confirmed
  rejection case, strategy-sunpharma p008, used to set the taper boundary above)"
---

# Block: funnel-diagram

Grew from a single instance (test2's Awareness->Consideration->Conversion funnel) to 11
linked occurrences across 10 corpus decks; this anatomy has now been checked render-by-render
against a sample spanning 7 of those decks plus one deliberately-sampled rejection case.

**Confirmed as originally written:** the core claim — N tapering tiers, full-width at top
narrowing toward the bottom, one label plus one figure per tier, never past ~6 tiers — holds
up cleanly across every genuine corpus instance, including the strongest match
(strategy-ashok-leyland p007's plain 3-tier stack, which reproduces the original description
almost exactly). Single-hue-per-tier fill as the default also holds.

**Contradicted or incomplete in the original:** (1) the anatomy assumed a single discrete
trapezoid-stack rendering; the corpus shows two other equally common constructions — a
continuous unsegmented cone/triangle silhouette with no internal tier boundaries, and a
horizontal bar-chart rendering (solid bars of decreasing width, not trapezoids). (2) label
placement is far more varied than "centered inside or at its right margin" — fully external
labels with no leader line at all are common, especially on the continuous-taper variant. (3)
"drop-off percentage/value annotated between adjacent tiers" was never actually observed in
that literal form — real per-tier figures are each tier's own absolute value, and a separate
summary conversion-rate callout (usually a stat-ring-badge) sits beside the funnel, not
textually between two tiers; the content slot has been renamed and corrected accordingly. (4)
the single biggest risk this anatomy did not originally guard against was false positives from
the word "funnel" itself: strategy-sunpharma p008 labels a zone "disease-specific funnel by
SKU" over three flat, equal-width boxes with no taper, and was correctly rejected — that
boundary is now made explicit above rather than left implicit.
