---
spec_id: spec.diagnosis.gray-notebook-problem-approach-pairing.001
spec_name: Gray Notebook Problem/Approach Pairing
slide_archetype: diagnosis
design_family: gray-notebook-problem-approach-pairing
source_references:
- source_id: src.others-asian-paints-chain-reaction
  pages:
  - 6
  - 7
  note: 'Demand-forecasting diagnosis pair: p006 (SAS-forecasting-server-dominant
    hybrid, escalated to orchestrator) and p007 (new-vs-existing distributor problem/approach
    pairing, cleaner diagnosis primary)."'
- source_id: src.strategy-asian-paints-chain-reaction-round-2-2021-submission-1
  pages:
  - 8
  note: Explicitly confirmed by its own classification record to be content-identical
    to src.others-asian-paints-chain-reaction p007 — the same team's slide surfacing
    under a second source-file name, not independent corroboration.
confidence: 0.65
status: review-required
visual_summary: 'A light gray-to-white gradient background (#F0F1F5) carries a small,
  plain (non-bannered) subheading rather than a full-width title bar. Content is organized
  as repeated gray-problem-box-to-green-approach-box pairs: each problem statement
  sits in a gray rounded rectangle, connects via a circular icon-badge or hub-and-spoke
  diamond tag to a paired light-green approach/method box, sometimes including a typeset
  statistical formula (Holt''s exponential smoothing). A dashed horizontal divider
  separates a "new" scenario row from an "existing" scenario row when two parallel
  cases are compared. No deck-navigation strip or brand-color banner system is present
  — this is a plain, low-chroma, text-forward chassis.

  '
use_cases:
- Operational/methodological diagnosis slides that pair each named problem with its
  own analytical or procedural approach, side by side, rather than listing problems
  and solutions in separate blocks.
- Slides that need to show two parallel sub-cases (e.g. new vs. existing distributors)
  with a matching problem/approach structure for each.
canvas:
  aspect_ratio: '16:9'
  margins: Generous whitespace around each gray/green box pair; a dashed horizontal
    rule separates parallel scenario rows when two are present.
layout_zones:
- zone_id: zone-title
  position: top-band
  approx_size: small, left-aligned
  section_id: sec-title
- zone_id: zone-problem-approach-pairs
  position: center (full-bleed)
  approx_size: remaining canvas, 1-2 stacked rows
  section_id: sec-problem-approach-pair
reading_flow: 'Small subheading, then each problem-box-to-approach-box pair read left
  to right; when two parallel scenario rows are present, the upper ("new") row is
  read before the lower ("existing") row, separated by a dashed divider.

  '
color_palette:
  background_gradient: '#F0F1F5 (light gray-to-white)'
  problem_gray: '#D9D9D9 (problem-statement boxes)'
  approach_green: '#E2EFDA (approach/method boxes)'
  factor_tag_orange: '#F4B183 / orange diamond or hexagon factor tags'
typography:
  general: Consistent deck sans-serif; red bold sub-labels ('For new distributors',
    'For existing distributors'); italicized formula notation where a statistical
    method is shown.
iconography: Circular avatar/line icons (people silhouette, bar-chart, package-cycle)
  marking each problem-to-approach transition; a hub-and-spoke pattern of small diamond/hexagon
  tags labels the qualitative factors feeding an approach box.
chart_patterns: []
section_archetypes:
- section_id: sec-title
  section_name: Scope subheading
  section_archetype: slide-title
  parent_slide_archetype: diagnosis
  relative_position: top-band
  section_purpose: Scopes the slide to a specific sub-topic, continuing the previous
    slide's topic rather than introducing a new one.
  expected_content_type: short, small-scale bold subheading, no full title bar
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-problem-box
  section_name: Problem statement box
  section_archetype: evidence-block
  parent_slide_archetype: diagnosis
  relative_position: left of its paired approach box
  section_purpose: States a specific diagnosed problem in a plain gray rounded box.
  expected_content_type: 1-2 gray rounded-rectangle statements
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids: ["blk.icon-label-list.001", "blk.insight-card.001"]
  section_specific_rules:
  - "Render-verified 2026-07-29, treatment differs by member. p006 pairs an icon
    illustration with bold prose inside each blue rounded-rectangle box (2 stacked
    icon+text rows), matching blk.icon-label-list.001. p007/p008 use plain gray
    rounded-rectangle boxes with prose only (1-3 lines, no header, no icon inside
    -- the connecting icon sits outside the box on the arrow device, already
    covered by the annotation-layer factor-tag section), closer to
    blk.insight-card.001's bordered-card-of-short-lines shape than to any other
    candidate. Both linked; neither is the single template."
- section_id: sec-approach-box
  section_name: Approach / method box
  section_archetype: framework-diagram-zone
  parent_slide_archetype: diagnosis
  relative_position: right of its paired problem box
  section_purpose: Prescribes the qualitative or quantitative method addressing the
    paired problem, sometimes including a typeset formula.
  expected_content_type: 1-2 light-green boxes of prose, occasionally with a statistical
    formula
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  linked_block_schema_ids: ["blk.pyramid-diagram.001"]
  section_specific_rules:
  - "Render-verified 2026-07-29, mixed evidence across the 3 members. p007 (the
    'cleaner diagnosis primary' member, and its confirmed duplicate p008) shows
    the approach box as plain light-green prose text with an occasional typeset
    formula -- no diagram of any kind; none of the 5 framework-diagram-zone
    candidate blocks apply to this majority pattern. p006 (the escalated
    SAS-forecasting-server-dominant hybrid, the outlier member) shows a genuine
    layered pyramid under its 'SAS forecasting server -- proposed tools' panel
    (4 tiers -- Aggregate Demand/Primary/Secondary/Tertiary demand -- widest at
    the base, with top-down and bottom-up reconciliation arrows), a clean match
    to blk.pyramid-diagram.001. Linked because it is real, but it is attested on
    only 1 of 3 members and that member is itself the lower-confidence escalated
    hybrid -- do not treat the pyramid as this family's typical approach-box
    treatment."
- section_id: sec-factor-tags
  section_name: Categorization factor tags
  section_archetype: annotation-layer
  parent_slide_archetype: diagnosis
  relative_position: between the problem and approach boxes
  section_purpose: Labels the qualitative factors feeding the approach box's categorization
    logic.
  expected_content_type: 3-4 small diamond or hexagon icon tags
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: repeated-fixed
block_schemas:
- blk.section-header-chip.001
- blk.pyramid-diagram.001
- blk.icon-label-list.001
- blk.insight-card.001
content_fit_rules:
- Fits an operational/methodological diagnosis where each named problem has its own
  distinct approach, especially when 2 parallel sub-cases (new vs. existing, current
  vs. future) need matching treatment.
replication_rules:
- Every problem statement must be paired with its own approach box connected by an
  icon-badge or factor-tag device — confirmed on all 3 members as the family's defining
  unit.
- Gray (problem) and green (approach) coloring must stay consistent — never swapped
  or merged into one box.
flexible_rules:
- Number of parallel scenario rows (1 or 2) flexes with whether the slide compares
  sub-cases.
- Icon style for the problem-to-approach connector varies even within one source deck
  (circular badge vs. hexagon tag) — an acknowledged inconsistency, not a rule violation.
anti_patterns:
- Do not merge a problem statement and its approach into one box — the two must stay
  visually and spatially distinct, connected only by the icon/tag device.
- Do not add a full-width banner title — this family's identity is specifically its
  plain, small, non-bannered subheading; adding one would contradict the confirmed
  pattern.
downstream_generation_notes: 'The problem-approach connector (icon badge or hexagon/diamond
  tag) should be generated as an editable vector shape, since its color/shape is the
  primary device tying two otherwise-separate boxes together.

  '
token_overrides:
  note: 'Gray #F0F1F5/#D9D9D9 + green #E2EFDA + orange factor-tag accents are confirmed
    identically across both source files, which is expected since one is a confirmed
    content-duplicate of the other (same team, two source-file copies) rather than
    independent corroboration.

    '
source_decks: 2
effective_source_decks: 1
lineage_note: 'Deck count overstates independent evidence: ap-chain-reaction (2 decks
  -> 1 voice). These are rounds or draft/final versions of a single submission, not
  independent design voices. Confidence must follow effective voices, not deck count.'
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
  sec-problem-box and sec-approach-box render-verified 2026-07-29 against
  src.others-asian-paints-chain-reaction p006 and p007 (see section_specific_rules
  on each section for what settled it).
---

## Visual description

A plain gray-to-white gradient background carries a small subheading rather than
a full banner title. Content is built from repeated gray-problem-box-to-green-approach-box
pairs, connected by a circular icon badge or a small hub-and-spoke set of
diamond/hexagon factor tags. When two parallel sub-cases are compared (new vs.
existing distributors), a dashed horizontal divider separates the two rows, each
following the identical problem/approach pairing grammar. No deck-navigation
strip, banner system, or brand color chassis is present — this is a deliberately
plain, low-chroma, text-forward treatment distinct from every banner/nav-strip
family in this batch.

## When to use / when not

Use when: the diagnosis needs to pair each named operational problem directly
with its own analytical or procedural approach, especially across 2 parallel
sub-cases needing matching treatment.

When not to use: the diagnosis needs a persistent deck-wide nav strip or banner
chassis — this family's identity is specifically its plain, unbannered
minimalism.

## Section composition

Required on all 3 members: `slide-title` (small subheading), paired
`evidence-block` (problem) + `framework-diagram-zone` (approach) boxes.
Optional: `annotation-layer` factor tags.

Order: subheading -> problem-box-to-approach-box pair(s), top row before bottom
row when two parallel scenarios are compared.

## Synthesis decisions

- `src.strategy-asian-paints-chain-reaction-round-2-2021-submission-1` p008 is
  explicitly confirmed by its own classification record to be content-identical
  to `src.others-asian-paints-chain-reaction` p007 (same team, duplicate source
  file) — treated as one source of evidence, not two, when scoring confidence.
  Effective source count is therefore 1 (one team's deck, appearing under two
  file names), which is why confidence is set at 0.65 rather than the 0.69
  single-source ceiling despite nominally having "3 observations, 2 decks."
- `src.others-asian-paints-chain-reaction` p006 is itself a near-50/50
  diagnosis/solution-overview hybrid escalated to the orchestrator in its own
  observation record (confidence 0.55) because its lower two-thirds names and
  diagrams a specific proposed tool (a "SAS forecasting server"). Included here
  as a member showing this family's chassis extending into hybrid content, but
  its low per-slide confidence is a genuine OPEN flag, not smoothed away.
- No other within-cluster conflicts identified — the gray/green pairing device is
  confirmed identically across all 3 pages.

## Source gallery

- `src.others-asian-paints-chain-reaction`, p.6 — demand-forecasting challenges +
  SAS forecasting server (diagnosis/solution-overview hybrid, escalated).
- `src.others-asian-paints-chain-reaction`, p.7 — new vs. existing distributor
  problem/approach pairing.
- `src.strategy-asian-paints-chain-reaction-round-2-2021-submission-1`, p.8 —
  confirmed duplicate of the above p.7.
