---
spec_id: spec.solution-overview.hero-persona-benefit-pitch.001
spec_name: Photoreal-Hero Idea Pitch with Persona Quote Cluster
slide_archetype: solution-overview
design_family: hero-persona-benefit-pitch
source_references:
- source_id: src.marketing-asian-paints-canvas-2024
  pages:
  - 9
  - 11
  - 14
  - 24
  note: THIN EVIDENCE — single source deck. Four consecutive "IDEA N/4" pitch pages
    from the same deck; p009 and p011 are template-identical per the extractor's own
    note ("Identical 5-zone solution-overview composition reused verbatim from p009"),
    p014 and p024 are structural variants (stakeholder table / quote-block instead
    of persona-card).
confidence: 0.69
status: review-required
visual_summary: 'A repeatable "idea N of 4" template: a bold-italic white-on-accent
  title banner names the idea and its position in the sequence, a 4-box problem-solution-goal-benefit
  reasoning chain spans the width beneath it, a large photoreal or AI-generated lifestyle
  hero image occupies roughly half the canvas, and the remaining half stacks a persona
  quote-cluster (an illustrated avatar with radiating first-person speech bubbles)
  over a 3-tile benefit-pill row.'
use_cases:
- Pitching one of several parallel numbered ideas ('Idea N of M') using a lifestyle/experiential
  hero image rather than a UI mockup
- Grounding a concept-level pitch in a named persona's own voice via radiating quote
  callouts
- Decks that want a strict 5-zone repeatable template across a run of similar idea-pitch
  slides
canvas:
  aspect_ratio: '16:9'
  grid: top-band title / 4-box reasoning-chain row / left-half hero photo / center-right
    persona quote cluster / lower-right benefit-pill row
  margins: tight 4-across grid in the reasoning chain; generous padding around the
    hero photo; tight 3-up grid in the benefit row
layout_zones:
- zone_id: idea-title
  position: top-band
  approx_size: 100% x ~10%
  section_id: sec-idea-title
- zone_id: reasoning-chain
  position: upper-band, below title
  approx_size: 100% x ~15%
  section_id: sec-problem-solution-chain
- zone_id: hero-photo
  position: left-half
  approx_size: ~50% x ~55%
  section_id: sec-hero-mockup
- zone_id: persona-cluster
  position: center-right
  approx_size: ~50% x ~30%
  section_id: sec-main-attractions
- zone_id: benefit-row
  position: lower-right
  approx_size: ~50% x ~20%
  section_id: sec-customer-benefits
reading_flow: Title -> 4-box reasoning chain (problem/solution/goal/brand-feel or
  step 1-4) -> left-to-right between the hero photo and the stacked right column (persona
  quotes above, benefit pills below).
color_palette:
  red-orange: '#EE3A21 (title banner)'
  peach: '#F9C89A (reasoning-chain boxes)'
  purple: '#5B1F8C (persona/benefit section headers)'
  quote-red: '#E8443D (speech-bubble fill)'
  benefit-accents: '#F14FA0 magenta, #F9B233 orange/yellow (benefit tiles)'
typography:
  family: sans-serif throughout
  title_style: bold italic uppercase white-on-red-orange banner, with an 'IDEA N/4'
    counter
  weight_contrast: bold italic banner + purple section headers vs. regular body/caption
    text
iconography: Flat 2-color vector icons in circular badges for the benefit tiles; a
  single illustrated cartoon-style persona avatar (varies male/female per idea) for
  the quote cluster.
chart_patterns:
- None — no charts on any of the 4 observations
section_archetypes:
- section_id: sec-idea-title
  section_name: Idea name banner
  section_archetype: slide-title
  parent_slide_archetype: solution-overview
  relative_position: top-band
  section_purpose: Name concept N of 4 and its one-line label so it can be tracked
    across the multi-idea sequence.
  expected_content_type: 'short bold-italic title phrase with idea counter (''IDEA
    N/4: ...'')'
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - '4/4 observations: white bold italic text on full-width red-orange banner, identical
    treatment across the run.'
- section_id: sec-problem-solution-chain
  section_name: Problem-to-goal reasoning chain
  section_archetype: supporting-rationale
  parent_slide_archetype: solution-overview
  relative_position: upper-band (below title)
  section_purpose: Walk the reader through the customer problem, the proposed fix,
    the business goal, and the desired brand perception (or a 4-step customer journey)
    before the visual pitch.
  expected_content_type: 4 short prose boxes linked by arrow/chevron connectors, always
    4 boxes wide
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-hero-mockup
  section_name: Photoreal/AI-generated hero image
  section_archetype: hero-visual
  parent_slide_archetype: solution-overview
  relative_position: left-half
  section_purpose: Set the concept's tone and plausibility with a lifestyle image
    rather than a UI screenshot.
  expected_content_type: full-bleed photoreal or AI-generated lifestyle image, black-bordered
    frame
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - 4/4 observations use a photoreal or AI-composited lifestyle scene, never a UI/app
    screenshot — the defining distinction from hero-anchored-pitch's product-mockup
    hero medium.
- section_id: sec-main-attractions
  section_name: Customer-voice quote cluster
  section_archetype: persona-card
  parent_slide_archetype: solution-overview
  parent_slide_archetype_note: p024 uses quote-block instead of persona-card for the
    same visual device (judgment call recorded in that observation, not a disagreement)
  relative_position: center-right
  section_purpose: Voice the customer's own reasons for being drawn to the idea, radiating
    from a single illustrated persona.
  expected_content_type: illustrated persona with 3-4 radiating first-person quote
    callouts under a purple section header
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - p014 substitutes a 3-column stakeholder-benefit table for this zone instead of
    a persona — see Synthesis decisions.
- section_id: sec-customer-benefits
  section_name: Benefit-pill row
  section_archetype: insight-card
  parent_slide_archetype: solution-overview
  relative_position: lower-right
  section_purpose: Close the pitch with concrete customer-facing benefits.
  expected_content_type: icon + short caption, always 3 parallel tiles in distinct
    accent colors
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: repeated-fixed
block_schemas:
- blk.insight-card.001
- blk.persona-card.001
- blk.split-band-bookend.001
content_fit_rules:
- Reasoning chain is fixed at exactly 4 boxes — do not add or drop steps.
- Benefit row is fixed at exactly 3 tiles across all 4 observations.
- Hero image must be a single dominant photoreal/illustrated scene, not a collage
  or UI screenshot.
replication_rules:
- Title banner is always white bold italic text on a full-width red-orange band with
  an 'IDEA N/4' counter.
- The reasoning chain always precedes the hero image in reading order.
flexible_rules:
- The persona quote-cluster zone may be replaced by a 3-column stakeholder table (p014)
  when the idea depends on multiple stakeholder types rather than one customer voice
  — a content-driven substitution, not a broken template.
- Persona identity (male/female illustrated avatar) varies per idea; not a fixed token.
anti_patterns:
- Do not substitute a UI/app-screenshot hero for the photoreal lifestyle image — that
  shifts this into hero-anchored-pitch's product-mockup register instead.
- Do not drop the 'IDEA N/4' counter from the title — it is the reader's only cue
  that this is one of a parallel sequence, not a standalone slide.
downstream_generation_notes: Single-deck template; if a second deck using this exact
  5-zone skeleton (reasoning chain + photoreal hero + persona quotes + benefit pills)
  is found, re-evaluate confidence upward per the confidence rubric's cross-source
  corroboration rule.
token_overrides:
  marketing-asian-paints-canvas-2024: 'red-orange #EE3A21 / purple #5B1F8C / peach
    #F9C89A — competition-deck-specific palette, not a shared token.'
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

A repeatable "Idea N/4" template: bold-italic red-orange title banner naming the idea and its
position in a 4-idea sequence, a 4-box problem-solution-goal-benefit reasoning chain beneath it,
a large photoreal/AI-generated lifestyle hero image on the left half, and a stacked right column
of an illustrated-persona quote cluster over a fixed 3-tile benefit-pill row.

## When to use / when not

**Use when:** pitching one of several parallel numbered concepts, where a lifestyle/experiential
hero image (not a UI mockup) and a named persona's own voice are the strongest available
evidence for the idea's appeal.

**Avoid when:** the pitch is a digital product best shown via UI mockup (use
`hero-anchored-pitch`), or when there is no natural sequence of parallel ideas to number.

## Section composition

Required, in observed order: slide-title (idea counter) -> supporting-rationale (4-box
reasoning chain) -> hero-visual (photoreal hero) -> persona-card (quote cluster, or a
stakeholder table variant) -> insight-card (3-tile benefit row).

## Synthesis decisions

- **THIN EVIDENCE:** all 4 observations are drawn from a single source deck
  (marketing-asian-paints-canvas-2024). Per the confidence rubric, this caps the spec at 0.69
  regardless of the 4-observation internal consistency, and the status is `review-required`.
- **Internal consistency, not a conflict:** p009 and p011 are template-identical per the
  extractor's own family_hints; p014 and p024 vary the persona-cluster zone (a stakeholder table
  and a quote-block respectively) to fit different idea content. These are recorded as flexible
  content substitutions, not disagreements, since no two observations describe the *same* zone
  differently.
- **Excluded, flagged for orchestrator:** obs.marketing-asian-paints-canvas-2024.p008 ("4 Big
  Ideas" divider page — hero lightbulb graphic + 4 circular idea-preview thumbnails, sparse
  density) sits immediately before this run and shares its palette, but its own record explicitly
  flags a genuine hybrid with the newly canonical `section-divider` archetype (confidence 0.72,
  "requesting orchestrator confirmation of the primary/secondary assignment"). It was not folded
  into this cluster because its structure (sparse, thumbnail-preview, no reasoning chain) does
  not match this family's skeleton — noted here rather than silently dropped.
- No cross-deck corroboration exists yet for this specific 5-zone skeleton.

## Source gallery

- obs.marketing-asian-paints-canvas-2024.p009 — "IDEA 1/4: 'At Home' AI Powered VR Tools" — template-defining instance.
- obs.marketing-asian-paints-canvas-2024.p011 — "IDEA 2/4: Self-Help Kiosks" — verbatim structural repeat of p009.
- obs.marketing-asian-paints-canvas-2024.p014 — "IDEA 4/4: Bringing Art to Homes Through Artists" — stakeholder-table variant of the persona-cluster zone.
- obs.marketing-asian-paints-canvas-2024.p024 — "IDEA 2/4: CASABLEND AI" — quote-block variant of the persona-cluster zone.
