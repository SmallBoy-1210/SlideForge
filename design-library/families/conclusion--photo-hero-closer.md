---
spec_id: spec.conclusion.photo-hero-closer.002
spec_name: "Photographic / Illustrated-Wash Hero Closer (broadened)"
slide_archetype: conclusion
design_family: photo-hero-closer
source_references:
  - source_id: src.test2
    pages: [7]
    note: "Existing corpus member (see final spec .001), carried forward."
  - source_id: src.test8
    pages: [21]
    note: "Existing corpus member (see final spec .001), carried forward."
  - source_id: src.marketing-amazon-2021
    pages: [7]
    note: "Full-bleed cityscape photo, explicitly a 'matched bookend pair' with p1 (different city image, same treatment, subtitle dropped)."
  - source_id: src.others-jsw-2023
    pages: [5]
    note: "Same molten-steel photo as p1 (title), institutional logos added in both top corners (not present on the title version)."
  - source_id: src.finance-idfc-fame-2024
    pages: [10]
    note: "Same tunnel/motion-blur photo as p1; team-photo row retained, serif display title retained ('FAME 4.0' / 'THANK YOU')."
  - source_id: src.prod-analytics-big-basket-now-2024
    pages: [9]
    note: "Same dark-forest-green/lime palette and photography-framing device as title; split light/dark message band between Thank-You text and team attribution."
  - source_id: src.prod-analytics-makemytripyoungturks
    pages: [10]
    note: "Explicit 'matched open/close pair sharing the identical photo, diagonal seam, palette, and icon-strip/logo placement.'"
  - source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
    pages: [11]
    note: "Reuses the identical dark-teal architecture-photo/ribbon graphic from p1 as the bottom-half background band; top half swaps in a different blurred stock photo."
  - source_id: src.strategy-ashok-leyland
    pages: [15]
    note: "'Confirms the split-band-bookend template is reused verbatim across title (p1) and closer (p15) with only the bottom-band content swapped.'"
  - source_id: src.strategy-avalon-suntzu
    pages: [17]
    note: "'Pixel-identical reuse of p1's hero photo and cyan background.'"
  - source_id: src.strategy-ey-quest
    pages: [12]
    note: "'Pixel-for-pixel identical' hero-globe reuse from p1; persona row dropped in favor of a Thank You line."
  - source_id: src.strategy-tatasteel
    pages: [13]
    note: "'Direct confirmation of the split-band-bookend template hinted on p001'; identical hero photo, card position, and logo placement."
  - source_id: src.others-mv-cityspace
    pages: [12]
    note: "Full-bleed illustrated (not photographic) future-cityscape hero, matching the OPEN photographic-vs-illustrated question already raised in the title-side family."
  - source_id: src.prod-analytics-xlri-chi-square-tata-iq-analytics-2024
    pages: [11]
    note: "Full-bleed green tech/world-map illustration (same icon family as p1's bounded hero, here rendered full-bleed rather than bounded) — confirms blk.split-band-bookend.001's 'one master, three uses' across a bounded-title/full-bleed-closer pair."
confidence: 0.79
status: usable
visual_summary: >-
  A single full-bleed image — a genuine photograph in the large majority,
  an illustrated full-canvas wash in a thin minority — fills the entire
  canvas, reused verbatim or near-verbatim from the deck's own title slide.
  A dominant "Thank You"/executive-takeaway phrase sits on top, with optional
  corner logos and optional team-credit (text or persona photos) carried
  over from the title. Density is sparse; no recap or data content appears
  in any member.
use_cases:
  - "Deck closers for decks whose title slide already established a full-bleed photographic or illustrated-wash chassis, reused here with only the central message changed."
  - "Sign-off slides that re-surface institutional/sponsor branding and, optionally, a final team-credit moment, without any recap content."
canvas:
  aspect_ratio: "16:9"
  margins: "Identical to the deck's own title-slide instance of this chassis in the large majority of members — content floats over the image rather than following a strict grid."
layout_zones:
  - zone_id: zone-photo-background
    position: full-bleed
    approx_size: "100% x 100%"
    section_id: sec-hero-background
  - zone_id: zone-logo-corners
    position: "top-left / top-right, or single corner"
    approx_size: "small, corner-anchored"
    section_id: sec-logo-strip
  - zone_id: zone-message
    position: "left-two-thirds, center-left, or center"
    approx_size: "~50-60% canvas width"
    section_id: sec-closing-message
  - zone_id: zone-persona
    position: "bottom-band or bottom-right"
    approx_size: "varies with team size"
    section_id: sec-team-cards
reading_flow: >-
  Corner logos (where present) register brand/competition context first,
  then the eye lands on the large closing message, optionally closing on a
  team-credit cluster (text or photos) carried over from the title.
color_palette:
  background: "Full-bleed photo/illustrated wash; tint strategy is source-specific and reused verbatim from the title slide in the large majority of members."
  message_text: "High-contrast against the image: white on dark-washed photos (majority), navy/black on light/high-key photos."
typography:
  display_font: "Bold, large display type for the closing message, matching the title slide's own register in every member that confirms direct reuse."
iconography: "None — photographic/illustrated and (where present) portrait-based; no functional iconography."
section_archetypes:
  - section_id: sec-hero-background
    section_name: "Full-bleed photographic/illustrated background"
    section_archetype: hero-visual
    parent_slide_archetype: conclusion
    relative_position: full-bleed
    section_purpose: "Closes the deck with the same image field established at the title slide, signaling a narrative bookend."
    expected_content_type: "full-bleed background photograph or illustrated wash, reused from the title"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-logo-strip
    section_name: "Institutional / sponsor logo(s)"
    section_archetype: logo-strip
    parent_slide_archetype: conclusion
    relative_position: "top corners, or single corner"
    section_purpose: "Repeats institutional and competition/sponsor branding through the closing slide."
    expected_content_type: "1-2 logos"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: repeated-variable
  - section_id: sec-closing-message
    section_name: "Closing sign-off statement"
    section_archetype: executive-takeaway
    parent_slide_archetype: conclusion
    relative_position: "left-two-thirds, center-left, or center"
    section_purpose: "Delivers the deck's final closing gesture; a valediction rather than a recap sentence."
    expected_content_type: "single large 1-3 word headline, no supporting body text"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Several extraction records explicitly reject the taxonomy's default executive-takeaway/slide-title assignment and note this is a bare valediction with no condensed-argument content — see the corpus-wide closing-valediction gap noted in Synthesis decisions."
  - section_id: sec-team-cards
    section_name: "Team member credit row"
    section_archetype: persona-card
    parent_slide_archetype: conclusion
    relative_position: "bottom-band or bottom-right"
    section_purpose: "Re-credits the presenting team members on the closing slide, where the title slide used photographic credit."
    expected_content_type: "headshot + name caption, repeated per member"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-variable
block_schemas: ["blk.split-band-bookend.001"]
content_fit_rules:
  - "Needs the same image asset already established at the title slide; team size of 2-5 fits a persona cluster where used."
replication_rules:
  - "Full-bleed single-image background, reused identically (or near-identically) from the deck's own title-slide chassis, is the defining device — do not source a new or different image for the closer."
  - "Sparse density with a single dominant closing message and no recap content."
flexible_rules:
  - "Photo tint strategy and message placement flex per brand, matching whatever the title slide established."
  - "Team-credit presence (persona row vs. dropped entirely) varies — several members explicitly drop the title slide's persona row at the close (strategy-ey-quest, strategy-tatasteel)."
anti_patterns:
  - "Do not run dense recap/dashboard content on this background — no member shows this family carrying body-slide density or data."
  - "Do not source a new or different image for the closer where the title slide already established one — the corpus shows near-universal verbatim reuse."
downstream_generation_notes: >-
  Requires the same image asset already established at the deck's title
  slide, reused verbatim per blk.split-band-bookend.001 — generation should
  not source a new image for the closer.
token_overrides:
  note: >-
    Photo tint color and accent hex are institution/competition-specific
    brand furniture, reused unchanged from the title slide in every member —
    score any reuse as a family-level override keyed to the matching title.
---

## Visual description

Fourteen members (2 existing + 12 new) confirm, with unusual directness,
that this family's closer is almost always the SAME master image as the
deck's own title slide, differing only in the central text. Nine of the
twelve new members contain an explicit statement to this effect in their own
extraction record ("pixel-identical," "pixel-for-pixel identical," "direct
confirmation," "matched bookend pair," "matched open/close pair"). One
member (`others-mv-cityspace`) uses a full-canvas AI-generated illustration
rather than a photograph, echoing the same photographic-vs-illustrated
tension already flagged in the title-side family. One member
(`prod-analytics-xlri-chi-square-tata-iq-analytics-2024`) shows an
interesting title/closer asymmetry: its title slide's hero was BOUNDED
(white left-third + green hero right-two-thirds, `hero-panel-asymmetric`
territory), while its closer drops the white portion and runs the same
green illustration full-bleed — the closer moves INTO this family even
though the title slide belongs to a different one.

## When to use / when not

Use when: the deck's title slide already established a full-bleed
photographic or illustrated-wash chassis and the closer should reuse it
verbatim with only the central message changed.

When not to use: the title chassis is a flat/gradient color field (see
`gradient-brand-closer`), a literal color-block split (`split-band-closer`),
or the closer needs to carry a data-bearing recap (`content-recap-pillars`).

## Section composition

Required across nearly all 14 members: `executive-takeaway` (the closing
message, though several records argue for `slide-title` instead — see
below), `hero-visual` (full-bleed image, reused from title). `logo-strip`
and `persona-card`/`team-attribution` are each optional and roughly
evenly split — several members drop the title slide's persona row entirely
at the close.

Typical order: corner logos (where present) -> closing message -> optional
team-credit (text or photos).

## Synthesis decisions

- **Confirms the title/closer reuse pattern documented in
  `title--photo-hero-bookend.md` at scale.** This is the direct evidentiary
  basis for that spec's "strong replication rule" claim — nearly every
  member here traces back to a specific title-family member with an
  explicit same-deck citation.
- **Corpus-wide closing-valediction taxonomy gap, concretely illustrated.**
  Per the task brief, a bare "THANK YOU" valediction has no exact taxonomy
  fit. Within this family alone, extraction records classify the identical
  kind of content as `executive-takeaway` (test2, test8, amazon-2021,
  most members), `slide-title` (others-jsw-2023's own record explicitly
  chooses slide-title over executive-takeaway), and as carrying
  `hero-visual` as its dominant zone with the text a secondary element
  (xlri-chi-square). This scattering is exactly the gap described in the
  task brief and is NOT resolved here — retained as an OPEN item pending
  the pending `closing-valediction` archetype ruling. When that ruling
  lands, every `sec-closing-message` entry in this family (and its
  siblings below) should be re-pointed to the new archetype rather than
  hand-corrected in place.
- **OPEN — illustrated vs. photographic full-bleed asset**, mirroring the
  identical question raised in `title--photo-hero-bookend.md` for
  `others-mv-cityspace`'s sibling title-side illustrated members.
- Confidence: mean of member confidences is very high (~0.92-0.96),
  discounted to 0.79 to reflect the unresolved closing-valediction taxonomy
  gap and the illustrated-vs-photographic open question.
  `status: review-required`.

## Source gallery

See `source_references` above for the full list of 14 members (2 existing
corpus + 12 new).
