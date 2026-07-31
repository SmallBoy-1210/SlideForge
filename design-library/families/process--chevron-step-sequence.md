---
spec_id: spec.process.chevron-step-sequence.001
spec_name: Linear Chevron/Card Step Sequence
slide_archetype: process
design_family: chevron-step-sequence
status: usable
confidence: 0.76
source_references:
- source_id: src.marketing-asian-paints-canvas-2018
  pages:
  - 5
  note: 5 icon-labeled implementation-step cards in an S-shaped (boustrophedon) two-row
    flow, connected by teal arrows, no shared lane/matrix grid.
- source_id: src.marketing-asian-paints-canvas-2023
  pages:
  - 3
  note: 'Two independent 5-box step rows (product journey, service journey), each
    box carrying icon+description+pain-point+recommendation, cross-linked by dashed
    connectors, plus a bottom 6-step ''ideal flow'' strip. Denser variant. secondary_archetype:
    recommendation.'
- source_id: src.others-asian-paints-chain-reaction
  pages:
  - 5
  note: 4-step green chevron row (STEP 1-4) with dashed connectors, preceded by supporting-rationale
    prose, closed by a decorative illustration.
- source_id: src.strategy-asian-paints-chain-reaction-round-2-2021-submission-1
  pages:
  - 6
  note: Same 4-step green chevron content as others-asian-paints-chain-reaction p5
    (near-duplicate submission of the same case), plus an added evidence-block logic-formula
    box.
- source_id: src.others-redefine
  pages:
  - 4
  note: 4-column step row (icon+heading+italic summary+2 detail sub-boxes per column),
    dotted column dividers, rotated sidebar title label, preceded by a key-message-banner.
confidence_note: '5 observations across 5 decks, all sharing the same core grammar
  (a single or lightly-wrapped row of self-contained, individually-captioned step
  units connected by arrows/chevrons/dashed lines, with no shared lane or matrix grid).
  Two members (the Chain Reaction pair) are near-duplicate submissions of the same
  underlying case content across two separate decks, which somewhat inflates the apparent
  cross-deck count; the remaining 3 (2018, 2023, redefine) are independent corroboration.
  Held at 0.76 given real cosmetic-to-structural variation in row count, shape (chevron
  vs. card vs. column), and content richness (single caption vs. icon+desc+pain+rec).

  '
visual_summary: 'A mechanism explained as a single row (occasionally wrapping into
  two rows, S-shaped or mirrored) of self-contained, individually captioned step units
  -- chevrons, cards, or boxed columns -- chained left-to-right by arrows, dashed
  connectors, or simple adjacency. Unlike the `staged-swimlane-journey` family, there
  is no shared phase-header cascading into a lane grid: each step unit carries its
  own complete label/description and the row itself is the entire diagram.

  '
use_cases:
- Explaining a strictly linear multi-step mechanism (4-6 steps observed) where each
  step needs its own icon and description, with no cross-tabulation against a second
  dimension
- A 'how it works' row that closes a section or introduces a process before deeper
  diagnostic/comparison content
canvas:
  aspect_ratio: '16:9'
  grid: single full-width row of N step units (N=4-6), optionally wrapping to a second
    row; preceded by a title and/or rationale paragraph
  margins: even horizontal spacing between step units; step count determines unit
    width
layout_zones:
- zone_id: title-zone
  position: top-band
  approx_size: 100% x ~10%
  section_id: sec-slide-title
- zone_id: rationale-zone
  position: top-band (below title)
  approx_size: 100% x ~10-15%
  section_id: sec-rationale
- zone_id: step-row
  position: center, full-width
  approx_size: 100% x ~40-60%
  section_id: sec-step-row
- zone_id: step-row-2
  position: center-lower, full-width
  approx_size: 100% x ~30%
  section_id: sec-step-row-2
- zone_id: closing-visual
  position: bottom-band
  approx_size: varies
  section_id: sec-closing-visual
reading_flow: 'Title (and optional rationale paragraph), then left-to-right through
  the step row; when a second row is present the eye drops down and continues left-to-right
  (2023''s mirrored rows) or wraps S-shape right-to-left (2018).

  '
color_palette:
  step_unit_fill: OPEN -- green chevrons (chain-reaction pair), navy header bars on
    white cards (2018), orange header bars (2023), black sub-header boxes (redefine)
    -- no shared cross-deck hue.
  background: '#FFFFFF / light gradient in all instances'
typography:
  family: sans-serif throughout
  weight_contrast: bold step titles/numbers against regular-weight description text
    in every member
iconography: 'Present in 4/5 members (clip-art stick figures on 2018, semantic pain/recommendation
  icons on 2023, line icons on redefine) but absent on the chain-reaction pair''s
  plain chevron captions -- a flexible, not fixed, trait.

  '
chart_patterns:
- None -- pure step-row diagram, no axis-based charts
section_archetypes:
- section_id: sec-slide-title
  section_name: Mechanism title
  section_archetype: slide-title
  parent_slide_archetype: process
  relative_position: top-band
  section_purpose: Names the mechanism/process the step row explains.
  expected_content_type: short topic title, occasionally a key-message-banner claim
    (redefine)
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-rationale
  section_name: Introductory rationale
  section_archetype: supporting-rationale
  parent_slide_archetype: process
  relative_position: top-band, below title
  section_purpose: Explains why the mechanism exists before walking through its steps.
  expected_content_type: 1-2 prose paragraphs, first sentence often bolded
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in the chain-reaction pair only; other members go straight from title
    to the step row.
- section_id: sec-step-row
  section_name: Primary step-unit row
  section_archetype: implementation-step
  parent_slide_archetype: process
  relative_position: center, full-width
  section_purpose: The mechanism's ordered step sequence, each unit self-contained.
  expected_content_type: 4-6 chevron/card/column units, each icon + label + description,
    chained by arrows or dashed connectors
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Content richness ranges from a single caption line (chain-reaction) to icon+heading+summary+2
    sub-boxes (redefine) to icon+desc+pain-point+recommendation (2023) -- a flexible,
    not fixed, trait.
- section_id: sec-step-row-2
  section_name: Secondary/wrapped step-unit row
  section_archetype: implementation-step
  parent_slide_archetype: process
  relative_position: center-lower, full-width
  section_purpose: Continues the sequence when it wraps to a second row (S-flow) or
    mirrors a parallel sequence (2023's service journey / bottom ideal-flow strip).
  expected_content_type: same grammar as the primary row
  visual_priority: 1
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present in 2018 (S-flow wrap) and 2023 (mirrored second row plus a third 'ideal
    flow' strip) only.
- section_id: sec-closing-visual
  section_name: Closing decorative or evidence element
  section_archetype: hero-visual
  parent_slide_archetype: process
  relative_position: bottom-band
  section_purpose: 'Source-specific closer: a decorative illustration (chain-reaction),
    a benchmark callout box (2018), or a logic-formula box (strategy chain-reaction).'
  expected_content_type: varies by source
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.staged-sequence-row.001
content_fit_rules:
- Fits a linear mechanism with 4-6 discrete steps, each nameable in a short label
  plus optional description
- Does not fit content requiring a second cross-tabulated dimension (see staged-swimlane-journey)
  or a branching/network structure (see annotated-node-network)
replication_rules:
- Keep step units as the single atomic repeated element, chained by one consistent
  connector style (arrows, dashed lines, or plain adjacency) per instance
- Keep the row as the entire diagram -- do not add a lane/matrix cross-tabulation,
  which would move this into staged-swimlane-journey
flexible_rules:
- Step count flexes 4-6; row may wrap to 2 (S-flow or mirrored) or stay single
- Step-unit shape (chevron, card, column) and content richness (caption-only through
  icon+desc+pain+rec) both flex freely per source
- Icon presence is optional, not required
anti_patterns:
- Do not silently pick one step-unit shape/color as canonical -- no shared cross-deck
  styling exists
- Do not add a shared lane/matrix header -- that structural device belongs to the
  sibling staged-swimlane-journey family, not this one
downstream_generation_notes: 'The chain-reaction pair (others-asian-paints-chain-reaction
  p5 and strategy-asian-paints-chain-reaction-round-2-2021-submission-1 p6) are near-duplicate
  submissions of the same underlying case content across two separate decks -- treat
  as reinforcing but not fully independent evidence when weighing this family''s confidence
  further.

  '
source_decks: 5
effective_source_decks: 4
lineage_note: 'Deck count overstates independent evidence: ap-chain-reaction (2 decks
  -> 1 voice). These are rounds or draft/final versions of a single submission, not
  independent design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

A single (or lightly wrapped) full-width row of self-contained step units -- chevrons, plain
cards, or icon-labeled columns -- each carrying its own short label and description, chained
left-to-right by arrows or dashed connectors. No shared color-cascading header or lane grid sits
above the row; the row itself is the entire mechanism diagram. An optional rationale paragraph
introduces the row, and an optional decorative or evidence element closes it.

## When to use / when not

**Use when:** the mechanism is a strictly linear (or lightly wrapping) sequence of 4-6 steps that
does not need to be cross-tabulated against a second dimension.

**Avoid when:** the content needs to show the same stage sequence read against multiple parallel
tracks (segments, channels) -- use `staged-swimlane-journey` instead -- or when the mechanism is a
branching/causal network rather than a line of discrete steps -- use `annotated-node-network`.

## Section composition

Required in every member: `slide-title` and the primary step row (`implementation-step`).
Optional: an introductory `supporting-rationale` paragraph (chain-reaction pair only), a second
wrapped/mirrored step row (2018, 2023), and a closing decorative or evidence element (varies by
source). Observed ordering agrees: title (+ optional rationale) above, step row(s) below,
left-to-right within each row.

## Synthesis decisions

- **OPEN -- step-unit shape and richness.** No two sources use the same shape (chevron vs. card
  vs. column) or the same content depth (single caption through icon+description+pain-point+
  recommendation). Recorded as a flexible trait rather than normalized to one shape.
- **Near-duplicate evidence pair.** others-asian-paints-chain-reaction p5 and
  strategy-asian-paints-chain-reaction-round-2-2021-submission-1 p6 describe the identical Stock
  Balance Run mechanism, almost certainly the same case content resubmitted across two decks. Not
  treated as two independent sources for confidence purposes; flagged rather than silently counted
  at full weight.
- No conflicting section ordering across members.
- Confidence set to 0.76: 5 decks nominally, but with the near-duplicate pair discounted and real
  shape/richness variation, this sits mid-band rather than at the top.

## Source gallery

- `src.marketing-asian-paints-canvas-2018` p5 -- 5-card S-shaped flow (Need Recognition through
  Post Purchase), clip-art icons, teal arrows.
- `src.marketing-asian-paints-canvas-2023` p3 -- two mirrored 5-box journey rows with
  pain-point/recommendation icons, dashed cross-connectors, bottom 6-step "ideal flow" strip.
- `src.others-asian-paints-chain-reaction` p5 -- 4-step green chevron row (Stock Balance Run),
  rationale paragraph, decorative illustration.
- `src.strategy-asian-paints-chain-reaction-round-2-2021-submission-1` p6 -- same content,
  plus an evidence-block logic-formula box.
- `src.others-redefine` p4 -- 4-column ESG data-flow row, icon+heading+summary+2 sub-boxes,
  rotated sidebar title label.
