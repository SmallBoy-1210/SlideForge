---
spec_id: spec.team-intro.split-band-photo-roster.001
spec_name: "Split-Band Photo Roster"
slide_archetype: team-intro
design_family: split-band-photo-roster
source_references:
  - source_id: src.finance-hul-finace-finals-2024-watermarked
    pages: [1]
    note: >-
      obs.finance-hul-finace-finals-2024-watermarked.p001: left-third full-bleed
      campus hero photo; top-right competition logo; top-center-right two-line
      team/institution title; center-right 3-column arch-topped pill persona
      row, fill alternating navy/gray/navy.
  - source_id: src.strategy-sunpharma
    pages: [1]
    note: >-
      obs.strategy-sunpharma.p001: left-third full-bleed sepia hero photo;
      top-right sponsor logo; top-center two-line title over the right
      two-thirds; center-band capsule/stadium persona row (solid terracotta
      fill), also right two-thirds.
confidence: 0.68
status: review-required
visual_summary: >
  A full-bleed decorative photograph occupies exactly the left third of the
  canvas, full height, with a hard vertical edge against a white content
  panel on the right two-thirds. That right panel stacks a small corner logo,
  a two-line team-name/institution title, and a row of exactly 3 pill/capsule-
  shaped persona cards (name plate over lower-half headshot photo). Both
  members reuse this same left-photo-band / right-title-plus-roster
  composition -- confirmed as the same structural chassis referenced by
  `blk.split-band-bookend.001` in the sunpharma source's own family hints --
  but the two members disagree on card shape and color treatment (see
  Synthesis decisions), so this is recorded as a genuine but still-thin
  2-member cluster, not a settled convention.
use_cases:
  - "Team-credentials slides in decks that want a decorative full-bleed institutional/campus photo alongside a compact photo-roster of 3 members, without a full-bleed gradient chassis (contrast with `gradient-brand-stack`)."
  - "Case-competition team-intro pages that reuse the deck's title-slide split-band bookend template for the team beat."
canvas:
  aspect_ratio: "16:9 widescreen"
  margins: "Hard vertical split at the one-third mark; right two-thirds carries all text/photo-roster content with generous internal margins."
layout_zones:
  - zone_id: zone-hero-photo
    position: "left-third"
    approx_size: "~33% width x 100% height"
    section_id: sec-hero-photo
  - zone_id: zone-logo
    position: "top-right"
    approx_size: "small"
    section_id: sec-logo
  - zone_id: zone-title
    position: "top-center (right two-thirds)"
    approx_size: "~55% width"
    section_id: sec-title
  - zone_id: zone-persona-row
    position: "center (right two-thirds)"
    approx_size: "~55% width, 3 equal columns"
    section_id: sec-persona-row
reading_flow: >
  Hero photo registers first as decorative context, then top-right logo, then
  the title, then left-to-right across the 3 persona cards.
color_palette:
  note: >
    No shared palette across the 2 members -- HUL/finance member uses navy
    #1B4F72 / light gray #A6ACAF alternating card fills on a white panel;
    Sun Pharma member uses a single terracotta #C1652C card fill with
    warm-brown #6B5642 title ink on white. Record per-deck as
    `token_overrides`, not as this family's own palette.
typography:
  header: "Bold sans-serif two-line title (team name, then institution)."
  body: "Bold sans-serif name labels on the persona cards; no serif use in either member."
iconography: "Photographic content only (hero photo + headshots) plus a single small sponsor/institution logo; no icon glyphs."
chart_patterns: []
section_archetypes:
  - section_id: sec-hero-photo
    section_name: "Decorative institutional hero photo"
    section_archetype: hero-visual
    parent_slide_archetype: team-intro
    relative_position: "left-third"
    section_purpose: "Sets institutional tone via a full-bleed campus/monument photo; carries no data."
    expected_content_type: "full-bleed photograph, no text overlay"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Full canvas height, exactly the left third of canvas width, hard edge against the white content panel -- no crop-safe margin."
  - section_id: sec-logo
    section_name: "Sponsor/competition logo"
    section_archetype: logo-strip
    parent_slide_archetype: team-intro
    relative_position: "top-right corner"
    section_purpose: "Brands the slide with the case sponsor or competition identity."
    expected_content_type: "single small logo image"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
  - section_id: sec-title
    section_name: "Team and institution title"
    section_archetype: slide-title
    parent_slide_archetype: team-intro
    relative_position: "top-center (right two-thirds)"
    section_purpose: "States the team name and host institution."
    expected_content_type: "two-line bold headline: team name, then institution"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-persona-row
    section_name: "Team member persona cards"
    section_archetype: persona-card
    parent_slide_archetype: team-intro
    relative_position: "center (right two-thirds)"
    section_purpose: "Introduces each of the 3 team members by name and face."
    expected_content_type: "pill/capsule-shaped card: colored name-plate upper half + circular/cropped headshot lower half, x3"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.split-band-bookend.001"]
    section_specific_rules:
      - "OPEN: card shape/color is not settled across members -- see Synthesis decisions."
block_schemas:
  - "blk.split-band-bookend.001"
content_fit_rules:
  - "Fits exactly a 2-line title plus a fixed 3-person roster; not designed to carry per-member roles or bios beyond the name on the card."
replication_rules:
  - "Left-third hero photo + right-two-thirds title-over-persona-row split is the one constant across both members."
  - "Persona row is fixed at 3 evenly-spaced cards in this cluster; larger rosters are unobserved."
flexible_rules:
  - "Hero photo treatment (sepia/desaturated vs. full color) and persona-card fill color/shape both flex per deck brand -- see OPEN conflict below before assuming either as default."
  - "Sponsor/competition logo presence and scale are deck-specific chrome."
anti_patterns:
  - "Do not assume the arch-topped-pill/alternating-navy-gray card treatment or the capsule/terracotta treatment is 'the' family default -- both are single-deck evidence with no tie-breaker yet."
downstream_generation_notes: >
  Treat persona-card shape and fill color as an open per-deck styling choice
  until a third corroborating source resolves it one way or the other.
token_overrides:
  note: "Each member's palette (navy/gray vs. terracotta/warm-brown) is deck-specific; do not promote either into a shared token."
---

## Visual description

A full-bleed decorative photograph fills exactly the left third of the
canvas at full height, with a hard vertical edge against a white content
panel occupying the right two-thirds. That panel carries, top to bottom: a
small sponsor/competition logo at the top-right corner, a two-line bold
team-name/institution title, and a row of exactly 3 pill or capsule-shaped
persona cards (a colored name-plate over a photo in the lower half),
evenly spaced. One member uses arch-topped pill cards alternating navy and
gray fill over a real campus photo; the other uses solid-terracotta capsule
cards over a sepia-toned photo. The zone geometry (left-third photo, right
two-thirds title-plus-roster) is identical between the two; the card
shape/color is not.

## When to use / when not

Use when: the deck wants a decorative institutional photo alongside a
compact 3-person photo roster, without committing to a full-bleed branded
gradient chassis (compare `gradient-brand-stack`) or a full-bleed color band
(compare `full-bleed-pill-band-roster`).

When not to use: the team size is not close to 3, or the deck's team-intro
beat needs to name individual roles/bios beyond name + face.

## Section composition

Required: `slide-title` (team name + institution), `persona-card` (3-member
row). Optional: `hero-visual` (left-third decorative photo), `logo-strip`
(sponsor/competition mark).

Order: hero photo (peripheral, read last or not at all) -> logo -> title ->
persona row, left to right.

## Synthesis decisions

- **OPEN CONFLICT -- persona-card shape/color.** `finance-hul-finace-finals-2024-watermarked`
  p1 uses arch-topped pill cards with fill alternating navy #1B4F72 / gray
  #A6ACAF / navy across the row. `strategy-sunpharma` p1 uses capsule/stadium
  cards with a single solid terracotta #C1652C fill throughout. Both are
  genuine full-bleed-photo-band structural matches, but the card treatment
  itself is NOT averaged into one value here -- both readings are kept, and
  a third corroborating source is needed before either becomes the family
  default.
- Confidence built from the mean of the two contributing classification
  confidences (0.95 both), then reduced substantially because n=2 sources
  is thin and the one open conflict above is a real (non-cosmetic) visual
  disagreement, not just a palette swap. Set to 0.68, `status:
  review-required` -- below the 0.70 usable threshold deliberately, not
  merely at the single-source cap.

## Source gallery

- `src.finance-hul-finace-finals-2024-watermarked`, p.1 -- team-intro.
- `src.strategy-sunpharma`, p.1 -- team-intro.
