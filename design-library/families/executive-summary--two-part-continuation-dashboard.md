---
spec_id: spec.executive-summary.two-part-continuation-dashboard.001
spec_name: "Executive Summary — Two-Part Continuation Dashboard"
slide_archetype: executive-summary
design_family: two-part-continuation-dashboard
source_references:
  - source_id: src.strategy-avalon-suntzu
    pages: [2, 3]
    note: >
      obs.strategy-avalon-suntzu.p002 ("EXECUTIVE SUMMARY (1/2)": case background, growth-chart
      opportunity, challenges, industry-highlights stats, 3-fold deliverables, 10-step
      chevron approach) and p003 ("EXECUTIVE SUMMARY (2/2)": segment/criteria issue-tree,
      Balanced Scorecard grid, scored 4-column recommendation panel). Red/navy palette.
  - source_id: src.strategy-renew-relead-8-0
    pages: [2, 3]
    note: >
      obs.strategy-renew-relead-8-0.p002 ("EXECUTIVE SUMMARY (1/2)": case background, key
      challenges, growth-drivers/competitive-landscape evidence, analytical approach,
      dual-horizon recommendation logic) and p003 ("EXECUTIVE SUMMARY (2/2)": mirrored
      short-term/long-term strategy bands, each with 3 lever columns, a risk column, and a
      tapering strategy cascade). Forest-green palette; own family_hints flag this as a denser,
      more "graphic-design-driven" register than the corpus's typical exec-summary treatment.
confidence: 0.72
status: usable
visual_summary: >
  The executive summary is deliberately split across two sequential slides, each explicitly
  labeled "(1/2)" and "(2/2)" in the title chip — a structural device not observed in any
  single-page executive-summary record in this corpus slice. Both contributing decks pair this
  split with a very-dense, nested section-header-chip hierarchy, a required
  challenges/risk-mitigation-box list, and at least one framework-diagram-zone (an issue-tree
  or a tapering strategy cascade) somewhere across the pair. The two decks diverge sharply on
  specific grid shape and on how the "resolving payoff" is expressed (see Synthesis decisions).
use_cases:
  - "An executive summary whose argument is too dense to compress onto one page even by this
     archetype's own dense-panel standards, and is instead deliberately serialized across two
     consecutive slides"
  - "A case-competition deck that wants to preview both the diagnostic backbone (segmentation,
     criteria, scorecard) and the resulting strategic recommendation as two linked exec-summary
     beats"
canvas:
  aspect_ratio: "16:9"
  grid: "Slide 1 of 2: top-band title chip + logo; 2-column dense body (context/challenges left, stats/deliverables/approach or growth-drivers/competitive right). Slide 2 of 2: top-band title chip + logo; either a 2-column upper half (segmentation + scorecard) resolving into one full-width recommendation panel, or 2 mirrored short-term/long-term strategy bands each with 3 lever columns plus a risk column."
  margins: "Very-dense on both slides of both decks; near-zero gutters between nested header chips and their content cards"
layout_zones:
  - zone_id: part-title
    position: "top-band"
    section_id: sec-part-title
  - zone_id: logo-mark
    position: "top-right"
    section_id: sec-logo-brand
  - zone_id: context-evidence
    position: "left column or left two-thirds"
    section_id: sec-context-evidence
  - zone_id: risk-callout
    position: "left-lower or right column"
    section_id: sec-risk-callout
  - zone_id: framework-diagram
    position: "left or right column (part-2 heavy)"
    section_id: sec-framework-diagram
  - zone_id: recommendation-or-claim
    position: "bottom-strip or full-width (part-2)"
    section_id: sec-recommendation-or-claim
  - zone_id: supporting-rationale
    position: "center columns"
    section_id: sec-supporting-rationale
reading_flow: >
  Each slide reads top-down from its "(n/2)" title chip, then left-to-right across its body
  columns; the pair together reads as diagnosis-and-context (part 1) resolving into
  scored/segmented recommendation logic (part 2), though the specific column arrangement differs
  substantially between the two contributing decks.
color_palette:
  note: "2 unrelated brand systems (avalon-suntzu: red/navy; renew-relead-8-0: forest-green/peach) — do not treat either as canonical."
  avalon_red: "#C0272D"
  renew_green: "#1B5E20"
typography:
  family: "Sans-serif in both members"
  weight_contrast: "Bold white text on solid-color title chips and section-header-chip bands; bold black inline emphasis on key figures within body text; large plain (non-badged) numerals used for risk-list ordinals in renew-relead-8-0"
iconography: "Flat, multicolor cartoon-style icon pack (avalon-suntzu: syringe, mountain-flag, coin-hand, gear-hands); flat two-tone corporate pictograms (renew-relead-8-0: debt/chart, leaf, globe, EV, battery) — both denotative, one icon per list item"
chart_patterns:
  - "single navy-filled area/line growth-projection chart with a CAGR callout arrow (avalon-suntzu p002 only)"
  - "no axis-based charts elsewhere across either deck's pair — quantitative content is bolded inline numerals, a root-and-branches issue-tree, a 4x3 Balanced Scorecard grid, or a tapering arrow-cascade diagram"
section_archetypes:
  - section_id: sec-part-title
    section_name: "Executive Summary (n/2) title chip"
    section_archetype: slide-title
    parent_slide_archetype: executive-summary
    relative_position: "top-band"
    section_purpose: "Identify which half of the two-part executive summary this slide is"
    expected_content_type: "arrow-shaped or solid-band chip reading 'EXECUTIVE SUMMARY (1/2)' or '(2/2)'"
    visual_priority: 3
    linked_block_schema_ids: ["blk.section-header-chip.001"]
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Present in all 4 contributing observations — the family's one universal, defining signal"
  - section_id: sec-logo-brand
    section_name: "Competition/sponsor logo"
    section_archetype: logo-strip
    parent_slide_archetype: executive-summary
    relative_position: "top-right corner"
    section_purpose: "Brand the slide with the case-competition identity"
    expected_content_type: "single wordmark logo"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Present in renew-relead-8-0's pair (2/4); absent from avalon-suntzu's pair"
  - section_id: sec-context-evidence
    section_name: "Case background / context evidence"
    section_archetype: evidence-block
    parent_slide_archetype: executive-summary
    relative_position: "left column or left two-thirds"
    section_purpose: "Ground the summary in company background, market opportunity, or policy/competitive facts before the recommendation"
    expected_content_type: "intro paragraph + supporting icon rows, or growth-opportunity chart + stat figures"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Present in 3/4 (avalon p002, renew p002, renew p003); absent in avalon p003, whose upper half is instead a segmentation/criteria framework diagram"
  - section_id: sec-risk-callout
    section_name: "Challenges / risks list (mitigation-less)"
    section_archetype: risk-mitigation-box
    parent_slide_archetype: executive-summary
    relative_position: "left-lower or right column"
    section_purpose: "Flag headwinds or risks attached to the strategy, without a paired mitigation column"
    expected_content_type: "3-5 icon + short-caption tiles or numbered risk items"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Present in 3/4 (avalon p002, renew p002, renew p003 — twice, once per strategy horizon); absent only in avalon p003"
  - section_id: sec-framework-diagram
    section_name: "Segmentation tree / scorecard / strategy cascade"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: executive-summary
    relative_position: "left or right column, typically on the '(2/2)' slide"
    section_purpose: "Show the analytical structure (segmentation criteria, Balanced Scorecard, or a tapering strategy cascade) underpinning the recommendation"
    expected_content_type: "root-and-branches issue-tree (avalon p003), 4x3 perspective grid (avalon p003), or a 3-tier tapering arrow cascade (renew p003)"
    visual_priority: 2
    linked_block_schema_ids: ["blk.issue-tree.001", "blk.funnel-diagram.001"]
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "avalon p003's evaluation-criteria tree uses blk.issue-tree.001's root-rect + elbow-connector + child-rect construction but with 6 sibling branches, above that block's typical 2-5 branch_count parameter — a genuine but stretched match, flagged for the block's own corpus-evidence review"
      - "renew p003's Ecosystem & Sustainability cascade is a GENUINE blk.funnel-diagram.001 match (wide-top to narrow-bottom tapering tiers, sequential-narrowing-of-scope semantics) though its tiers are diagonally cascaded arrow shapes rather than centered trapezoids, and it adds a cross-section annotation-layer connector into the adjacent risk list not in the base block anatomy — recorded as a variant, not a rejection"
      - "Present in 2/4 only — thin within this family, but distinguishes it from dense-panel-compression-grid, where framework diagrams are rarer still"
  - section_id: sec-recommendation-or-claim
    section_name: "Recommendation panel or claim banner"
    section_archetype: recommendation-panel
    parent_slide_archetype: executive-summary
    relative_position: "bottom-strip (full-width) or a full-width payoff panel"
    section_purpose: "State the resolving recommendation, scored option set, or strategic claim"
    expected_content_type: "4-column scored checklist panel (avalon p003), a dual-horizon boxed-statement pair (renew p002), or a full-sentence claim banner (renew p003, x2)"
    visual_priority: 1
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Present as recommendation-panel in 2/4 (avalon p003, renew p002); renew p003 instead expresses its payoff via 2 separate key-message-banner claim bands (Short Term / Long Term), not a recommendation-panel — recorded as an OPEN archetype-label variance, not merged into one, mirroring the same open question found in the dense-panel-compression-grid sibling family"
  - section_id: sec-supporting-rationale
    section_name: "Strategy-lever detail columns"
    section_archetype: supporting-rationale
    parent_slide_archetype: executive-summary
    relative_position: "center columns"
    section_purpose: "Detail each named strategy lever (operational efficiency, debt restructuring, revenue diversification, etc.) beneath its claim banner"
    expected_content_type: "3-5 dashed- or solid-border cards, each icon + bold lead phrase + one-sentence elaboration"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Present only in renew-relead-8-0's pair (2/4); avalon-suntzu uses a 3-fold numbered insight-card device for the equivalent content instead — a genuine archetype-label difference, not resolved"
block_schemas:
  - "blk.section-header-chip.001"
  - "blk.issue-tree.001"
  - "blk.funnel-diagram.001"
  - "blk.insight-card.001"
  - "blk.icon-label-list.001"
content_fit_rules:
  - "Fits an executive-summary argument dense enough to need 2 slides rather than 1 — if the
     content genuinely fits one page, use the dense-panel-compression-grid family instead"
  - "Part 1 typically carries context/opportunity/challenges; Part 2 typically carries the
     analytical structure (segmentation, scorecard, or strategy cascade) and the resolving
     recommendation — but the two contributing decks diverge enough on specifics that this
     ordering is a tendency, not a fixed rule (see Synthesis decisions)"
replication_rules:
  - "Keep the explicit '(1/2)' / '(2/2)' labeling in the title chip — this is the family's one
     universal, defining structural device"
  - "Keep a required risk/challenges list (risk-mitigation-box, mitigation-less variant) present
     on at least one of the two slides"
flexible_rules:
  - "Brand color and specific column/row grid are deck-owned and may flex freely between the 2
     contributing decks"
  - "The resolving payoff's archetype label (recommendation-panel vs. paired key-message-banner
     claim bands) may flex"
  - "A framework-diagram-zone (issue-tree, scorecard grid, or tapering cascade) may be present on
     either or neither slide of the pair"
anti_patterns:
  - "Do not compress this family's content back onto one slide — the 2-slide split is the
     defining device; a single-page version of this content belongs to
     dense-panel-compression-grid instead"
  - "Do not assume the '(2/2)' slide is always the 'answer' slide — renew-relead-8-0's pair
     distributes recommendation logic across BOTH parts (a dual-horizon panel in part 1, mirrored
     strategy bands in part 2), while avalon-suntzu concentrates its scored recommendation panel
     in part 2 only"
downstream_generation_notes: >
  Only 2 corroborating decks, and they diverge substantially on specific grid shape beyond
  sharing the "(1/2)/(2/2)" convention. This family should be treated as a real but narrow
  structural pattern (the split-summary device itself is well-evidenced and rare enough to be
  meaningful), not as a tightly specified visual template — downstream generation should honor
  the 2-part split and required risk list, but expect to improvise the rest per-deck.
token_overrides:
  note: "Two unrelated brand systems (avalon-suntzu red/navy; renew-relead-8-0 forest-green/peach) — no shared token set."
---

## Visual description

Both decks split their executive summary across two consecutive slides, each opening with an
arrow-shaped or solid-band title chip reading "EXECUTIVE SUMMARY (1/2)" or "(2/2)" and (in one
deck) a sponsor logo top-right. avalon-suntzu's first slide pairs a left-column case-background/
growth-chart/challenges stack with a right-column stat-trio/deliverables/10-step-chevron stack;
its second slide resolves a segmentation + evaluation-criteria tree and a Balanced Scorecard grid
into one full-width, 4-column scored recommendation panel. renew-relead-8-0's first slide pairs a
left-third case-background/challenges stack with a right-two-thirds growth-drivers and
competitive-landscape evidence block, closing in a bottom-strip dual-horizon recommendation-logic
panel; its second slide mirrors two full-width strategy bands (Short Term, Long Term), each with
3 lever columns and an adjacent numbered risk column, the second band closing in a tapering
arrow-cascade diagram pointing into its own risk list.

## When to use / when not

Use when an executive-summary argument is deliberately serialized across two slides rather than
compressed onto one — signaled by an explicit "(1/2)/(2/2)" (or equivalent) label in the title.
Do not use for a single-page dense summary (see `dense-panel-compression-grid`), and do not use
when the split is merely a content-overflow accident rather than an intentional structural device
— both contributing decks treat the split as a deliberate two-beat narrative (diagnosis-then-
resolution or dual-horizon-then-mirrored-detail), not an overflow fix.

## Section composition

Required across all 4 observations: the "(n/2)" title chip. Required across 3/4: evidence-block
context panel, risk-mitigation-box challenges/risk list. Optional and genuinely divergent between
the two decks: framework-diagram-zone (2/4), a recommendation-panel-labeled payoff (2/4, with
renew-relead-8-0's p003 instead using 2 key-message-banner claim bands), supporting-rationale
lever-detail columns (2/4, renew-relead-8-0 only), logo-strip (2/4, renew-relead-8-0 only).

## Synthesis decisions

- **OPEN — payoff-zone archetype label, not merged into one:** avalon p003 and renew p002 use a
  recommendation-panel; renew p003 instead uses 2 separate key-message-banner claim bands for the
  same structural role. This mirrors the identical open question flagged in the sibling
  dense-panel-compression-grid family — both readings are kept.
- **OPEN — part-1/part-2 content split, not averaged:** avalon-suntzu concentrates its scored
  recommendation logic entirely in part 2, while renew-relead-8-0 distributes recommendation
  content across BOTH parts (a dual-horizon panel already in part 1). The two decks do not agree
  on which half of the pair carries "the answer" — recorded as a content_fit tendency, not a
  fixed rule.
- **Thin evidence (OPEN):** only 2 corroborating decks (4 observations). Confidence is set to
  0.72 (usable, but only just) — base mean of the 4 observation confidences is 0.91, but that
  mean is held down substantially given how much the specific grid diverges between the two
  decks beyond the shared "(1/2)/(2/2)" device; this is not treated as a confident, tightly
  specified template.
- Not merged with `dense-panel-compression-grid`: none of that family's 9 members use a
  "(1/2)/(2/2)" split, and this family's own 4 members all do — a clean, non-overlapping
  structural signal.

## Source gallery

- src.strategy-avalon-suntzu, pages 2-3 (obs.strategy-avalon-suntzu.p002, p003)
- src.strategy-renew-relead-8-0, pages 2-3 (obs.strategy-renew-relead-8-0.p002, p003)
