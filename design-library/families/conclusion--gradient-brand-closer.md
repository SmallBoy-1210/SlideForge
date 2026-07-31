---
spec_id: spec.conclusion.gradient-brand-closer.002
spec_name: Vertical Gradient/Flat Brand Closer (broadened)
slide_archetype: conclusion
design_family: gradient-brand-closer
source_references:
- source_id: src.test4
  pages:
  - 6
  note: Existing corpus member (see final spec .001), carried forward. Single-source
    cap no longer applies.
- source_id: src.marketing-rebel-foods
  pages:
  - 13
  note: Full-bleed solid indigo/purple background, oversized centered 'THANK YOU!!'
    + team-attribution line, matching the title slide's solid-color register (though
    the title's specific sponsor lockup is dropped).
- source_id: src.others-flipkart-wired-8-0
  pages:
  - 5
  note: Full-bleed Flipkart-blue background with the title slide's translucent swoosh
    motif reused; single centered yellow 'THANK YOU!' line.
- source_id: src.strategy-vodafone-2020
  pages:
  - 7
  note: Full-bleed red radial-gradient background (echoes this deck's team-intro maroon
    field), centered title + acrostic executive-takeaway + team attribution.
- source_id: src.strategy-rb
  pages:
  - 7
  note: Reuses the title slide's centered overlapping-circle competition badge and
    light blue-grey background verbatim; a single magenta 'THANK YOU' banner replaces
    the title's team/member-name banners.
- source_id: src.strategy-rb-submission
  pages:
  - 7
  note: Sibling submission of strategy-rb; identical centered-badge composition, same
    banner-swap pattern.
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 13
  note: Deep indigo/purple gradient identical to the title slide; confirms 'the split-band-bookend
    template is reused verbatim across title and closer, only the central text changing.'
- source_id: src.prod-analytics-publicis-sapient-prod-spotlight
  pages:
  - 11
  note: Full-bleed blue field with the title slide's swirl-ribbon mark and world-map
    texture reused verbatim; 'Thank you' replaces the product wordmark.
confidence: 0.75
status: usable
visual_summary: A full-bleed flat or gradient color background — reused verbatim from
  the deck's own title slide in the majority of members — carries a centered or tightly-focal
  closing message (a "Thank You" phrase, or a title-slide badge/graphic with the message
  substituted into its variable slot). No bounded hero-visual zone, no literal two-tone
  band split, no photograph.
use_cases:
- Deck closers for decks whose title slide established a full-bleed flat-color or
  gradient competition-brand chassis, reused here with only the central message changed.
- Sign-off slides for competition-branded decks that want the closer to visually echo
  the cover exactly.
canvas:
  aspect_ratio: 16:9 widescreen
  margins: Generous, largely symmetric; single vertical center axis or a tightly centered
    focal cluster, mirroring the title slide's own composition in most members.
layout_zones:
- zone_id: zone-gradient-background
  position: full-bleed
  approx_size: 100% x 100%
- zone_id: zone-brand-lockup
  position: top-band or top-center
  approx_size: small
  section_id: sec-brand-lockup
- zone_id: zone-message
  position: center
  approx_size: single display word/phrase
  section_id: sec-thank-you-message
reading_flow: 'Top-to-bottom or center-outward: brand/competition lockup or badge
  (where present, reused from the title), then the closing message as the sole focal
  point.'
color_palette:
  background: Full-bleed flat color or gradient, reused verbatim from the title slide
    in the large majority of members — never a shared cross-deck token.
  text: High-contrast against the background; the specific accent color is reused
    unchanged from the title in every confirmed-reuse member.
typography:
  display: Bold sans-serif display word/phrase in every member; register matches whatever
    the title slide established.
iconography: Decorative motif (swoosh, ribbon, badge, faceted texture) reused verbatim
  from the title slide where present.
section_archetypes:
- section_id: sec-brand-lockup
  section_name: Host/competition/sponsor brand lockup
  section_archetype: logo-strip
  parent_slide_archetype: conclusion
  relative_position: top-band or top-center
  section_purpose: Persistent competition/host-brand identity above the closing message,
    reused from the title chassis.
  expected_content_type: wordmark + icon logo, or a badge/emblem graphic reused from
    the title
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-thank-you-message
  section_name: Closing 'Thank You' statement
  section_archetype: executive-takeaway
  parent_slide_archetype: conclusion
  relative_position: center
  section_purpose: Delivers the deck's single closing statement.
  expected_content_type: large bold display word/phrase
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Occupies the exact variable slot the title slide reserved for team-name/member
    banners in several members (strategy-rb, strategy-rb-submission) — direct evidence
    that the bookend template's content slots are optional and swapped per bookend
    use.
block_schemas:
- blk.split-band-bookend.001
content_fit_rules:
- Fits a single 1-3 word closing statement; not designed to carry recap/data content.
replication_rules:
- Full-bleed flat/gradient background (not a photograph, not a two-tone color-block
  split), reused identically from the deck's own title-slide chassis where confirmed,
  is the defining device.
- Single centered or tightly-focal composition mirroring the title slide.
flexible_rules:
- Brand-lockup/badge scale, position, and presence may flex — several members drop
  secondary title-slide content (agenda, persona rows, tagline) at the close while
  keeping the core background and badge.
anti_patterns:
- Do not substitute a photographic or two-tone color-block background — that collapses
  this family's identity into photo-hero-closer or split-band-closer.
- Do not run dense content on this canvas — no member shows this family carrying body-slide
  density or data.
downstream_generation_notes: The closing word/phrase should be treated as a bespoke
  display-text element on the deck's existing brand-kit background asset, reused verbatim
  from the title slide.
token_overrides:
  note: The entire palette and any badge/lockup graphic are competition-organizer
    brand assets tied specifically to each source's own competition template — do
    not promote any single value as a shared cross-deck token.
source_decks: 8
effective_source_decks: 7
lineage_note: 'Deck count overstates independent evidence: rb (2 decks -> 1 voice).
  These are rounds or draft/final versions of a single submission, not independent
  design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

Eight members (1 existing + 7 new) share a full-bleed flat or gradient
color background with a single centered or tightly-focal closing message,
in the majority of cases reusing the title slide's exact background, badge,
or decorative motif and substituting only the message text into a variable
slot. `strategy-rb` and `strategy-rb-submission` are the clearest
illustration of this "variable slot" mechanic: both reuse the title
slide's centered overlapping-circle competition badge completely unchanged,
and simply replace the team/member-name banners with a single "THANK YOU"
banner in the same visual grammar. `prod-analytics-publicis-sapient-prod-
spotlight` does the same with a swirl-ribbon brand mark. `strategy-
vodafone-2020` is the one member whose background (a red radial gradient)
is NOT confirmed as a verbatim title-slide reuse, but matches the family on
every other structural criterion.

## When to use / when not

Use when: the deck's title slide already established a full-bleed flat/
gradient competition-brand chassis and the closer should mirror it, with
only the central message (and, optionally, secondary content like personas
or a tagline) changed.

When not to use: the title chassis is photographic (`photo-hero-closer`) or
a literal two-tone color-block split (`split-band-closer`); or the closer
needs to carry recap/data content (`content-recap-pillars`).

## Section composition

Required across all 8 members: `executive-takeaway` (the closing message).
`logo-strip`/brand-badge is present in the majority but scored optional
since it is reused chrome rather than closer-specific content.

Order: brand lockup/badge (where present) -> closing message.

## Synthesis decisions

- **Confirms the title/closer reuse pattern at scale**, mirroring the
  evidence documented in `conclusion--photo-hero-closer.md` for the
  photographic sub-family — the "variable slot" mechanic (background/badge
  fixed, one content banner swapped) recurs across both families.
- **Corpus-wide closing-valediction taxonomy gap** — same observation as in
  `conclusion--photo-hero-closer.md`: several members' own extraction
  records debate `executive-takeaway` vs. `slide-title` for the bare
  closing phrase. Not resolved here; flagged for the pending
  `closing-valediction` archetype ruling.
- Confidence: mean of member confidences is high (~0.93-0.96), discounted
  to 0.75 to reflect (a) the closing-valediction taxonomy gap and (b) one
  member (`strategy-vodafone-2020`) whose title-slide reuse is unconfirmed,
  making it a slightly weaker fit than the rest. `status: review-required`.

## Source gallery

See `source_references` above for the full list of 8 members (1 existing
corpus + 7 new).
