---
spec_id: spec.title.hero-panel-asymmetric.002
spec_name: Asymmetric Bounded Hero Panel Cover (broadened)
slide_archetype: title
design_family: hero-panel-asymmetric
source_references:
- source_id: src.test3
  pages:
  - 1
  note: Existing corpus member (see final spec .001), carried forward.
- source_id: src.test7
  pages:
  - 1
  note: Existing corpus member (see final spec .001), carried forward.
- source_id: src.finance-icici-submission
  pages:
  - 1
  note: Full-bleed orange background + bounded innovation-illustration hero occupying
    the right half; text/attribution column left-third.
- source_id: src.marketing-airtelicreate
  pages:
  - 1
  note: White canvas left half (title+team-attribution) + full-bleed red-wave hero
    illustration bounded to the right two-thirds.
- source_id: src.marketing-asian-paints-canvas-2021
  pages:
  - 1
  note: Hero icon-collage illustration bounded to the left half; logo+title+team-attribution
    text column right.
- source_id: src.marketing-asian-paints-canvas-2022-submission
  pages:
  - 1
  note: Dark purple gradient full-bleed background + bounded tech/network hero illustration
    on the right two-thirds; text column left-third.
- source_id: src.marketing-asian-paints-canvas-2023
  pages:
  - 1
  note: Warm gradient full-bleed background + a bounded white content card (logo+persona+attribution)
    floating center-right — an inverted variant (content bounded, not the hero).
- source_id: src.marketing-asian-paints-canvas-round-2
  pages:
  - 1
  note: 'Near-duplicate of canvas-2022-submission: dark purple gradient + bounded
    hero right two-thirds + text left-third.'
- source_id: src.marketing-drl-ac-dc
  pages:
  - 1
  note: Deep-violet sunburst full-bleed background + bounded telescope-explorer illustration
    on a lime disc, right half; title/team-info column left half.
- source_id: src.marketing-samsung-submission
  pages:
  - 1
  note: White canvas left-third (team-attribution) + full-bleed blue rocket-illustration
    hero bounded to the right two-thirds; gradient title band across the bottom.
- source_id: src.others-mv-cityspace
  pages:
  - 1
  note: Two-tone vertical split with a 3D hero title-graphic filling the upper band
    and team-credit band below — placed here provisionally; see Synthesis decisions
    for the T3 boundary question.
- source_id: src.others-pwc
  pages:
  - 1
  note: White canvas + bounded AI-hero photo and SDG icon-grid on the right, separated
    from the left text column by a diagonal white swoosh mask.
- source_id: src.others-rb-global-challenge
  pages:
  - 1
  note: White canvas + bounded papercut world-landmark illustration occupying the
    left two-thirds; title/credit text right-third.
- source_id: src.others-redefine
  pages:
  - 1
  note: White canvas + full-width sustainability icon-collage hero occupying the top
    ~55% band (horizontal, not side-by-side, variant); persona row below.
- source_id: src.others-renew-2
  pages:
  - 1
  note: Full-bleed forest-green background + bounded decarbonization icon-collage
    hero on the right half; text column left half.
- source_id: src.prod-analytics-isb-analytics-strategy
  pages:
  - 1
  note: White canvas + bounded data-analytics illustration top-right; logos scattered
    at fixed anchors rather than one strip.
- source_id: src.prod-analytics-salesforce-round1
  pages:
  - 1
  note: White canvas + bounded mascot illustration on the right half; title/team-attribution
    column left.
- source_id: src.prod-analytics-salesforce-round2
  pages:
  - 1
  note: Same sponsor/mascot pattern as round1, right-third bounded hero.
- source_id: src.prod-analytics-salesforce-round3
  pages:
  - 1
  note: Same sponsor/mascot pattern, right-half bounded hero.
- source_id: src.prod-analytics-xlri-chi-square-tata-iq-analytics-2024
  pages:
  - 1
  note: White canvas left third + bounded green tech/world-map hero on the right two-thirds
    — a literal side-by-side split matching this family's core geometry.
- source_id: src.strategy-ab-inbev
  pages:
  - 1
  note: Full-bleed yellow background + bounded lightbulb-photo hero on the right half;
    text/persona column left.
- source_id: src.strategy-renew-relead-8-0
  pages:
  - 1
  note: White content column left ~63% + full-bleed 2x3 photo-collage grid bounded
    to the right ~37% — a photo-grid variant of the bounded-hero device.
- source_id: src.strategy-tvs
  pages:
  - 1
  note: Light gradient background + bounded celebratory-illustration hero on the left
    third; title/team-attribution center/bottom.
confidence: 0.76
status: usable
visual_summary: A canvas — white in some members, a flat or gradient brand color in
  others — is divided into an asymmetric BOUNDED hero-visual zone (an illustration,
  mascot, 3D render, icon collage, or photo collage occupying roughly a third to two-thirds
  of canvas width or height on one side) and a text column carrying logo(s), the title,
  and team credentials on the other side. Unlike photo-hero-bookend, the hero never
  spans the full canvas; unlike gradient-brand-stack, content is organized around
  this asymmetric two-zone split rather than a single centered vertical axis.
use_cases:
- Deck openers where the team/competition wants a themed illustration, mascot, or
  icon-collage to set tone within a bounded zone, keeping the rest of the canvas (white
  or a brand color) plain and text-forward.
- Sponsor/competition templates supplying a themed illustration or mascot as part
  of the brand kit, whether the surrounding field is white or the sponsor's own brand
  color.
canvas:
  aspect_ratio: '16:9'
  margins: Loose, asymmetric; two (occasionally three, via a bounded content card)
    loosely balanced zones — hero panel and text column — rather than a gridded layout.
    A horizontal top/bottom split (others-redefine) is an attested minority variant
    of the same device.
layout_zones:
- zone_id: zone-hero-illustration
  position: 'left-third/-half, or right-third/-half/-two-thirds, or top-band (qualifier:
    side/edge is flexible)'
  approx_size: ~33-65% canvas width or height
  section_id: sec-hero-visual
- zone_id: zone-logo
  position: top corner(s), or scattered fixed anchors
  approx_size: small
  section_id: sec-logo-strip
- zone_id: zone-title
  position: opposite the hero panel, or bottom-band
  approx_size: ~35-55% canvas width
  section_id: sec-slide-title
- zone_id: zone-team-credit
  position: same column as the title, or bottom-strip/-band
  approx_size: varies
  section_id: sec-team-attribution
- zone_id: zone-persona
  position: within the text column, or a dedicated bottom row
  approx_size: varies with team size
  section_id: sec-persona-cards
reading_flow: Corner/scattered logo(s) register sponsor/brand identity first; the
  eye is then drawn to the large bounded hero panel (dominant by area/color despite
  carrying no data), then to the title/brand-name text, closing on team credit (text
  or photos).
color_palette:
  background: Flat white in roughly half the members (test3, samsung, isb-analytics,
    salesforce x3, rb-global-challenge, pwc, xlri-chi-square); flat or gradient brand
    color in the other half (test7, icici orange, canvas-2022/round-2 purple gradient,
    drl-ac-dc violet, ab-inbev yellow, renew-2 green, tvs light gradient) — background
    color is a flexible/token-level choice, not a family-defining one.
  hero_treatment: Illustration, mascot, 3D render, icon collage, or photo collage
    — render style is competition/brand-kit specific and varies member to member;
    do not fix one style as canonical.
typography:
  family: Sans-serif in the large majority; weight/register contrast (bold wordmark
    vs. lighter body) is common but not universal.
iconography: Themed illustration/mascot/icon-collage specific to each competition
  or brand kit — decorative and non-generalizable; several members explicitly trace
  the asset to a competition-supplied brand kit rather than team-original art.
section_archetypes:
- section_id: sec-logo-strip
  section_name: Sponsor / competition / institution logo(s)
  section_archetype: logo-strip
  parent_slide_archetype: title
  relative_position: top corner(s), or scattered fixed anchors
  section_purpose: Identifies the sponsoring brand and/or case-competition program.
  expected_content_type: 1-3 logo marks
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: repeated-variable
- section_id: sec-hero-visual
  section_name: Bounded asymmetric hero illustration/collage/mascot
  section_archetype: hero-visual
  parent_slide_archetype: title
  relative_position: left/right third-to-two-thirds, or top-band
  section_purpose: Sets thematic tone via decorative imagery bounded to part of the
    canvas; carries no data or labels.
  expected_content_type: illustration, mascot, 3D render, icon collage, or photo collage,
    occupying a third to two-thirds of the canvas
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Side/edge (left vs. right vs. top) is flexible and mirrors across members without
    changing the family.
- section_id: sec-slide-title
  section_name: Deck/project/competition title
  section_archetype: slide-title
  parent_slide_archetype: title
  relative_position: opposite the hero panel, or bottom-band
  section_purpose: States the deck's function/project/competition name.
  expected_content_type: kicker line + project/case/competition name, 1-3 lines
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-team-attribution
  section_name: Team/institution attribution
  section_archetype: team-attribution
  parent_slide_archetype: title
  relative_position: text column, or bottom-strip
  section_purpose: Credits the presenting team and institution, without necessarily
    using portraits.
  expected_content_type: label:value box or plain name+institution line(s)
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-persona-cards
  section_name: Team member photo row
  section_archetype: persona-card
  parent_slide_archetype: title
  relative_position: within the text column, or a dedicated row
  section_purpose: Introduces team members by face and name in addition to, or instead
    of, text attribution.
  expected_content_type: headshot + name caption, repeated
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: repeated-variable
block_schemas:
- blk.dual-logo-header.001
- blk.persona-card.001
- blk.split-band-bookend.001
content_fit_rules:
- Requires a themed illustration/mascot/collage asset of adequate visual weight to
  justify occupying a bounded third-to-two-thirds of the canvas.
- Team credit content fits either a compact label:value box, a plain text line, or
  a photo row of up to ~5 members; larger rosters are unconfirmed.
replication_rules:
- An asymmetric BOUNDED hero zone (not full-bleed, not a literal two-tone band) opposite
  a text column is the defining structural device — this is the boundary against photo-hero-bookend
  (full-bleed) and split-band-invert (literal color-block split).
- At least one logo mark is present in nearly every member, though position and count
  vary widely.
flexible_rules:
- Background may be white or a flat/gradient brand color — this varies within the
  family and is treated as a token-level choice, not a structural split.
- Hero-panel side (left/right/top) and width fraction (third to two-thirds) both flex.
- Team credit may be a bordered box, a plain text line, or a photographic persona
  row — all three are attested.
anti_patterns:
- Do not let the hero panel exceed roughly two-thirds canvas coverage without increasing
  whitespace elsewhere — members keep the remaining column visually lighter than the
  hero to preserve tone-setting/content balance.
- Do not substitute a full-bleed single photograph for the bounded panel and still
  call it this family (see photo-hero-bookend).
- Do not substitute a literal two-solid-color band split for the bounded panel (see
  split-band-invert).
downstream_generation_notes: Hero-panel assets in this family are frequently traceable
  to competition- supplied brand kits (mascots, icon packs) rather than team-original
  art — generation should treat the illustration as a brand-kit input.
token_overrides:
  note: Background color/gradient, brand accent pairs, and hero render style (mascot
    vs. icon collage vs. 3D vs. photo collage) are competition/brand- specific — scope
    any reuse to the matching template, not to a shared cross-deck token.
source_decks: 23
effective_source_decks: 21
lineage_note: 'Deck count overstates independent evidence: salesforce (3 decks ->
  1 voice). These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

Twenty-two members share one structural invariant: the canvas splits into a
bounded, asymmetric hero-visual zone — never full-bleed, never a literal
two-tone band — and a text column carrying logo(s), title, and team credit.
What varies substantially is the background beneath that split: roughly half
the members keep it flat white (test3, prod-analytics-isb-analytics-
strategy, the three Salesforce decks, rb-global-challenge, pwc, xlri-chi-
square), while the other half fill it with a flat or gradient brand color
(test7, finance-icici-submission's orange, the two Asian-Paints-Canvas
gradient-purple decks, marketing-drl-ac-dc's violet sunburst, strategy-ab-
inbev's yellow, others-renew-2's forest green, strategy-tvs's light
gradient). This is treated as a token-level/flexible choice rather than a
family split, per the instruction that brand-colour differences belong in
`token_overrides` — but it is a real broadening of the `.001` spec's
"flat white canvas" requirement, and is flagged as such below.

## When to use / when not

Use when: a themed illustration, mascot, icon collage, or photo-collage
asset of adequate visual weight is available to anchor a bounded zone,
regardless of whether the remaining canvas is white or a brand color; and
team identity can be communicated as text, a compact box, or a photo row.

When not to use: a full-bleed single image is wanted (`photo-hero-bookend`);
a literal flat two-tone color-block split is the house style
(`split-band-invert`); the opener needs an agenda/contents box
(`banner-title-agenda`); or content should organize around a single centered
vertical axis with no distinct bounded hero panel (`gradient-brand-stack`).

## Section composition

Required across the great majority of members: `slide-title`, `hero-visual`
(bounded, not full-bleed). `logo-strip` appears in nearly all members but
position/count varies too much to call it a single fixed convention.
`team-attribution` and `persona-card` are each present in roughly half the
members and are mutually substitutable — some decks use one, some the
other, a few use both.

Typical order: corner/scattered logo(s) -> bounded hero panel (asymmetric
third-to-two-thirds) -> title/brand claim -> team/institution attribution
(text, box, or photo row).

## Synthesis decisions

- **OPEN — does broadening this family to admit flat/gradient BRAND-COLOR
  backgrounds (not just white) dilute its identity relative to
  `gradient-brand-stack`?** Both families now include gradient/flat-color
  full-bleed canvases; the discriminator is solely "bounded asymmetric hero
  + text column" (this family) vs. "single centered vertical axis, no
  bounded hero" (`gradient-brand-stack`). This is a real structural
  distinction (zone geometry), but the two families now share the
  background-color axis, which may read as confusing to retrieval unless
  the orchestrator confirms the zone-geometry discriminator is sufficient.
- **OPEN — `others-mv-cityspace` placement.** This member's 3D hero
  title-graphic occupies the FULL top band (not a side-by-side asymmetric
  split), with a distinct color-band (sky gradient) transitioning to a
  second color-band (purple) below for team credits. It could equally be
  read as a `gradient-brand-stack` variant (two-tone vertical gradient
  bands) or a horizontal-orientation member of this family. Placed here
  provisionally because the hero art is bounded to one band rather than
  merged into a single center axis; orchestrator should confirm.
- **OPEN — `marketing-asian-paints-canvas-2023`'s inverted geometry.** Here
  the BOUNDED element is a white content card (holding logo, persona row,
  attribution) floating over a full-bleed gradient background, rather than
  the hero illustration being the bounded element. Structurally this is the
  same "one zone bounded, one zone full-bleed" device with the roles
  swapped. Kept in this family on that basis, but flagged as a variant
  worth a dedicated rule if more examples of the inverted pattern surface.
- **Broadening note.** The `.001` spec's replication rule stated "flat white
  background... distinguishes this family from photo-hero-bookend and
  gradient-brand-stack" as a fixed, non-negotiable rule. This draft
  broadens that rule based on 11 new members with colored/gradient
  full-bleed backgrounds that otherwise match every other structural
  criterion. This is an orchestrator-level scope decision, not a
  synthesis-agent one — surfaced loudly rather than applied silently.
- Confidence: mean of member confidences is high (~0.93-0.95), discounted to
  0.76 to reflect the significant, unresolved broadening decision above and
  the `others-mv-cityspace` / `canvas-2023` placement questions.
  `status: review-required`.

## Source gallery

See `source_references` above for the full list of 22 members (2 existing
corpus + 20 new).
