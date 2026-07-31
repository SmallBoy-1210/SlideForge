---
spec_id: spec.conclusion.two-band-gradient-closer.001
spec_name: "Two-Band Gradient Brand-Banner Closer"
slide_archetype: conclusion
design_family: two-band-gradient-closer
source_references:
  - source_id: src.test5
    pages: [12]
    note: >-
      Single-source spec — thin evidence. Shares only the event-brand
      pink/maroon gradient and logo pairing with this deck's title slide
      (src.test5 p1, classified `title`, family `banner-title-agenda`) — the
      title's embedded agenda box, chevron-banner title, and 5-across
      persona row are all dropped here in favor of a plain two-band "Thank
      You" composition. Per the title family's own synthesis notes, this
      page does NOT corroborate that family's distinctive composition and
      is drafted here as its own independent conclusion-level family.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >-
  The canvas splits into two horizontal bands: an upper-half hot
  pink-to-maroon diagonal gradient brand banner carrying the competition's
  event wordmark and a sponsor logo, and a lower-half plain white field
  holding a single centered "Thank You" in a bold serif/slab display
  font — a deliberate typographic departure from the sans-serif used
  throughout the rest of the deck. No agenda box, no persona row, no
  recap content; a pure two-band sign-off that echoes only the title
  slide's event-brand palette and logo pairing, not its structure.
use_cases:
  - "Deck closers for decks whose title slide carries a distinctive competition-brand gradient banner, reused here as a top-half band while the rest of the title's content (agenda, personas) is deliberately dropped."
  - "Sign-off slides that want a visual tonal shift (e.g. a serif display font) to mark the closing statement as distinct from the deck's working sans-serif register."
canvas:
  aspect_ratio: "16:9"
  margins: "Exactly two horizontal bands; generous whitespace below the brand banner."
layout_zones:
  - zone_id: zone-brand-banner
    position: "top-band (upper half)"
    approx_size: "100% x 50%"
    section_id: sec-hero-brand
  - zone_id: zone-message
    position: "bottom-band (lower half)"
    approx_size: "100% x 50%"
    section_id: sec-thank-you
reading_flow: "Top brand banner first, then the centered closing text below."
color_palette:
  primary: "#D5127A to #6E0B3E pink-to-maroon diagonal gradient (top half)"
  secondary: "#FFFFFF white (bottom half)"
  text: "#6C2C91 purple 'Thank You' text"
  accent: "#A4C639 green accent within the event-brand logo"
typography:
  display: "Bold serif/slab display font for 'Thank You' — distinct from the sans-serif used throughout the rest of the deck, matching a more formal closing tone."
  body: "none — no body copy on this slide"
iconography: "None beyond the two brand logos (event wordmark + sponsor logo) in the top band."
chart_patterns: []
section_archetypes:
  - section_id: sec-hero-brand
    section_name: "Closing brand banner"
    section_archetype: hero-visual
    parent_slide_archetype: conclusion
    relative_position: "top-band (upper half)"
    section_purpose: "Bookends the deck by repeating the competition's event branding seen on the title slide."
    expected_content_type: "event wordmark logo on a pink/maroon gradient geometric background, with a sponsor logo in the top-right corner"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: unique
  - section_id: sec-thank-you
    section_name: "Thank-you message"
    section_archetype: executive-takeaway
    parent_slide_archetype: conclusion
    relative_position: "bottom-band (lower half)"
    section_purpose: "Delivers the deck's final closing gesture to the audience."
    expected_content_type: "single large centered 'Thank You' text on a plain white field"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
block_schemas: ["blk.split-band-bookend.001"]
content_fit_rules:
  - "Fits a single 2-word closing phrase; no recap content or agenda/persona carryover from the title slide."
replication_rules:
  - "Two-band split (gradient brand banner top half / plain white field bottom half), reusing the event-brand gradient and logo pairing established on the deck's title slide (see `blk.split-band-bookend.001`), is the defining device — but the closer does NOT reuse the full title-slide composition (agenda box and persona row are dropped)."
  - "Serif display font for the closing word is fixed in this instance, as a deliberate tonal departure from the deck's working sans-serif."
  - "CAVEAT: drawn from a single primary source (n=1) — capped at 0.69 confidence regardless of the classifier's own 0.96 per-slide confidence."
flexible_rules:
  - "n/a beyond word choice — single source; no attested variation within this family."
anti_patterns:
  - "Do not carry the title slide's agenda-box or persona-row content onto this closer — the source's own record confirms both are deliberately dropped, distinguishing the closer variant from the title variant of the same brand gradient."
  - "Do not use the deck's default sans-serif for the closing word — the serif departure is a deliberate closing-tone signal in this source; using the working sans-serif would understate the intended tonal shift."
downstream_generation_notes: >-
  The event-brand gradient and logo pairing should be reused verbatim from
  the title slide's brand-kit assets; the serif display treatment for the
  closing word is this source's own choice and should be flagged as an
  optional stylistic device pending corroboration, not treated as a fixed
  brand-kit rule.
token_overrides:
  note: >-
    The pink/maroon event-brand gradient, wordmark, and green accent are
    Interrobang-competition-specific brand assets — do not promote as
    shared cross-deck tokens (per the source's own deck-tokens record,
    which confines this gradient exclusively to the two bookend slides,
    pp1 and 12).
---

## Visual description

The canvas splits into two clean horizontal halves: the upper half carries
a hot pink-to-maroon diagonal gradient brand banner with the Interrobang
event wordmark and the ITC sponsor logo in the top-right corner; the lower
half is a plain white field holding a single centered "Thank You" set in a
bold serif/slab display font — the only serif usage anywhere in the deck,
a deliberate tonal departure from the sans-serif used on every other page.
There is no agenda box, no persona row, and no recap content: everything
present on the title slide beyond the gradient banner and logo pairing has
been dropped.

## When to use / when not

Use when: the deck's title slide carries a distinctive event-brand gradient
banner (see the corresponding `title` family, `banner-title-agenda`) and
the closer should reuse only that banner/logo element as a top-half band,
deliberately shedding the title's agenda-box and persona-row content for a
simpler two-band sign-off.

When not to use: the closer needs to carry recap content (see
`content-recap-pillars`); a full-bleed single-field treatment is wanted
(see `photo-hero-closer` / `gradient-brand-closer`); or a flat two-tone
color-block split without a gradient is the house style (see
`split-band-closer`).

## Section composition

Required: `executive-takeaway` (centered "Thank You," bottom half).
Optional: `hero-visual` (event-brand gradient banner, top half) — present
here but scored optional since it is a partial reuse of title-slide chrome
rather than closer-specific content.

Order: brand banner (top) -> closing message (bottom).

## Synthesis decisions

- No cross-record conflicts to report — this is a single-observation
  cluster (n=1). Flagged as thin evidence: every rule above rests on one
  slide.
- Cross-archetype note (not a merge): this source's title slide belongs to
  a structurally very different `title`-archetype family
  (`banner-title-agenda` — kicker/chevron title, embedded
  deck-navigation-tab agenda box, 5-across persona row). That family's own
  synthesis notes already record that this conclusion slide (`test5` p12)
  "shares only the event-brand pink/maroon gradient and logo pairing... but
  does not corroborate this family's distinctive composition." This
  conclusion-level family is therefore drafted as its own independent
  cluster, not merged with or treated as a variant of `banner-title-agenda`.
- Flag for the orchestrator: the serif display font used only on this
  slide is called out in the source observation's own `family_hints` as
  "worth checking against other decks for a shared closing-slide
  convention" — an open question this spec does not resolve, since no
  other conclusion observation in the current corpus uses a serif closing
  treatment.
- Per the confidence rubric, single-source specs are capped at 0.69
  regardless of the classifier's own high per-slide confidence (0.96 here).
  Set to exactly 0.69, `status: review-required`.

## Source gallery

- `src.test5`, p.12 — conclusion (primary and only member).
- Corroboration only (not members): `src.test5` p.1 (title, family
  `banner-title-agenda`) — shares the event-brand gradient/logo pairing
  only; does not corroborate this family's two-band composition.
