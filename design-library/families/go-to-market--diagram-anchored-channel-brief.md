---
spec_id: spec.go-to-market.diagram-anchored-channel-brief.001
spec_name: "Go-to-Market — Diagram-Anchored Channel Brief"
slide_archetype: go-to-market
design_family: diagram-anchored-channel-brief
source_references:
  - source_id: src.finance-hdfc-life-aspire
    pages: [7]
    note: "7Ps marketing-mix table (left) + segmentation/targeting + Gen-Z positioning map (right)."
  - source_id: src.strategy-ab-inbev
    pages: [6]
    note: "Distribution/pricing map (left) + pricing table + quick-commerce fulfillment flow (right)."
  - source_id: src.marketing-asian-paints-canvas-2024
    pages: [16, 17]
    note: >
      p016: décor-category opportunity matrix + Channel/Consumer Venn diagram. p017: single
      framework-diagram-zone, minimal supporting text — sparsest member of this cluster.
  - source_id: src.others-mv-cityspace
    pages: [8]
    note: "AIM framework table + nested-triangle growth-journey diagram + stakeholder columns."
  - source_id: src.strategy-natwest-2022
    pages: [5]
    note: "Phase-chevron + wave-path touchpoint-to-channel diagram, framing text above."
confidence: 0.74
status: usable
visual_summary: >
  A plain or lightly-styled slide title (no card grid, no rotated tabs, no gradient-banner
  chrome) sits above one or two large framework-diagram-zone elements that carry the visual
  weight of the argument — 4P/7Ps tables, competitive-positioning or opportunity-fit maps,
  Venn diagrams, nested-triangle growth frameworks, or touchpoint-to-channel flow diagrams.
  Supporting evidence (segmentation/targeting statements, pricing tables, stakeholder columns)
  fills any remaining canvas as plain header-bar-topped boxes, never as dashed-border cards or
  colored chip grids. Corroborated across 5 independent decks with no shared color system.
use_cases:
  - "A go-to-market argument built primarily on a strategic framework or map (4Ps/7Ps,
     positioning map, Venn diagram, opportunity matrix) rather than on channel-mix cards or a
     phased timeline"
  - "Decks with a plain, low-decoration consulting aesthetic that want the diagram itself,
     not chrome or card styling, to carry the argument"
canvas:
  aspect_ratio: "16:9"
  grid: "Top-left or top-band title; body split 1-2 large diagram zones (left-dominant,
    right-column, or side-by-side) with plain evidence-block support"
  margins: "Dense but diagram-led; header-bar-topped boxes for supporting text, no card
    grid or dashed borders"
layout_zones:
  - zone_id: title
    position: "top-left or top-band"
    section_id: sec-title
  - zone_id: primary-diagram
    position: "left two-thirds or left-half"
    section_id: sec-primary-diagram
  - zone_id: secondary-diagram
    position: "right column or right-half (lower)"
    section_id: sec-secondary-diagram
  - zone_id: evidence-support
    position: "right column (upper) or flanking the diagrams"
    section_id: sec-evidence-support
reading_flow: >
  Title, then top-to-bottom or left-to-right through the primary diagram (the argument's main
  evidence), with a secondary diagram or supporting evidence column read in parallel or
  immediately after.
color_palette:
  note: >
    No shared palette across the 5 contributing decks — see Synthesis decisions. Each deck
    supplies its own brand accent: HDFC blue (#1B6FB5), AB InBev red/navy (#C0272D/#1F3B73),
    Asian Paints red-orange/purple (#EE3A21/#5B1F8C), mv-cityspace purple (#4B1E73), Natwest
    purple/mauve/blush (#4B2E5B/#8B6FA8/#FCE9E9).
typography:
  font_tendency: "Sans-serif throughout across all 5 decks; bold lead-ins within bullets is the
    one recurring typographic convention; header-bar-topped boxes (dark fill, white bold text)
    recur on 3 of 5 decks for supporting evidence zones"
iconography: "Not a shared convention — ranges from simple flat line icons per framework row
  (HDFC) to product-can photography (AB InBev) to none (Asian Paints p017)"
chart_patterns:
  - "2x2 or scatter positioning maps with logos/labels as data points, not plotted values"
  - "Venn diagrams and nested-triangle frameworks used as argument structure, not data charts"
  - "Wave-path/ribbon touchpoint flow diagrams (Natwest) — a distinct diagram grammar from the
     others, still framework-diagram-zone"
section_archetypes:
  - section_id: sec-title
    section_name: "Plain slide title"
    section_archetype: slide-title
    parent_slide_archetype: go-to-market
    relative_position: "top-left or top-band"
    section_purpose: "Names the go-to-market topic without card-grid or gradient-banner chrome."
    expected_content_type: "bold header text, optionally with a small corner logo"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-primary-diagram
    section_name: "Primary framework/positioning diagram"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: go-to-market
    relative_position: "left two-thirds, left-half, or full-width"
    section_purpose: "Carries the dominant visual argument — a marketing-mix table, a
      positioning/opportunity map, or a channel/stakeholder framework."
    expected_content_type: "varies: 7Ps vertical-label table, region/pin-marker map, 2-axis
      opportunity matrix, Venn diagram, nested-triangle framework, wave-path touchpoint diagram"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-secondary-diagram
    section_name: "Secondary diagram (where present)"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: go-to-market
    relative_position: "right column or lower half"
    section_purpose: "Adds a second framework view (e.g. a positioning map alongside a
      marketing-mix table, or a fulfillment-flow diagram alongside a distribution map)."
    expected_content_type: "a second, distinct diagram type from the primary zone"
    visual_priority: 1
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Present on 3 of 6 observations (hdfc-life-aspire p007, ab-inbev p006, mv-cityspace
         p008); absent on the sparser canvas-2024 p017 and single-diagram natwest-2022 p005."
  - section_id: sec-evidence-support
    section_name: "Supporting evidence/rationale box"
    section_archetype: evidence-block
    parent_slide_archetype: go-to-market
    relative_position: "flanking or beneath the diagram zones"
    section_purpose: "States segmentation, targeting, pricing, or stakeholder detail supporting
      the diagram's argument."
    expected_content_type: "header-bar-topped box with icon-led bold-lead-in bullets, or a
      plain data table"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
block_schemas: ["blk.pin-marker-map.001"]
content_fit_rules:
  - "Fits a go-to-market argument whose evidentiary weight is carried by 1-2 strategic
     frameworks or maps rather than by channel cards, a phased timeline, or branded chrome"
  - "Scales from a single sparse diagram (canvas-2024 p017) up to a dense two-diagram-plus-
     evidence page (hdfc-life-aspire p007, ab-inbev p006)"
replication_rules:
  - "Keep the diagram(s) as the visually dominant element(s) — no card-grid or dashed-border
     styling should compete with them for visual priority"
  - "Keep supporting evidence in plain header-bar-topped boxes or tables, not decorative cards"
flexible_rules:
  - "Number of framework-diagram-zone elements flexes from 1 to 2"
  - "Diagram type flexes freely (marketing-mix table, positioning map, Venn, opportunity
     matrix, nested-triangle, touchpoint-flow) — the shared trait is dominance, not a specific
     diagram grammar"
  - "Color palette is entirely deck-specific — see token_overrides and Synthesis decisions"
anti_patterns:
  - "Do not add a dashed-border card grid or a rotated-tab labeling system — those are this
     archetype's other families' signatures, not this one's"
  - "Do not assume a shared color token exists for this family — none was found across the 5
     contributing decks (see Synthesis decisions)"
downstream_generation_notes: >
  This is the most cross-deck-corroborated go-to-market family identified in this pass (5
  independent decks, 6 observations) — stronger structural evidence than any single-source
  family in this archetype, but the total absence of a shared color signal means downstream
  generation must always request/derive brand tokens separately rather than inheriting one from
  this spec.
token_overrides:
  note: "No shared palette across contributing decks; supply brand tokens per target project."
---

## Visual description

A plain, lightly-styled title (sometimes with a small corner logo, never a gradient banner or
rotated tab) sits above one or two large framework-diagram-zone elements — a 7Ps marketing-mix
table, a region/pin-marker distribution map, a 2-axis opportunity or positioning matrix, a Venn
diagram, a nested-triangle growth framework, or a wave-path touchpoint-to-channel diagram.
Supporting evidence (segmentation criteria, pricing tables, stakeholder columns) fills any
remaining canvas in plain header-bar-topped boxes. No card grids, dashed borders, or branded
chrome systems appear anywhere in this family.

## When to use / when not

Use where the go-to-market argument's evidentiary weight rests on a strategic framework or map
rather than on channel-mix cards, a phased rollout timeline, or branded competition chrome. Do
not use where the plan's substance is a set of parallel short topics better served by cards
(see this archetype's card-grid sibling families), or where phasing/budget is the point (see
the phase-rail/timeline sibling families).

## Section composition

Required, in observed order: plain title (slide-title) -> primary framework diagram
(framework-diagram-zone) -> optional secondary diagram -> optional supporting evidence box(es).
The secondary diagram was present on 3 of 6 observations; its absence on the remaining 3 is
treated as a legitimate density variant (this family scales from one sparse diagram up to a
dense two-diagram page), not a structural conflict.

## Synthesis decisions

- **Cross-deck corroboration (the strongest in this batch).** 6 observations across 5
  independent decks (finance-hdfc-life-aspire, strategy-ab-inbev, marketing-asian-paints-
  canvas-2024 x2, others-mv-cityspace, strategy-natwest-2022) — none sharing a competition
  edition or template — independently converge on the same structural signature: plain title +
  1-2 dominant framework diagrams + plain-box evidence support, with zero card grids or
  branded-chrome systems. Confidence set at 0.74, above the single-source cap, reflecting +0.05
  for 3+ consistent independent sources per the confidence rubric.
- **OPEN — no shared color palette.** Despite strong structural agreement, the 5 decks use
  five entirely unrelated color systems (HDFC blue, AB InBev red/navy, Asian Paints
  red-orange/purple, mv-cityspace purple, Natwest purple/mauve/blush). This is recorded as an
  open item rather than averaged into one invented "family palette" — downstream generation
  must source brand tokens per target project, not from this spec.
- **OPEN — two incompatible diagram grammars within one deck.** The Natwest-2022 source notes
  its own p002 uses a straight-line circular-badge customer-journey diagram while p005 (this
  family's member) uses a curved wave-path/hexagon-tag diagram — the source record itself flags
  these as visually irreconcilable within one deck. Only p005 is included here; p002's
  straight-line variant is not claimed as evidence for this family.
- Kept `review-required` rather than `usable` despite the 0.74 score because the palette and
  diagram-grammar diversity, while individually flagged as flexible rather than conflicting,
  compound to a level the orchestrator should review before promoting.

## Source gallery

- src.finance-hdfc-life-aspire, page 7 — 7Ps marketing mix + segmentation/targeting +
  Gen-Z positioning map.
- src.strategy-ab-inbev, page 6 — Distribution/pricing map + pricing table + quick-commerce
  fulfillment flow.
- src.marketing-asian-paints-canvas-2024, page 16 — Décor-category opportunity matrix +
  Channel/Consumer Venn diagram.
- src.marketing-asian-paints-canvas-2024, page 17 — Single framework-diagram-zone, minimal text.
- src.others-mv-cityspace, page 8 — AIM framework + nested-triangle growth journey +
  stakeholder columns.
- src.strategy-natwest-2022, page 5 — Phase chevron + wave-path touchpoint-to-channel diagram.
