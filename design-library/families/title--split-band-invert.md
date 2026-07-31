---
spec_id: spec.title.split-band-invert.002
spec_name: "Split-Band Color-Block Cover (broadened)"
slide_archetype: title
design_family: split-band-invert
source_references:
  - source_id: src.test6
    pages: [1]
    note: "Existing corpus member (see final spec .001), carried forward. Single-source cap no longer applies."
  - source_id: src.marketing-itc-interrobang-2024
    pages: [1]
    note: "Full-bleed solid rust-orange top band + rust-orange bottom band (same color, not inverted) framing a white center canvas — a top+bottom variant rather than test6's stacked-height two-band split."
  - source_id: src.strategy-mmt-young-turks
    pages: [1]
    note: "Full-bleed solid red top band + matching solid red bottom band (decorative, no content) framing a white center title+photo canvas."
  - source_id: src.strategy-flipkart-wired-7-0-hr-track
    pages: [1]
    note: "Full-bleed diagonal split between two solid flat colors (Flipkart blue / Flipkart yellow), not horizontal — a diagonal-geometry variant."
  - source_id: src.others-flipkart-wired-8-0
    pages: [1]
    note: "Same competition, same diagonal blue/yellow split, sibling submission deck."
  - source_id: src.strategy-unstop-talent-park
    pages: [1]
    note: "Full-bleed vertical column split: a solid yellow-circle-on-navy left column (~40% width) against the remaining white/navy right field — a vertical-geometry variant."
  - source_id: src.others-renew
    pages: [1]
    note: "Two solid-color horizontal bands: full-bleed dark-green top band (hero+title) and white bottom band (team-name+persona) — closest structural match to test6 among new members."
confidence: 0.71
status: usable
visual_summary: >-
  The canvas is built from two (or more) solid, FLAT color fields — never a
  gradient, never a photograph, never an illustration filling the field —
  arranged as horizontal bands, a vertical column split, or a diagonal seam.
  Content (logo strip, title, team credit, persona photos) is distributed
  across the fields, sometimes with a color-inverting text treatment across
  the seam. This is the family's defining discriminator against
  gradient-brand-stack (gradient/single field) and hero-panel-asymmetric
  (bounded illustrated hero, not a flat color field).
use_cases:
  - "Competition-branded openers where a simple flat two-tone (or more) color-block split is the house template."
  - "Decks that reuse the same split-band chassis for title, section-divider, and closing beats, varying only the text/content within each field."
canvas:
  aspect_ratio: "16:9"
  margins: "Generous whitespace within each field; band/column/diagonal geometry varies by source — horizontal (test6, itc-interrobang, mmt-young-turks, renew), vertical (unstop-talent-park), or diagonal (flipkart wired 7.0/8.0)."
layout_zones:
  - zone_id: zone-field-a
    position: "top-band, left-column, or upper-diagonal-half"
    approx_size: "~30-45% of canvas"
    section_id: sec-logo-strip
  - zone_id: zone-field-b
    position: "bottom-band, right-column, or lower-diagonal-half"
    approx_size: "~55-70% of canvas"
    section_id: sec-slide-title
  - zone_id: zone-persona
    position: "within field-b, bottom-strip"
    approx_size: "on the second field, evenly spaced"
    section_id: sec-persona-cards
reading_flow: >-
  Logo/brand field first, then the title/content field (spanning or sitting
  within the seam, occasionally color-inverting across it), then persona
  photos if present.
color_palette:
  primary: "Two (occasionally three) flat brand colors per source — navy/white/red (test6), rust-orange/white (itc-interrobang), red/white (mmt-young-turks), Flipkart blue/yellow (flipkart wired 7.0/8.0), navy/gold (unstop-talent-park), forest-green/white (others-renew). Never a shared cross-deck value."
typography:
  style: "Bold sans-serif display weight throughout every member; no serif observed in this family."
iconography: "None beyond partner/sponsor logos in every member."
section_archetypes:
  - section_id: sec-logo-strip
    section_name: "Sponsor/institute logo (strip or lockup)"
    section_archetype: logo-strip
    parent_slide_archetype: title
    relative_position: "top-band, or within one of the color fields"
    section_purpose: "Establishes institutional credibility, often reused unchanged across other slide roles in the same deck."
    expected_content_type: "1-3 logos"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: repeated-variable
  - section_id: sec-slide-title
    section_name: "Competition title / team designation"
    section_archetype: slide-title
    parent_slide_archetype: title
    relative_position: "spanning or within the seam between fields"
    section_purpose: "States the competition/deck name and the presenting team's identifier."
    expected_content_type: "1-2 line bold headline, sometimes color-inverting across the field boundary"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-persona-cards
    section_name: "Team member photo cards"
    section_archetype: persona-card
    parent_slide_archetype: title
    relative_position: "within the larger field, bottom-strip"
    section_purpose: "Introduces the presenting team members by face and name."
    expected_content_type: "circular-cropped headshot + name caption, count = team size"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
block_schemas: ["blk.split-band-bookend.001"]
content_fit_rules:
  - "Fits small-to-medium teams (2-5) comfortably in a single evenly-spaced row within the larger field."
replication_rules:
  - "Two or more FLAT (not gradient, not photographic, not illustrated) color fields is the family's defining, non-negotiable device."
  - "Field geometry (horizontal band, vertical column, diagonal seam) flexes; flatness of the fields does not."
flexible_rules:
  - "Band/column/diagonal geometry, field count (2 vs. 3), and color-inverting text treatment all flex per source."
  - "Persona-card presence/count is optional/variable — several members drop photos entirely in favor of text or a single word (divider/closer variants within the same deck)."
anti_patterns:
  - "Do not substitute a gradient for either flat field — that collapses this family's identity into gradient-brand-stack."
  - "Do not substitute a bounded illustrated hero for one of the fields — see hero-panel-asymmetric."
downstream_generation_notes: >-
  Field colors are fixed competition-submission brand furniture in every
  member — treat as family-level token_overrides tied to the specific
  competition template, never as shared tokens.
token_overrides:
  note: >-
    Every member's two-to-three-color palette is tied to its own competition/
    institution template (Flipkart blue/yellow, ITC rust-orange, Reckitt/RB
    magenta-adjacent decks elsewhere, etc.) — do not promote any single pair
    as a shared cross-deck token.
---

## Visual description

Seven members (1 existing + 6 new) share the defining device of two or more
FLAT color fields — never a gradient, never a photograph. The geometry of
the split varies more than in the `.001` spec's single example: horizontal
bands (test6's white-top/navy-bottom; `marketing-itc-interrobang-2024`'s
rust-orange top+bottom framing a white center; `strategy-mmt-young-turks`'s
red top+bottom; `others-renew`'s green-top/white-bottom), a vertical column
split (`strategy-unstop-talent-park`'s yellow-circle-on-navy left column),
and a diagonal seam (`strategy-flipkart-wired-7-0-hr-track` and its sibling
`others-flipkart-wired-8-0`, both Flipkart blue/yellow). All seven avoid
gradients and photographs entirely, which is the discriminating criterion
that keeps this family distinct from the much larger `gradient-brand-stack`
and `hero-panel-asymmetric` clusters.

## When to use / when not

Use when: the house template is a simple flat multi-color-block split
(horizontal, vertical, or diagonal) with no gradient and no photographic or
illustrated fill within either field.

When not to use: any field should carry a gradient (`gradient-brand-stack`)
or a bounded illustration/photograph (`hero-panel-asymmetric`,
`photo-hero-bookend`).

## Section composition

Required across all 7 members: `slide-title` (spanning or within the seam),
`logo-strip` (position varies: single top band, top+bottom pair, or within
one field). `persona-card` is optional and present in fewer than half the
members (test6, others-renew); the rest carry text-only content or drop
team-credit content from the title slide entirely (itc-interrobang,
mmt-young-turks show only a title + logos with no team-attribution or
persona section recorded on this specific page).

Typical order: logo field -> title field (color-inverting or not) ->
optional persona row within the larger field.

## Synthesis decisions

- **OPEN — is a top+bottom band pair of the SAME color (itc-interrobang,
  mmt-young-turks) structurally the same family as test6's two DIFFERENT-
  color, unequal-height bands?** Both share "flat color field(s) framing/
  bounding a white or content canvas," but itc-interrobang and mmt-young-
  turks arguably read as "white canvas with a color frame" rather than
  "canvas split into two dominant fields." Kept in this family because the
  underlying device (flat, non-gradient, non-photographic color blocking as
  the structural chassis) is shared, but this is a broadening decision the
  orchestrator should confirm, not a settled call.
  - **Corroborating evidence for this reading**: `marketing-itc-
    interrobang-2024`'s own conclusion-slide observation (p022) explicitly
    confirms this exact "orange top-band / white center / burnt-orange
    bottom-band" master is reused pixel-identically for both a
    section-divider and the closer, changing only the center text — direct,
    independent confirmation of the split-band-bookend replication rule at
    the block level, strengthening the case for keeping it in this family.
- **OPEN — diagonal geometry (Flipkart Wired decks) vs. horizontal/vertical
  band geometry.** The diagonal seam is a materially different visual
  device from a stacked horizontal or vertical band, even though the
  underlying "two flat colors, no gradient/photo" rule holds. Kept together
  here on that rule; flagged in case the orchestrator prefers a
  geometry-specific split (e.g., `split-band-invert` for stacked
  bands, a new `diagonal-color-split` for the Flipkart pair).
- Confidence: mean of member confidences is high (~0.93-0.95) but discounted
  to 0.71 — just above the usable threshold — to reflect the two open
  geometry-boundary questions above, which are more consequential than
  ordinary flexible-rule variation. `status: review-required`.

## Source gallery

See `source_references` above for the full list of 7 members (1 existing
corpus + 6 new).
