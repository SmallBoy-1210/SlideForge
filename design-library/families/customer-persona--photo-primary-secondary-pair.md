---
spec_id: spec.customer-persona.photo-primary-secondary-pair.001
spec_name: Photo Primary/Secondary Persona Pair
slide_archetype: customer-persona
design_family: photo-primary-secondary-pair
source_references:
- source_id: src.prod-analytics-salesforce-round2
  pages:
  - 3
  note: 'obs.prod-analytics-salesforce-round2.p003 — Andrew (primary: solid light-blue
    fill, red solid border) and Emma (secondary: pale-gray fill, black dotted border),
    each photo + name + phase label + 3 bulleted subsections (current state / future
    state / interventions), paired job-story ("When I am/I want/so that I can") statement
    cards below each, closing dark-navy executive-takeaway rationale banner.'
- source_id: src.prod-analytics-salesforce-round3
  pages:
  - 3
  note: obs.prod-analytics-salesforce-round3.p003 — same Andrew (solid border, pale-blue
    fill, "Primary") / Emma (dashed border, pale-gray fill, "secondary/supporting")
    convention; red-X/green-check current vs. future state boxes replace round2's
    plain bullets; closing "why we chose Andrew" executive-takeaway banner.
confidence: 0.6
status: review-required
visual_summary: 'Two real-photo persona cards presented as an explicit hierarchy,
  not peers: a "primary/chosen" card in a solid, colored-fill, solid-bordered (often
  red-bordered) container, and a "secondary/supporting" card in a paler, dashed- or
  dotted-bordered container. Each card independently carries its own name, photo,
  phase label, and current-state / future-state (or interventions) bullet fields —
  unlike the twin-persona family, fields are NOT shared across columns. The slide
  always closes with a full-width, dark-accent-color "why we chose X" executive-takeaway
  banner beneath the pair, making the border/fill hierarchy an explicit, stated design
  decision rather than an implicit visual cue.

  '
use_cases:
- Presenting two candidate personas and explicitly justifying which one the team is
  designing for, within a single slide.
- Product/UX-flavored decks (design-thinking process) that want a visible chosen-vs-considered
  persona contrast rather than two equal-status profiles.
canvas:
  aspect_ratio: '16:9'
  margins: Standard deck margins; two persona cards occupy the upper half as a symmetric
    pair, executive-takeaway banner spans the full width beneath them.
layout_zones:
- zone_id: zone-header
  position: top-band
  approx_size: full-width
  section_id: sec-header
- zone_id: zone-persona-primary
  position: left-half
  approx_size: ~50% width
  section_id: sec-persona-primary
- zone_id: zone-persona-secondary
  position: right-half
  approx_size: ~50% width
  section_id: sec-persona-secondary
- zone_id: zone-takeaway
  position: bottom-strip, full-width
  approx_size: 100% width x ~10% height
  section_id: sec-takeaway
reading_flow: 'Header first, then left-to-right comparison of the two persona cards
  (each read top-to-bottom internally: photo/demographics, current state, future state,
  closing statement), landing on the full-width takeaway banner that states the hierarchy
  decision explicitly.

  '
color_palette:
  note: 'Both contributing observations are from the same "Salesforce" case template
    across two competition rounds: primary card pale-blue fill (~#CFE8FB/#EAF0FB)
    with red border (~#E03C31); secondary card pale-gray fill (~#F2F2F2/#F2F2F5) with
    black dotted/dashed border; closing banner dark navy (~#0B2E5C/#142B6F). Treat
    as family-level, tied to this template, per token_overrides.

    '
typography:
  body: Sans-serif throughout; bold caps sub-headers on colored bars; bold white text
    on the closing navy takeaway banner for maximum contrast.
iconography: 'Small circular icon badges label each persona''s guiding theme (document
  icon, clock icon, org-chart icon); round3 additionally uses red-X and green-check
  glyphs to mark current-state pain points vs. future-state outcomes within each card.

  '
chart_patterns: []
section_archetypes:
- section_id: sec-header
  section_name: Title + framing subtitle
  section_archetype: slide-title
  parent_slide_archetype: customer-persona
  relative_position: top-band
  section_purpose: Names the slide's topic and, in one member, a one-line framing
    subtitle.
  expected_content_type: bold headline + optional one-line subtitle + sponsor logo
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-persona-primary
  section_name: Primary persona profile
  section_archetype: persona-card
  parent_slide_archetype: customer-persona
  relative_position: left-half
  section_purpose: Profile the chosen/primary target user in depth, visually marked
    as the design target.
  expected_content_type: photo + name + phase label + current-state list + future-state
    list (+ interventions or job-story statement)
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids: []
  section_specific_rules:
  - Solid, colored-fill container with a solid (often red) border — this hierarchy
    marker is the family's defining device.
- section_id: sec-persona-secondary
  section_name: Secondary persona profile
  section_archetype: persona-card
  parent_slide_archetype: customer-persona
  relative_position: right-half
  section_purpose: Profile the secondary/supporting target user with the same field
    structure as the primary, visually demoted.
  expected_content_type: same structure as the primary card, in a paler container
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Paler fill with a dashed or dotted border, consistently demoting this card relative
    to the primary.
- section_id: sec-takeaway
  section_name: Why we chose X
  section_archetype: executive-takeaway
  parent_slide_archetype: customer-persona
  relative_position: bottom-strip, full-width
  section_purpose: States the explicit rationale for prioritizing the primary persona
    over the secondary one.
  expected_content_type: single bold white sentence on a full-width dark-navy bar
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
block_schemas:
- blk.persona-card.001
content_fit_rules:
- Fits exactly 2 candidate personas where the deck wants to name a winner and state
  why, rather than present both as equally valid.
- Needs enough content per persona for parallel current-state/future-state (or interventions)
  fields — this is a content-rich card, not a compact icon-grid unit.
replication_rules:
- Keep the solid-vs-dashed (or solid-color-fill-vs-pale) border convention as the
  explicit primary/secondary marker — this is the family's core identity, distinct
  from the equal-status pairing in `photo-twin-persona-shared-attributes`.
- Always close with a full-width executive-takeaway banner stating the choice rationale
  — the hierarchy is explained, not just implied by styling.
flexible_rules:
- Per-card field content (current/future state prose vs. red-X/green-check iconized
  lists; plain bullets vs. job-story statements) flexes between the two contributing
  observations — not a fixed template beyond the primary/secondary marker and the
  closing banner.
anti_patterns:
- Do not present both personas in identical containers — an unmarked pair belongs
  to `photo-twin-persona-shared-attributes` instead, a materially different (peer,
  not hierarchy) treatment.
- Do not omit the closing takeaway banner — both contributing observations treat it
  as load-bearing, not decorative.
downstream_generation_notes: 'Distinctive persona-card variant for the block library:
  a container-styling pair (solid/colored vs. pale/dashed) can encode primary-vs-secondary
  hierarchy without needing separate iconography, reusable wherever a design/product
  deck must justify one persona choice over another.

  '
token_overrides:
  note: 'Pale-blue/red-border (primary) vs. pale-gray/dotted-border (secondary) convention
    and the dark-navy takeaway banner are specific to this one team''s Salesforce-branded
    case template, observed across two competition rounds from the same source family
    — do not promote to shared-tokens without independent confirmation from an unrelated
    source.

    '
source_decks: 2
effective_source_decks: 1
lineage_note: 'Deck count overstates independent evidence: salesforce (2 decks ->
  1 voice). These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

Two observations, both from the same team's Salesforce-branded case
template across two competition rounds, show the same named pair (Andrew,
Emma) with an explicit visual hierarchy: Andrew's card is solid-filled
pale-blue with a solid red border ("Primary"); Emma's card is pale-gray
with a black dotted or dashed border ("secondary/supporting"). Each card
independently carries a photo, name, phase label, and current-state /
future-state fields (plain bullets plus a paired job-story statement in
round2; red-X/green-check iconized lists in round3). The slide always
closes with a full-width, bold-white-on-dark-navy "why we chose Andrew"
executive-takeaway banner, making the hierarchy an explicitly stated
decision rather than only an implied styling cue.

## When to use / when not

Use when: two candidate personas are being compared and the deck needs to
explicitly justify which one the team designs for, with each persona's
fields shown independently (not shared).

When not to use: the two personas should read as equal-status peers with
shared attribute rows — see `photo-twin-persona-shared-attributes`. Not for
illustrated/cartoon avatars — see `icon-avatar-persona-grid`.

## Section composition

Required in both contributing observations: `slide-title`,
`persona-card` x2 (primary + secondary, independently fielded),
`executive-takeaway` (closing rationale banner), `deck-navigation-tab`.
round2 additionally carries two `candidate:job-story-statement` sections
(one per persona); round3 additionally carries `logo-strip`. Neither extra
element is treated as required beyond its single attestation.

Order: header, then left-to-right comparison of the two persona cards
(each read top-to-bottom internally), then the closing takeaway banner,
then footer nav.

## Synthesis decisions

- **THIN EVIDENCE — same-team, multi-round risk.** Both contributing
  observations come from the same team's two competition-round
  submissions (`src.prod-analytics-salesforce-round2` and
  `src.prod-analytics-salesforce-round3`), profiling the same named
  personas (Andrew, Emma) with the same primary/secondary marking
  convention. This is very likely one team's iterated deck, not two
  independent design choices. Confidence is set to 0.60 (below the
  rubric's single-source ceiling) rather than treated as genuine 2-source
  corroboration, and the near-duplicate-source risk is flagged for the
  orchestrator.
- **OPEN — per-card field format differs between the two members.** round2
  uses plain current/future-state bullets plus a separate job-story
  statement card; round3 uses red-X/green-check iconized lists with no
  separate job-story card. Recorded as a documented variation, not
  resolved to one "typical" field format.

## Source gallery

- src.prod-analytics-salesforce-round2, p.3 — Andrew (primary, solid
  border) / Emma (secondary, dotted border), plain-bullet fields + job-story
  cards.
- src.prod-analytics-salesforce-round3, p.3 — same pair and hierarchy
  convention, red-X/green-check iconized fields.
