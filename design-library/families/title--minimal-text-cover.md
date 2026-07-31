---
spec_id: spec.title.minimal-text-cover.001
spec_name: Minimal Text-Only Corporate Cover
slide_archetype: title
design_family: minimal-text-cover
source_references:
- source_id: src.finance-exchequer-iima-netmeds
  pages:
  - 1
  note: White canvas, thin tri-color accent-bar header, brand-teal title+tagline,
    bottom team-roster band (no photos). No hero-visual section recorded at all.
- source_id: src.finance-idfc
  pages:
  - 1
  note: White canvas, full-height solid red decorative accent bar (left ~13%, no text),
    serif title stack, team-attribution below a rule. No hero-visual section.
- source_id: src.finance-idfc-submission
  pages:
  - 1
  note: Same bank/competition as finance-idfc, near-identical red accent-bar chassis,
    sibling submission deck.
- source_id: src.finance-sud-life
  pages:
  - 1
  note: White canvas, italic running kicker, corner-bracket-framed team persona panel,
    no separate hero-visual section, navy footer bar.
- source_id: src.strategy-binance
  pages:
  - 1
  note: White canvas, thin gold accent bars top/bottom, corner-pair dual-logo lockup,
    centered title, persona photo row. No hero-visual section recorded.
- source_id: src.strategy-kotak
  pages:
  - 1
  note: White canvas, black stadium-pill brand-logo lockup, thin divider rules, two
    empty content placeholders (incomplete source). No hero-visual section; classifier's
    own family_hints flag this as a 'candidate new family... distinct from the corpus's
    full-bleed photographic/gradient bookend family.'
confidence: 0.72
status: usable
visual_summary: A flat white (or near-white) canvas carries logo(s), the deck/competition
  title, and team-credit content (text attribution, a roster band, or persona photos)
  with NO dedicated hero-visual section at all — no bounded illustration, no full-bleed
  image, no gradient field. The only decorative device, where present, is a thin accent
  bar, a solid color panel/plate behind a logo, or a corner-bracket frame around the
  persona block. This is the sparsest, most text-forward register observed in the
  title archetype.
use_cases:
- Institutional/corporate case-competition covers where the team or sponsor brand
  has no illustrated or photographic hero asset, and the opener is built entirely
  from typography, logos, and plain-text or photographic team credit.
- Decks whose visual identity is carried by a single accent color/bar rather than
  imagery.
canvas:
  aspect_ratio: '16:9'
  margins: Extreme whitespace; content occupies at most half the canvas height/width,
    with no competing hero element to balance against.
layout_zones:
- zone_id: zone-logo
  position: top corner(s), or top-band
  approx_size: small
  section_id: sec-logo-strip
- zone_id: zone-title
  position: center-left, or top-band
  approx_size: ~40-60% canvas width
  section_id: sec-slide-title
- zone_id: zone-team-credit
  position: bottom-band, or below a divider rule
  approx_size: varies
  section_id: sec-team-attribution
- zone_id: zone-persona
  position: center, or bottom-band
  approx_size: varies with team size
  section_id: sec-persona-cards
reading_flow: Logo(s) register brand/institution context first, then the title, then
  team-credit content (roster band, plain text, or persona photos) — no imagery competes
  for attention at any point.
color_palette:
  background: Flat white or near-white in every member — the one universal constant
    of this family.
  accent: A single brand accent color (teal, red, gold, navy) applied to accent bars,
    logo plates, or title text — always source-specific.
typography:
  family: Sans-serif in the majority; one member (finance-idfc, finance-idfc-submission)
    uses a serif display face for the title paired with sans-serif attribution text,
    a mixed-register signature worth tracking if more members corroborate it.
iconography: None — this family carries no icon system or illustrated motif of any
  kind; branding is typographic and logo-based only.
section_archetypes:
- section_id: sec-logo-strip
  section_name: Institutional / sponsor logo(s)
  section_archetype: logo-strip
  parent_slide_archetype: title
  relative_position: top corner(s), or top-band
  section_purpose: Establishes institutional/sponsor credibility.
  expected_content_type: 1-2 logo marks, sometimes on a solid-color plate
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: repeated-variable
- section_id: sec-slide-title
  section_name: Deck/competition title
  section_archetype: slide-title
  parent_slide_archetype: title
  relative_position: center-left, or top-band
  section_purpose: States the deck/case/competition name.
  expected_content_type: 1-3 line bold (or serif) display headline
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-team-attribution
  section_name: Team roster / institution attribution
  section_archetype: team-attribution
  parent_slide_archetype: title
  relative_position: bottom-band, or below a divider rule
  section_purpose: Credits the presenting team and institution as plain text, sometimes
    as a formal roster list.
  expected_content_type: team name + institution + member list, no portraits
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
- section_id: sec-persona-cards
  section_name: Team member photo row (where present)
  section_archetype: persona-card
  parent_slide_archetype: title
  relative_position: center, or bottom-band
  section_purpose: Introduces team members by face and name when the deck chooses
    photographic over text-only credit.
  expected_content_type: headshot + name caption, repeated
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
block_schemas:
- blk.dual-logo-header.001
- blk.persona-card.001
- blk.split-band-bookend.001
content_fit_rules:
- Fits any team size the roster/attribution format can hold as a text list (finance-exchequer-iima-netmeds
  shows 8 names); persona-photo variants are unconfirmed beyond 2-3 members.
replication_rules:
- Absence of any hero-visual section — no bounded illustration, no full-bleed image,
  no gradient field — is the family's single defining, non-negotiable device.
- Flat white/near-white canvas throughout.
flexible_rules:
- Team credit may be a formal roster band (finance-exchequer-iima-netmeds), a plain
  attribution line (finance-idfc, finance-idfc-submission), a corner-bracket persona
  panel (finance-sud-life), or an evenly-spaced persona row (strategy-binance).
- Accent device (thin bar, solid logo plate, corner bracket, stadium-pill lockup)
  varies per source and is not fixed.
anti_patterns:
- Do not add any bounded illustration, full-bleed photo, or gradient field — any of
  these moves the design into hero-panel-asymmetric, photo-hero-bookend, or gradient-brand-stack
  respectively.
- Do not treat the thin accent bar/plate devices as load-bearing hero content — they
  are decorative chrome, not a scored hero-visual section, in every member observed.
downstream_generation_notes: This family requires no image asset at all — retrieval
  should treat it as the fallback-safe option when no photographic/illustrated hero
  material is available for a target deck.
token_overrides:
  note: Accent hex (teal, red, gold, navy) is institution/competition-specific in
    every member — do not promote any single value as a shared token.
source_decks: 6
effective_source_decks: 5
lineage_note: 'Deck count overstates independent evidence: idfc (2 decks -> 1 voice).
  These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

Six members share one negative-space-defining trait: none of them records a
hero-visual section anywhere on the title slide. Two are literal sibling
submissions of the same bank/competition (`finance-idfc`,
`finance-idfc-submission`) sharing a full-height red accent bar as their
only decorative device. `finance-exchequer-iima-netmeds` substitutes a thin
tri-color accent-bar header and a formal bottom team-roster band (names +
ID codes, no photos) for any imagery. `finance-sud-life` and
`strategy-binance` both use photographic persona rows but no independent
hero-visual zone — the photos ARE the only imagery, framed respectively by a
corner-bracket panel and a plain evenly-spaced row. `strategy-kotak` is the
sparsest member: a black stadium-pill logo lockup and two literally empty
placeholder boxes (an incomplete source file, not a rendering artifact) —
its own extraction record independently proposes this as "a candidate new
family... distinct from the corpus's full-bleed photographic/gradient
bookend family," which this draft resolves by establishing exactly that
family.

## When to use / when not

Use when: no illustrated, photographic, or gradient hero asset is available
or wanted, and the opener should rely entirely on typography, logo(s), and
plain-text or photographic team credit.

When not to use: any hero-visual asset (bounded illustration, full-bleed
image, gradient field) is available and preferred — see the other four
title families in this batch for those registers.

## Section composition

Required across all 6 members: `slide-title`, `logo-strip`. `team-
attribution` and `persona-card` are mutually exclusive-or-combined across
members — `finance-exchequer-iima-netmeds`/`finance-idfc`/`finance-idfc-
submission` use text-only attribution; `finance-sud-life`/`strategy-binance`
use photographic persona rows; `strategy-kotak` uses neither (title-only,
incomplete source).

Typical order: logo(s) -> title -> team credit (roster/attribution text or
persona photos).

## Synthesis decisions

- **OPEN — is this family genuinely distinct, or a residual/degenerate case
  of `hero-panel-asymmetric` with the hero simply omitted?** All six
  members otherwise resemble the corporate-cover register of
  `hero-panel-asymmetric`'s white-canvas members (test3-like), differing
  only in the complete absence of any hero-visual content. The orchestrator
  should decide whether "no hero at all" merits a standalone family (current
  reading, since the section-composition table differs materially — no
  `hero-visual` row at all rather than an optional one) or should be folded
  into `hero-panel-asymmetric` as a "hero-visual: optional, sometimes
  entirely absent" flexible rule.
- **Thin-evidence flag.** `strategy-kotak`'s member observation itself
  flags `incomplete-placeholder-content` — two empty design-placeholder
  boxes on the source slide. This does not disqualify it as a structural
  match (logo lockup + minimal white canvas + no hero), but its contribution
  to typography/spacing rules should be weighted lightly.
- **Cross-reference to conclusion.** At least three of this family's decks
  have same-source conclusion pages that land in the new
  `conclusion--minimal-text-closer` family (see that spec), corroborating
  minimal-text as a stable register across a deck's bookend beats for these
  sources specifically (`strategy-binance`, `strategy-kotak`, and — via the
  broader minimal-text-closer evidence set — several other decks whose
  TITLE slide is NOT in this family but whose CLOSER still lands here,
  which is itself a notable asymmetry; see that spec's Synthesis decisions).
- Confidence: mean of member confidences (~0.93-0.95) discounted to 0.72 to
  reflect (a) n=6 rather than a very large corroborating set, (b) the
  open question of whether this should be a standalone family at all, and
  (c) one member's incomplete source content. `status: review-required`.

## Source gallery

See `source_references` above for the full list of 6 members.
