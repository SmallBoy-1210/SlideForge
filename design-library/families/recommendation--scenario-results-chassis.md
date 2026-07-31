---
spec_id: spec.recommendation.scenario-results-chassis.001
spec_name: "Scenario Results Chassis"
slide_archetype: recommendation
design_family: scenario-results-chassis
source_references:
  - source_id: src.test5
    pages: [8, 11]
    note: >-
      Single-source spec (both pages from src.test5). obs.test5.p008:
      Scenario 1 detailed results (demand-share donut + leg-cost notes, left;
      total-cost donut, center; mill-capacity table + hubs-WH note, right) —
      its own family_hints explicitly flag this as dropping the pill-header/
      dashed-arrow quadrant motif used elsewhere in the deck, in favor of a
      "plain 3-column results layout." obs.test5.p011: closing scenario
      comparison + recommendation (comparison table, left; cost-curve chart +
      boxed recommendation-panel, right) — retains a magenta "Results" pill
      header. OPEN structural conflict — see Synthesis decisions.
confidence: 0.65
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >
  Both members open with the deck's 6-tab purple nav strip inside the pink
  chassis border, but diverge below it. p008 renders a dense, plain
  3-column results layout with thin blue arrow rules separating columns and
  no pill-shaped zone headers — a denser, more table-like register than the
  rest of the deck. p011 retains a single magenta "Results" pill header over
  a full-height 12-row x 4-column scenario-comparison table (recommended
  column outlined for emphasis), paired on the right with a small 4-point
  cost-curve chart and a boxed, navy-headed "Business Recommendations" panel
  with 4 bolded-lead-in bullets. Both members share the multi-ring donut
  cost-chart convention and rupee/percentage-figure emphasis, but their
  header/chrome treatment is not consistent between them.
use_cases:
  - "Scenario-by-scenario results slides within a longer analytical deck, presenting cost/demand breakdowns for one chosen scenario in detail."
  - "The deck's closing recommendation slide, pairing an all-scenario comparison table with a cost-optimality chart and a boxed recommendation-panel naming the chosen option."
canvas:
  aspect_ratio: "16:9"
  margins: "Consistent pink-chassis outer frame retained on both members; internal column spacing is tighter/table-like on p008, more generously split into 2 stacked blocks on p011's right column."
layout_zones:
  - zone_id: zone-nav-strip
    position: top-band
    approx_size: "full-width, thin band"
    section_id: sec-nav-tabs
  - zone_id: zone-left-column
    position: "left column"
    approx_size: "~33-40% width, full height"
    section_id: sec-left-evidence
  - zone_id: zone-center-or-chart
    position: center
    approx_size: "~25-33% width"
    section_id: sec-center-content
  - zone_id: zone-right-column
    position: "right column"
    approx_size: "~33% width, full height"
    section_id: sec-right-content
reading_flow: >
  Nav strip, then left column top-to-bottom, then center content, then right
  column top-to-bottom (table/notes structure on p008; chart-then-panel
  structure on p011).
color_palette:
  chassis_border: "#C0176B magenta (pill header on p011; absent as a header device on p008)"
  donut_primary: "#12235A navy blue dominant donut-chart ring color"
  donut_secondary: "#8E1B48 maroon fixed-cost donut segment"
  table_header_purple: "#E1BEE7 light-purple table header row fill (p011)"
  table_row_green: "#C8E6C9 light-green alternating table row fill (p011)"
  recommendation_panel: "#FDF3D8 cream fill, #12235A navy header bar (p011)"
typography:
  header: "Bold sans-serif pill header (p011) or plain bold column labels with no pill fill (p008)"
  body: "Plain sans-serif; bold spans for cost/percentage figures and scenario names"
iconography: "Rupee-symbol glyphs prefix cost callouts (p008); small up/down colored arrow glyphs beside cost deltas (p011); no illustrative icons on either page."
chart_patterns:
  - "multi-ring donut chart with a center total-cost label"
  - "small 4-point line/cost-curve chart (p011)"
  - "alternating-row comparison data table with an emphasis outline on the recommended column (p011)"
section_archetypes:
  - section_id: sec-nav-tabs
    section_name: "Deck section tab strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: recommendation
    relative_position: top-band
    section_purpose: "Orients the audience within the deck flow (Scenario Analysis / Conclusion)."
    expected_content_type: "6-tab horizontal strip; active tab lighter fill"
    visual_priority: 4
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
  - section_id: sec-left-evidence
    section_name: "Left-column evidence"
    section_archetype: evidence-block
    parent_slide_archetype: recommendation
    relative_position: "left column"
    section_purpose: "Documents supporting cost/demand-share detail (p008) or lays out the full-scenario comparison table (p011)."
    expected_content_type: "demand-share donut + 3 stacked leg-cost notes (p008), or a 12-row x 4-column scenario comparison table with the recommended column outlined (p011)"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.section-header-chip.001"]
    section_specific_rules:
      - "OPEN CONFLICT: this zone is table-and-note-based with no pill header on p008, but is a single comparison-criterion-row table under a magenta pill header on p011 — see Synthesis decisions."
  - section_id: sec-center-content
    section_name: "Total-cost breakdown / cost curve"
    section_archetype: stat-cluster
    parent_slide_archetype: recommendation
    relative_position: center
    section_purpose: "Shows the scenario's full cost composition (p008) or confirms the cost-optimal scenario visually (p011)."
    expected_content_type: "multi-ring donut chart with center total-cost label (p008), or a small 4-point cost-curve line chart (p011)"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-right-content
    section_name: "Right-column supporting detail / recommendation panel"
    section_archetype: recommendation-panel
    parent_slide_archetype: recommendation
    relative_position: "right column"
    section_purpose: "Provides mill-capacity supporting detail (p008), or states the recommended scenario and business rationale (p011)."
    expected_content_type: "9-row mill-capacity data table + short note (p008), or a boxed navy-headed 'Business Recommendations' panel with 4 bolded-lead-in bullets (p011)"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "OPEN CONFLICT: this zone is a plain data table on p008 but a dedicated boxed recommendation-panel block on p011 — p011's own extraction calls it 'this deck's only recommendation-panel instance.' See Synthesis decisions."
block_schemas:
  - "blk.chevron-nav-strip.001"
  - "blk.section-header-chip.001"
content_fit_rules:
  - "Fits either a single-scenario deep-dive (3-column cost/demand/capacity breakdown, p008) or an all-scenario comparison-plus-recommendation close (table + chart + panel, p011) — the two members serve different points in the analytical narrative, not interchangeable content."
  - "Recommendation panel (where present) fits exactly 4 bolded-lead-in bullets covering cost, flexibility, sensitivity, and risk resilience."
replication_rules:
  - "Nav strip and pink chassis border persist on both members regardless of the pill-header/table-chrome divergence below them — the one confirmed constant."
  - "Multi-ring donut with a center total-cost figure is the shared cost-visualization device across both members."
  - "CAVEAT: both members are from a single source deck (src.test5) and disagree on pill-header/chrome treatment (see anti_patterns and Synthesis decisions) — capped well under the rubric's 0.69 single-source ceiling at 0.65 to reflect the unresolved conflict."
flexible_rules:
  - "Presence of a pill-shaped zone header versus a plain column-label treatment is genuinely unresolved between the two members — downstream generation should treat both as valid within this family rather than forcing one."
  - "Right-column content type (data table vs. dedicated recommendation-panel block) flexes with whether the slide is a mid-sequence scenario deep-dive or the deck's closing recommendation."
anti_patterns:
  - "Do not assume the pill-header/dashed-arrow quadrant motif is required for every recommendation slide in this chassis family — p008 demonstrates a deliberate, denser 'results/appendix-like' sub-treatment that drops it entirely while keeping the same nav strip and border."
  - "Do not drop the nav strip or pink chassis border even when the pill-header device is dropped — p008 keeps both even as it strips the pill headers, showing these are independent design choices, not a package deal."
downstream_generation_notes: >
  Because the two members disagree on chrome (pill header vs. plain), a
  downstream generator should treat "pill header present" as a slide-level
  flag to be set per use case (mid-sequence results page = optional; closing
  recommendation page = more likely present) rather than a fixed family rule.
token_overrides:
  note: >
    Donut-chart color set (navy/maroon) and table banding colors
    (light-purple/light-green) are this deck's own chassis system: high
    internal reliability (source consistency_score 0.85) but scoped to this
    competition template.
---

## Visual description

Both members open with the deck's 6-tab purple nav strip inside the pink
chassis border. p008 then drops into a dense, plain 3-column results layout
with thin blue arrow rules separating columns and no pill-shaped zone
headers: a small demand-share donut and leg-cost notes on the left, a large
total-cost donut with a center label in the middle, and a mill-capacity data
table plus a short note on the right — a noticeably more table-like, less
"designed" register than the deck's other analytical pages. p011, by
contrast, keeps a single magenta "Results" pill header over a full-height
12-row x 4-column scenario-comparison table with the recommended column
outlined in a dark border, paired on the right with a small 4-point cost-
curve chart above a boxed, cream-filled, navy-headed "Business
Recommendations" panel listing 4 bolded-lead-in bullets.

## When to use / when not

Use when: the deck needs either (a) a single-scenario results deep-dive that
can afford a denser, plainer table-based register, or (b) a closing
recommendation slide pairing an all-scenario comparison table with a
dedicated boxed recommendation-panel. Do not use when the slide needs the
full pill-header/dashed-arrow quadrant chassis used by this deck's
`diagnosis` pages — this family is specifically the point where that motif
is either dropped (p008) or partially retained (p011), not the diagnosis
chassis itself (see `spec.diagnosis.pink-border-pill-quadrant.001`).

## Section composition

Required on both members: `deck-navigation-tab` (nav strip), `evidence-block`
(left-column detail), `stat-cluster` (center cost visualization),
`recommendation-panel`/evidence zone (right column). Ordering and internal
chrome (pill header vs. plain) is not consistent between members — see Open
conflicts below.

Order: nav strip -> left column -> center -> right column.

## Synthesis decisions

- **OPEN — pill-header presence is not settled.** p011 retains a magenta
  "Results" pill header over its comparison-table zone; p008 has no
  pill-shaped zone headers anywhere, using plain column labels instead. Its
  own family_hints explicitly call this out: "Drops the pill-header/dashed-
  arrow quadrant motif seen on pp2-3/6-7 in favor of a plain 3-column
  results layout — a denser 'results/appendix-like' sub-treatment within the
  same pink-border/nav-tab chassis." Both readings are kept; the section
  entries above are marked OPEN CONFLICT rather than resolved toward either
  reading. The orchestrator may want to split this into two named
  sub-families once a second example of either mode surfaces — at n=1 each,
  that split would currently be thin-evidence on its own.
- **OPEN — right-column content type is not settled.** p008's right column
  is a plain data table; p011's right column is a dedicated boxed
  recommendation-panel block, which its own extraction calls "this deck's
  only recommendation-panel instance." This is recorded as a flexible rule
  (content type depends on sequence position: mid-scenario vs. closing
  slide), not resolved as one being the "standard" treatment.
- Confidence set to 0.65, below the rubric's 0.69 single-source ceiling:
  both members are from a single source deck (mean member confidence 0.825)
  and carry a genuine unresolved structural conflict on top of the
  single-source cap, warranting the additional downward adjustment.
  `status: review-required`.

## Source gallery

- `src.test5`, p.8 (obs.test5.p008) — Scenario 1 detailed results, plain
  3-column layout.
- `src.test5`, p.11 (obs.test5.p011) — closing scenario comparison +
  recommendation, pill-header + boxed recommendation panel.
