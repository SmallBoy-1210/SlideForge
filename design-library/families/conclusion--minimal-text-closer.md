---
spec_id: spec.conclusion.minimal-text-closer.001
spec_name: Minimal Text-Only Corporate Closer
slide_archetype: conclusion
design_family: minimal-text-closer
source_references:
- source_id: src.finance-exchequer-iima-netmeds
  pages:
  - 61
  note: White canvas, tri-color accent-bar header (reused from the deck's own template),
    single left-aligned 'THANK YOU' with no supporting content. No hero-visual section.
    Same deck's title slide is also in title--minimal-text-cover — consistent minimal
    register at both bookends.
- source_id: src.finance-hul-finace-finals-2024-watermarked
  pages:
  - 12
  note: White canvas, single teal horizontal band with centered 'THANK YOU', no logo,
    no hero.
- source_id: src.others-pwc
  pages:
  - 10
  note: White canvas, single red banner (reusing the deck's key-message-banner component)
    containing 'Thank you!', no hero. PwC's own TITLE slide belongs to hero-panel-asymmetric
    — the closer drops the hero entirely.
- source_id: src.marketing-p-g-peakathon
  pages:
  - 10
  note: Near-empty canvas, bare left-aligned 'Thank You!' with a thin underline and
    a small smiley icon, reusing the deck's own section-divider template verbatim.
- source_id: src.strategy-binance
  pages:
  - 9
  - 14
  note: Two pixel-identical occurrences (a deck-authoring duplicate) of a white canvas
    with thin gold accent bars top/bottom, centered logo + 'Thank You!', no hero.
    Binance's own TITLE slide is also in title--minimal-text-cover — consistent minimal
    register at both bookends.
- source_id: src.strategy-lodha
  pages:
  - 19
  note: White canvas, thin gray/gold top strip + tan bottom band, centered 'THANK
    YOU!' + Q&A line, no hero. Lodha's own TITLE slide belongs to photo-hero-bookend
    (full-bleed collage hero) — the closer explicitly drops the hero, a documented
    cross-family shift.
- source_id: src.strategy-wipro-round-2
  pages:
  - 9
  note: White canvas, vestigial accent bar + logo + footer, centered 'THANK YOU' only.
    Wipro's own TITLE slide belongs to photo-hero-bookend (full-bleed photo, curved
    mask) — closer drops the hero entirely, matching Lodha's pattern.
- source_id: src.prod-analytics-winzo-boss-2024
  pages:
  - 7
  note: White canvas, thin black/orange top-strip + orange footer bar, centered 'THANK
    YOU!' only. Deck's own TITLE slide belongs to gradient-brand-stack (dark purple
    gradient) — its own family_hints explicitly flag 'this closer uses a plain white
    background rather than the dark-purple gradient hero treatment... not built from
    the same template instance.'
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 12
  note: White canvas, thin purple/orange accent bars, 'THANK YOU!' + Q&A line. Same
    competition/sponsor as winzo-boss-2024; same cross-family shift away from the
    title's gradient chassis, independently confirmed.
- source_id: src.strategy-sunpharma
  pages:
  - 11
  note: 'White canvas, single peach horizontal band with ''THANK YOU'', sponsor logo
    corner, no hero. Own record: ''this deck does not reuse one literal bookend master...
    differs from p001''s.'''
- source_id: src.strategy-kotak
  pages:
  - 12
  note: White canvas, navy/red stadium-pill 'Thank you' shape echoing the title slide's
    own pill-logo motif (the one member with a confirmed, if minimal, title-chassis
    echo); one unresolved empty placeholder box. Kotak's TITLE slide is also in title--minimal-text-cover.
- source_id: src.others-renew
  pages:
  - 11
  note: White canvas, thin dark-green/pale-sage top and bottom accent bars (reused
    from the title slide's edge-bar motif), centered 'THANK YOU! / We are open to
    Questions now :)'. Deck-navigation strip dropped entirely, corroborating blk.chevron-nav-strip.001's
    documented drop-at-close rule.
- source_id: src.finance-bikajifoods-stockpitch
  pages:
  - 10
  note: White canvas, no hero-visual; denser than the rest of this family (3 oval
    persona-card portraits + a formal team/company attribution table above the 'THANK
    YOU!' line) — thin-evidence outlier flagged below.
- source_id: src.finance-hdfc-life-aspire
  pages:
  - 12
  note: White canvas, solid blue 'THANK YOU' banner with red corner-cut accents, 3
    brand-credibility badges along the bottom edge — no hero-visual, but denser chrome
    than the plainest members.
- source_id: src.others-redefine
  pages:
  - 10
  note: White/faint-grid canvas, light-blue-tint 'THANK YOU!' + Q&A line, a thin decorative
    icon strip reused from the title slide compressed into the bottom edge, sponsor
    logo corner. No bounded or full-bleed hero.
- source_id: src.strategy-asianpaintschainreaction
  pages:
  - 9
  note: Bare white canvas, two-line 'THANK YOU' / 'Q&A with the Jury', brand lockup
    corner, deck's own thin chrome ticks top/bottom. Deck's own TITLE slide belongs
    to gradient-brand-stack (full-bleed yellow collage) — its own record explicitly
    notes the closer does NOT reuse that master, using 'two unrelated templates' for
    open/close.
confidence: 0.74
status: usable
visual_summary: A flat white (or near-white) canvas carries a single "Thank You" /
  executive-takeaway phrase, sometimes with a short Q&A invitation, with NO hero-visual
  section at all — no bounded illustration, no full-bleed image, no gradient field.
  The only decorative device, where present, is a thin accent bar (or pair of bars),
  a small solid-color banner behind the text, or a corner logo. This is the largest
  single conclusion cluster in the corpus and the closing-side counterpart of `title--minimal-text-cover`,
  though — notably — a majority of its members belong to a DIFFERENT, hero-bearing
  title family, meaning their deck deliberately simplifies at the close rather than
  reusing the title's own chassis.
use_cases:
- Deck closers that want the plainest possible sign-off — a bare valediction on white,
  with at most a thin accent bar or corner logo — regardless of how elaborate the
  title slide's own treatment was.
- Sign-off slides for decks that deliberately drop a photographic/gradient/illustrated
  title chassis at the close in favor of a quiet, low-chrome final beat.
canvas:
  aspect_ratio: '16:9'
  margins: Extreme whitespace; content occupies a small fraction of the canvas, with
    no hero element to balance against.
layout_zones:
- zone_id: zone-accent-chrome
  position: top-band and/or bottom-band (thin)
  approx_size: ~2-8% of canvas height each
  section_id: sec-logo-strip
- zone_id: zone-message
  position: center, or center-left
  approx_size: single line or short block
  section_id: sec-closing-message
- zone_id: zone-secondary
  position: below the message, or a bottom row
  approx_size: varies
  section_id: sec-secondary-content
reading_flow: 'A single focal read: the closing message, with thin accent bars and
  a corner logo (where present) read as peripheral chrome rather than sequenced content.'
color_palette:
  background: Flat white or near-white in every member — the family's one universal
    constant.
  accent: A single brand accent color (teal, red, gold, purple, peach, navy) applied
    to thin bars or a small banner — always source-specific.
typography:
  family: Sans-serif, bold, in the overwhelming majority; no distinct closing-only
    typeface observed (contrast with several photo-hero-closer members that reuse
    a serif register reserved for bookend slides).
iconography: None to minimal — a small decorative icon (smiley, badge) appears in
  a few members but never a full icon system.
section_archetypes:
- section_id: sec-logo-strip
  section_name: Accent chrome / corner logo
  section_archetype: logo-strip
  parent_slide_archetype: conclusion
  relative_position: top-band and/or bottom-band, thin; or a single corner
  section_purpose: Persistent minimal brand chrome carried through to the close.
  expected_content_type: thin accent bar(s), or a single small logo
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: repeated-variable
- section_id: sec-closing-message
  section_name: Thank You / closing statement
  section_archetype: executive-takeaway
  parent_slide_archetype: conclusion
  relative_position: center, or center-left
  section_purpose: Delivers the deck's final closing gesture with no supporting imagery.
  expected_content_type: single bold word/phrase, occasionally with a short Q&A invitation
    beneath it
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Multiple extraction records in this family independently propose or debate a dedicated
    closing-salutation/valediction archetype distinct from executive-takeaway or slide-title
    — see Synthesis decisions.
- section_id: sec-secondary-content
  section_name: Secondary closing content (where present)
  section_archetype: team-attribution
  parent_slide_archetype: conclusion
  relative_position: below the message, or a bottom row
  section_purpose: Additive content beyond the bare valediction in a minority of denser
    members.
  expected_content_type: a short Q&A line, a persona-card + attribution-table pair
    (finance-bikajifoods-stockpitch), or brand-credibility badges (finance-hdfc-life-aspire)
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
block_schemas:
- blk.split-band-bookend.001
content_fit_rules:
- Fits a single short phrase, optionally with one additional line (Q&A invitation)
  or a small badge/logo row; the two densest members (finance-bikajifoods-stockpitch,
  finance-hdfc-life-aspire) push toward the edge of this family's sparse identity
  — see Synthesis decisions.
replication_rules:
- Absence of any hero-visual section — no bounded illustration, no full-bleed image,
  no gradient field — is the family's single defining, non-negotiable device, exactly
  mirroring title--minimal-text-cover's own rule.
- Flat white/near-white canvas throughout.
flexible_rules:
- Accent chrome (thin bar, small banner, corner logo, badges) varies freely and is
  not fixed.
- A short Q&A invitation beneath the main phrase is common but not universal.
anti_patterns:
- Do not add any bounded illustration, full-bleed photo, or gradient field — any of
  these moves the design into hero-panel-asymmetric-closer, photo-hero-closer, or
  gradient-brand-closer respectively.
- Do not assume this closer necessarily reuses its own deck's title-slide chassis
  — the majority of members in this family demonstrably do NOT, per the cross-family
  shift evidence below.
downstream_generation_notes: This family requires no image asset at all and is retrieval's
  safest fallback for a closer when no hero material is available or wanted, independent
  of what the deck's own title slide used.
token_overrides:
  note: Accent hex is institution/competition-specific in every member — do not promote
    any single value as a shared token.
source_decks: 16
effective_source_decks: 15
lineage_note: 'Deck count overstates independent evidence: winzo-boss-2024 (2 decks
  -> 1 voice). These are rounds or draft/final versions of a single submission, not
  independent design voices. Confidence must follow effective voices, not deck count.'
---

## Visual description

Seventeen observations across 16 decks (Binance appears twice as a verbatim
in-deck duplicate) share the trait of carrying NO hero-visual content
whatsoever at the close — the largest single conclusion cluster identified
in this batch. Most are the plainest possible sign-off: a bold phrase on
white, framed by at most a thin accent bar or a small colored banner. Two
members are denser outliers that still qualify on the "no hero" criterion:
`finance-bikajifoods-stockpitch` pairs the valediction with a full
persona-card row and a formal team/company attribution table, and
`finance-hdfc-life-aspire` pairs it with three brand-credibility badges.
Both are flagged as thin-evidence edge cases within this otherwise very
sparse family.

## When to use / when not

Use when: the closer should be the plainest possible sign-off — a bare
"Thank You" on white with at most a thin accent bar, corner logo, or small
banner — regardless of how elaborate the deck's title slide was.

When not to use: the closer should visually echo an elaborate title chassis
(see `photo-hero-closer`, `gradient-brand-closer`, `split-band-closer`,
`hero-panel-asymmetric-closer` for those matched-bookend registers).

## Section composition

Required across all 17 observations: `executive-takeaway` (the closing
phrase). `logo-strip`/accent chrome is present in the large majority but
scored optional given a few members carry no logo at all. Secondary content
(Q&A line, persona+table, badges) is optional and present in roughly half
the members.

Order: thin accent chrome (where present) -> closing message -> optional
secondary content.

## Synthesis decisions

- **Major, loudly-flagged finding: title/closer reuse is NOT universal, and
  this family is the concrete counter-evidence.** At least 7 of this
  family's 16 decks (`strategy-lodha`, `strategy-wipro-round-2`,
  `prod-analytics-winzo-boss-2024`, `prod-analytics-winzo-boss-2024-2`,
  `strategy-sunpharma`, `strategy-asianpaintschainreaction`, and — more
  weakly — `others-pwc`) have a TITLE slide belonging to a full-bleed
  photographic or gradient family (`photo-hero-bookend` or
  `gradient-brand-stack`), yet their CLOSER lands here instead of reusing
  that chassis. Four of these decks' own extraction records say so
  explicitly and independently ("this closer uses a plain white background
  rather than the dark-purple gradient hero treatment... not built from the
  same template instance"; "this deck does not reuse one literal bookend
  master... differs from p001's"; "does NOT reuse the title slide's...
  template... two unrelated templates"). This directly qualifies the
  "one master reused for title+closer" replication rule documented as a
  strong pattern in the title-side photo-hero-bookend and gradient-brand-
  stack specs — it is common (see those specs' own corroborating evidence)
  but by no means universal, and retrieval/generation should not assume it
  without a deck-specific check.
- **Only one member (`strategy-kotak`) shows even a weak title-chassis
  echo** (the stadium-pill shape reused from the logo lockup to the
  "Thank you" text) — and even this deck's own title slide belongs to the
  new, separately-drafted `title--minimal-text-cover` family, so this is a
  within-family echo, not a cross-family one.
- **Corpus-wide closing-valediction taxonomy gap**, again concretely
  illustrated: `marketing-p-g-peakathon`'s own record explicitly flags
  "section-archetype-ambiguity-flagged-for-orchestrator" for its bare
  "Thank You!" mapped to slide-title rather than executive-takeaway;
  `prod-analytics-winzo-boss-2024`'s own record calls its valediction "a
  thinner fit for executive-takeaway than the taxonomy's typical condensed-
  conclusion signal" and proposes `candidate:closing-salutation`. Not
  resolved here; flagged for the pending ruling exactly as instructed.
- **Thin-evidence outliers.** `finance-bikajifoods-stockpitch` and
  `finance-hdfc-life-aspire` are denser than the rest of this family
  (persona+table; badges) and should be weighted lightly when deriving
  "extreme sparsity" as a hard rule — they qualify on the no-hero criterion
  alone.
- Confidence: mean of member confidences is high (~0.92-0.96), discounted
  to 0.74 to reflect (a) the major title/closer-non-reuse finding above,
  which materially limits how confidently retrieval can assume chassis
  continuity, (b) the unresolved closing-valediction taxonomy gap, and (c)
  the two denser thin-evidence outliers. `status: review-required`.

## Source gallery

See `source_references` above for the full list of 16 decks (17
observations, including one in-deck duplicate).
