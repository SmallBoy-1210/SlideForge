---
spec_id: spec.customer-persona.photo-twin-persona-shared-attributes.001
spec_name: Photo Twin-Persona with Shared Attribute Rows
slide_archetype: customer-persona
design_family: photo-twin-persona-shared-attributes
source_references:
- source_id: src.marketing-asian-paints-canvas-2020-2
  pages:
  - 3
  note: 'obs.marketing-asian-paints-canvas-2020-2.p003 — top half of a two-band slide:
    real circular photo headshots for Sapna (42, Ludhiana) and Srikanth (28, Bangalore),
    demographic bullets, then three shared full-width attribute sub-header rows (DIY
    Pattern / Motivation / Occasion) spanning both columns, paired with a Social/Basics/Home
    evidence panel and a TG Matrix; bottom half adds an unrelated 5-stage customer-journey
    lane diagram not part of this family''s core persona anatomy.'
- source_id: src.marketing-asian-paints-canvas-2020-3
  pages:
  - 4
  note: 'obs.marketing-asian-paints-canvas-2020-3.p004 — the same Sapna/ Srikanth
    persona pair (identical names, ages, cities, attributes) on a single-purpose slide:
    DIY Consumer Profile evidence panel + TG Matrix on the left, the two real-photo
    persona columns on the right with the same three shared DIY Pattern/Motivation/Occasion
    sub-header rows, dotted rule separating the columns. Render-verified (p004.png):
    rounded-rect real photographs, not illustrations.'
confidence: 0.6
status: review-required
visual_summary: 'A two-persona, real-photograph pair presented as visual equals (no
  hierarchy marker): each person gets a rounded/circular photo, a name/age/city/occupation
  demographic block, and then three attribute sub-headers (DIY Pattern / Motivation
  / Occasion in both contributing observations) that run full-width and are SHARED
  across both columns rather than duplicated per-person — each sub-header is a bold
  centered label with a small thematic icon and a horizontal dotted rule, with the
  two people''s answers sitting side by side beneath it. The pair is always paired
  with an aggregate "DIY Consumer Profile" evidence panel (Social/Basics/Home attribute
  clusters) and a 2x2 TG (target-group) matrix on the same slide, establishing the
  segment before naming its two faces.

  '
use_cases:
- Grounding an aggregate consumer-segment profile in two named, photographed individuals
  who share the exact same attribute template, without duplicating the template's
  labels per person.
- Decks that have real respondent/interview photography and want a peer-to-peer (not
  primary/secondary) persona comparison.
canvas:
  aspect_ratio: '16:9'
  margins: Standard deck margins; persona photo columns are separated by a thin dotted
    or dashed vertical rule.
layout_zones:
- zone_id: zone-nav
  position: top-band
  approx_size: full-width, thin band
  section_id: sec-nav
- zone_id: zone-consumer-profile
  position: left-half or left-third
  approx_size: ~35-50% width
  section_id: sec-consumer-profile
- zone_id: zone-tg-matrix
  position: left-half, lower band
  approx_size: ~25-35% width x ~25% height
  section_id: sec-tg-matrix
- zone_id: zone-persona-pair
  position: right-half or right two-thirds
  approx_size: ~50-65% width
  section_id: sec-persona-pair
reading_flow: 'Nav strip, then the aggregate consumer-profile evidence and TG matrix
  (left), then the two photo persona columns read left-to-right at the top, then down
  through the three shared DIY Pattern / Motivation / Occasion rows reading both columns
  per row before moving to the next row.

  '
color_palette:
  note: 'Both contributing observations are from the same "Asian Paints Canvas 2020"
    template family: red (~#C0272D) header bars and sub-header labels, purple (~#5B2E91)
    rotated side-labels, green (~#8FCB7A) TG Matrix highlight cells. Treat as a family-level
    override tied to this specific competition template, not a shared token, per token_overrides.

    '
typography:
  body: Sans-serif; bold red centered sub-headers with icon for the three shared attribute
    rows; small red ring/dot bullet markers within persona bullets; regular weight
    for demographic detail.
iconography: 'Small flat single-color pictograms mark each shared attribute row (an
  abacus/loom-like icon for DIY Pattern, a raised-arms figure for Motivation, a clock
  for Occasion); a generic three-person silhouette marks the aggregate-profile header.
  Photos are real headshots in a rounded/circular frame, not illustrations.

  '
chart_patterns: []
section_archetypes:
- section_id: sec-nav
  section_name: Deck section navigation strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: customer-persona
  relative_position: top-band
  section_purpose: Orients the reader within the deck's fixed 5-section flow.
  expected_content_type: 5 chevron labels, current one gold-highlighted
  visual_priority: 4
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-consumer-profile
  section_name: DIY Consumer Profile evidence panel
  section_archetype: evidence-block
  parent_slide_archetype: customer-persona
  relative_position: left-half or left-third
  section_purpose: Establishes the aggregate demographic/psychographic profile shared
    by the segment before the two named individuals are introduced.
  expected_content_type: labeled bullet clusters (Social/Basics, or Social/Basics/Home)
    plus a generic-people silhouette icon
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-tg-matrix
  section_name: Target-group matrix
  section_archetype: framework-diagram-zone
  parent_slide_archetype: customer-persona
  relative_position: left-half, lower band
  section_purpose: Segments the addressable target group along two axes to justify
    which quadrant the named personas represent.
  expected_content_type: 2x2 grid (Corporates/Individuals x Simple/Complex) with 2
    labeled green-filled cells
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: unique
  linked_block_schema_ids: ["blk.two-by-two-matrix.001"]
  section_specific_rules:
  - "Render-verified 2026-07-29 on both canvas-2020-2 p003 and canvas-2020-3 p004:
    a literal 2x2 positioning grid (rows Corporates/Individuals, columns
    Simple/Complex -- Nature of Product/Service), with 2 gray unlabeled 'x' cells
    and 2 green labeled cells (Early DIY Adaptors/COVID Health TG; DIY Enthusiast
    (Influencers)). Identical on both pages, consistent with the one-team/two-rounds
    lineage note below -- not independent corroboration of the pattern, but a clean
    match to blk.two-by-two-matrix.001."
- section_id: sec-persona-pair
  section_name: Twin real-photo persona columns
  section_archetype: persona-card
  parent_slide_archetype: customer-persona
  relative_position: right-half or right two-thirds
  section_purpose: Gives the aggregate consumer segment two concrete, named, photographed
    individuals as equal peers, sharing one attribute template.
  expected_content_type: circular/rounded real photo + name/age/city/occupation bullets
    per person, followed by 3 shared full-width sub-header rows (DIY Pattern/Motivation/Occasion)
    spanning both columns
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids: []
  section_specific_rules:
  - Both photos use the same rounded/circular frame regardless of photo content, keeping
    visual parity between the two people.
  - The three attribute sub-headers are SHARED (one label spans both columns) rather
    than duplicated per-card — this is the family's defining anatomy device, distinct
    from the primary/secondary pair family where each card carries its own independent
    field labels.
  - OPEN — one contributing observation (canvas-2020-2) extracted the pair as a single
    persona-card section; the other (canvas-2020-3) extracted it as two separate persona-card
    sections. Both describe the same 2-person visual unit; recorded as an extraction-granularity
    difference, not a design difference.
block_schemas:
- blk.chevron-nav-strip.001
- blk.insight-card.001
- blk.persona-card.001
- blk.two-by-two-matrix.001
content_fit_rules:
- Fits exactly 2 named, photographed individuals sharing one 3-row attribute template
  — not designed to scale to 3+ people without redesigning the shared-row-header device.
- Requires an aggregate segment-profile panel and TG matrix to precede the persona
  pair; the pair is not shown as a stand-alone unit in either contributing observation.
replication_rules:
- Keep the two real photos in matching rounded/circular frames — this family's discriminator
  against the illustrated-avatar families in this archetype.
- Keep the three attribute rows as shared full-width headers spanning both columns,
  not duplicated per person — duplicating them shifts the design toward `photo-primary-secondary-pair`'s
  per-card-field-label anatomy instead.
flexible_rules:
- Whether the pair is extracted as one combined section or two separate persona-card
  sections is an extraction/labeling choice, not a visual variant to replicate deliberately.
- A lower customer-journey band (5-stage lane diagram) is attested once (canvas-2020-2)
  but not in the sibling observation; treat as optional, not required.
anti_patterns:
- Do not add a hierarchy/priority marker (solid vs. dashed border, different fill)
  distinguishing one persona as primary — both contributing observations show equal-status
  peers; a hierarchy marker belongs to `photo-primary-secondary-pair` instead.
- Do not substitute an illustrated/cartoon avatar for the real photo — that shifts
  the slide into `icon-avatar-persona-grid`.
downstream_generation_notes: 'Useful evidence for the persona-card block''s shared-attribute-row
  variant: when a persona pair (or larger set) answers the identical attribute template,
  a single full-width sub-header spanning all columns is a valid alternative to per-card
  field labels. Generation should prefer this layout only when persona count is small
  (2 observed) and attributes are fully identical across people.

  '
token_overrides:
  note: Red/purple/green palette is specific to the "Asian Paints Canvas 2020" competition
    template and shared by both contributing sources (likely the sponsor-provided
    deck skeleton, not each team's independent choice) — do not promote to shared-tokens
    without a third, unrelated source confirming independent adoption.
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log. sec-tg-matrix render-verified
  2026-07-29 against marketing-asian-paints-canvas-2020-2 p003 and marketing-asian-paints-canvas-2020-3
  p004 (see section_specific_rules on that section for what settled it).
---

## Visual description

Two observations, both real photographs of the same two named individuals
(Sapna, 42, Ludhiana; Srikanth, 28, Bangalore) with identical demographic
detail, presented as equal peers with no primary/secondary hierarchy marker.
Each gets a rounded/circular photo and a short demographic bullet block,
followed by three attribute sub-headers — DIY Pattern, Motivation,
Occasion — that run full-width and are shared across both columns rather
than duplicated per person, each introduced by a bold centered red label
with a small icon and a horizontal dotted rule. The pair always follows an
aggregate "DIY Consumer Profile" evidence panel and a 2x2 target-group
matrix on the same slide, which ground the segment before the two named
faces are introduced.

## When to use / when not

Use when: two named, photographed individuals answer an identical short
attribute template and should read as equal representatives of one segment,
following an aggregate profile panel that establishes the segment first.

When not to use: one persona should visually outrank the other (chosen vs.
supporting) — see `photo-primary-secondary-pair`. Also not for illustrated
or non-photographic avatars — see `icon-avatar-persona-grid`.

## Section composition

Required in both contributing observations: `deck-navigation-tab`,
`evidence-block` (aggregate consumer-profile panel), `framework-diagram-zone`
(TG matrix), and `persona-card` (the twin real-photo pair with shared
attribute rows). One observation (canvas-2020-2) additionally carries a
lower customer-journey band (`phase-row` + `workstream-lane` x2 +
a second `framework-diagram-zone` for a loyalty loop) not present in the
other member; the other (canvas-2020-3) additionally carries `logo-strip`,
`supporting-rationale`, and `source-footnote-strip`. Neither extra set is
treated as required.

Order: nav strip, then aggregate profile + TG matrix (left), in parallel
with the two photo columns (right) read left-to-right, then down through
the three shared attribute rows.

## Synthesis decisions

- **THIN EVIDENCE — near-duplicate content risk.** Both contributing
  observations profile the exact same two named individuals with identical
  demographic detail (Sapna/Srikanth), from two different source decks
  (`src.marketing-asian-paints-canvas-2020-2` and
  `src.marketing-asian-paints-canvas-2020-3`) that are both "Asian Paints
  Canvas 2020" submissions. This strongly suggests either the same team
  represented twice in the corpus under different source suffixes, or two
  teams reusing a near-identical persona brief — either way, the two
  "sources" likely do not represent independent design corroboration.
  Confidence is set to 0.60 (below the rubric's already-conservative
  single-source ceiling) rather than treated as genuine 2-source evidence,
  and this concern is flagged for the orchestrator to resolve (e.g. via a
  hash/content check against the near-duplicate precedent already noted for
  Publicis sources in CLAUDE.md).
- **OPEN — extraction granularity differs.** canvas-2020-2 records the pair
  as one persona-card section; canvas-2020-3 records it as two. Both
  describe the same visual unit; not treated as a design disagreement.
- **OPEN — lower customer-journey band attested once only** (canvas-2020-2);
  not required.

## Source gallery

- src.marketing-asian-paints-canvas-2020-2, p.3 — DIY Consumer Profile +
  Sapna/Srikanth photo pair (top half) + customer-journey lanes (bottom
  half).
- src.marketing-asian-paints-canvas-2020-3, p.4 — DIY Consumer Profile + TG
  Matrix (left) + Sapna/Srikanth photo pair with shared attribute rows
  (right). Render-verified.
