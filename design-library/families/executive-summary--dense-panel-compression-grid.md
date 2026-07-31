---
spec_id: spec.executive-summary.dense-panel-compression-grid.001
spec_name: Executive Summary — Dense Panel Compression Grid
slide_archetype: executive-summary
design_family: dense-panel-compression-grid
source_references:
- source_id: src.marketing-colgate-transcend-2025
  pages:
  - 2
  note: obs.marketing-colgate-transcend-2025.p002 — 8-tab nav, red dashed stat boxes,
    pink BIG IDEA recommendation panel, bottom 5P icon row.
- source_id: src.marketing-drl-ac-dc
  pages:
  - 2
  note: obs.marketing-drl-ac-dc.p002 — purple/pink/teal, whole-slide dotted-border
    frame, pyramid segmentation diagram, no stat-cluster.
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 2
  note: obs.marketing-itc-interrobang-2024.p002 — 10-tab nav, 4-row x 2-3-col mosaic,
    the densest single member (11 sections).
- source_id: src.marketing-rebel-foods
  pages:
  - 2
  note: obs.marketing-rebel-foods.p002 — purple/pale-blue, sky-blue full-bleed slide
    border, 3-column grid, no nav-tab.
- source_id: src.others-mv-cityspace
  pages:
  - 2
  note: obs.others-mv-cityspace.p002 — purple/lavender, parallel 1:1 key-issues/proposed-solution
    columns, no nav-tab.
- source_id: src.others-renew-2
  pages:
  - 2
  note: obs.others-renew-2.p002 — forest green, 3x2 card grid, no nav-tab.
- source_id: src.prod-analytics-salesforce-round2
  pages:
  - 2
  note: obs.prod-analytics-salesforce-round2.p002 — azure/navy, nav-tab at the BOTTOM
    strip (not top), hub-and-spoke solution diagram.
- source_id: src.prod-analytics-salesforce-round3
  pages:
  - 2
  note: obs.prod-analytics-salesforce-round3.p002 — same deck/template family as round2,
    one competition round later; nav-tab again at the bottom.
- source_id: src.strategy-sunpharma
  pages:
  - 2
  note: obs.strategy-sunpharma.p002 — orange/peach, 3-col x 2-row grid, the only member
    with a native chart-zone (donut) and a phase-row.
confidence: 0.85
status: usable
visual_summary: 'A dense, multi-column grid of dashed- or solid-bordered rectangular
  panels, each labeled with a colored section-header-chip, condenses the whole deck''s
  argument onto one page: a headline stat cluster fronts or is embedded in the grid,
  evidence/context panels (problem statement, research findings, industry background)
  occupy the left/center columns, and a single distinctly-colored recommendation/big-idea/core-idea
  panel — the visual_priority-1 payoff — anchors one column or the right side. A preview
  grid of solution tracks/features/pillars (insight-card) recurs as the slide''s closing
  beat. This is the corpus''s "one-page summary" compression treatment: 9 independent
  decks/companies converge on the same structural grammar despite each carrying its
  own brand color.

  '
use_cases:
- A downstream request for a single, information-dense 'one-page summary' reference
  slide that must condense problem, evidence, and recommendation into one canvas —
  this is the primary exemplar for that request across the corpus slice sampled here
- An executive-summary slide embedded early in a case-competition deck (page 2, immediately
  after the title/cover), whatever the deck's own brand color
canvas:
  aspect_ratio: '16:9'
  grid: top-band header (title +/- claim +/- nav strip +/- logo); 2-3 column x 1-2
    row body grid of bordered panels; one panel visually dominant as the recommendation
    payoff; optional bottom-band takeaway/preview row
  margins: Tight, near-zero gutters between panels; dashed or solid thin-rule borders
    demarcate nearly every content cell; density recorded as 'dense' to 'very-dense'
    on all 9 members
layout_zones:
- zone_id: header-title
  position: top-band
  section_id: sec-header-title
- zone_id: nav-strip
  position: top-band or bottom-strip
  section_id: sec-nav-strip
- zone_id: logo-mark
  position: top-right or top-left corner
  section_id: sec-logo-brand
- zone_id: stat-headline
  position: upper-band or embedded column
  section_id: sec-stat-headline
- zone_id: context-evidence
  position: left/center columns
  section_id: sec-context-evidence
- zone_id: rationale-column
  position: left/center column
  section_id: sec-supporting-rationale
- zone_id: recommendation-payoff
  position: right column or dominant zone
  section_id: sec-recommendation-payoff
- zone_id: preview-grid
  position: bottom band or right column
  section_id: sec-insight-preview
- zone_id: takeaway-strip
  position: bottom-band, full-width
  section_id: sec-executive-takeaway
reading_flow: 'Title (and claim line, when present) first, then a left-to-right, top-to-bottom
  sweep across a 2-3 column body grid — front-loaded headline stats where present,
  context/evidence columns read in parallel, converging on the single recommendation/big-idea
  panel as the resolving payoff, then an optional closing takeaway banner or preview-chip
  row.

  '
color_palette:
  note: Brand color is deck-owned and varies across all 9 contributing decks (Colgate
    red, purple/teal, burnt orange, purple, purple/lavender, forest green, azure/navy
    x2, orange/peach). Do not treat any single hex below as canonical for this family
    — record per-deck as a token_overrides entry at retrieval time.
  example_red: '#E2131A'
  example_purple: '#5B3A9E'
  example_orange: '#B5451D'
  example_azure: '#17A5E6'
typography:
  family: Sans-serif across all 9 members; no serif observed
  weight_contrast: High — bold white text on solid-color header chips; oversized bold
    numerals for stats; regular body text inside bordered panels; italic used for
    so-what/subtitle lines in several members
iconography: Small flat or duotone line/glyph icons, one per bullet/list item, denotative
  rather than decorative — consistent across all members, though icon color treatment
  (monochrome vs. full-color) is occasionally inconsistent within a single slide (itc-interrobang
  flags this explicitly)
chart_patterns:
- No axis-based charts in 8/9 members — quantitative content is delivered via oversized
  bold numerals in bordered/dashed stat cells, not plotted charts
- 'One exception: sunpharma''s single center-column donut chart with a center text
  label (EBIT split) — flagged as thin, single-instance evidence for chart-zone within
  this otherwise chart-free family'
section_archetypes:
- section_id: sec-header-title
  section_name: Executive-summary title / claim header
  section_archetype: slide-title
  parent_slide_archetype: executive-summary
  relative_position: top-band
  section_purpose: Name the slide as the deck's executive summary, or state the summary's
    so-what claim
  expected_content_type: short topic kicker (most members) or a full-sentence claim
    (see sec-key-message-claim)
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Present in 6/9 as a bare topic label (colgate uses nav+stat row only; itc uses
    nav strip only; salesforce-round2/3 combine title+claim in one header zone)
- section_id: sec-key-message-claim
  section_name: So-what claim line
  section_archetype: key-message-banner
  parent_slide_archetype: executive-summary
  relative_position: top-band, directly below the title
  section_purpose: State the slide's single takeaway as a complete sentence, distinct
    from the plain-label title above it
  expected_content_type: one italic or bold full-sentence claim, on white or accent
    background
  visual_priority: 1
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in 4/9 (rebel-foods, mv-cityspace's Overview banner, salesforce-round3,
    sunpharma) — this family does not converge on plain-label-only vs. label+claim;
    both conventions recur (OPEN, see Synthesis decisions)
- section_id: sec-nav-strip
  section_name: Deck chevron/tab navigation strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: executive-summary
  relative_position: top-band OR bottom-strip
  section_purpose: Show this slide's place in the deck's overall structure
  expected_content_type: 7-10 tab labels, one highlighted
  visual_priority: 4
  linked_block_schema_ids:
  - blk.chevron-nav-strip.001
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present in 5/9 (colgate, drl-ac-dc, itc — all top-band; salesforce-round2 & round3
    — both BOTTOM-strip). Position itself is an OPEN, unresolved conflict, not just
    presence/absence — see Synthesis decisions.
- section_id: sec-logo-brand
  section_name: Sponsor/client logo mark
  section_archetype: logo-strip
  parent_slide_archetype: executive-summary
  relative_position: top-right, top-left, or bottom-right corner
  section_purpose: Deck-chrome brand identification, consistent with the deck's other
    pages
  expected_content_type: 1-2 small logo marks
  visual_priority: 5
  linked_block_schema_ids:
  - blk.dual-logo-header.001
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in 5/9 (drl-ac-dc, rebel-foods, mv-cityspace x2, salesforce-round3)
- section_id: sec-stat-headline
  section_name: Headline statistics row/cluster
  section_archetype: stat-cluster
  parent_slide_archetype: executive-summary
  relative_position: upper-band or embedded within a column
  section_purpose: Front-load oversized headline figures that frame the scale of the
    problem/opportunity before the argument unpacks
  expected_content_type: 3-6 dashed- or solid-bordered boxes, each an oversized numeral/percentage
    with a short caption
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Present in 8/9 — absent only in drl-ac-dc, whose payoff zone is instead an executive-takeaway
    'Key Decisions' panel with no oversized-numeral stat row
- section_id: sec-context-evidence
  section_name: Problem/context/research evidence panels
  section_archetype: evidence-block
  parent_slide_archetype: executive-summary
  relative_position: left or center columns
  section_purpose: Ground the summary in company/market context, competitive landscape,
    or primary/secondary research findings
  expected_content_type: 'bordered panel(s): prose + figures, product photos, competitor
    logos, or research-finding rows'
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Present in 8/9 (all except mv-cityspace, whose parallel key-issues/proposed-solution
    columns are classified insight-card and recommendation-panel instead)
- section_id: sec-supporting-rationale
  section_name: Problem-statement / rationale panel
  section_archetype: supporting-rationale
  parent_slide_archetype: executive-summary
  relative_position: left-column, upper-to-mid
  section_purpose: Frame the core business question or challenge the rest of the slide
    answers
  expected_content_type: 2-3 bullet points or a short prose paragraph under a colored
    sub-header
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Present in 6/9 (colgate, itc, rebel-foods, renew-2, salesforce-round2, salesforce-round3)
- section_id: sec-recommendation-payoff
  section_name: Recommendation / big-idea / core-idea panel
  section_archetype: recommendation-panel
  parent_slide_archetype: executive-summary
  relative_position: right column or the single most visually dominant zone (often
    a distinct accent-color fill)
  section_purpose: Present the chosen solution/recommendation as the slide's resolving
    payoff
  expected_content_type: bold heading + 2-4 supporting bullets or numbered tactic
    sub-panels, usually on a distinctly colored background from the rest of the slide
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - 'Present as recommendation-panel in 7/9 (colgate, itc, rebel-foods, mv-cityspace,
    renew-2, salesforce-round2, salesforce-round3). In the remaining 2/9, the functionally
    equivalent ''answer'' zone is labeled differently: drl-ac-dc uses an executive-takeaway
    ''Key Decisions'' panel (visual_priority 1, right column, full height); sunpharma
    uses an insight-card ''Our Core Idea'' panel (visual_priority 2). Recorded as
    an OPEN archetype-naming variance for the family''s payoff zone rather than forced
    into one label — see Synthesis decisions.'
- section_id: sec-insight-preview
  section_name: Solution/feature preview grid
  section_archetype: insight-card
  parent_slide_archetype: executive-summary
  relative_position: bottom band or a dedicated column
  section_purpose: Preview the concrete solution tracks, features, or pillars that
    later deck slides will each detail
  expected_content_type: 3-6 parallel mini-cards or icon-labeled tiles
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present in 7/9 (colgate's 5P row, itc's app-recommendations + campaign-tagline
    cards, rebel-foods' 2x3 solution grid, mv-cityspace's key-issues + USP grids,
    renew-2's CEMS feature grid, salesforce-round3's engagement-benefit grid, sunpharma's
    core-idea pillars overlap with sec-recommendation-payoff)
- section_id: sec-executive-takeaway
  section_name: Closing takeaway / impact banner
  section_archetype: executive-takeaway
  parent_slide_archetype: executive-summary
  relative_position: bottom-band, full-width or bottom-right strip
  section_purpose: Close the slide with a condensed bottom-line statement of what
    the whole strategy is meant to achieve
  expected_content_type: one full-width sentence on a solid accent banner, or a compact
    icon+phrase impact strip
  visual_priority: 1
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in 3/9 (colgate, drl-ac-dc, mv-cityspace)
- section_id: sec-framework-diagram
  section_name: Segmentation / process framework diagram
  section_archetype: framework-diagram-zone
  parent_slide_archetype: executive-summary
  relative_position: center column
  section_purpose: Define a segmentation model or show how the solution drives a benefit,
    via a bespoke diagram
  expected_content_type: 3-tier pyramid (drl-ac-dc) or hub-and-spoke benefit diagram
    (salesforce round2/3)
  visual_priority: 1
  linked_block_schema_ids:
  - blk.pyramid-diagram.001
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in 2/9 only — thin within this family; not required
block_schemas:
- blk.section-header-chip.001
- blk.insight-card.001
- blk.chevron-nav-strip.001
- blk.dual-logo-header.001
- blk.icon-label-list.001
- blk.pyramid-diagram.001
- blk.stat-ring-badge.001
content_fit_rules:
- Fits a request to condense an entire deck argument — problem, evidence, recommendation,
  and solution preview — onto a single dense page, regardless of the deck's own brand
  color
- Column count flexes from 2 to 4; row count from 1 to 2 (3x2, 2x3, and asymmetric
  grids all observed); the one fixed structural requirement is a single, visually
  dominant recommendation/payoff zone distinct in fill color from its neighbors
- Stat-cluster count flexes from 3 (avalon-style, not in this family) to 6 (itc's
  research stat quad plus embedded figures); absent only when the payoff zone itself
  doubles as the headline device (drl-ac-dc)
- 'DENSITY FLOOR (added 2026-07-28 from a generation test, not from corpus observation):
  this family needs at least 5 body panels plus a stat row to instantiate honestly.
  A test render with 3 body panels was schema-valid and spec-compliant yet produced
  tall half-empty boxes — the sparse treatment this family''s own anti_patterns forbid.
  If the supplied content yields fewer than 5 panels, do not stretch them to fill
  the canvas: either return more content, or choose a different family. Contributing
  members carry 6-11 sections; itc carries 11 on one slide.'
replication_rules:
- Keep exactly one visually dominant recommendation/payoff panel, distinguished by
  a fill color or border treatment different from the surrounding context/evidence
  panels — this is the family's universal 'so that's the answer' device across all
  9 members
- Keep the section-header-chip (solid-color bar, bold white label) as the default
  way to label each bordered panel — this is the most frequently and independently
  reinforced convention in the underlying records (itc alone reuses it 6 times on
  one slide)
- Keep the dense, near-zero-gutter multi-panel grid — this is a compression treatment;
  do not loosen it into a sparse, generous-whitespace layout without also changing
  the family
flexible_rules:
- Brand color, header-chip color, and border style (dashed vs. solid vs. whole-slide
  framing) are deck-owned and may flex freely — 9 different color systems observed
- Deck-navigation-tab may be absent, present at the top, or present at the bottom
  strip
- The payoff zone's taxonomy label may be recommendation-panel, executive-takeaway,
  or insight-card depending on house convention, provided it remains the slide's single
  most visually dominant zone
- A native chart (donut, bar) may substitute for one stat-cluster cell in place of
  a plain numeral, though this was observed only once (sunpharma)
anti_patterns:
- Do not treat this family as sparse or lightweight — it is deliberately the corpus's
  densest compression treatment; a version with generous whitespace and few panels
  is not this family
- Do not force a single canonical position for the nav strip — top-band and bottom-strip
  placements are both corroborated and neither should be treated as the 'correct'
  one
- Do not assume every member includes a native chart — 8 of 9 carry zero axis-based
  charts, communicating all quantitative content through oversized-numeral stat cells
  instead
downstream_generation_notes: 'This is the primary "one-page summary" reference for
  downstream projects requesting a compressed, single-slide condensation of an entire
  deck''s argument. It is corroborated by 9 independently branded decks/companies
  converging on the same panel-grid + section-header-chip + single-dominant-payoff
  grammar — the strongest cross-deck signal found in either archetype sampled for
  this drafting pass, directly matching the pattern flagged in the task brief (the
  sibling solution-overview archetype''s analogous compression pattern recurring in
  ~38/56 decks). This family should NOT be treated as a one-off; it is the dominant
  executive-summary treatment in this corpus slice.

  '
token_overrides:
  note: 'No single token_overrides block applies — this family spans 9 independently
    branded decks. Per-deck brand color, header-chip color, and border style should
    be captured as a per-retrieval override, not baked into this family spec.

    '
source_decks: 9
effective_source_decks: 8
lineage_note: 'Deck count overstates independent evidence: salesforce (2 decks ->
  1 voice). These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

A dense grid of dashed- or solid-bordered rectangular panels, each headed by a solid-color
section-header-chip, condenses the entire deck argument onto one canvas. A headline stat row
(oversized numerals in bordered cells) fronts the argument in 8 of 9 members. Left/center
columns carry problem-statement, competitive-landscape, or primary/secondary-research evidence
panels. One panel — visually distinguished by a different accent fill (pink, teal, navy, or a
dashed vs. solid border) from its neighbors — carries the slide's recommendation, "big idea," or
key decisions, and functions as the visual-priority-1 payoff regardless of its exact taxonomy
label. A closing row of solution/feature-preview mini-cards, and occasionally a full-width
executive-takeaway banner, wraps up the composition. A deck-navigation chevron strip appears in
just over half the members, positioned at the top in some decks and the bottom in others.

## When to use / when not

Use for any request that needs a single, information-dense executive-summary or "one-page
argument" slide that must fit problem, evidence, and recommendation on one canvas, independent of
the target deck's own brand palette. Do not use when the executive summary is deliberately split
across two sequential slides — see the sibling `two-part-continuation-dashboard` family for that
register — and do not use for a summary that is itself dominated by a diagnosis/journey-mapping
zone rather than a recommendation payoff — see `pill-banner-diagnosis-recap`.

## Section composition

Required (present in 6-9 of 9 members): headline stat-cluster (8/9), context/research
evidence-block (8/9), a single visually-dominant recommendation-style payoff zone (7/9 labeled
recommendation-panel, 2/9 labeled executive-takeaway or insight-card instead), solution-preview
insight-card grid (7/9), plain-label slide-title (6/9), supporting-rationale problem framing
(6/9). Optional: deck-navigation-tab (5/9, position varies), logo-strip (5/9), full-claim
key-message-banner (4/9), closing executive-takeaway banner (3/9), framework-diagram-zone (2/9).
Ordering: header first, then a left-to-right/top-to-bottom sweep across context/evidence
columns, converging on the recommendation payoff, closing with the preview grid and/or takeaway
banner.

## Synthesis decisions

- **OPEN — nav-strip position, not averaged:** where present, deck-navigation-tab sits at the
  top-band in 3 members (colgate, drl-ac-dc, itc) and at the bottom-strip in 2 (salesforce
  round2 and round3 — the same underlying deck template across competition rounds). Both
  positions are kept as valid, unreconciled readings; this is a genuine cross-deck disagreement,
  not resolved by picking a default.
- **OPEN — payoff-zone archetype label, not merged into one:** 7/9 members label their
  visually-dominant "answer" zone recommendation-panel; drl-ac-dc labels it executive-takeaway
  ("Key Decisions"); sunpharma labels it insight-card ("Our Core Idea"). All three occupy the
  same structural role (visual_priority 1, distinct accent fill, the slide's resolving element)
  despite different taxonomy labels — recorded as a flexible_rule rather than forcing one
  archetype to be "correct."
- **OPEN — title vs. claim header convention, not averaged:** 6/9 use a bare topic-label title
  with no separate claim sentence; 4/9 (overlapping) add a distinct full-claim key-message-banner
  beneath it. Both are kept as valid alternates.
- **Thin, single-instance devices kept but flagged rather than dropped:** framework-diagram-zone
  (pyramid or hub-and-spoke, 2/9), a native donut chart-zone (1/9, sunpharma only), and a
  risk-mitigation-box impact strip (1/9, mv-cityspace only) are retained as optional sections
  since they do not contradict the majority pattern, but they should not be read as required.
- Confidence set to 0.85 (usable): base mean of the 9 contributing observation confidences is
  ~0.906; held below that mean (rather than boosted further) to account for the several
  unresolved OPEN structural variances above (nav-strip position, payoff-zone label), even
  though none of them contradicts the family's core grammar — they are genuine flexible_rules,
  not evidence the family should be split, given how consistently the panel-grid +
  section-header-chip + single-dominant-payoff signature recurs across 9 independent decks.
- Not merged with `two-part-continuation-dashboard` (that family's defining "(1/2)/(2/2)"
  split-summary convention never appears in any of these 9 records) or with
  `pill-banner-diagnosis-recap` (that single record's diagnosis content dominates the
  composition in a way none of these 9 exhibit).

## Source gallery

- src.marketing-colgate-transcend-2025, page 2 (obs.marketing-colgate-transcend-2025.p002)
- src.marketing-drl-ac-dc, page 2 (obs.marketing-drl-ac-dc.p002)
- src.marketing-itc-interrobang-2024, page 2 (obs.marketing-itc-interrobang-2024.p002)
- src.marketing-rebel-foods, page 2 (obs.marketing-rebel-foods.p002)
- src.others-mv-cityspace, page 2 (obs.others-mv-cityspace.p002)
- src.others-renew-2, page 2 (obs.others-renew-2.p002)
- src.prod-analytics-salesforce-round2, page 2 (obs.prod-analytics-salesforce-round2.p002)
- src.prod-analytics-salesforce-round3, page 2 (obs.prod-analytics-salesforce-round3.p002)
- src.strategy-sunpharma, page 2 (obs.strategy-sunpharma.p002)
