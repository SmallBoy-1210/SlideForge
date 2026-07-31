---
spec_id: spec.title.photo-hero-bookend.002
spec_name: "Photographic / Illustrated-Wash Hero Bookend (broadened)"
slide_archetype: title
design_family: photo-hero-bookend
source_references:
  - source_id: src.test2
    pages: [1]
    note: "Existing corpus member (see final spec .001), carried forward."
  - source_id: src.test8
    pages: [1]
    note: "Existing corpus member (see final spec .001), carried forward."
  - source_id: src.finance-bikajifoods-stockpitch
    pages: [1]
    note: "4-panel edge-to-edge product/lifestyle photo strip fills the center band; title/stats/badge overlaid top and bottom."
  - source_id: src.finance-exchequer-iima-pharmeasy
    pages: [1]
    note: "OPEN — full-bleed hero is a flat ILLUSTRATION (hand+coin+cityscape), not a photograph. See Synthesis decisions."
  - source_id: src.finance-exchequer-iima-round-1
    pages: [1]
    note: "OPEN — same as pharmeasy: illustrated (not photographic) full-bleed wash. Sibling deck, same competition."
  - source_id: src.finance-idfc-fame-2024
    pages: [1]
    note: "Full-bleed tunnel/motion-blur photo with translucent text bands."
  - source_id: src.marketing-amazon-2021
    pages: [1]
    note: "Full-bleed daytime aerial cityscape photo, unfiltered/high-key."
  - source_id: src.marketing-asian-paints-canvas-2018
    pages: [1]
    note: "Full-bleed interior photo with semi-transparent teal color-wash overlay on the right two-thirds."
  - source_id: src.others-jsw-2023
    pages: [1]
    note: "Full-bleed molten-steel close-up photo, dark overlay, left-anchored text stack."
  - source_id: src.prod-analytics-big-basket-now-2024
    pages: [1]
    note: "Full-bleed grocery/ingredient photography wrapping the left and lower canvas edges (framing device, not a clean rectangle)."
  - source_id: src.prod-analytics-makemytripyoungturks
    pages: [1]
    note: "Full-bleed stock photo behind a diagonal navy color panel — hybrid photo/panel split."
  - source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
    pages: [1]
    note: "Dark-teal duotone architecture photo, diagonal ribbon cut opening a white wedge on the right third."
  - source_id: src.strategy-accenture-b-school-challenge-2023
    pages: [1]
    note: "Full-bleed blurred photograph (hand on glowing digital surface) behind a solid-color title overlay panel."
  - source_id: src.strategy-ashok-leyland
    pages: [1]
    note: "Full-bleed photographic background (vehicle light-bar, night scene)."
  - source_id: src.strategy-avalon-suntzu
    pages: [1]
    note: "Full-bleed product photograph (stethoscope) on the left half."
  - source_id: src.strategy-ey-quest
    pages: [1]
    note: "Full-bleed twilight cityscape photo plus a 3D-rendered hero object (globe) — photo is still the base layer."
  - source_id: src.strategy-lodha
    pages: [1]
    note: "Full-bleed halftone paper-texture photographic/illustrated collage hero."
  - source_id: src.strategy-natwest-2022
    pages: [1]
    note: "Diagonal split: solid color band (left) + double-exposed full-bleed photograph (right)."
  - source_id: src.strategy-sparsh-iimb-submission
    pages: [1]
    note: "OPEN — full-bleed flat-style ILLUSTRATION (not photographic), pastel wash. See Synthesis decisions."
  - source_id: src.strategy-tatasteel
    pages: [1]
    note: "Full-bleed abstract photographic image (hand reaching toward light/particles)."
  - source_id: src.strategy-wipro-round-2
    pages: [1]
    note: "Full-bleed photograph with a curved (not straight) mask edge and bokeh-circle overlays."
confidence: 0.78
status: usable
visual_summary: >-
  A single full-bleed background image — in most members a genuine environmental,
  product, or lifestyle photograph; in a thin minority a flat illustrated wash of
  comparable full-canvas coverage — fills the entire slide. Sparse identity text
  (competition/case title, team/institution credit) and corner logo(s) sit directly
  on top of the image, sometimes behind a translucent color band or solid overlay
  panel for legibility. No bounded "hero third" and no literal two-tone color-block
  split (contrast with hero-panel-asymmetric and split-band-invert respectively).
  Persona photos, when present, are integrated onto the photographic field rather
  than placed on a separate panel.
use_cases:
  - "Deck openers where a genuine environmental, product, or lifestyle photograph is available and preferred over a flat/illustrated register."
  - "Decks that reuse the same photographic/illustrated master across title, section-divider, and closing slides for a bookend effect (see conclusion--photo-hero-closer for the matching closer family and the title/closer reuse evidence below)."
canvas:
  aspect_ratio: "16:9"
  margins: "Generous, asymmetric; content floats over the image rather than following a strict grid. A minority of members (natwest, wipro-round-2, product-decipher, makemytripyoungturks) cut the canvas along a diagonal or curved seam rather than keeping the photo fully full-bleed."
layout_zones:
  - zone_id: zone-photo-background
    position: full-bleed
    approx_size: "100% x 100% (or ~55-90% width when a diagonal/curved seam reserves the remainder for a solid color panel)"
    section_id: sec-hero-visual
  - zone_id: zone-logo-corner
    position: "top-left / top-right (qualifier: corner pair, single corner, or scattered fixed anchors — varies by source)"
    approx_size: "small, corner-anchored"
    section_id: sec-logo-strip
  - zone_id: zone-title
    position: "left-third, or center-left, or top-band — varies by source; see Synthesis decisions"
    approx_size: "~35-60% canvas width"
    section_id: sec-slide-title
  - zone_id: zone-team-credit
    position: "bottom-strip, or bottom-left/right, or center — varies by source"
    approx_size: "varies"
    section_id: sec-team-attribution
  - zone_id: zone-persona
    position: "bottom-band or bottom-strip, on the photo field"
    approx_size: "varies with team size"
    section_id: sec-persona-cards
reading_flow: >-
  Corner logo(s) or a top-band brand strip register institutional/competition
  context first; the eye is then drawn into the dominant photographic field,
  settling on the title text block and finally on team-credit text or
  persona photos integrated onto the same field.
color_palette:
  background: "Full-bleed photograph or illustrated wash; tint strategy (dark color-wash overlay vs. untinted/high-key photo vs. duotone) is source-specific — do not fix a single overlay hex, treat as family-level token_overrides."
  title_text: "High-contrast against the image: white on dark-washed/duotone photos (majority), navy/black on light or high-key photos (marketing-amazon-2021, others-jsw-2023's warm gold, finance-idfc-fame-2024's near-black)."
  accent: "One brand/competition accent color reused for subtitle/badge/credit text — always source-specific, never a shared token."
typography:
  display_font: "Bold display type for the title in nearly every member; register varies more than in other families — bold sans (majority), serif/slab (finance-idfc-fame-2024, strategy-avalon-suntzu, strategy-ashok-leyland), italic serif specifically reserved for bookend slides in several decks (ashok-leyland, avalon-suntzu)."
  caption_font: "Smaller, lighter-weight companion face for subtitle/name captions; several sources note this bookend-only serif/slab register is dropped on the deck's own body slides."
iconography: "None to sparse — this family is photographic/illustrated-image-led; where icons appear they are decorative accents on the image itself (e.g. hand-drawn glow rays, embedded chart glyphs), never a functional icon system."
section_archetypes:
  - section_id: sec-hero-visual
    section_name: "Full-bleed background image"
    section_archetype: hero-visual
    parent_slide_archetype: title
    relative_position: full-bleed
    section_purpose: "Sets deck-opener tone via a single dominant image rather than a graphic device or data."
    expected_content_type: "full-bleed background photograph or full-canvas illustrated wash, tinted/overlaid for text legibility"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Several members (test8, xlri-chi-square's closer) do not itemize this as an explicit scored section, treating it as canvas/background texture instead — carried forward from the .001 spec's OPEN conflict, still unresolved."
  - section_id: sec-logo-strip
    section_name: "Institutional / sponsor / competition logo(s)"
    section_archetype: logo-strip
    parent_slide_archetype: title
    relative_position: "top corners (pair), single corner, or scattered fixed anchors"
    section_purpose: "Establishes institutional and competition/sponsor credibility."
    expected_content_type: "1-3 logo marks"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: repeated-variable
  - section_id: sec-slide-title
    section_name: "Deck/competition/case title"
    section_archetype: slide-title
    parent_slide_archetype: title
    relative_position: "left-third, center-left, or top-band"
    section_purpose: "States the deck/campaign/case name and its competition context."
    expected_content_type: "1-3 line bold display headline, optional kicker/subtitle"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-team-attribution
    section_name: "Team/institution credit line"
    section_archetype: team-attribution
    parent_slide_archetype: title
    relative_position: "bottom-strip, bottom-left/right, or center"
    section_purpose: "Credits the presenting team and institution as plain text."
    expected_content_type: "1-3 line team name + institution + optional member list, no portraits"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: unique
  - section_id: sec-persona-cards
    section_name: "Team member credit row (photographic)"
    section_archetype: persona-card
    parent_slide_archetype: title
    relative_position: "bottom-band or bottom-strip, integrated on the photo field"
    section_purpose: "Credits the presenting team members by face and name, directly on the image."
    expected_content_type: "circular or rounded-square headshot photo + name caption, repeated per member"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
block_schemas: ["blk.split-band-bookend.001"]
content_fit_rules:
  - "Needs a genuine full-canvas image asset (photo or high-coverage illustration) of adequate resolution to run full-bleed without pixelation — the family does not degrade gracefully to a small stock icon or flat-color substitute."
  - "Team size of 2-5 fits comfortably in a single bottom row of persona cards; larger rosters have not been observed."
replication_rules:
  - "Full-bleed single-image background (photographic in the large majority; illustrated wash in a thin, flagged minority) is the family's defining device — do not substitute a bounded/asymmetric hero zone (see hero-panel-asymmetric) or a literal two-tone color-block split (see split-band-invert)."
  - "Sparse density and generous negative space throughout."
  - "This family and conclusion--photo-hero-closer are frequently the SAME underlying master template reused for a deck's title and closing slides — see Synthesis decisions for the corroborating evidence set."
flexible_rules:
  - "Photo tint strategy (dark overlay vs. untinted/high-key vs. duotone) flexes per brand/competition."
  - "Title/credit placement (left-third vs. center-left vs. top-band; bottom-strip vs. bottom-left/right vs. center) flexes; no single geometry dominates."
  - "Diagonal or curved seams splitting the photo from a solid color panel (natwest, wipro-round-2, makemytripyoungturks) are an attested structural variant within this family, not a separate family, since the photograph remains the dominant device."
anti_patterns:
  - "Do not run dense dashboard/infographic content on this background — no member shows this family carrying body-slide density."
  - "Do not drop corner logo(s) where present; several sources treat them as a fixed institutional throughline reused unchanged across title/divider/closer."
downstream_generation_notes: >-
  Requires a real image asset; if none is available for a target deck, retrieval
  should surface this family with a "gap: no source image" warning rather than
  substituting a placeholder, per the retrieval contract's gap-statement requirement.
token_overrides:
  note: >-
    Tint color, accent hex, and border-frame presence are institution/competition-
    specific — score any reuse as a family-level override keyed to the matching
    competition template, never as a shared cross-deck token.
---

## Visual description

Twenty-one observations across 21 decks share one structural device: a single
image occupies the entire canvas, and sparse identity text (competition/case
title, team credit, corner logos) is overlaid directly on it. In the large
majority (18 of 21) the image is a genuine photograph — a cityscape, an
industrial close-up, a product/lifestyle photo, a portrait backdrop. In two
sibling decks from the same competition (`finance-exchequer-iima-pharmeasy`,
`finance-exchequer-iima-round-1`) the full-bleed image is instead a flat
illustration (hand-and-coin, cityscape silhouette) rendered in the same tonal
role a photograph would occupy elsewhere in the family — see the OPEN item
below. A further single member (`strategy-sparsh-iimb-submission`) uses a
full-bleed flat-style pastel illustration behind a translucent card. These
illustrated-wash members are folded into this family on structural grounds
(full-canvas single image, no bounded hero-third, no band split) rather than
asset type, but the tension with the family's photographic identity is
recorded, not silently resolved.

## When to use / when not

Use when: the team has a genuine full-canvas image asset (photographic or
high-coverage illustrated) to anchor the opener, and wants a single-image
register rather than a bounded hero zone (`hero-panel-asymmetric`), a flat
color/gradient field (`gradient-brand-stack`), or a literal color-block split
(`split-band-invert`).

When not to use: no adequate full-canvas image exists; the opener needs to
carry an agenda/contents box (`banner-title-agenda`); or the deck's identity
is built around a bounded illustration/mascot rather than a full-canvas
image (`hero-panel-asymmetric`).

## Section composition

Across 21 members: `slide-title` is required in all. `hero-visual` (the
full-bleed image) is required in the great majority but is implicit/uncounted
in a minority (test8, xlri-chi-square-closer-adjacent decks) — see Synthesis
decisions, carried forward from the `.001` OPEN conflict. `logo-strip` and
`team-attribution` are each present in roughly two-thirds of members but
scored optional given inconsistent presence. `persona-card` (photographic
team credit integrated on the image) appears in under half the members and
is optional/variable.

Typical order: corner/top logo(s) -> title -> team credit (text or persona
photos on the image field).

## Synthesis decisions

- **OPEN (carried forward from `.001`) — is the full-bleed image its own
  scored `hero-visual` section?** Several members (test8 among them) do not
  itemize it; most do. Preserved as an open question, not silently resolved.
- **OPEN — photographic vs. illustrated full-bleed asset.** Three members
  (`finance-exchequer-iima-pharmeasy`, `finance-exchequer-iima-round-1`,
  `strategy-sparsh-iimb-submission`) use a full-canvas illustration rather
  than a photograph, yet structurally match every other family rule (full
  bleed, no bounded third, no band split, sparse overlay text). The
  orchestrator should decide whether this family's *defining* device is
  "full-bleed single image" (photo-or-illustration, current broadened
  reading) or strictly "genuine photograph" (in which case these 3 members
  should be split into a sibling "illustrated-wash-bookend" family). Not
  resolved here — flagged loudly per task instructions.
- **Title/closer reuse — strong replication evidence.** At least 11 of this
  family's title members have a same-deck conclusion observation that reuses
  the identical image/background verbatim, differing only in the closing
  text: `marketing-amazon-2021` (p1/p7, explicit "matched bookend pair"),
  `others-jsw-2023` (p1/p5, same photo + watermark), `finance-idfc-fame-2024`
  (p1/p10, "identical background image... bookending the deck"),
  `prod-analytics-big-basket-now-2024` (p1/p9), `prod-analytics-
  makemytripyoungturks` (p1/p10, "matched open/close pair sharing the
  identical photo"), `prod-analytics-product-decipher-iim-sambalpur-2024`
  (p1/p11, mirrored reuse), `strategy-ashok-leyland` (p1/p15, "confirms...
  same master template"), `strategy-avalon-suntzu` (p1/p17, "pixel-identical
  reuse"), `strategy-ey-quest` (p1/p12, "pixel-for-pixel identical"),
  `strategy-tatasteel` (p1/p13, "direct confirmation"), `strategy-lodha`
  (title collage hero not directly confirmed reused, but see conclusion
  family for its own minimal-text-closer divergence). This corroborates
  `blk.split-band-bookend.001`'s "one master, three uses" rule at a scale
  the 9-deck corpus alone could not support. See `conclusion--photo-hero-
  closer.002` for the matching closer-side family.
- **Counter-evidence — NOT every photo-hero title reuses its master at the
  close.** `strategy-lodha` and `strategy-wipro-round-2` both use this
  family at the title slide but their own conclusion observations
  explicitly state the closer does NOT reuse the title's photographic hero,
  instead landing in the new `conclusion--minimal-text-closer` family
  (plain white canvas, thin accent bars only). This directly qualifies the
  "one master reused for title+closer" generalization — it is common but
  not universal, and should not be assumed without deck-specific
  confirmation.
- Confidence: mean of member classification confidences is high (~0.93-0.95)
  but discounted to 0.78 for (a) the unresolved photographic-vs-illustrated
  scope question, (b) the still-open hero-visual-as-section conflict
  inherited from `.001`, and (c) the counter-evidence that title/closer
  reuse is not universal. `status: review-required`.

## Source gallery

See `source_references` above for the full list (21 title-slide members).
Corroborating same-deck conclusion pages are cited within each entry where
applicable and are documented independently in `conclusion--photo-hero-
closer.002`.
