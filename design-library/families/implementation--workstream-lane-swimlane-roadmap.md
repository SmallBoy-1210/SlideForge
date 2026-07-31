---
spec_id: spec.implementation.workstream-lane-swimlane-roadmap.001
spec_name: "Implementation — Workstream-Lane Swimlane Roadmap"
slide_archetype: implementation
design_family: workstream-lane-swimlane-roadmap
source_references:
  - source_id: src.finance-sud-life
    pages: [8]
    note: "Strict 5-phase x 5-workstream grid (Product/Marketing/Principles/Entry-gates/Risks)."
  - source_id: src.prod-analytics-publicis-sapient-prod-spotlight
    pages: [10]
    note: "Owner-lane rows x quarter-column Gantt with curved dependency connectors + legend."
  - source_id: src.strategy-asianpaintschainreaction
    pages: [7]
    note: "Phase-header + blk.colored-cell-gantt.001 workstream lane + risk-impact matrix below."
  - source_id: src.strategy-sunpharma
    pages: [10]
    note: "T0-5 timeline + 8 grouped workstream lanes (growing-intensity arrow-bar variant)."
  - source_id: src.marketing-asian-paints-canvas-2024
    pages: [20]
    note: "phase-row + workstream-lane + annotation-layer."
  - source_id: src.marketing-itc-interrobang-2024
    pages: [11]
    note: "workstream-lane + dependency-note, no separate phase-row/timeline header section."
  - source_id: src.strategy-ab-inbev
    pages: [10]
    note: "workstream-lane + candidate:kpi-tag-list, sparse, no explicit phase-row/timeline section."
  - source_id: src.strategy-ey-quest
    pages: [11]
    note: "workstream-lane + evidence-block + chart-zone, sparse single-lane instance."
  - source_id: src.strategy-renew-relead-8-0
    pages: [14]
    note: "phase-row + workstream-lane + evidence-block + framework-diagram-zone."
  - source_id: src.strategy-unstop-talent-park
    pages: [8]
    note: >
      workstream-lane + risk-mitigation-box; shares this deck's own distinct gold/navy/
      dashed-border chrome (see implementation--unstop-talent-park-plan-cascade) rather than a
      neutral treatment — included here for its structural swimlane match, flagged as a
      chrome outlier within this cluster.
  - source_id: src.prod-analytics-winzoboss5-national
    pages: [9]
    note: "workstream-lane + phase-row + timeline-band + milestone-row, dense multi-zone page."
confidence: 0.73
status: usable
visual_summary: >
  A time axis — usually a phase-row banner or timeline-band header, occasionally embedded
  within the lanes themselves rather than as a separate section — is crossed with 2 or more
  workstream-lane rows, each detailing one function's (Product, Marketing, Operations,
  solution-area, etc.) activities per time-slice. Additional lane types recur across
  contributing decks: owner-responsibility-box (who owns each lane), dependency-note
  (Go/No-Go gates between phases), and risk-mitigation-box (a closing risk/mitigation lane).
  Rendering of the "lane" itself varies: strict shaded-cell tables (blk.colored-cell-gantt.001),
  rounded colored task bars with curved dependency connectors, or growing color-intensity
  arrow bars — all read as the same underlying swimlane grammar.
use_cases:
  - "An execution roadmap that must show multiple functions'/workstreams' activities against
     one shared time axis, optionally gated by dependency/entry-gate rules or closed with a
     risk-mitigation lane"
  - "Agile/product delivery plans crossing team-owner rows against a quarter or phase axis"
canvas:
  aspect_ratio: "16:9"
  grid: "Top-band title; time-axis header (phase-row or timeline-band) directly above or
    embedded in a stack of workstream-lane rows; optional risk/dependency lane closing the grid"
  margins: "Very dense; rigid column/row grid alignment is the dominant spacing signature"
layout_zones:
  - zone_id: title
    position: "top-band or top-left"
    section_id: sec-title
  - zone_id: time-axis
    position: "upper-band, full-width"
    section_id: sec-time-axis
  - zone_id: workstream-lanes
    position: "body, full-width, majority of slide height"
    section_id: sec-workstream-lanes
  - zone_id: dependency-or-owner-lane
    position: "within or beneath the lane stack"
    section_id: sec-dependency-owner
  - zone_id: risk-lane
    position: "bottom band"
    section_id: sec-risk-lane
reading_flow: >
  Title, then the time axis left-to-right, then down each workstream lane (or across a lane
  left-to-right through all time-slices) — the grid supports both reading directions equally.
color_palette:
  note: >
    No shared palette across the 10 contributing decks — each supplies its own brand accent.
    Recurring role, not hex, is consistent: one accent color marks the active/highlighted
    time-slice, a second marks lane-group category shading. See Synthesis decisions.
typography:
  font_tendency: "Sans-serif throughout across all contributing decks; small caption-sized
    body text is common given the density; bold lane/phase headers"
iconography: "Not a shared convention — ranges from one flat icon per lane-group (sunpharma,
  sud-life) to none (publicis-sapient, ab-inbev)"
chart_patterns:
  - "blk.colored-cell-gantt.001 in at least 2 variants: uniform single-hue fill
     (asianpaintschainreaction) and growing-intensity arrow bars (sunpharma)"
  - "Rounded colored task bars with curved dependency connectors, a Jira/Monday.com-style
     rendering (publicis-sapient)"
section_archetypes:
  - section_id: sec-title
    section_name: "Roadmap/plan title"
    section_archetype: slide-title
    parent_slide_archetype: implementation
    relative_position: "top-band or top-left"
    section_purpose: "Names the execution roadmap topic, plainly."
    expected_content_type: "short bold topic label, not a claim sentence"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-time-axis
    section_name: "Phase or timeline header"
    section_archetype: phase-row
    parent_slide_archetype: implementation
    relative_position: "upper-band, full-width"
    section_purpose: "Establishes the shared time axis every workstream lane is plotted against."
    expected_content_type: "named phases with date ranges, OR a quarter/T-number timeline axis"
    visual_priority: 1
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Present as a distinct section on 9 of 11 observations; absent on strategy-ab-inbev
         p010 and marketing-itc-interrobang-2024 p011, where the time signal is folded into
         the workstream-lane cells themselves rather than broken out — flagged as an OPEN
         internal-composition disagreement rather than resolved by force-adding a phase-row."
      - "May render as timeline-band (quarter/T-number axis) instead of phase-row (named
         phases) — both fulfil the same structural role and are treated as interchangeable
         for this section."
  - section_id: sec-workstream-lanes
    section_name: "Workstream/function lane rows"
    section_archetype: workstream-lane
    parent_slide_archetype: implementation
    relative_position: "body, full-width, majority of slide height"
    section_purpose: "Details what each function/workstream does in each time-slice."
    expected_content_type: "2-8 lane rows, each a time-sliced sequence of task/milestone cells
      or bars"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Lane count ranges from 2 (publicis-sapient) to 8 (sunpharma) across contributing
         decks — genuinely variable, not a fixed count."
      - "Cell rendering varies (shaded table, task bars, arrow bars) — see chart_patterns."
  - section_id: sec-dependency-owner
    section_name: "Owner or dependency-gate lane"
    section_archetype: owner-responsibility-box
    parent_slide_archetype: implementation
    relative_position: "left column (owner) or within the lane stack (dependency)"
    section_purpose: "Identifies which team owns each lane, or states the Go/No-Go condition
      gating progression between phases."
    expected_content_type: "team/role labels per lane, OR dashed 'must be true' boxes linked
      by double-headed arrows between phases"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Renders as owner-responsibility-box (publicis-sapient, prod-analytics-winzoboss5-
         national) or as dependency-note (finance-sud-life's entry-gates lane, itc-
         interrobang-2024) depending on the deck — both recorded as this same optional
         section role."
  - section_id: sec-risk-lane
    section_name: "Risk/mitigation closing lane"
    section_archetype: risk-mitigation-box
    parent_slide_archetype: implementation
    relative_position: "bottom band"
    section_purpose: "Names risks that could derail the plan, optionally paired with
      mitigations."
    expected_content_type: "risk cells per phase, or a 3-item risk/mitigation pair list"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-fixed
block_schemas: ["blk.colored-cell-gantt.001"]
content_fit_rules:
  - "Fits an execution plan spanning 2-8 distinct workstreams/functions that all need to be
     shown against one shared time axis"
  - "Scales from a sparse 1-lane instance (strategy-ey-quest) to a dense 5x5 grid
     (finance-sud-life) or 8-lane grouped grid (strategy-sunpharma)"
replication_rules:
  - "Keep workstream-lane rows aligned to a single shared time axis, whether that axis is a
     rendered phase-row/timeline-band or implicit within the lane cells"
  - "Keep the shaded-cell/colored-bar table construction — no native PowerPoint Gantt chart
     object was observed anywhere in this cluster, consistent with corpus-wide convention"
flexible_rules:
  - "Lane count flexes from 2 to 8"
  - "Time-axis rendering flexes between phase-row (named phases) and timeline-band
     (quarter/T-number axis), and may be omitted as a separate section entirely"
  - "Owner/dependency/risk lanes are all optional and independently present or absent"
  - "Color palette and cell-rendering style (shaded table vs. task bars vs. arrow bars) are
     entirely deck-specific — see Synthesis decisions"
anti_patterns:
  - "Do not assume a single fixed Gantt-cell rendering — at least 3 distinct visual variants
     were observed (uniform shaded cells, growing-intensity arrow bars, rounded task bars with
     dependency connectors) all serving the identical structural role"
  - "Do not assume a shared color token exists for phase or lane-group coding"
downstream_generation_notes: >
  This is one of the two flagship implementation families identified in this pass (11
  observations, 10 independent decks). blk.colored-cell-gantt.001 already exists as a corpus
  block and directly grounds the sec-workstream-lanes section in at least 2 of these
  observations; orchestrator should consider whether the owner-lane and dependency-gate
  variants documented here warrant new block schemas of their own.
token_overrides:
  note: "No shared palette; each contributing deck supplies its own brand accent and lane-group
    color coding. See per-source token_readings in the individual observation records."
---

## Visual description

A time axis — named phases with date ranges, or a quarter/T-number timeline — sits above (or is
folded into) a stack of 2-8 workstream-lane rows, each detailing one function's activities per
time-slice. The lane cells themselves render in at least three distinct visual grammars across
the corpus: uniform or per-phase shaded table cells (blk.colored-cell-gantt.001), rounded
colored task bars linked by curved dependency connectors, or growing color-intensity arrow
bars. Optional additional lanes name who owns each row (owner-responsibility-box), gate
progression between phases with explicit Go/No-Go conditions (dependency-note), or close the
grid with a risk/mitigation row.

## When to use / when not

Use for any execution roadmap that must show multiple functions or workstreams against one
shared time axis — the archetype's single strongest, most cross-deck-corroborated treatment.
Do not use for a single linear rollout with no distinct parallel workstreams; see this
archetype's `phased-timeline-narrative` sibling family for that simpler case.

## Section composition

Required, in observed order: title -> time axis (phase-row or timeline-band; present as its
own section on 9 of 11 observations) -> workstream-lane rows (repeated-variable, 2-8 lanes).
Owner/dependency and risk-mitigation lanes are optional and independently present or absent
across the 11 observations.

## Synthesis decisions

- **Strong cross-deck corroboration.** 11 observations across 10 independent decks converge
  on the same core swimlane grammar (time axis x workstream lanes), spanning finance,
  marketing, product-analytics, and strategy source categories. Confidence set at 0.73,
  reflecting the confidence-rubric's +0.05-0.10 adjustment for 3+ consistent sources, offset by
  the open items below.
- **OPEN — time-axis section sometimes absent.** 2 of 11 observations (strategy-ab-inbev p010,
  marketing-itc-interrobang-2024 p011) show workstream-lane content with no separately-rendered
  phase-row/timeline-band section — the time signal may be folded into the lane cells
  themselves. Recorded as an open composition question rather than forcing a phase-row section
  onto records that did not extract one.
- **OPEN — no shared color palette or cell-rendering convention.** At least 3 visually distinct
  lane-cell renderings were confirmed (uniform shaded cells, growing arrow bars, task bars with
  dependency connectors) plus fully deck-specific color systems. Downstream generation must
  source both from the target project, not from this spec.
- **Deck-chrome outlier flagged, not excluded.** strategy-unstop-talent-park p008 matches this
  cluster's swimlane structure but carries that deck's own distinct gold/navy/dashed-border
  chrome (see `implementation--unstop-talent-park-plan-cascade`, which covers that deck's other
  3 implementation pages). Included here for the structural match; the chrome divergence is
  additional evidence for the "no shared palette" item above, not a reason to exclude it.

## Source gallery

- src.finance-sud-life, page 8 — 5-phase x 5-workstream grid with Go/No-Go entry gates.
- src.prod-analytics-publicis-sapient-prod-spotlight, page 10 — owner-lane Gantt with
  dependency connectors.
- src.strategy-asianpaintschainreaction, page 7 — phase header + colored-cell Gantt + risk matrix.
- src.strategy-sunpharma, page 10 — T0-5 timeline + 8 grouped workstream lanes.
- src.marketing-asian-paints-canvas-2024, page 20 — phase-row + workstream-lane + annotations.
- src.marketing-itc-interrobang-2024, page 11 — workstream-lane + dependency-note.
- src.strategy-ab-inbev, page 10 — sparse workstream-lane + KPI tags.
- src.strategy-ey-quest, page 11 — sparse single-lane instance.
- src.strategy-renew-relead-8-0, page 14 — phase-row + workstream-lane + diagram.
- src.strategy-unstop-talent-park, page 8 — workstream-lane + risk-mitigation-box
  (deck-chrome outlier, see note above).
- src.prod-analytics-winzoboss5-national, page 9 — dense multi-zone workstream/phase/timeline page.
