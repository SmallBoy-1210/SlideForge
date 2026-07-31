---
spec_id: spec.title.gradient-brand-stack.002
spec_name: Vertical Gradient/Flat Brand Stack (broadened)
slide_archetype: title
design_family: gradient-brand-stack
source_references:
- source_id: src.test4
  pages:
  - 1
  note: Existing corpus member (see final spec .001), carried forward. Single-source
    cap no longer applies now that 11 corroborating members exist.
- source_id: src.marketing-asian-paints-canvas-2020
  pages:
  - 1
  note: White canvas, centered brand-lockup + campaign-badge stack; full-width symmetric
    product-hero row at the bottom (no asymmetric bounded hero).
- source_id: src.marketing-asian-paints-canvas-2020-2
  pages:
  - 1
  note: 'Near-duplicate of canvas-2020: centered logo+event-banner+team-byline stack,
    symmetric bottom product row.'
- source_id: src.marketing-asian-paints-canvas-2020-3
  pages:
  - 1
  note: Same centered-stack pattern; no team-attribution content on this specific
    instance (pass-2 corrected).
- source_id: src.marketing-asian-paints-canvas-2024
  pages:
  - 1
  note: Full-bleed maroon-to-purple gradient background, single vertical center-axis
    stack (logo -> tagline -> team name -> persona row).
- source_id: src.marketing-colgate-transcend-2025
  pages:
  - 1
  note: Full-bleed solid red background, centered logo+tagline+dashed-box team/persona
    stack.
- source_id: src.marketing-rebel-foods
  pages:
  - 1
  note: Full-bleed solid indigo-purple background, centered sponsor-lockup+title+persona
    stack, no bounded hero-visual section at all.
- source_id: src.others-mv-cityspace
  pages:
  - 1
  note: Two-tone vertical gradient split (sky-blue hero band over dark-purple credit
    band); hero art merges into the center axis as the title itself rather than a
    side-bounded panel — see Synthesis decisions for the boundary question against
    hero-panel-asymmetric.
- source_id: src.prod-analytics-winzo-boss-2024
  pages:
  - 1
  note: Full-bleed dark-purple gradient with faceted-shard texture; symmetric centered
    composition (logos top, wordmark center, persona pair flanking).
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 1
  note: Same competition, near-identical centered-gradient composition.
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 1
  note: Same competition family, violet gradient, centered crest+title with two profile
    cards flanking.
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 1
  note: Same competition family, indigo/purple gradient, centered emblem+case-topic+two
    presenter photos.
- source_id: src.strategy-rb
  pages:
  - 1
  note: Light blue-grey background, centered overlapping-circle competition badge
    as the dominant focal element; scattered credit banners around it.
- source_id: src.strategy-rb-submission
  pages:
  - 1
  note: Same competition/sponsor as strategy-rb, same centered-badge composition,
    sibling submission deck.
- source_id: src.strategy-lucknownawabs-iimlucknow-cr22-2
  pages:
  - 1
  note: Light grey gradient background, centered logo+kicker+team/case-title stack;
    decorative hero graphic confined to a bottom-right corner, not a bounded side-panel.
- source_id: src.strategy-asian-paints-chain-reaction-round-2-2021-submission-1
  pages:
  - 1
  note: Near-white background, centered title+team-attribution stack; decorative network/chart
    illustration confined to the bottom strip.
- source_id: src.strategy-asian-paints-chain-reaction-submission-1
  pages:
  - 1
  note: Same competition, same centered-stack composition, sibling submission.
- source_id: src.strategy-asianpaintschainreaction
  pages:
  - 1
  note: Full-bleed solid yellow background, centered brand-lockup+persona-row+team-name-banner
    stack.
- source_id: src.prod-analytics-publicis-sapient-prod-spotlight
  pages:
  - 1
  note: Full-bleed solid blue field with faint texture; centered logo+wordmark+tagline
    stack, decorative ribbon confined to one corner rather than a bounded panel.
confidence: 0.77
status: usable
visual_summary: A full-bleed flat or gradient color background (occasionally near-white
  with only a faint texture) carries content organized along a SINGLE vertical center
  axis or a tightly centered focal cluster — a stacked logo/wordmark, a title/tagline,
  and team credentials — rather than a distinct bounded hero-visual zone occupying
  one side of the canvas (contrast with hero-panel-asymmetric). Where a decorative
  illustration is present, it is confined to a corner or a thin bottom strip, or merges
  into the center composition itself (e.g., a badge, emblem, or product row) rather
  than claiming an independent asymmetric zone.
use_cases:
- Competition-branded openers where the host/sponsor supplies a full brand kit (gradient,
  wordmark, decorative texture) skinned wholesale, with content organized as one centered/vertical
  composition rather than a two-zone split.
- Decks that reuse one flat/gradient chassis across title, team-intro, and closing
  beats.
canvas:
  aspect_ratio: 16:9 widescreen
  margins: Generous, largely symmetric; single vertical center axis with wide gaps
    between stacked elements, or a tightly centered focal cluster (badge/emblem) with
    credits scattered symmetrically around it.
layout_zones:
- zone_id: zone-background
  position: full-bleed
  approx_size: 100% x 100%
- zone_id: zone-host-logo
  position: top-band or top-center
  approx_size: small
  section_id: sec-logo-strip
- zone_id: zone-title-stack
  position: center
  approx_size: ~50-70% canvas width
  section_id: sec-slide-title
- zone_id: zone-team-credit
  position: center-lower, or symmetric flanking positions
  approx_size: varies
  section_id: sec-team-attribution
- zone_id: zone-persona
  position: center-lower row, or symmetric flanking pair
  approx_size: varies
  section_id: sec-persona-cards
reading_flow: 'Top-to-bottom (or center-outward) along a single vertical axis: host/
  competition logo, then the title/wordmark/badge as the dominant focal element, then
  team-name and/or persona credit stacked or flanking beneath.'
color_palette:
  background: Full-bleed flat color (red, indigo, yellow, blue) or gradient (purple/violet/maroon,
    light grey) — always source-specific brand-kit material, never a shared token.
  text: High-contrast white or black against the background; one accent color for
    the title/wordmark is typical.
typography:
  wordmark: Custom or stylized logotype for the event/brand name in several members
    — treat as a brand-kit image input, not a generalizable typeface.
  body: Bold sans-serif for stacked credit lines; occasional script/brush display
    for the title (asianpaintschainreaction-family decks reuse a torn-paper/brush
    treatment).
iconography: Decorative texture (faceted shards, circuit lines, network mesh) confined
  to the background or a corner/bottom-strip — not a bounded independent zone.
section_archetypes:
- section_id: sec-logo-strip
  section_name: Host-brand / competition / sponsor logo
  section_archetype: logo-strip
  parent_slide_archetype: title
  relative_position: top-band or top-center
  section_purpose: Establishes host-brand/competition identity above or around the
    title.
  expected_content_type: wordmark + icon logo, centered or corner-anchored
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-slide-title
  section_name: Event/competition/brand title
  section_archetype: slide-title
  parent_slide_archetype: title
  relative_position: center
  section_purpose: Names the competition/event/brand as the slide's dominant focal
    element.
  expected_content_type: stylized wordmark, badge, or bold headline + kicker line
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-team-attribution
  section_name: Team / institution credit
  section_archetype: team-attribution
  parent_slide_archetype: title
  relative_position: center-lower, or symmetric flanking
  section_purpose: Credits the presenting team and institution, centered on the same
    axis as the title.
  expected_content_type: team name + institution, 1-3 lines, no portraits
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-persona-cards
  section_name: Team member photo row/pair
  section_archetype: persona-card
  parent_slide_archetype: title
  relative_position: center-lower row, or symmetric flanking pair
  section_purpose: Introduces team members by face and name, centered or symmetrically
    flanking the title.
  expected_content_type: headshot + name caption, repeated 2-3x
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
block_schemas:
- blk.split-band-bookend.001
content_fit_rules:
- Fits a single wordmark/event-name claim plus team-name/persona content organized
  on one center axis; not designed to carry an agenda or a bounded secondary illustration
  zone.
replication_rules:
- Single centered vertical axis (or tightly centered focal cluster) with NO distinct
  bounded asymmetric hero-visual zone is the defining structural device — this is
  the boundary against hero-panel-asymmetric.
- Full-bleed flat or gradient background (not a photograph) distinguishes this family
  from photo-hero-bookend.
flexible_rules:
- Decorative texture/motif (circuit lines, faceted shards, network mesh) is brand-kit
  specific and may be confined to a corner, a bottom strip, or merged into the background.
- Team credit may be a stacked centered block, a symmetric flanking pair, or dropped
  entirely (marketing-asian-paints-canvas-2020-3).
anti_patterns:
- Do not add a distinct bounded asymmetric hero-illustration zone occupying one side
  of the canvas — that collapses this family's identity into hero-panel-asymmetric.
- Do not substitute a full-bleed real photograph for the flat/gradient field — see
  photo-hero-bookend.
downstream_generation_notes: Wordmarks/badges in this family are frequently bespoke
  competition-supplied logotype assets — generation should treat them as image/logo
  inputs, not attempt to re-typeset them.
token_overrides:
  note: The entire palette (gradient stops, accent hex, wordmark) is competition/
    brand-specific in every member — do not promote any single palette as a shared
    cross-deck token.
source_decks: 19
effective_source_decks: 15
lineage_note: 'Deck count overstates independent evidence: winzo-boss-2024 (2 decks
  -> 1 voice); winzoboss5 (2 decks -> 1 voice); rb (2 decks -> 1 voice); ap-chain-reaction
  (2 decks -> 1 voice). These are rounds or draft/final versions of a single submission,
  not independent design voices. Confidence must follow effective voices, not deck
  count.'
---

## Visual description

Nineteen members (1 existing + 18 new) organize their title-slide content
around a single vertical center axis or a tightly centered focal cluster,
against a full-bleed flat or gradient color field. Four decks form a
same-competition sub-cluster (`prod-analytics-winzo-boss-2024`,
`-2024-2`, `-winzoboss5-national`, `-winzoboss5-national-2`) sharing a dark
purple/violet gradient with faceted-shard texture and a centered
wordmark/emblem flanked symmetrically by persona photos or profile cards —
the strongest internally-consistent sub-pattern in this family. A second
same-competition sub-cluster (`strategy-rb`, `strategy-rb-submission`)
centers on an overlapping-circle competition badge. A third
(`marketing-asian-paints-canvas-2020`, `-2020-2`, `-2020-3`) centers a
brand-lockup over a symmetric full-width product-hero row. In every case the
decorative/thematic graphic element, where present, is confined to the
background, a corner, or a thin strip — never claiming an independent
bounded zone the way `hero-panel-asymmetric` does.

## When to use / when not

Use when: a competition/sponsor brand kit supplies a gradient-and-motif or
flat-color system meant to be skinned wholesale, and the title's job is to
state the event/brand/team identity as one centered composition rather than
splitting the canvas into a hero zone and a text column.

When not to use: the team wants a distinct bounded illustration/mascot zone
on one side (`hero-panel-asymmetric`); a real photograph is the intended
register (`photo-hero-bookend`); or a literal two-tone color-block split is
the house style (`split-band-invert`).

## Section composition

Required across the majority: `slide-title` (wordmark/badge/headline,
centered). `logo-strip` (host/competition/sponsor mark) is present in
nearly every member. `team-attribution` and `persona-card` are each optional
and roughly evenly split across members — several decks (rebel-foods, the
Asian-Paints-Canvas-2020 trio) drop one or both.

Typical order: host/competition logo -> centered title/wordmark/badge ->
team-name and/or persona credit, centered or symmetrically flanking.

## Synthesis decisions

- **OPEN — boundary against `hero-panel-asymmetric` on colored/gradient
  backgrounds.** Both families now include full-bleed flat/gradient
  backgrounds; the sole discriminator is zone geometry (single center axis
  here vs. a bounded asymmetric hero-plus-text-column there). `others-
  mv-cityspace` and `strategy-lucknownawabs-iimlucknow-cr22-2` sit close to
  this boundary — both have a decorative/hero element that is *nearly* but
  not quite a bounded independent zone. Placed here because the hero
  element merges into (mv-cityspace) or is confined to a small corner/strip
  of (lucknownawabs) the center composition; cross-referenced as an OPEN
  question in `title--hero-panel-asymmetric.md` as well. Orchestrator should
  rule on whether a firmer geometric threshold (e.g., hero width fraction)
  is needed to separate the two families reliably.
- **Same-competition sub-clusters, not full duplicates.** The four WinZo
  Boss decks and the two RB Global Challenge decks are each same-sponsor,
  different-team/year submissions with near-identical chassis — strong
  within-competition corroboration, but each remains a distinct source deck
  and is counted as a separate member rather than collapsed, per task scope
  (brand-colour/subject-matter differences belong in token_overrides, not
  in cluster-membership decisions).
- Confidence: mean of member confidences is high (~0.92-0.95), discounted to
  0.77 for the unresolved boundary question against `hero-panel-asymmetric`
  and the fact that two members (`others-mv-cityspace`,
  `strategy-lucknownawabs-iimlucknow-cr22-2`) are placement judgment calls
  rather than clean fits. `status: review-required`.

## Source gallery

See `source_references` above for the full list of 19 members (1 existing
corpus + 18 new).
