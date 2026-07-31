---
spec_id: spec.research-methodology.nav-tab-pill-chassis.001
spec_name: Research Methodology — Nav-Tab Pill-Header Chassis
slide_archetype: research-methodology
design_family: nav-tab-pill-chassis
source_references:
- source_id: src.test5
  pages:
  - 3
  - 4
  - 5
  note: obs.test5.p003 — modelling tools + assumptions + 7-step flow diagram, full
    quadrant chassis with icons and dashed connectors. obs.test5.p004 — mathematical
    objective-function/variables/constraints page, chassis retained but quadrant/icon
    motif dropped for dense equation typesetting ("technical-appendix-within-body"
    mode per the record's own family_hints). obs.test5.p005 — Anylogistix software-UI
    screenshots (objective/variables/constraints), chassis retained, icon-free, "tool-evidence"
    mode per the record's own family_hints. All three are the SAME single source (src.test5);
    no other deck in this corpus contributes to this family.
confidence: 0.62
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A pink-bordered, six-tab-navigation "analysis chassis" used across
  a multi-page methodology arc (Methodology -> Mathematical Model -> Anylogistix Model).
  Every page keeps the pink rounded-rectangle outer border, the purple 6-tab top strip
  (active tab lightened), a small persistent host-brand logo, and bold pill-shaped
  section headers (magenta/navy/green). Inside that shared frame, the actual content
  mode varies substantially: a quadrant layout with icons, dashed connectors, and
  a color-coded step-flow diagram (p3); a near-total drop of icons/quadrant framing
  in favor of dense serif/math-italic equation typesetting (p4); and a return to a
  quadrant-like split but filled with literal software-UI screenshots instead of diagrams
  (p5). The chassis (border + nav tabs + pill headers) is the invariant; the content
  treatment inside it is not.

  '
use_cases:
- A multi-page methodology/mathematical-modeling arc inside a case-competition deck
  that wants a persistent navigational 'you are here' chassis across several technical
  sub-topics.
- Documenting a quantitative modeling approach (tools used, assumptions, formal objective/constraints,
  and software-tool configuration) as a connected sequence rather than one dense single
  slide.
canvas:
  aspect_ratio: '16:9'
  margins: Consistent ~15-20px outer margin from the pink chassis border to the slide
    edge; the border itself is a hard content boundary never crossed by text or icons.
layout_zones:
- zone_id: zone-nav-tabs
  position: top-band
  approx_size: 100% width x ~8% height
  section_id: sec-nav-tabs
- zone_id: zone-left-top
  position: left-column (upper half in p3/p5; full-width top band in p4 — see Synthesis
    decisions)
  approx_size: ~50% width x ~45% height (p3/p5) OR 100% width x ~35% height (p4)
  section_id: sec-primary-evidence
- zone_id: zone-left-bottom
  position: left-column (lower half in p3/p5); bottom-left in p4
  approx_size: ~50% width x ~45% height (p3/p5) OR ~50% width x ~45% height (p4)
  section_id: sec-secondary-evidence-or-assumptions
- zone_id: zone-right-column
  position: right-column (full height in p3/p5); bottom-right only in p4 — see Synthesis
    decisions
  approx_size: ~50% width x ~90% height (p3/p5) OR ~50% width x ~45% height (p4)
  section_id: sec-framework-or-constraints
reading_flow: 'Nav strip first, then left column top-to-bottom, then right column
  top-to-bottom (p3/p5 quadrant mode); OR nav strip, then full-width objective statement,
  then bottom row left-to-right (p4''s collapsed top/bottom mode) — the two reading-flow
  shapes are not the same and are not merged (see Synthesis decisions).

  '
color_palette:
  chassis_border: '#B2004B crimson magenta chassis border / left-side banners (deck-level
    reading) — individual pages read this as #C0176B (p3, p5-objective) or #E91E63
    (p4, p5-variables); treat as the same underlying hue with hex-read variance, not
    3 distinct colors (OPEN, see Synthesis decisions)'
  nav_tabs: '#6A2C91 royal purple 6-tab navigation strip fill'
  opposing_banner: '#12235A / #1F3864 navy pill headers and right-side section banners'
  assumptions_accent: '#4EA72E green pill header + green step boxes (p3 only)'
  parallel_track_accent: '#B39DDB light-purple step boxes for parallel a/b tracks
    (p3 only)'
  outcome_accent: '#F5A623 orange outcome-callout fill (p3 only)'
  ui_chrome: '#E0E0E0 grey software-UI table chrome + #F26522 orange toggle accents
    (p5 only)'
typography:
  body: Plain sans-serif for captions/bullets and pill headers throughout; p4 substitutes
    a serif/math-italic equation-editor typeface for all notation, distinct from the
    sans-serif used everywhere else in the deck.
  display: Bold sans-serif pill headers, consistent across all three pages.
iconography: 'Present and load-bearing on p3 (small product logos inline with tool
  cards; numbered circular tag icons for assumptions/tool ordering). Entirely absent
  on p4 (pure typographic/notational content) and on p5 (screenshot-style software
  UI in place of illustrative icons) — icon presence is not a family constant (see
  Synthesis decisions).

  '
chart_patterns:
- None on any of the 3 contributing pages — this chassis's methodology arc is diagram/equation/screenshot-based,
  never native-chart-based.
section_archetypes:
- section_id: sec-nav-tabs
  section_name: Deck section tab strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: research-methodology
  relative_position: top-band
  section_purpose: Orients the audience within the deck flow, highlighting the current
    methodology sub-topic as the active tab.
  expected_content_type: 6-tab horizontal strip; active tab lighter fill
  visual_priority: 4
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-primary-evidence
  section_name: Primary evidence / objective statement
  section_archetype: evidence-block
  parent_slide_archetype: research-methodology
  relative_position: left-top (p3, p5) or top full-width (p4)
  section_purpose: 'States the core technical claim of the page: tools used (p3),
    the cost-minimization objective function (p4), or the software-configured objective
    (p5).'
  expected_content_type: intro sentence + boxed tool cards (p3); full-width labeled
    equation (p4); software-UI table with intro sentence (p5)
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-secondary-evidence-or-assumptions
  section_name: Assumptions OR model variables
  section_archetype: assumption-note
  parent_slide_archetype: research-methodology
  relative_position: left-bottom
  section_purpose: Either documents explicit modeling assumptions (p3) or defines
    model notation/variables (p4, p5) — same zone, two different purposes across the
    3 members (see Synthesis decisions).
  expected_content_type: 5 numbered assumption bullets with tag boxes (p3); vertical
    symbol-to-meaning variable list (p4); demand/cost-parameter software form + table
    (p5)
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - 'OPEN CONFLICT: obs.test5.p003 classifies this zone''s section_archetype as assumption-note;
    obs.test5.p004 and obs.test5.p005 classify the same zone as evidence-block (variables/demand-parameters).
    Recorded here as assumption-note (majority-adjacent label per schema slot) but
    the alternate evidence-block reading for 2 of 3 members is preserved, not discarded.'
- section_id: sec-framework-or-constraints
  section_name: Sequential model flow OR constraint set
  section_archetype: framework-diagram-zone
  parent_slide_archetype: research-methodology
  relative_position: right-column, full height (p3, p5) OR bottom-right only (p4)
  section_purpose: Walks through the model's sequential steps (p3), enumerates its
    formal constraints (p4), or documents its software-configured constraints (p5).
  expected_content_type: 7-step chevron/box flow with parallel a/b tracks and a validation
    outcome callout (p3); grouped constraint equation blocks (p4); 4 stacked software-UI
    constraint tables with captions (p5)
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 'OPEN CONFLICT — zone geometry: this zone occupies the full-height right column
    in p3 and p5, but only the bottom-right quadrant in p4 (which instead gives the
    top full width to the objective-function equation). This is a structural, not
    cosmetic, layout difference and is not averaged into one geometry.'
block_schemas:
- blk.chevron-nav-strip.001
- blk.two-by-two-matrix.001
- blk.icon-label-list.001
content_fit_rules:
- Fits a multi-page technical methodology/modeling narrative (tools -> assumptions/variables
  -> formal model/constraints -> tool-specific configuration) that benefits from a
  persistent nav-tab 'you are here' chassis across sub-topics.
- 'Tolerates 3 distinct content modes inside the same chassis: icon-rich diagram mode
  (p3), icon-free dense-equation mode (p4), and icon-free literal-screenshot mode
  (p5) — a target case should pick the mode matching its own content type rather than
  assuming one look fits all three.'
replication_rules:
- Keep the pink rounded-rectangle outer border and the 6-tab purple navigation strip
  constant across every page in the arc, regardless of which content mode is used
  inside.
- Keep bold pill-shaped section headers (magenta/navy/green) as the zone-labeling
  device in every mode.
- Keep the small host-brand/institution logo mark in the same corner position on every
  chassis page.
flexible_rules:
- The left-bottom zone's content and section-archetype reading flexes between assumption-note
  (introducing the model) and evidence-block/variables-definition (elaborating the
  model) depending on where the page sits in the methodology arc — OPEN, not merged
  (see Synthesis decisions).
- The right-column zone's geometry flexes from full-height (p3, p5) to bottom-right-only
  (p4) when a full-width top element (the objective function) is required — OPEN structural
  variance, not cosmetic.
- Icon presence flexes from fully iconized (p3) to entirely icon-free (p4, p5) depending
  on whether the content is diagrammatic, purely notational, or a software screenshot.
anti_patterns:
- Do not drop the nav-tab strip or pink border even on the densest equation-typesetting
  page — the source deck deliberately preserves the chassis there rather than reverting
  to a plain unframed page.
- Do not force decorative icons onto the pure-equation (p4) or software-screenshot
  (p5) sub-modes — both deliberately go icon-free/literal, and adding icons would
  misrepresent the observed treatment.
- Do not confuse this family with `badge-table-dashboard` or `native-survey-chart-grid`
  in the same archetype — this chassis is a supply-chain optimization modeling narrative
  (Anylogistix/Gurobi tooling), not a survey-evidence or persona-synthesis dashboard.
- Do not average the two right-column geometries (full-height vs. bottom-right-only)
  into a single 'typical' zone size — treat the choice as content-driven and keep
  both documented.
downstream_generation_notes: 'This family is a chassis (persistent frame) with 3 attested
  content modes, not one fixed content layout. Generation should first confirm which
  mode the target content matches (diagram-and-icon-rich; dense-notation; literal-software-screenshot)
  before committing to a zone geometry, since the geometry itself changes between
  modes (see the right-column OPEN conflict above).

  '
token_overrides:
  note: Per src.test5's deck-tokens consistency_notes, the purple/crimson/navy chassis
    palette "echoes the purple of the Interrobang [event] wordmark but is not itself
    branded — likely institution/team-specific rather than a reusable shared token."
    Do not promote this palette to shared-tokens without independent cross-deck confirmation.
block_link_basis: 'section->block resolved from the spec''s own prose (resolve_block_links.py); the naming evidence is recorded per link in the run log. Render-verified on 2026-07-29 across all three source pages (test5 p003, p004, p005): the sec-primary-evidence zone''s container is NOT consistent across the arc -- it matches icon-label-list on p003 only. p004 and p005 match none of the four candidates. See block_gap_note; this is a genuine per-page disagreement, not averaged into one answer.'
block_gap_note: 'The sec-primary-evidence zone disagrees across its own 3 source
  pages -- confirmed by render, not merged into one answer. p003 ("Modelling Tools"):
  a dashed-border "Tools Used" panel holding a 2-item vertical list, each a circled
  numeral (1, 2) + product logo + short label ("Anylogistix - Supply Chain Modelling
  software", "Open Solver with Gurobi") -- this is blk.icon-label-list.001''s numbered-badge
  variant and is linked to block_schemas accordingly. p004 ("Objective Function"):
  a full-width multi-line summation equation in math notation (no cells, no icons,
  no cards -- pure typeset formula); none of the four candidates apply, and no existing
  block schema covers equation typesetting. p005 ("Objective Function"): a literal
  Anylogistix software-UI screenshot -- a grey-chrome "Name / Expression / Add to
  Objective" grid with two rows and toggle switches, not a native ruled or numeric
  table (it is a screenshot of a live tool, matching this family''s own "tool-evidence"
  mode note rather than any authored table); none of the four candidates apply. Net:
  1 of 3 modes resolves to icon-label-list, 2 of 3 remain an open gap (equation typesetting
  and software-screenshot containers both lack a block schema).'
---

## Visual description

Three observations, all from a single source (src.test5), share one
persistent chassis: a pink rounded-rectangle border, a 6-tab purple
navigation strip (with the active tab lightened) naming the deck's analysis
stages, and a small host-brand logo mark in a fixed corner. Inside that
shared frame, the treatment diverges by content mode. On p3 (Methodology),
the chassis holds a quadrant layout: modelling-tools cards top-left, 5
numbered assumptions bottom-left, and a full-height 7-step color-coded
flow diagram (green/purple alternating boxes, orange outcome callout) on the
right, connected by dashed lines and small product-logo icons. On p4
(Mathematical Model), the quadrant motif is dropped: a full-width labeled
summation equation spans the top under the chassis, with a bottom row split
between a variables/notation key and grouped constraint equations, set in a
serif/math-italic typeface distinct from the rest of the deck, with zero
icons. On p5 (Anylogistix Model), the quadrant shape returns but is filled
with literal software-UI screenshots (filter rows, toggle switches, grey
chrome) documenting how the model was configured in the tool — again
icon-free, but for a different reason (screenshot fidelity, not notation
density).

## When to use / when not

Use for a multi-page technical/quantitative methodology arc that benefits
from a persistent "you are here" navigation chassis carried across several
sub-topics (tools, assumptions, formal model, tool configuration). Do not
use for a single self-contained research-evidence slide with no multi-page
nav strip (see `badge-table-dashboard`), and do not use for pasted
third-party survey output with no deck-authored chassis at all (see
`native-survey-chart-grid`).

## Section composition

Required across all 3 members: the 6-tab nav strip (`deck-navigation-tab`),
a primary-evidence/objective zone (`evidence-block`), a
secondary-evidence-or-assumptions zone (occupied by `assumption-note` on 1
member and `evidence-block` on 2 — see Synthesis decisions), and a
framework/constraint zone (`framework-diagram-zone`). No section is optional
in this family — all 3 contributing pages carry all 4 zones, only the
content and geometry inside them vary. Observed order: nav strip -> left
column (top-to-bottom) -> right column (top-to-bottom), except p4, which
orders nav strip -> full-width objective -> bottom row (left-to-right).

## Synthesis decisions

- **OPEN — left-bottom zone purpose conflict.** obs.test5.p003 assigns this
  zone `assumption-note` (5 numbered modeling assumptions); obs.test5.p004
  and obs.test5.p005 both assign the same zone `evidence-block` (variable
  definitions / demand parameters). This is recorded as a genuine 1-vs-2
  disagreement about the zone's purpose, not averaged into a single
  archetype — a target case should decide by content (assumptions vs.
  variable definitions), not by this spec picking one for it.
- **OPEN — right-column zone geometry conflict.** p3 and p5 give this zone
  the full-height right column; p4 gives it only the bottom-right quadrant,
  because p4's objective-function equation claims the full-width top band
  instead. This is a structural layout difference, not a cosmetic one, and
  is documented rather than resolved into one "typical" geometry.
- **OPEN — minor chassis-color hex variance.** Per-page token_readings
  record the chassis/pill accent color as `#C0176B` (p3, and p5's objective
  header), `#E91E63` (p4, and p5's variables header), while the source's own
  deck-tokens record calls the same chassis border color `#B2004B`. These
  are likely one underlying crimson-magenta hue read with sampling
  variance across pages/tools, not 3 deliberately distinct colors, but the
  discrepancy is surfaced rather than silently collapsed to one hex value.
- **THIN EVIDENCE — single source.** All 3 contributing observations come
  from one deck (src.test5). Per the confidence rubric, single-source specs
  are capped at 0.69 regardless of how internally consistent the chassis
  frame is; confidence is set to 0.62 (review-required), reflecting both the
  single-source cap and the two OPEN structural conflicts above.

## Source gallery

- src.test5, page 3 (obs.test5.p003) — Methodology: modelling-tools cards,
  numbered assumptions, 7-step color-coded flow diagram with outcome
  callout.
- src.test5, page 4 (obs.test5.p004) — Mathematical Model: full-width
  objective-function equation, variables key, grouped constraint equations,
  icon-free serif/math-italic typesetting.
- src.test5, page 5 (obs.test5.p005) — Anylogistix Model: software-UI
  screenshot tables for objective/variables/constraints configuration,
  icon-free.
