---
spec_id: spec.recommendation.mockup-solution-stack.001
spec_name: "Mockup Solution Stack"
slide_archetype: recommendation
design_family: mockup-solution-stack
source_references:
  - source_id: src.prod-analytics-winzoboss5-national-2
    pages: [5, 7, 8, 9, 10]
    note: >-
      Single-source spec (all 5 pages from src.prod-analytics-winzoboss5-national-2), a
      "Solution Stack" section that runs a consistent per-solution template: chevron nav
      (blk.chevron-nav-strip.001) -> a "Solution N:" key-message-banner claim -> dense
      rows of before/after or step-sequence product-mockup screens
      (blk.product-mockup-flow.001) -> supporting evidence/insight/risk cards.
      p005's OWN classification confidence is 0.68 (below the 0.70 usable threshold) and
      was flagged by extraction as a genuine three-way hybrid among recommendation /
      ui-wireframe / solution-overview, escalated for an orchestrator ruling on whether
      this "evidence-driven UI-modification recommendation" pattern warrants its own
      candidate archetype -- carried into this family as-is, not resolved here.
      p006 (same deck, same "Solution Stack" section) is EXCLUDED: it has only one
      incidental product-mockup section amid an otherwise evidence/chart/stat-cluster-dominant
      body and does not share this family's mockup-dominant treatment -- filed instead in
      `recommendation--argument-chassis`.
confidence: 0.69
status: review-required
visual_summary: >
  A "Solution N:" claim banner sits beneath a 5-segment chevron deck-nav strip, and the
  body is dominated by 2-5 dense rows/columns of annotated device-screen product-mockups --
  before/after comparison pairs, sequential numbered UI-flow steps, or annotated
  callout-bubble screens -- rendered on a deep navy/purple (#241A3D-ish) dark-UI background.
  Supporting evidence is folded into short bordered claim-restatement sentences beside the
  mockups rather than charts or tables; a dark-crimson-red recommendation-panel band or a
  light-lavender risk-mitigation-box card row sometimes closes the argument. One member
  (p005) is a genuine three-way hybrid the extraction itself escalated rather than resolved.
use_cases:
  - "A UX/product-strategy deck section walking through several 'Solution N' feature
     recommendations, each justified primarily via annotated before/after or sequential
     app-screen mockups rather than charts or prose evidence."
canvas:
  aspect_ratio: "16:9"
  grid: "Top chevron nav, upper claim band, then a 1-3 column body of mockup groups (each a claim restatement + 2-5 device screens + occasional recommendation-panel band)."
  margins: "Nav strip and claim banner span full width; mockup columns split the remaining canvas 2-way, 3-way, or into uneven left/right groups."
layout_zones:
  - zone_id: zone-nav
    position: top-band
    approx_size: "full-width, thin"
    section_id: sec-nav
  - zone_id: zone-claim
    position: upper-band
    approx_size: "full-width, ~10%"
    section_id: sec-key-message
  - zone_id: zone-mockup-body
    position: center
    approx_size: "~75-85% of canvas"
    section_id: sec-mockup-rows
  - zone_id: zone-recommendation-band
    position: "lower-band or interleaved"
    approx_size: "variable"
    section_id: sec-recommendation-panel
reading_flow: >
  Nav -> claim banner -> left-to-right and/or top-to-bottom across the mockup groups
  (each group: brief claim/evidence restatement, then its mockup pair or sequence, then an
  optional recommendation-panel band) -> optional trailing risk/impact cards.
color_palette:
  dark_ui_bg: "#241A3D deep navy/purple claim banner and dark-theme mockup background (recurs across all 5 members)"
  recommendation_red: "#7A1F1F dark crimson-red solid recommendation-panel bands"
  callout_lavender: "#E4DEF2 light lavender callout-bubble and risk-card fills"
  before_after_semantic: "red 'Before Version' vs. green 'After Version' chip-header pairing on p010, distinct from the plainer red-circle/purple-pointer-line annotation styles on p007/p008"
typography:
  header: "Bold italic sans-serif claim sentence, 'Solution N:' prefix bolded."
  body: "Native in-app fonts inside screenshots; bold sans-serif for chip headers and recommendation bands; rotated small-caps side labels for diagnostic call-outs."
iconography: "No independent icon set added by the deck authors on these pages -- all iconography is native in-app UI chrome inside the screenshots themselves. Annotation devices vary: purple rounded-rectangle pointer-line callouts (p007), red hand-drawn-style circle annotations (p008), red/green Before/After chip headers (p010)."
chart_patterns:
  - "One XY bubble/scatter impact-vs-complexity prioritization chart (p005 only) -- otherwise no charts; all evidence is screenshot- and callout-based."
section_archetypes:
  - section_id: sec-nav
    section_name: "Deck section chevron nav"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: recommendation
    relative_position: top-band
    section_purpose: "Deck wayfinding, 'Solution Stack' section highlighted."
    expected_content_type: "5-segment chevron strip, one highlighted"
    visual_priority: 5
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
  - section_id: sec-key-message
    section_name: "Solution N claim banner"
    section_archetype: key-message-banner
    parent_slide_archetype: recommendation
    relative_position: upper-band
    section_purpose: "States the recommendation for this specific solution/feature."
    expected_content_type: "one full-width italic claim sentence, 'Solution N:' prefix bolded"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "p010 reuses IDENTICAL claim text to p009 -- a direct continuation page of the same solution, not a new one."
  - section_id: sec-mockup-rows
    section_name: "Before/after or sequential product-mockup rows"
    section_archetype: product-mockup
    parent_slide_archetype: recommendation
    relative_position: center
    section_purpose: "Carries the argument almost entirely via annotated app-screen comparisons or step sequences, justifying the recommended UI/UX change."
    expected_content_type: "2-5 device-screen mockups per group, paired (current vs. modified) or sequential (Step 1-N), with pointer-line callouts, red-circle annotations, or red/green Before/After chip headers"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.product-mockup-flow.001"]
    section_specific_rules:
      - "Three distinct annotation conventions observed across members (purple pointer-line bubbles, red hand-drawn circles, red/green Before/After chips) -- not standardized within the family; record as a per-instance choice."
  - section_id: sec-recommendation-panel
    section_name: "Per-feature recommendation band"
    section_archetype: recommendation-panel
    parent_slide_archetype: recommendation
    relative_position: "lower-band or interleaved with mockup groups"
    section_purpose: "States the concrete recommended change, often one dark-red solid band per mockup group."
    expected_content_type: "solid dark-red band, one imperative sentence"
    visual_priority: 1
    required_or_optional: optional
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Present on p005 (5x, one per feature column) and p009 (1x); absent on p007, p008 (which instead close with insight-card/risk-mitigation-box), p010."
  - section_id: sec-supporting-note
    section_name: "Impact / risk / rationale cards"
    section_archetype: insight-card
    parent_slide_archetype: recommendation
    relative_position: "flanking the mockup body"
    section_purpose: "Optional business-case or risk framing alongside the mockup walkthrough."
    expected_content_type: "insight-card (impact drivers) or risk-mitigation-box (execution challenges, mitigation-less variant)"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
block_schemas:
  - "blk.chevron-nav-strip.001"
  - "blk.product-mockup-flow.001"
content_fit_rules:
  - "Fits recommendations best justified by showing the literal current-vs-proposed (or step-by-step) UI rather than by charts or tables."
  - "Fits 2-5 mockup groups per page; higher counts (5, on p005) push density to 'very-dense' and crowd out chart/table evidence entirely."
replication_rules:
  - "Chevron nav + 'Solution N:' claim banner is the fixed opening on every member."
  - "Product-mockup rows are always visual_priority=1 -- the dominant element -- never subordinate to text or charts."
  - "Deep navy/purple dark-UI background recurs across all 5 members."
flexible_rules:
  - "Mockup annotation convention (pointer-line bubble, red circle, or red/green Before/After chips) flexes per page within the same deck."
  - "Trailing recommendation-panel band and impact/risk cards are optional, present on some pages and not others."
anti_patterns:
  - "Do not add chart/table evidence as the primary justification device -- this family's argument is carried by the mockups themselves, not by data visualization (p005's one bubble chart is a minor exception, not the norm)."
  - "Do not include this deck's p006, which despite sharing the same 'Solution Stack' nav section, is evidence/chart-dominant with only one incidental mockup -- that page belongs to argument-chassis, not here."
downstream_generation_notes: >
  p005 carries its own classification confidence of 0.68 and an explicit escalation_reason
  in its observation record (three-way hybrid among recommendation/ui-wireframe/
  solution-overview). It is included here as the corpus records it, but a generator or
  reviewer should treat it as the weakest-confidence member and consult the orchestrator's
  eventual ruling on whether this deck's "evidence-driven UI-modification recommendation"
  pattern deserves a distinct archetype before treating p005 as a clean exemplar.
token_overrides:
  note: >
    Deep navy/purple (#241A3D) dark-theme chrome and dark-crimson-red (#7A1F1F)
    recommendation bands are this single deck's own brand system (WinZO Boss 5 national
    round). Gold/mustard CTA buttons and olive-green header bars appear inside the
    screenshots themselves, not as deck chrome. Scoped to this deck until corroborated
    elsewhere.
---

## Visual description

Each page opens with a 5-segment chevron deck-nav strip ("Solution Stack" highlighted)
and a bold italic "Solution N:" claim banner. Below it, the canvas is dominated by dense
rows or columns of annotated device-screen mockups on a deep navy/purple dark-UI
background -- paired current-vs-proposed screens connected by arrows, numbered
sequential step screens with red-circle callouts, or explicit red "Before Version" /
green "After Version" chip-headed pairs. Short bordered claim-restatement sentences sit
beside the mockup groups in place of chart or table evidence. Some pages close each
mockup group with a solid dark-crimson-red recommendation-panel band stating the concrete
change; others close instead with a column of impact-driver insight-cards or a row of
light-lavender risk-mitigation-box cards.

## When to use / when not

Use when: the recommendation's evidence and argument are carried almost entirely by
annotated before/after or sequential product-mockup screens, not by charts, tables, or
prose evidence.

Do not use when a mockup is only one supporting element among a dense evidence/chart body
(that pattern belongs to `argument-chassis` -- see this same source deck's own p006, which
was excluded from this family for exactly that reason).

## Section composition

Required on all 5 members: deck-navigation-tab, key-message-banner ("Solution N:" claim),
product-mockup rows (dominant, repeated-variable).

Optional: recommendation-panel band (present on 2 of 5), insight-card / risk-mitigation-box
supporting cards (present on 2 of 5).

Order: nav -> claim banner -> mockup group(s) (each: brief claim restatement -> mockups ->
optional recommendation band) -> optional trailing impact/risk cards.

## Synthesis decisions

- **Carried-over escalation, not resolved here.** `p005`'s own classification confidence
  (0.68) is below the usable threshold and its observation record carries an explicit
  `escalation_reason` flagging it as a genuine three-way hybrid (recommendation /
  ui-wireframe / solution-overview) and asking whether this whole pattern deserves its own
  candidate archetype. This drafting pass does not resolve that question -- it is a
  slide-archetype-level call, out of scope for family drafting, and is surfaced here so
  the orchestrator sees it attached to the family it would affect.
- **Scoping decision, not a conflict:** this deck's p006 (same "Solution Stack" nav
  section) was deliberately EXCLUDED from this family and filed under
  `recommendation--argument-chassis` instead, because its body is evidence/chart/
  stat-cluster-dominant with only one incidental product-mockup -- it does not share this
  family's mockup-dominant treatment despite sharing the deck and section.
- Confidence set to 0.69 (single-source cap per rubric): all 5 members are from
  `src.prod-analytics-winzoboss5-national-2`. Internal consistency is otherwise strong
  (consistent nav+claim+mockup skeleton across all 5), but the single-source ceiling
  applies regardless, compounded by p005's own sub-threshold confidence. `status:
  review-required`.

## Source gallery

- `src.prod-analytics-winzoboss5-national-2` p.5 -- 5-feature perception-gap mockup grid + solution-set list + priority matrix; own confidence 0.68, escalated hybrid.
- `src.prod-analytics-winzoboss5-national-2` p.7 -- "Solution 1" real-time odds mockups, purple pointer-line callouts.
- `src.prod-analytics-winzoboss5-national-2` p.8 -- "Solution 2" private-lobby 4-step UX flow, red-circle callouts, impact-driver cards, risk cards.
- `src.prod-analytics-winzoboss5-national-2` p.9 -- "Solution 3" trust/engagement mockups, milestone recommendation band.
- `src.prod-analytics-winzoboss5-national-2` p.10 -- "Solution 3" continuation page, red/green Before/After chip mockup pairs.
