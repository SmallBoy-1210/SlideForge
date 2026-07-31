---
spec_id: spec.team-intro.gradient-brand-portrait-row.001
spec_name: Gradient Brand-Stack Portrait Row
slide_archetype: team-intro
design_family: gradient-brand-stack
source_references:
- source_id: src.test4
  pages:
  - 2
  note: 'Single-source spec — thin evidence. obs.test4.p002: team name + institution
    headline over a 3-member circular-portrait row, on the identical full-bleed dark-blue
    gradient/circuit-texture chassis used for this deck''s title (p1), thank-you (p6),
    and appendix-divider (p7) pages. Only page in the sampled corpus classified to
    `team-intro`. Reuses the same "gradient-brand-stack" chassis already drafted for
    this source''s `title` archetype (spec.title.gradient-brand-stack.001) — named
    identically here to signal the shared chassis, per library convention that families
    are scoped per archetype.'
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'The same full-bleed deep-blue gradient background with a thin white
  circuit-line texture carries a reduced-scale host-brand logo lockup at the top,
  a bold yellow team-name-and-institution headline beneath a thin diamond-tipped divider
  rule at center, and a row of exactly 3 circular cropped member portraits (white
  ring border, bold yellow name caption beneath each) in the lower half. No role/title
  text beyond each name — a minimal persona-card variant. Density is sparse; the composition
  relies on wide vertical gaps and a strict 3-column even grid rather than any bordered
  panel structure.

  '
use_cases:
- Team-credentials slides in decks that already establish a full-bleed branded gradient
  chassis on their title slide and want the team-intro beat to reuse it verbatim.
- Minimal team introductions that need only name + face per member, with institution
  named once in a shared headline rather than repeated per card.
canvas:
  aspect_ratio: 16:9 widescreen
  margins: Even 3-column grid with equal gutters; wide vertical gap between headline
    and portrait row.
layout_zones:
- zone_id: zone-gradient-background
  position: full-bleed
  approx_size: 100% x 100%
- zone_id: zone-brand-lockup
  position: top-center
  approx_size: small
  section_id: sec-brand-lockup
- zone_id: zone-team-title
  position: center
  approx_size: ~60% canvas width
  section_id: sec-team-title
- zone_id: zone-member-cards
  position: center-bottom, full-width row
  approx_size: ~70% width, 3 equal columns
  section_id: sec-member-cards
reading_flow: 'Top-to-bottom (brand lockup -> headline), then left-to-right across
  the three member cards.

  '
color_palette:
  background: '#0F3B96 deep blue full-bleed gradient (same gradient as the deck''s
    title slide)'
  accent: '#FFC220 yellow headline and name-caption text'
  ring_border: '#FFFFFF photo ring borders and divider rule'
typography:
  headline: Bold sans-serif headline in yellow; no italic used here (contrast with
    the deck's title-slide italic wordmark)
  caption: Smaller bold sans-serif captions under each portrait
iconography: Circular cropped portrait photos with a white ring border — no other
  iconography; a thin horizontal divider rule with diamond endpoints separates the
  brand block from the content below.
chart_patterns: []
section_archetypes:
- section_id: sec-brand-lockup
  section_name: Host-brand logo lockup
  section_archetype: logo-strip
  parent_slide_archetype: team-intro
  relative_position: top-band
  section_purpose: Persistent competition/host-brand identity above the team content.
  expected_content_type: wordmark + icon logo, smaller scale than the title slide
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Same lockup as the deck's title slide, reduced in scale and pushed to the top
    of the frame.
- section_id: sec-team-title
  section_name: Team name & institution headline
  section_archetype: slide-title
  parent_slide_archetype: team-intro
  relative_position: center
  section_purpose: States the team's name and academic institution as the slide's
    primary claim.
  expected_content_type: single bold headline line
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Bold yellow headline sits directly beneath a thin horizontal divider rule with
    diamond endpoints.
- section_id: sec-member-cards
  section_name: Team member portrait row
  section_archetype: persona-card
  parent_slide_archetype: team-intro
  relative_position: center-bottom, full-width row
  section_purpose: Identifies each team member by face and name.
  expected_content_type: circular cropped photo + bold name caption, one per member
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Exactly 3 cards, evenly spaced in a single row; circular photo crop with a thin
    white ring border; no role/title text beyond the name — a minimal persona-card
    variant.
block_schemas:
- blk.persona-card.001
content_fit_rules:
- Fits exactly a team-name+institution claim plus a small, fixed-size member roster
  (3 observed) — not designed to carry per-member roles, bios, or additional credential
  text.
- Institution name is stated once in the shared headline rather than repeated per
  member card.
replication_rules:
- Reuse the identical full-bleed gradient/circuit-texture background from the deck's
  own title-slide chassis — do not invent a new background for this beat.
- Member portraits must be circular-cropped with a white ring border and a name caption
  only, no role/title text — the minimal persona-card variant that distinguishes this
  family from fuller persona-card treatments elsewhere in the corpus.
- 'CAVEAT: drawn from a single primary source (n=1) — capped at 0.69 confidence per
  the confidence rubric regardless of the classifier''s own 0.92 per-slide score.'
flexible_rules:
- Member count (3 observed) may flex with actual team size, provided the even-column
  grid and equal gutters are preserved.
- Host-brand lockup presence/scale is competition-specific chrome and may be swapped
  for a different competition's brand kit without breaking the vertical-stack/portrait-row
  structure.
anti_patterns:
- Do not add role, title, or bio text to the member cards — the observed treatment
  is deliberately name-only, distinct from fuller persona-card variants used elsewhere
  in this corpus for customer/user personas.
- Do not depart from the deck's own gradient-background chassis for this slide — it
  is one beat in a confirmed 4-page bookend/divider set (title, team-intro, thank-you,
  appendix-divider) sharing the identical background treatment.
downstream_generation_notes: 'This family is chassis-identical to spec.title.gradient-brand-stack.001;
  downstream generation should treat the gradient background, brand lockup, and divider-rule
  motif as shared assets pulled from whichever title-family choice a deck has already
  made, rather than as an independent design system.

  '
token_overrides:
  note: The entire blue/yellow gradient and logo lockup are Flipkart/WIRED competition-organizer
    brand assets, tied specifically to this competition template — do not promote
    as shared cross-deck tokens (per the source's own deck-tokens record, echoing
    the same caveat already logged in spec.title.gradient-brand-stack.001).
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

The identical full-bleed deep-blue gradient background and thin white
circuit-line texture from the deck's title slide carries a smaller-scale
host-brand logo lockup at the top, a bold yellow "Team Battlestars, SIBM
Pune" headline directly beneath a thin diamond-tipped divider rule at
center, and a row of exactly 3 circular cropped member portraits in the
lower half — each with a thin white ring border and a bold yellow name
caption beneath, evenly spaced in a single row. There is no role or title
text on any card, only the name. The composition is sparse, relying on
generous vertical gaps and a strict 3-column even grid rather than any
bordered panel structure.

## When to use / when not

Use when: the deck's title slide already establishes a full-bleed branded
gradient chassis (competition/sponsor brand kit) and the team-intro beat
should reuse it verbatim with a minimal name-only member roster.

When not to use: team members need roles, bios, or additional credentials
beyond name + photo — this family's card is deliberately minimal and would
need to be extended or swapped for a fuller persona-card treatment.

## Section composition

Required: `slide-title` (team name + institution headline), `persona-card`
(3-member portrait row). Optional: `logo-strip` (host-brand lockup, reduced
scale).

Order: host-brand lockup -> team name/institution headline -> member
portrait row (left to right).

## Synthesis decisions

- No within-cluster conflicts to reconcile — this is a single-observation
  cluster (n=1 page, n=1 source). Flagged as thin evidence instead: every
  rule above rests on one slide.
- This family deliberately reuses the `gradient-brand-stack` family slug
  already established for this same source's `title` archetype
  (`spec.title.gradient-brand-stack.001`), because the underlying chassis
  (background, brand lockup, divider-rule motif) is confirmed pixel-
  identical across both slides. This is a same-slug convention across two
  archetype namespaces, not a merge — `design_family` values are scoped per
  `slide_archetype` per the schema, so there is no ID collision, but the
  orchestrator should be aware the two specs are intentionally paired.
- Per the confidence rubric, single-source specs are capped at 0.69
  regardless of the classifier's own high per-slide confidence (0.92 here).
  Set to exactly 0.69, `status: review-required`.

## Source gallery

- `src.test4`, p.2 — team-intro (primary and only member).
- Corroboration only (not a member): `src.test4` p.1 (title), p.6
  (conclusion), p.7 (appendix/section-divider) — identical gradient chassis
  reused across the deck's bookend/divider beats (see
  `spec.title.gradient-brand-stack.001`).
