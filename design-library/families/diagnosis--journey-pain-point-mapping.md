---
spec_id: spec.diagnosis.journey-pain-point-mapping.001
spec_name: Journey Pain-Point Mapping
slide_archetype: diagnosis
design_family: journey-pain-point-mapping
source_references:
- source_id: src.prod-analytics-makemytripyoungturks
  pages:
  - 4
  note: 3-lane traveler journey (Pre/Booking/Post-Booking), red/green chevron color-coding,
    emotion-tag pills.
- source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
  pages:
  - 6
  note: 2-column journey-step-vs-pain-point table with rotated phase-group labels,
    dark-teal deck background.
- source_id: src.prod-analytics-salesforce-round2
  pages:
  - 4
  note: Two stacked journey rows (general clinical journey + post-discharge focus)
    each with icon-badge steps, red pain-point flags beneath, bottom IMPACT row.
- source_id: src.prod-analytics-salesforce-round3
  pages:
  - 4
  note: Same two-tier journey-plus-pain-point-callout template as round2, confirming
    a reused cross-deck pattern (both decks are the same case competition, different
    submission rounds)."
- source_id: src.others-rb-global-challenge
  pages:
  - 4
  - 5
  note: Stat-cluster-plus-icon hotspot analysis (p4) and 4-lane persona/chevron-flow/legend
    swimlane (p5), dashed-red risk-step highlight.
confidence: 0.75
status: usable
visual_summary: 'A horizontal (or stacked) sequence of process/journey steps — rendered
  as icon-badge boxes, chevron/arrow chains, or table rows — is walked left-to-right
  or top-to-bottom, with a color-coded flag (red for friction/pain, green for smooth)
  or a directly-attached callout box naming the specific problem diagnosed at that
  step. A summary row at the bottom (or a paired column) aggregates the downstream
  consequences ("Impact") or the concrete facts backing each pain point. Two independent
  decks in this cluster (Salesforce round2 and round3, the same case competition''s
  two submission rounds) reuse an almost-identical two-tier journey-plus-pain-point-callout-plus-impact-row
  template, confirming this is a stable, repeatable device rather than a one-off.
  Density is dense to very-dense; a chevron nav strip appears on some members (Salesforce,
  half of rb-global-challenge) but not others.

  '
use_cases:
- Diagnosing where in an existing customer/user/patient journey friction, drop-off,
  or root-cause problems concentrate, before a later recommendation slide proposes
  fixes.
- Slides that need to pair an as-is process walkthrough with quantified or qualitative
  evidence of what goes wrong at each step.
canvas:
  aspect_ratio: '16:9'
  margins: Full-bleed swimlanes/rows; minimal margin between the journey band and
    its pain-point annotation layer.
layout_zones:
- zone_id: zone-title
  position: top-band
  approx_size: full-width, thin
  section_id: sec-title
- zone_id: zone-journey
  position: center
  approx_size: ~50-60% of canvas height
  section_id: sec-journey-flow
- zone_id: zone-pain-points
  position: directly beneath or paired with the journey band
  approx_size: ~20-30% of canvas height
  section_id: sec-pain-point-callouts
- zone_id: zone-impact
  position: bottom-band
  approx_size: ~15-20% of canvas height
  section_id: sec-impact-row
reading_flow: 'Title names the journey being examined, then the eye tracks the journey
  band step-by-step (left-to-right within a lane, or lane-by-lane top-to-bottom for
  multi-lane swimlanes), pausing at each pain-point flag/callout, before landing on
  a closing impact/consequence row.

  '
color_palette:
  friction_red: '#D3342D / #C0392B / #F4B6C2 (pain-point fills, flags, callouts)'
  smooth_green: '#D5E8D4 / #4C9F4C (positive-stage fills)'
  neutral_blue: '#4FA8DF / #0B3D91 (step-icon badges, navy headers)'
typography:
  general: Bold sans-serif step/category labels; regular body for pain-point and impact
    captions; consistent icon-above-label composition for every step box across members.
iconography: Circular flat-line icon badges denoting each journey stage (calendar,
  clipboard, phone, medication, house); colored line-icons for impact/consequence
  tags — icon style varies by deck but the icon-badge-above-step-label grammar recurs
  across all 5.
chart_patterns: []
section_archetypes:
- section_id: sec-title
  section_name: Journey / pain-point topic label
  section_archetype: slide-title
  parent_slide_archetype: diagnosis
  relative_position: top-band
  section_purpose: Names the journey being examined without asserting a conclusion.
  expected_content_type: descriptive gerund-phrase or plain topic headline
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-journey-flow
  section_name: Journey step sequence
  section_archetype: framework-diagram-zone
  parent_slide_archetype: diagnosis
  relative_position: center
  section_purpose: Maps the as-is journey into sequential stages via icon-badge boxes,
    chevrons, or table rows, color-coded or later paired with pain-point flags.
  expected_content_type: 3-8 sequential icon-labeled steps connected by arrows, or
    an equivalent table-row sequence
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids:
  - blk.icon-label-list.001
- section_id: sec-pain-point-callouts
  section_name: Pain-point / gap callouts
  section_archetype: annotation-layer
  parent_slide_archetype: diagnosis
  relative_position: directly beneath or paired with the journey band
  section_purpose: Attaches a specific diagnosed friction, gap, or problem to each
    journey step.
  expected_content_type: 1-3 short problem statements per step, often with an emotion-tag
    pill or warning icon
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-variable
- section_id: sec-impact-row
  section_name: Downstream impact / consequence row
  section_archetype: evidence-block
  parent_slide_archetype: diagnosis
  relative_position: bottom-band
  section_purpose: Aggregates the downstream consequences of the diagnosed pain points
    at a system level.
  expected_content_type: row of icon+short-label consequence tags, sometimes with
    a vertical category label
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
- section_id: sec-nav-strip
  section_name: Deck navigation strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: diagnosis
  relative_position: top-band
  section_purpose: Orients the reader in the deck when present.
  expected_content_type: chevron tab strip, one highlighted
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  linked_block_schema_ids:
  - blk.chevron-nav-strip.001
block_schemas:
- blk.icon-label-list.001
- blk.chevron-nav-strip.001
content_fit_rules:
- Fits diagnosis content organized around a concrete, steppable process (customer
  journey, patient journey, transit routine) rather than an abstract market/industry
  argument.
- Needs a fixed or near-fixed step count (3-8) per lane; works best when pain points
  map one-to-one or few-to-one with steps.
replication_rules:
- Each journey step must carry its own icon badge and label — confirmed as the family's
  core repeating unit across all 5 source decks.
- Pain-point flags/callouts must attach directly beneath or adjacent to their specific
  step, not be pooled into one generic list — confirmed on every member.
flexible_rules:
- Number of lanes (1 single lane vs. up to 4 parallel persona lanes) flexes with how
  many journeys/personas the diagnosis covers.
- Color-coding scheme (red/green stage fill vs. red pain-flag-only) flexes per deck.
- Presence of a chevron deck-navigation-tab strip flexes — present on the Salesforce
  and rb-global-challenge (p005) members, absent on makemytripyoungturks and product-decipher.
anti_patterns:
- Do not pool pain-point findings into one undifferentiated list disconnected from
  the journey steps — every member ties each finding to a specific step/lane.
- Do not omit the impact/consequence closing row when the deck's own convention includes
  one (Salesforce round2/round3 both confirm this device) — it is the slide's synthesizing
  payoff, not decoration.
downstream_generation_notes: 'Journey steps and their pain-point callouts should be
  generated as paired, linked editable shapes (not flattened into one image) since
  the family''s defining device is the visual attachment between a step and its diagnosed
  problem.

  '
token_overrides:
  note: 'Color-coding for friction vs. smooth stages (red vs. green) recurs across
    3 of the 5 member decks but is not independently confirmed as a shared cross-corpus
    token; record per-deck until more evidence accumulates.

    '
source_decks: 5
effective_source_decks: 4
lineage_note: 'Deck count overstates independent evidence: salesforce (2 decks ->
  1 voice). These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

A sequence of journey steps — rendered as icon-badge boxes in a chevron chain, or
as table rows — is laid out and walked step-by-step, with each step paired to a
directly-attached callout or color flag naming the specific problem diagnosed
there (red = friction/pain, green = smooth, in the members that use color-coding
at all). A closing row aggregates the downstream consequences. Two of the five
member decks (Salesforce round2 and round3 — the same case competition's two
submission rounds) reuse an almost identical two-tier "general journey -> zoomed
post-discharge journey -> pain-point flags -> Impact row" template, which is the
strongest piece of cross-deck corroboration in this cluster.

## When to use / when not

Use when: the diagnosis needs to show *where along a concrete process* problems
concentrate (customer/patient/user journey, daily routine) rather than diagnosing
an abstract market or industry condition.

When not to use: the underlying content has no natural step sequence (e.g. a
SWOT analysis or market-sizing argument) — forcing it into a journey-lane
metaphor would misrepresent the content.

## Section composition

Required on all 6 members: `slide-title` (topic label), `framework-diagram-zone`
(the journey step sequence), `annotation-layer` (pain-point callouts). Optional:
`evidence-block` impact row (present on 3/6), `deck-navigation-tab` (present on
3/6).

Order: title -> journey step sequence (lane by lane if multiple) -> pain-point
callouts attached per step -> closing impact/consequence row.

## Synthesis decisions

- No conflicting readings within this cluster — the step-plus-attached-callout
  device is confirmed identically (just with different icon styles and color
  schemes) across all 5 source decks.
- `src.prod-analytics-salesforce-round2` and `src.prod-analytics-salesforce-round3`
  are two submission rounds of the same case competition reusing a
  near-identical template — treated as strong (not merely single-source)
  corroboration for this family, per the confidence rubric's "+0.05-0.10 for ≥3
  consistent sources" guidance (5 independent decks here, one of which
  duplicates).
- `src.others-rb-global-challenge` contributes two structurally different pages
  (p004: a stat-cluster/icon hotspot analysis without a journey-step sequence at
  all; p005: a genuine 4-lane persona/chevron-flow swimlane). Both are kept in
  this cluster because p004's icon-labeled hotspot categories function as an
  implicit "steps" precursor to p005's explicit journey lanes within the same
  deck's problem-diagnosis arc — flagged here as a looser fit than the other
  four members, worth orchestrator review if the family is split further.

## Source gallery

- `src.prod-analytics-makemytripyoungturks`, p.4 — 3-lane traveler journey.
- `src.prod-analytics-product-decipher-iim-sambalpur-2024`, p.6 — 2-column
  journey-step/pain-point table.
- `src.prod-analytics-salesforce-round2`, p.4 — two-tier patient journey +
  pain-point flags + Impact row.
- `src.prod-analytics-salesforce-round3`, p.4 — near-identical template to round2.
- `src.others-rb-global-challenge`, p.4 — stat-cluster/icon hotspot analysis.
- `src.others-rb-global-challenge`, p.5 — 4-lane persona/chevron-flow swimlane.
