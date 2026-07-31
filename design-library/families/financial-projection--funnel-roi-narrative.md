---
block_schemas:
- blk.chart-zone.001
- blk.funnel-diagram.001
- blk.insight-card.001
spec_id: spec.financial-projection.funnel-roi-narrative.001
spec_name: Financial Projection — Funnel + ROI Narrative
slide_archetype: financial-projection
design_family: funnel-roi-narrative
source_references:
- source_id: src.test2
  pages:
  - 6
  note: Sole contributing observation (obs.test2.p006). Single-source draft — thin
    evidence.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A no-title-band, three-vertical-thirds close-out slide: a purple
  funnel diagram with green leader-line stat callouts and curved conversion-rate annotations
  (left), a metrics glossary column paired with three stacked channel-budget donut
  charts (center), and two cream rounded callout boxes — Challenges and Campaign Success
  Realization — anchoring the financial/ROI takeaway (right).

  '
use_cases:
- Campaign close-out slide that must show the funnel/conversion math, the channel-budget
  allocation feeding it, and the resulting financial payoff (revenue vs. spend, market
  share) in one glance
- Slides pairing a caveats/limitations list with a bottom-line financial recommendation,
  without a formal risk-mitigation structure
canvas:
  aspect_ratio: '16:9'
  grid: 3 roughly equal vertical thirds; no title band
  margins: Funnel and stat callouts carry generous whitespace; the cream boxes on
    the right are denser/text-packed
layout_zones:
- zone_id: funnel
  position: left-third
  section_id: sec-funnel
- zone_id: metrics-column
  position: center-left
  section_id: sec-metrics-column
- zone_id: budget-pies
  position: center-right
  section_id: sec-budget-pies
- zone_id: challenges-box
  position: top-right
  section_id: sec-challenges-box
- zone_id: success-realization
  position: bottom-right
  section_id: sec-success-realization
reading_flow: 'Top-to-bottom down the funnel (left) in parallel with top-to-bottom
  down the metrics column and donut-chart stack (center) — the right-column callouts
  (Challenges, then Campaign Success Realization) are read last as the takeaway.

  '
color_palette:
  funnel_purple: '#8874C9 (funnel fill)'
  stat_callout_green: '#D9EAD3 (pale-green stat callout fill)'
  metrics_header_orange: '#F4A94C (orange ''Metrics'' header)'
  callout_cream: '#FCE9A8 (cream Challenges/Success box fill)'
  key_figure_text: '#000080-ish navy-adjacent bold text for key figures'
typography:
  headline: No display headline on this slide
  body: Bold black sans-serif for box headers (Metrics, Challenges, Campaign Success
    Realization); heavy inline bold for numbers/key terms in prose paragraphs
iconography: None — purely shape (funnel, arrows) + chart + text-box composition
chart_patterns:
- Solid-fill inverted-trapezoid funnel with green leader-line stat callouts and curved
  white conversion-rate annotation arrows fused onto the diagram
- Stacked trio of flat donut charts, one per funnel phase, each titled in bold caps
  directly above it
section_archetypes:
- section_id: sec-funnel
  section_name: Awareness->Consideration->Conversion funnel with stat callouts
  section_archetype: framework-diagram-zone
  parent_slide_archetype: financial-projection
  relative_position: left-third
  section_purpose: Visualizes the campaign funnel and attaches the key volume figure
    at each stage plus the drop-off rate between stages
  expected_content_type: purple funnel shape with 3 labeled tiers + 4 green rounded
    stat callouts + curved arrow annotations carrying conversion %
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Conversion-rate annotations sit on curved white arrows between funnel tiers —
    an annotation-layer treatment fused directly onto the framework diagram rather
    than a separate section
  - Each funnel tier has its own green rounded-rectangle stat callout pointing at
    the tier with a short leader line
- section_id: sec-metrics-column
  section_name: Metrics definition list
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: center-left
  section_purpose: Documents which specific metrics are tracked at each funnel stage,
    giving the projection methodological grounding
  expected_content_type: orange 'Metrics' header + 3 stacked paragraphs of bolded
    metric-name lists, one per funnel stage
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-budget-pies
  section_name: Channel budget pies
  section_archetype: chart-zone
  parent_slide_archetype: financial-projection
  relative_position: center-right
  section_purpose: Shows how media budget is allocated across channels within each
    funnel phase, tying spend to the funnel/ROI story
  expected_content_type: 3 stacked donut charts, each with 4-5 labeled channel slices
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Each donut is titled by its funnel phase in bold caps directly above it
- section_id: sec-challenges-box
  section_name: Challenges callout
  section_archetype: risk-mitigation-box
  parent_slide_archetype: financial-projection
  relative_position: top-right
  section_purpose: Flags execution risks/limitations to the projection without pairing
    each to an explicit mitigation
  expected_content_type: cream rounded box, bold 'Challenges' header + 5-item bullet
    list (2 with sub-bullets)
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - No mitigation is paired with each risk, so this reads as a plain caveats list
    rather than a risk/response pairing — carried forward from the observation as
    `risk-mitigation-box`, NOT the canonical `risk-mitigation-box`, per that record's
    own flag
- section_id: sec-success-realization
  section_name: Campaign Success Realization
  section_archetype: executive-takeaway
  parent_slide_archetype: financial-projection
  relative_position: bottom-right
  section_purpose: Delivers the slide's bottom-line financial conclusion (revenue
    vs. spend, resulting market share) and a forward recommendation to continue investing
  expected_content_type: cream rounded box, bold header + prose paragraph with bolded
    figures + bolded closing recommendation sentence
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Closing sentence gives this box a next-step-callout flavor layered on top of its
    primary executive-takeaway function
content_fit_rules:
- Fits a campaign-close narrative that must simultaneously show funnel mechanics,
  channel-budget allocation, and financial payoff
- Fits caveats that are limitations/risks without a corresponding mitigation for each
  — do not force a risk-mitigation-box structure onto this content
- Works without a title band; the funnel diagram and cream takeaway box together carry
  the framing load
replication_rules:
- Keep the 3-vertical-thirds structure with the funnel dominant on the left and the
  ROI/success takeaway as the last-read element on the right
- Cream rounded callout-box treatment (bold header + bolded-figure prose) repeats
  for both Challenges and Success Realization — keep them visually matched
- Conversion-rate annotations stay fused onto the funnel diagram itself (curved arrows),
  not broken out as a separate annotation section
flexible_rules:
- Number of donut charts may flex with the number of funnel phases (3 observed)
- Metrics column is optional and may be dropped if methodological grounding is not
  needed
- Number of Challenges bullets may flex (5 observed, 2 with sub-bullets)
anti_patterns:
- Do not treat this funnel's purple/green/orange color mapping as a stable cross-slide
  legend — the same source deck restates this Awareness/Consideration/Conversion funnel
  with four different color codings across four separate pages (p004, p005, p006,
  p010), per that deck's own token record; reusing this exact palette elsewhere in
  the same deck would be inconsistent, not faithful
- Do not force the Challenges box into a risk/mitigation pairing it does not have
  — that misrepresents the observed content
downstream_generation_notes: 'Single-source draft. The `risk-mitigation-box` section
  archetype is not yet canonical; do not auto-promote it. If more decks surface an
  unpaired risk/limitations list distinct from `risk-mitigation-box`, escalate to
  the orchestrator for a taxonomy decision.

  '
token_overrides:
  competition: IIM Kozhikode case-competition submission (src.test2)
  funnel_purple: '#8874C9'
  metrics_orange: '#F4A94C'
  callout_cream: '#FCE9A8'
block_link_basis: 'section->block resolved from the spec''s own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log. Render-verified on 2026-07-29
  against test2 p006: none of the four candidate evidence-block containers apply --
  see block_gap_note.'
block_gap_note: 'Confirmed by render on test2 p006. The sec-metrics-column zone is
  a single orange "Metrics" header band over plain, unbordered running text -- three
  stacked prose paragraphs (one per funnel stage), each a comma-separated inline-bold
  list of metric names (e.g. "Impressions, Reach, Viewability (70%+)..."), not discrete
  bulleted or carded items. It fits none of the four candidates: not ruled-comparison-table
  or numeric-data-table (no ruled cells, no columns of figures -- the content is metric
  *names*, not values compared across options or periods); not icon-label-list (no
  icons/markers and no parallel grid of discrete short-label items -- this is continuous
  sentence-form prose, not itemized rows); and not insight-card, because the block''s
  anatomy requires its own heading per card deployed as a repeated 2-6-unit grid or
  stack, whereas this zone has exactly one shared "Metrics" header over three dash-divided
  paragraphs with no card border/fill/frame of their own (the dashed lines visible
  are the funnel''s own tier-divider lines extending rightward, not a card boundary
  drawn around the metrics text). No existing block schema covers a single-header,
  multi-paragraph plain-text glossary column; this remains a gap.'
block_not_applicable:
- 'evidence-block -> no block applies. Render-verified on test2 p006: the zone is
  a header band over continuous sentence-form prose - no cells, no cards, no discrete
  items, no markers. A text zone needs typography and position, which the spec already
  carries, not a component recipe. This is a CLOSED decision, not an outstanding one.'
---

## Visual description

No title band. The canvas splits into three vertical thirds. Left: a solid purple
inverted-trapezoid funnel with three labeled tiers, each paired with a green rounded stat
callout on a leader line, and curved white annotation arrows carrying conversion-rate
percentages between tiers. Center: an orange-headed "Metrics" column of three stacked
bolded metric-name paragraphs, next to a stack of three donut charts (one per funnel phase,
each titled in bold caps). Right: two cream rounded boxes stacked top-to-bottom — a
"Challenges" caveats list, then a "Campaign Success Realization" box delivering the
financial bottom line with bolded figures and a bolded closing recommendation.

## When to use / when not

Use for a campaign/initiative close-out slide that must land funnel mechanics, budget
allocation, and financial payoff together, closing on an explicit revenue-vs-spend /
market-share takeaway. Do not use when risks need to be paired 1:1 with mitigations (this
family's caveats box is a plain limitations list, not a risk-mitigation structure), and do
not use when a title band / explicit slide headline is required — none was observed here.

## Section composition

Required: funnel diagram (framework-diagram-zone) and the Campaign Success Realization
executive-takeaway box. Optional but present in the sole observation: metrics-definition
column (evidence-block), channel-budget donut trio (chart-zone), and the Challenges caveats
box (`risk-mitigation-box`). Reading order: funnel and metrics/donuts read in parallel
top-to-bottom, right-column callouts (Challenges, then Success Realization) read last.

## Synthesis decisions

- **Thin evidence (OPEN):** Drawn from exactly one observation (obs.test2.p006). Confidence
  capped at 0.69 (review-required) regardless of the source's own 0.80 classification
  confidence.
- **OPEN — candidate section archetype not promoted:** the observation explicitly proposed
  a new section type for the Challenges box ("risk-mitigation-box does not cleanly fit...
  proposing a new section archetype rather than forcing risk-mitigation-box"). This draft
  carries that forward as `risk-mitigation-box` rather than silently reusing
  `risk-mitigation-box`. Promotion/naming of the candidate is an orchestrator call.
- **OPEN — palette instability flagged, not resolved:** per src.test2's `_deck-tokens.yaml`
  `funnel_palette_inconsistency` note, this same deck renders the Awareness/Consideration/
  Conversion funnel with four different color mappings across pp004/005/006/010, and page
  006 (this slide) is the only one of the four with NO per-stage color coding at all (solid
  undifferentiated purple). This spec's palette is recorded as observed on this one page
  only — it must not be read as this deck's "funnel color standard."
- No averaging performed anywhere in this draft; single record, so every field reflects
  that one observation directly.

## Source gallery

- src.test2, page 6 (obs.test2.p006) — sole source. IIM Kozhikode ("Team Kollaborators")
  case-competition deck; funnel + channel-budget + ROI close-out slide.

## Orchestrator ruling (2026-07-17)

`candidate:caveats-list` was adjudicated during synthesis review: NOT promoted; instead the canonical `risk-mitigation-box` definition was broadened to cover mitigation-less caveat lists (single occurrence did not justify a new archetype). This spec's section labels were normalized accordingly; narrative references to the former candidate status are historical.
