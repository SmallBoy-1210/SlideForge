---
spec_id: spec.appendix.field-photo-evidence.001
spec_name: Appendix — Field Photo Evidence Collage
slide_archetype: appendix
design_family: field-photo-evidence
source_references:
- source_id: src.marketing-airtelicreate
  pages:
  - 13
  note: obs.marketing-airtelicreate.p013 — "APPENDIX-III (Photos)"; 6 uncaptioned
    color photographs (team-in-store, laptop work session, storefront exterior, signing
    moment) in an irregular staggered collage inside one thin black rule frame; both
    brand and competition corner logos plus the deck's bottom hashtag band all retained.
- source_id: src.marketing-asian-paints-canvas-2024
  pages:
  - 23
  note: obs.marketing-asian-paints-canvas-2024.p023 — "APPENDIX 1/4"; 3 equal-width
    black-bordered photographs (team at store, signage close-up, signage + team member)
    side by side under the deck's own orange-red banner title.
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 21
  note: obs.marketing-itc-interrobang-2024.p021 — "APPENDICES / PRIMARY RESEARCH AND
    EXPERIMENTS"; ~17 uncaptioned field-research photographs packed edge-to-edge in
    an irregular multi-row collage, under the deck's own two-tier orange/ burnt-red
    banner, footer logo band retained.
confidence: 0.68
status: review-required
visual_summary: 'A retained or near-fully-retained deck title banner sits over a grid
  or irregular collage of uncaptioned, unannotated color photographs -- store visits,
  field interviews, in-person research activity -- presented as raw documentary proof
  that primary research took place, with no data, charts, or analysis anywhere on
  the page. Chrome retention on the title/logo is generally HIGH across all 3 members
  (unlike most reduced-chrome appendix treatments), while the body content drops the
  deck''s decorative system entirely in favor of plain-bordered or borderless photographs.
  Only 3 observations, one per deck -- genuinely thin, but independently corroborated
  across 3 unrelated decks rather than resting on a single source.

  '
use_cases:
- Proving in-person primary research (store visits, interviews, field observation)
  actually took place, via raw uncaptioned photographic evidence rather than a summarized
  description.
- Closing out a research-methodology appendix run with a visual 'proof of fieldwork'
  page after preceding data/analysis pages.
canvas:
  aspect_ratio: '16:9'
  margins: Minimal to none within the photo zone -- photographs abut edge-to-edge
    or with thin white/black gutters; the deck's usual whitespace discipline is dropped
    for this page specifically.
layout_zones:
- zone_id: zone-title
  position: top-band
  approx_size: 100% x 8-15%
  section_id: sec-photo-page-title
- zone_id: zone-photo-grid
  position: center, full-width body
  approx_size: ~80-100% width x 70-85% height
  section_id: sec-photo-collage
- zone_id: zone-footer-chrome
  position: bottom-strip
  approx_size: small
  section_id: sec-footer-logo
reading_flow: 'Title/banner first, then an unstructured left-to-right, top-to-bottom
  scan across the photo tiles with no single focal image -- the evidentiary weight
  is volume and variety, not any one photograph.

  '
color_palette:
  banner: Deck's own retained banner color/gradient (orange-red, red) in 2 of 3 members;
    a plain black-ruled frame with no fill in the third.
  photo_borders: Thin black rule (airtelicreate, canvas-2024) or none (itc-interrobang's
    edge-to-edge collage).
typography:
  title: Deck's own bold caps banner typography, matching body-slide titles closely
    (not a reduced register).
iconography: None -- purely photographic content, no icons or illustration anywhere
  on the photo zone.
chart_patterns: []
section_archetypes:
- section_id: sec-photo-page-title
  section_name: Retained appendix photo-page title
  section_archetype: slide-title
  parent_slide_archetype: appendix
  relative_position: top-band
  section_purpose: Labels the page as photographic backup evidence, generally keeping
    the deck's own banner treatment rather than dropping to plain text.
  expected_content_type: banner or bold heading naming the photo set ('Appendix-III
    (Photos)', 'APPENDIX 1/4', two-tier 'APPENDICES / PRIMARY RESEARCH AND EXPERIMENTS')
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Chrome retention here is notably HIGHER than in stripped-chrome-workings -- 2
    of 3 members keep the deck's full banner treatment; this is a distinguishing trait
    of the family, not an inconsistency.
- section_id: sec-photo-collage
  section_name: Uncaptioned field-research photo grid or collage
  section_archetype: evidence-block
  parent_slide_archetype: appendix
  relative_position: center, full-width body
  section_purpose: Provides raw, unannotated documentary proof of field research/store
    visits as backup evidence, with no summarizing text or data.
  expected_content_type: 3 to ~17 uncaptioned color photographs, either an even equal-width
    row or an irregular staggered/edge-to-edge collage
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Photo count and grid regularity vary widely (3 evenly-spaced photos vs. ~17 in
    an irregular packed collage) but the trait held constant across all 3 members
    is a complete absence of captions, labels, or annotation on individual photos
    -- the evidentiary weight is volume/variety, not per-photo explanation.
- section_id: sec-footer-logo
  section_name: Retained footer/logo chrome
  section_archetype: logo-strip
  parent_slide_archetype: appendix
  relative_position: bottom-strip
  section_purpose: Persistent deck-wide branding chrome, carried through even on this
    content-light evidence page.
  expected_content_type: logo mark or footer band
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.dual-logo-header.001
- blk.photo-evidence-grid.001
- blk.section-header-chip.001
content_fit_rules:
- Fits primary-research documentation (store visits, field interviews, on-site photography)
  with no accompanying data, chart, or written analysis on the same page.
- Tolerates photo counts from 3 (evenly gridded) to ~17 (irregular packed collage).
replication_rules:
- Keep the deck's own title-banner treatment on this page rather than dropping to
  a plain/reduced title -- all 3 members retain notably more chrome here than typical
  stripped-chrome appendix pages.
- Present photographs uncaptioned and unannotated -- do not add labels, callouts,
  or summarizing text; the raw, unexplained volume of images is the evidentiary device.
- Do not impose a uniform grid if the source photographs have irregular aspect ratios
  -- an uneven staggered collage (2 of 3 members) is as typical as an even equal-width
  row.
flexible_rules:
- Photo count and grid regularity flex freely with how many field photographs exist.
- Photo border treatment (thin black rule vs. borderless edge-to-edge) is deck-specific
  and not fixed.
anti_patterns:
- Do not add captions, callouts, or interpretive text to the individual photographs
  -- none of the 3 members does, and doing so would move the page toward a documented
  case-study format rather than raw fieldwork proof.
- Do not assume this family shares stripped-chrome-workings' reduced-title-chrome
  signal -- 2 of 3 members keep the deck's full banner treatment on this specific
  page even while other appendix pages in the same deck (marketing-airtelicreate's
  data pages, for instance) strip chrome down.
downstream_generation_notes: 'Generation should insert real, uncaptioned field photographs
  at whatever count and aspect ratio the source material provides, keeping the deck''s
  own title-banner treatment rather than a reduced appendix skin, and should not synthesize
  placeholder captions or callouts on top of the photos.

  '
token_overrides:
  note: Banner colors are each deck's own retained brand accent (orange-red, deck-specific)
    and should be scored as family-level overrides tied to that deck's title-banner
    family, not shared tokens.
block_link_basis: render-verified as a raw uncaptioned photo collage; blk.photo-evidence-grid.001
  authored 2026-07-30 from 21 decks to close it
block_gap_note: 'Confirmed by render on marketing-airtelicreate p013 ("APPENDIX-III
  (Photos)"): the evidence-block zone is a raw, uncaptioned photo collage -- 6 color
  photographs of team-in-store and field-visit moments, irregularly staggered and
  abutting inside a single thin black rule frame, with no header chips, no ruled cells,
  no digits, and no icon+label rows anywhere in the zone. This matches the family''s
  own name and visual_summary (a photo grid/collage) and the section_specific_rules
  already on file for sec-photo-collage (uncaptioned, unannotated photographs). None
  of insight-card, ruled-comparison-table, numeric-data-table, or icon-label-list
  fits a bordered photograph collage; no existing block schema covers this container.
  The other two source pages (asian-paints-canvas-2024 p023, itc-interrobang-2024
  p021) are described identically in this spec''s own notes (equal-width bordered
  photos; edge-to-edge photo collage) and were not re-opened, since a single render
  already settles the container type for all three -- photographs, not any of the
  four candidates.'
---

## Visual description

Three unrelated decks each close (or punctuate) their appendix run with a page
whose entire content is raw, uncaptioned color photography documenting field
research -- store visits, in-person interviews, on-site signage -- with no data,
chart, or written analysis anywhere on the page. marketing-airtelicreate.p013
("APPENDIX-III (Photos)") arranges 6 photographs in an irregular staggered collage
inside one thin black rule frame, keeping both its brand and competition corner
logos plus the deck's bottom hashtag band. marketing-asian-paints-canvas-2024.p023
("APPENDIX 1/4") places 3 equal-width black-bordered photographs side by side
under the deck's own orange-red banner title. marketing-itc-interrobang-2024.p021
("APPENDICES / PRIMARY RESEARCH AND EXPERIMENTS") packs roughly 17 photographs
edge-to-edge in an irregular multi-row collage beneath a two-tier orange/burnt-red
banner, with the deck's footer logo band retained. In all three, title (and often
logo) chrome stays close to the deck's own body-slide treatment even as the photo
zone itself carries zero captions, icons, or data -- a distinctive combination of
"chrome mostly kept, content entirely undecorated" not seen together in this
form anywhere else in the appendix archetype's evidence set.

## When to use / when not

Use when the backup material to present is raw field/store-visit photography
intended as volume-of-evidence proof rather than annotated case documentation, and
the deck wants this specific page to still carry recognizable brand chrome even
though its content (unlike the rest of the appendix) is not data or text. Do not
use for a single supporting photograph embedded alongside a reference list or
table (see `stripped-chrome-workings`, where photos appear as a minor element
within a mixed-content page); do not use for pasted third-party screenshots of
tools or UIs (see `pasted-screenshot-run`).

## Section composition

Required across all 3 members: a retained-chrome title (`slide-title`) and an
uncaptioned photo collage (`evidence-block`). Optional: a footer/logo chrome
element (present in 2 of 3 members).

Typical order: title/banner -> photo grid/collage, with no further content.

## Synthesis decisions

- **Thin evidence, marked loudly.** Only 3 observations, one per deck -- this is
  the smallest multi-source cluster drafted for this archetype. It clears the
  single-source 0.69 cap (3 independent decks corroborate the same "uncaptioned
  photo evidence + retained chrome" pattern), but the sample is still far smaller
  than any other family in this batch and should be treated as provisional until
  a fourth source is found.
- **OPEN — is retained-chrome-on-a-photo-page a deliberate trait or
  coincidence?** All 3 members happen to keep more title/logo chrome than is
  typical elsewhere in their own decks' appendix runs (e.g. marketing-
  airtelicreate's own data-table appendix pages, p010/p011, drop the deck-nav
  strip and 2 of 3 corner logos, while this same deck's photo page, p013, keeps
  both remaining logos and the hashtag footer). Whether decks systematically treat
  photo-evidence pages as "still worth full branding" while stripping chrome from
  data pages, or this is incidental to these 3 examples, cannot be resolved from
  n=3 and is flagged rather than generalized.
- Confidence set to 0.68 (review-required): reflects genuine multi-source
  corroboration (3 independent decks, avoiding the single-source cap) balanced
  against the very small absolute observation count and the open chrome-retention
  question above.

## Source gallery

- src.marketing-airtelicreate, page 13 — "APPENDIX-III (Photos)", 6-photo irregular collage, both corner logos + hashtag footer retained.
- src.marketing-asian-paints-canvas-2024, page 23 — "APPENDIX 1/4", 3 equal-width bordered photographs under the deck's orange-red banner.
- src.marketing-itc-interrobang-2024, page 21 — "APPENDICES / PRIMARY RESEARCH AND EXPERIMENTS", ~17-photo edge-to-edge collage, two-tier banner + footer logo retained.
