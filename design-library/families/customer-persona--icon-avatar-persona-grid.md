---
spec_id: spec.customer-persona.icon-avatar-persona-grid.001
spec_name: Icon/Illustrated-Avatar Persona Grid
slide_archetype: customer-persona
design_family: icon-avatar-persona-grid
source_references:
- source_id: src.marketing-asian-paints-canvas-2020
  pages:
  - 3
  note: obs.marketing-asian-paints-canvas-2020.p003 — 2x2 grid, cartoon avatars (Varun/Priyanka/Disha/Akshay),
    colored rounded-rect cards, name+age header, 2 bullet traits, no quote.
- source_id: src.marketing-asian-paints-canvas-2021
  pages:
  - 6
  note: obs.marketing-asian-paints-canvas-2021.p006 — 3-across row, flat colored circular
    avatar icons (Simran/Raj/Dharam), 4 labeled attribute rows (Demographics/DIY Pattern/Motivation/Occasion),
    no quote.
- source_id: src.marketing-asian-paints-canvas-2024
  pages:
  - 6
  note: obs.marketing-asian-paints-canvas-2024.p006 — 3x2 grid (6 personas), cartoon
    avatar themed to role, colored column header bars, attributed quote per card.
- source_id: src.prod-analytics-big-basket-now-2024
  pages:
  - 3
  note: obs.prod-analytics-big-basket-now-2024.p003 — 4-across row, flat multi-color
    illustration avatar, one card boxed red as priority-persona marker, no quote.
- source_id: src.marketing-rebel-foods
  pages:
  - 6
  note: obs.marketing-rebel-foods.p006 — 2x2 grid, line-art thematic icon in place
    of avatar, Goals/Behaviour/Preference labeled rows, no quote.
- source_id: src.strategy-lodha
  pages:
  - 6
  note: obs.strategy-lodha.p006 — 2x2 grid, flat full-color vector icon avatar (person
    + accessory prop), 2-3 sentence description, no quote.
- source_id: src.strategy-mmt-young-turks
  pages:
  - 3
  - 4
  note: obs.strategy-mmt-young-turks.p003 (2x2 grid, customer personas) and .p004
    (5-row stack, property-owner personas, buildings instead of people) — same deck,
    same black-line-illustration + Goals/Behaviour/Preference template reused for
    two different populations.
- source_id: src.prod-analytics-winzo-boss-2024
  pages:
  - 3
  note: obs.prod-analytics-winzo-boss-2024.p003 — 4-across row, illustrated avatar
    with an attached speech-bubble quote, Pain Point/Motivation labeled rows.
- source_id: src.marketing-colgate-transcend-2025
  pages:
  - 3
  note: obs.marketing-colgate-transcend-2025.p003 — 3-across row, circular avatar
    icon + italic quote, Goals/Habits & Triggers/Barriers rows, representative-product
    thumbnail footer.
- source_id: src.prod-analytics-publicis-sapient-prod-spotlight
  pages:
  - 6
  note: obs.prod-analytics-publicis-sapient-prod-spotlight.p006 — 3-across row, illustrated
    full-body portrait + tagline, Pain-points/Needs & Expectations teal sub-panels.
- source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
  pages:
  - 4
  note: obs.prod-analytics-product-decipher-iim-sambalpur-2024.p004 — 7-row full-width
    stack, square icon-collage avatar, fixed 3-bullet attributes (Age&Occupation/Interests/Shopping
    Behavior), one row emphasis-bordered.
- source_id: src.marketing-asian-paints-canvas-round-2
  pages:
  - 4
  note: obs.marketing-asian-paints-canvas-round-2.p004 — render-verified 2x2 grid,
    cartoon avatars (Varun/Priyanka/Tanya/Akshay) in distinct colored bands (orange/gold/purple/blue),
    name+age header, 3 plain bullets (not row-labeled) with the last bolded as a decision-style
    tag, no quote; paired with a channel-journey candidate:journey-stage-matrix rather
    than a framework-diagram-zone.
- source_id: src.strategy-binance
  pages:
  - 5
  note: obs.strategy-binance.p005 — 3-across row, flat cartoon role-icon avatar (shopkeeper/graduate/tech-employee)
    standing in for a portrait, italic quote, 2 attribute lines, plus 3 numbered strategy-action
    rows per persona — richer/more prescriptive attribute block than the family's
    typical Goals/Behaviour triad.
confidence: 0.78
status: usable
visual_summary: 'The dominant customer-persona treatment across the corpus: a repeated
  card or row unit built from an illustrated/iconographic avatar (cartoon portrait,
  flat-color circular icon, line-art figure, role icon, or icon-collage — never a
  real photograph) paired with a name/short descriptor header and 2-5 attribute lines,
  most often as labeled rows (commonly Goals/Behaviour/Preference or a content-specific
  equivalent such as Pain Point/Motivation or DIY Pattern/Motivation/Occasion) but
  occasionally as plain unlabeled bullets with the final bullet bolded as a decision-style
  tag. A verbatim quote or tagline is attached to roughly a third of observed cards,
  either as an italic line or a speech-bubble; one contributing card extends this
  into a 3-item numbered strategy/action list beneath the quote. The unit repeats
  a fixed count of times (2 to 7 observed) arranged as a grid, a single row, or a
  full-width stack — this repeat geometry is deck-specific and not part of the fixed
  anatomy.

  '
use_cases:
- Introducing 2-7 named target-customer or target-employee segments with a consistent,
  template-driven attribute structure (Goals/Behaviour/Preference or an equivalent
  triad).
- Case-competition decks that want a lightweight, non-photographic persona treatment
  (cartoon, icon, or line-art avatar) either because no real photography was collected
  or as a deliberate house style.
canvas:
  aspect_ratio: '16:9'
  margins: Standard deck margins; persona units are evenly gridded/rowed with consistent
    gutters regardless of count.
layout_zones:
- zone_id: zone-title
  position: top-band
  approx_size: full-width, thin band
  section_id: sec-slide-title
- zone_id: zone-persona-units
  position: center (grid, row, or full-width stack — geometry varies, see Synthesis
    decisions)
  approx_size: 60-100% of body height depending on whether a journey/framework zone
    shares the slide
  section_id: sec-persona-grid
- zone_id: zone-secondary-context
  position: bottom-band or paired-column (optional)
  approx_size: 0-40% of body height
  section_id: sec-secondary-context
reading_flow: 'Title first, then the persona units read left-to-right within each
  row and top-to-bottom across rows (grid/row variants) or straight top-to-bottom
  (stack variant); any paired journey/framework/quote zone is read after the persona
  units, either below or beside them.

  '
color_palette:
  note: 'No shared cross-deck color values — each contributing deck uses its own accent
    palette for card fills/borders (observed: orange/olive/purple/blue per-card tinting,
    red/gold banner systems, teal sub-panels, purple column headers, gold persona-chip
    headers). Treat any specific hex as a family-level override, not a shared token.

    '
typography:
  body: Sans-serif throughout in every contributing observation; bold for persona
    name and attribute-row labels, regular weight for supporting bullet text, italic
    reserved for the optional quote/tagline.
iconography: 'Avatar rendering is the family''s defining, and most variable, element:
  cartoon/illustrated portrait (full- or half-body), flat-color circular icon/silhouette,
  black-line-art figure, a composed square icon-collage, or a role/occupation icon
  (shopkeeper, graduate, tech employee) — five distinct renderings observed, never
  a real photograph (see the separate real-photo families in this archetype for that
  treatment). Attribute rows are sometimes icon-prefixed (a small thematic glyph per
  labeled row).

  '
chart_patterns: []
section_archetypes:
- section_id: sec-slide-title
  section_name: Persona-section topic banner
  section_archetype: slide-title
  parent_slide_archetype: customer-persona
  relative_position: top-band
  section_purpose: Names the slide's topic (e.g. 'User Personas', 'Consumer Persona')
    without a claim sentence.
  expected_content_type: short topic headline, plain or on a colored banner
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-persona-grid
  section_name: Icon/illustrated-avatar persona units
  section_archetype: persona-card
  parent_slide_archetype: customer-persona
  relative_position: center (grid/row/stack)
  section_purpose: Profiles each named or archetypal customer/employee segment with
    a consistent illustrated-avatar-plus-attributes anatomy.
  expected_content_type: avatar (cartoon/icon/line-art/collage/role-icon) + name/short
    descriptor + 2-5 attribute lines (labeled rows or plain bullets), optionally a
    quote/tagline and/or a numbered action list, repeated 2-7 times
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids: []
  section_specific_rules:
  - 'OPEN: repeat geometry varies by deck — 2x2 grid (canvas-2020, rebel-foods, lodha,
    mmt p003, canvas-round-2), 3x2 grid (canvas-2024), 3-across row (canvas-2021 p006,
    colgate, publicis-sapient, binance), 4-across row (big-basket, winzo-boss-2024),
    5-row stack (mmt p004), 7-row stack (product-decipher) — not averaged into one
    geometry, see Synthesis decisions.'
  - Quote/tagline is present on roughly a third of contributing cards (canvas-2024,
    winzo-boss-2024, colgate, publicis-sapient, binance) and absent on the rest —
    treat as an optional card element, not a fixed anatomy part.
  - Attribute-line format is usually labeled rows (Goals/Behaviour/Preference-style)
    but is plain unlabeled bullets with a bolded final decision-style tag in canvas-round-2
    — OPEN, see Synthesis decisions.
  - binance p005 adds a 3-item numbered strategy/action list beneath the quote — the
    richest attribute block observed in this family and not attested elsewhere; treat
    as an optional extension, not required anatomy.
  - One contributing observation (big-basket-now-2024) marks a single card with a
    red priority-emphasis border; this hierarchy marker is not present elsewhere in
    this cluster.
- section_id: sec-secondary-context
  section_name: Paired journey / segmentation / quote context
  section_archetype: framework-diagram-zone
  parent_slide_archetype: customer-persona
  relative_position: bottom-band or paired column
  section_purpose: In most contributing observations, the persona grid is paired on
    the same slide (or immediately adjacent slide) with a customer-journey flow and/or
    a segmentation framework diagram that the personas ground.
  expected_content_type: 'varies: chevron/lane journey flow, channel x moment journey
    matrix, 2x2 or tree segmentation diagram, or supporting quote/insight cards'
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  section_specific_rules:
  - 'Highly variable zone: observed as a framework-diagram-zone, a phase-row/workstream-lane/implementation-step,
    a quote-block, or candidate:journey-stage-matrix. Recorded as framework-diagram-zone
    (the most frequent and most general); all four are accepted variants and retrieval
    should not treat a mismatch here as a defect.'
block_schemas:
- blk.persona-card.001
content_fit_rules:
- Fits 2-7 named or archetypal segments where each needs the same short attribute
  triad/quad (e.g. Goals/Behaviour/Preference) rather than free-form prose.
- Best suited to teams without real customer photography, or as a deliberate lighter-weight/illustrated
  house style.
replication_rules:
- 'Keep the avatar + name/descriptor + attribute-line anatomy fixed: whichever avatar
  rendering is chosen (cartoon/icon/line-art/collage/role-icon), it must not be a
  real photograph — that shifts the slide into this archetype''s real-photo families
  instead.'
- Attribute-row labels may be renamed to match content (Goals/Behaviour/Preference,
  Pain Point/Motivation, DIY Pattern/Motivation/Occasion, etc.) but the count stays
  small (2-5) and each row keeps a short bold label, OR the whole block may drop labels
  entirely in favor of plain bullets with the final bullet bolded as a takeaway (canvas-round-2
  variant).
flexible_rules:
- Repeat geometry (grid vs. row vs. stack) flexes with persona count and deck convention
  — not prescribed by this family.
- Verbatim quote/tagline is optional; roughly a third of observed cards carry one.
- A single-card priority/emphasis marker (colored border) is attested once (big-basket-now-2024)
  but not required.
- A paired journey/segmentation zone is common but not universal — treat as a strong
  recurring pattern, not a hard requirement; its own section_archetype may be a novel
  candidate (e.g. candidate:journey-stage-matrix) rather than the more common framework-diagram-zone/phase-row.
- A trailing numbered strategy/action list is attested once (binance) as an optional
  extension of the card, not required anatomy.
anti_patterns:
- Do not substitute a real photograph for the avatar — that is a materially different
  register belonging to this archetype's photo-based families (see photo-twin-persona-shared-attributes,
  photo-primary-secondary-pair, photo-quote-research-dashboard).
- Do not force all attribute rows into exactly one label set (e.g. always 'Goals/Behaviour/Preference')
  — the labels are content-driven and vary legitimately across contributing decks,
  and some decks drop labels entirely.
downstream_generation_notes: 'This is the flagship, best-corroborated persona-card
  treatment in the corpus (14 observations / 13 decks) and the primary evidence source
  for seeding a general-purpose persona-card block schema: anatomy = avatar (photo/illustration/icon/collage/role-icon)
  + name + optional quote/tagline + 2-5 attribute lines (labeled rows or plain bullets),
  with an optional single-card hierarchy marker and an optional trailing numbered
  action list. Generation should treat repeat count, geometry, and attribute-line
  format (labeled vs. plain-bulleted) as content-driven parameters, not fixed values.

  '
token_overrides:
  note: No shared palette — each contributing deck supplies its own accent colors
    for card fills/headers; do not promote any single hex value from this family to
    shared-tokens.
---

## Visual description

Across 14 observations spanning 13 different decks, the same underlying
persona unit recurs: an illustrated or iconographic avatar (never a real
photograph) sits above or beside a bold name/short descriptor line, followed
by 2-5 short attribute lines — most often labeled rows (Goals/Behaviour/
Preference and close variants recur most often), occasionally plain
unlabeled bullets with the final bullet bolded as a decision-style tag. The
unit repeats a fixed number of times — observed counts range from 2 to 7 —
arranged as a 2x2 or 3x2 grid, a 3-across or 4-across row, or a full-width
vertical stack. About a third of the observed cards add a verbatim quote or
tagline, rendered as italic text or a speech bubble; one card (binance)
extends this further with a 3-item numbered strategy/action list. Surrounding
context varies (deck-nav strips, topic banners, occasional priority-emphasis
borders, or a channel x moment journey matrix), but the persona-unit anatomy
itself — avatar, name, attribute lines — is the stable, cross-deck signature.

## When to use / when not

Use when: introducing several named or archetypal segments that share one
short attribute template, and the deck's persona content does not rely on
real customer photography (illustrated/iconographic register is either a
deliberate house style or the only art asset available).

When not to use: the deck has real persona photographs available and wants
to lead with them — see this archetype's photo-based families instead
(`photo-twin-persona-shared-attributes`, `photo-primary-secondary-pair`,
`photo-quote-research-dashboard`, and the two existing single-source specs
`dashed-outline-persona-dashboard` / `infographic-persona-quadrant`).

## Section composition

Required: `slide-title` (topic banner) and `persona-card` (the repeated
avatar+attribute unit, 2-7 instances). Optional and frequently co-occurring:
a customer-journey flow (`phase-row`/`workstream-lane`/`implementation-step`/
`candidate:journey-stage-matrix`) and/or a segmentation
`framework-diagram-zone`, either on the same slide or its immediate
neighbor — attested in 9 of the 14 contributing observations.

Order: title first, then the persona units (left-to-right, top-to-bottom, or
straight top-to-bottom for the stack variant), then any paired
journey/segmentation/quote content.

## Synthesis decisions

- **OPEN — repeat geometry is not one shape.** Contributing observations use
  five distinct arrangements (2x2 grid, 3x2 grid, 3-across row, 4-across
  row, 5-row stack, 7-row stack) for what is otherwise the same card
  anatomy. This is recorded as an attested range, not averaged into a single
  "typical" grid — a target case should pick geometry by persona count, not
  by this family prescribing one.
- **Quote/tagline presence is a genuine fork, not resolved.** 5 of 14 cards
  (canvas-2024, winzo-boss-2024, colgate-transcend-2025,
  publicis-sapient-prod-spotlight p006, binance) carry a quote or tagline;
  the other 9 do not. Kept as an optional element rather than forcing one
  reading.
- **OPEN — attribute-line format forks between labeled rows and plain
  bullets.** Every member except `marketing-asian-paints-canvas-round-2`
  uses named row labels (Goals/Behaviour/Preference or an equivalent);
  canvas-round-2's cards use 3 plain unlabeled bullets with only the final
  one bolded as a takeaway. Render-verified 2026 (p004.png): confirmed
  cartoon avatars in 4 distinct colored bands (orange/gold/purple/blue), no
  row labels present. Kept as a documented fork, not normalized to "always
  labeled."
- **Single-card priority marker is thin (n=1).** Only big-basket-now-2024
  marks one persona with a red emphasis border; not treated as a required
  or even common family feature.
- **binance's numbered strategy-list extension is thin (n=1).** No other
  contributing card carries a trailing 3-item numbered action list; recorded
  as an optional extension rather than folded into the required anatomy.
- Confidence held at 0.78 (usable) after adding 2 new members
  (canvas-round-2, binance): the added corroboration (now 14 observations /
  13 decks) is offset by the added internal heterogeneity (attribute-line
  format fork, numbered-list extension), so the net movement is roughly
  zero — see the confidence rubric's guidance to weigh both directions
  rather than only counting new sources.

## Source gallery

- src.marketing-asian-paints-canvas-2020, p.3 — 2x2 cartoon-avatar grid.
- src.marketing-asian-paints-canvas-2021, p.6 — 3-across icon-avatar row, 4 attribute rows.
- src.marketing-asian-paints-canvas-2024, p.6 — 3x2 cartoon-avatar grid with quote.
- src.prod-analytics-big-basket-now-2024, p.3 — 4-across illustration-avatar row, priority marker.
- src.marketing-rebel-foods, p.6 — 2x2 line-art-icon grid.
- src.strategy-lodha, p.6 — 2x2 flat-vector-icon grid.
- src.strategy-mmt-young-turks, pp.3-4 — 2x2 grid (customers) and 5-row stack (owners), same template.
- src.prod-analytics-winzo-boss-2024, p.3 — 4-across illustrated-avatar row with speech-bubble quote.
- src.marketing-colgate-transcend-2025, p.3 — 3-across icon-avatar row with quote and product thumbnail.
- src.prod-analytics-publicis-sapient-prod-spotlight, p.6 — 3-across illustrated-portrait row with tagline.
- src.prod-analytics-product-decipher-iim-sambalpur-2024, p.4 — 7-row icon-collage stack.
- src.marketing-asian-paints-canvas-round-2, p.4 — render-verified 2x2 cartoon-avatar grid, plain-bulleted attributes, paired with a channel-journey matrix.
- src.strategy-binance, p.5 — 3-across role-icon-avatar row with quote and numbered strategy list.
