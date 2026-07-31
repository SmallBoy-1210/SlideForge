---
spec_id: spec.conclusion.hero-panel-asymmetric-closer.001
spec_name: Bounded Asymmetric Hero Panel Closer
slide_archetype: conclusion
design_family: hero-panel-asymmetric-closer
source_references:
- source_id: src.strategy-ab-inbev
  pages:
  - 12
  note: 'Full-bleed yellow background + bounded lightbulb-photo hero on the right
    two-thirds; left-third stacks a campaign badge, team/institution credit, a ''THANK
    YOU'' line, and an APPENDIX forward-pointer chevron. Confident hybrid: primary
    conclusion, secondary_archetype section-divider (recorded, not a taxonomy gap).'
- source_id: src.others-rb-global-challenge
  pages:
  - 17
  note: Bounded papercut world-landmark illustration occupies the left two-thirds;
    right-third stacks a small sponsor logo, the competition brand lockup (promoted
    from its usual small footer scale to full closer size), and a 'THANK YOU' line.
- source_id: src.marketing-drl-ac-dc
  pages:
  - 11
  note: Full-bleed deep-violet background + bounded telescope-illustration hero on
    the right two-thirds; left-third stacks the campaign wordmark and a 'THANK YOU!'
    next-step-callout line.
- source_id: src.prod-analytics-salesforce-round3
  pages:
  - 16
  note: White canvas + bounded mascot-illustration hero on the right half; left-of-center
    stacks a large 'Thank You' word; no deck-navigation strip (confirms final-slide
    position).
- source_id: src.strategy-sparsh-iimb-submission
  pages:
  - 10
  note: 'White-left/lavender-right split: bounded graduation-illustration badge on
    the left with ''Thank You''; a formal ''References'' citation list occupies the
    right half. Concrete example of the closing-valediction/reference-list scatter
    flagged in the task brief — see Synthesis decisions.'
confidence: 0.72
status: usable
visual_summary: A canvas — white or a flat/gradient brand color — is divided into
  an asymmetric BOUNDED hero-visual zone (an illustration, mascot, or photo occupying
  roughly a third to two-thirds of canvas width) and a text column carrying logo(s),
  the closing message, and optional team credit or a reference list. This mirrors
  title--hero-panel-asymmetric's structural device at the closing beat, and in most
  members is a direct reuse of that same title-slide chassis with the content column's
  variable slot swapped for a closing message.
use_cases:
- Deck closers for decks whose title slide established a bounded asymmetric hero-panel
  chassis, reused here with the text column's content replaced by a closing message.
- Sign-off slides that want to keep a themed illustration/mascot visible at the close
  rather than dropping to a bare valediction.
canvas:
  aspect_ratio: '16:9'
  margins: Loose, asymmetric; two zones (hero panel, text column) rather than a gridded
    layout, mirroring the corresponding title family.
layout_zones:
- zone_id: zone-hero-illustration
  position: left-third/-half/-two-thirds, or right-third/-half/-two-thirds
  approx_size: ~33-65% canvas width
  section_id: sec-hero-visual
- zone_id: zone-logo
  position: top corner, or within the text column
  approx_size: small
  section_id: sec-logo-strip
- zone_id: zone-message
  position: opposite the hero panel
  approx_size: ~35-45% canvas width
  section_id: sec-closing-message
- zone_id: zone-secondary-content
  position: within the text column, below the message
  approx_size: varies
  section_id: sec-secondary-content
reading_flow: The bounded hero panel draws the eye first (dominant by area/color despite
  carrying no data), then the text column's closing message, then any secondary content
  (team credit, a forward-pointer, or a reference list).
color_palette:
  background: White (prod-analytics-salesforce-round3, strategy-sparsh-iimb-submission)
    or a flat brand color (strategy-ab-inbev's yellow, others-rb-global-challenge's
    white-canvas-with-color-hero, marketing-drl-ac-dc's deep violet) — flexible, not
    family-defining.
typography:
  display: Bold sans-serif closing word/phrase in every member, matching the title
    slide's own register where reuse is confirmed.
iconography: Illustration/mascot/photo specific to each source's brand kit — decorative,
  non-generalizable.
section_archetypes:
- section_id: sec-hero-visual
  section_name: Bounded asymmetric hero illustration/photo
  section_archetype: hero-visual
  parent_slide_archetype: conclusion
  relative_position: left/right third-to-two-thirds
  section_purpose: Carries the deck's thematic hero imagery through to the close,
    bounded to part of the canvas.
  expected_content_type: illustration, mascot, or photo occupying a third to two-thirds
    of the canvas
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-logo-strip
  section_name: Sponsor / competition / institution logo(s)
  section_archetype: logo-strip
  parent_slide_archetype: conclusion
  relative_position: top corner, or within the text column
  section_purpose: Repeats institutional/competition branding through the close.
  expected_content_type: 1-2 logo marks
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-closing-message
  section_name: Closing sign-off statement
  section_archetype: executive-takeaway
  parent_slide_archetype: conclusion
  relative_position: opposite the hero panel
  section_purpose: Delivers the deck's final closing gesture.
  expected_content_type: single large 1-2 word headline
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-secondary-content
  section_name: Secondary text-column content
  section_archetype: team-attribution
  parent_slide_archetype: conclusion
  relative_position: within the text column, below the message
  section_purpose: 'Additive content beyond the bare valediction: team/institution
    credit, a forward-pointer to backup material, or a reference list.'
  expected_content_type: 'varies: plain team-credit text (rb-global-challenge), an
    annex-reference-tag/section-divider chevron (ab-inbev), or a formal reference-list
    (sparsh-iimb-submission)'
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - OPEN — this slot's actual section_archetype varies by member more than in any
    other section of this family; see Synthesis decisions for the reference-list crossover
    specifically.
block_schemas:
- blk.dual-logo-header.001
- blk.split-band-bookend.001
content_fit_rules:
- Fits a single closing message plus one additional content element (credit line,
  forward-pointer, or short reference list) in the text column; larger amounts of
  secondary content are unconfirmed.
replication_rules:
- A bounded (not full-bleed) asymmetric hero zone opposite a text column is the defining
  structural device — the boundary against photo-hero-closer (full-bleed) and split-band-closer/gradient-brand-closer
  (no distinct hero zone at all).
flexible_rules:
- Background may be white or a flat/gradient brand color.
- 'The text column''s secondary content (below the closing message) flexes freely:
  team credit, a forward-pointer chevron, or a reference list are all attested.'
anti_patterns:
- Do not substitute a full-bleed single image for the bounded panel (see photo-hero-closer).
- Do not add dense recap/data content — no member shows this family carrying body-slide
  density.
downstream_generation_notes: Hero-panel assets in this family typically match the
  deck's own title- slide asset — generation should reuse it rather than sourcing
  a new image.
token_overrides:
  note: Background color and hero render style are competition/brand-specific in every
    member — never a shared cross-deck token.
---

## Visual description

Five members establish a genuine new conclusion family, structurally
paralleling `title--hero-panel-asymmetric` at the closing beat but with no
existing final spec to extend. In each, a bounded (not full-bleed)
illustration or photo occupies a third to two-thirds of the canvas, and the
opposite text column carries the closing message plus one additional
element that varies considerably: `strategy-ab-inbev` adds a forward-
pointer chevron into the deck's appendix (recorded with `secondary_archetype:
section-divider` per the taxonomy's own confident-hybrid rule); `others-rb-
global-challenge` promotes its usual small footer-scale brand lockup to
full size; `marketing-drl-ac-dc` adds only a wordmark; `prod-analytics-
salesforce-round3` adds nothing beyond the mascot and message; and
`strategy-sparsh-iimb-submission` pairs the closing message with a formal
two-item reference/bibliography list.

## When to use / when not

Use when: the deck's title slide (or house style) uses a bounded asymmetric
hero panel and the closer should keep the illustration/mascot visible
alongside the closing message, rather than dropping to a full-bleed image
or a bare text-only slide.

When not to use: the title chassis is full-bleed (`photo-hero-closer`), a
flat/gradient field with no distinct hero zone (`gradient-brand-closer`),
a literal band split (`split-band-closer`), or the closer needs a dense
diagrammatic recap (`content-recap-pillars`).

## Section composition

Required across all 5 members: `hero-visual` (bounded), `executive-
takeaway` (closing message). The text column's secondary content is
optional and highly variable in archetype — see Synthesis decisions.

Order: bounded hero panel (either side) -> closing message -> optional
secondary content in the text column.

## Synthesis decisions

- **Concrete instance of the task-flagged closing-valediction /
  reference-list scatter.** `strategy-sparsh-iimb-submission`'s closer
  (p10) is explicitly classified with BOTH `slide-title` (for the "Thank
  You" valediction) and `secondary_archetype: reference-list` (for the
  right-half citation panel) in its own extraction record — this is exactly
  the scattering pattern the task brief describes ("a closing 'THANK YOU'
  valediction has no fitting section archetype and got scattered across
  slide-title, executive-takeaway, hero-visual, reference-list and
  next-step-callout"). This spec does NOT invent a `closing-valediction`
  archetype; it records the observation as-is and flags it for correction
  once the pending archetype ruling lands. When it does, `sec-closing-
  message` above should be re-pointed, and this member's dual reference-
  list/valediction content should be re-examined to see whether it splits
  into two sections or stays merged.
- **OPEN — is this genuinely one family, or five loosely-related
  one-offs?** The secondary-content slot varies so much (forward-pointer,
  brand lockup, wordmark, nothing, reference-list) that the only truly
  shared invariant is "bounded hero + text column + closing message." This
  is a real structural commonality (and a clean mirror of the title-side
  family), but the orchestrator should confirm this is the right level of
  abstraction rather than 5 separate thin families.
- Confidence: mean of member confidences (~0.85-0.95 individually, several
  of which are themselves hybrids), discounted to 0.72 to reflect n=5 with
  high internal variance in the secondary-content slot and the unresolved
  closing-valediction taxonomy question. `status: review-required`.

## Source gallery

See `source_references` above for the full list of 5 members.
