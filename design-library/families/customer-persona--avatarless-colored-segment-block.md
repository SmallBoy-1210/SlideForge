---
spec_id: spec.customer-persona.avatarless-colored-segment-block.001
spec_name: Avatarless Colored Segment Block
slide_archetype: customer-persona
design_family: avatarless-colored-segment-block
source_references:
- source_id: src.marketing-airtelicreate
  pages:
  - 5
  note: 'obs.marketing-airtelicreate.p005 — 4 stacked behavioral-segment blocks (Loyalists/Migrants/Defectors/Freshers),
    each a solid colored header bar (color intensity darkest-to-lightest encoding
    segment value) over a "Motivations to Switch" bullet list, paired 1:1 with a dotted-border
    "Next Steps for Orbi-tel" action box. No avatar, photo, or icon represents any
    segment. Companion content: a concentric ring/arc size-legend diagram (left) and
    2 TAM/SAM/SOM revenue pyramids (right). Render-verified (p005.png): confirmed
    no portrait of any kind.'
- source_id: src.marketing-colgate-transcend-2025
  pages:
  - 4
  note: obs.marketing-colgate-transcend-2025.p004 — 3 stacked solid-color revenue-tier
    blocks (Hedonic/Premium, Enhanced Utility, Basic Utility), block height roughly
    proportional to each tier's revenue share, one-line definition + revenue/sales
    % pair. No avatar. Paired 1:1 with product-package photos (center) and a "how
    to premiumize" recommendation-box column (right) whose box count also decreases
    per tier.
confidence: 0.6
status: review-required
visual_summary: 'A named segment/tier is represented purely by a solid-colored block
  (a header bar or a proportionally-sized rectangle) carrying a label and 1-3 short
  descriptor lines — with no avatar, icon, or photograph standing in for a person
  at all. Each colored block is paired 1:1 with a distinct companion column that translates
  the segment into an action or supporting asset (a dotted "next steps" box, or a
  recommendation/product column), and the block set as a whole is quantified by adjacent
  stat/diagram content (TAM/SAM/SOM pyramids, or SKU imagery).

  '
use_cases:
- Behavioral or revenue-tier segmentation where the segment itself is the unit of
  analysis (not an individual human), and pairing each segment with a directly adjacent
  action/recommendation is more useful than a portrait-style card.
- Decks that want segment intensity/priority legible from color alone (darkest = most
  valuable, or block height = revenue share) rather than from card size or badges.
canvas:
  aspect_ratio: '16:9'
  margins: Standard deck margins; segment blocks stack with minimal gutters, paired
    tightly against their companion column.
layout_zones:
- zone_id: zone-title
  position: top-band
  approx_size: full-width, thin band
  section_id: sec-title
- zone_id: zone-segment-blocks
  position: body-center, stacked vertically
  approx_size: ~35-50% width
  section_id: sec-segment-blocks
- zone_id: zone-companion-column
  position: adjacent to each block (left or right)
  approx_size: ~25-40% width
  section_id: sec-companion-column
- zone_id: zone-quantification
  position: remaining third of canvas
  approx_size: ~20-30% width
  section_id: sec-quantification
reading_flow: 'Title, then down through the stacked segment blocks top-to-bottom,
  each read alongside its paired companion content before moving to the next block;
  a quantification zone (pyramids or SKU imagery) is read as supporting context, not
  in strict sequence.

  '
color_palette:
  note: 'No shared cross-deck color values. airtelicreate uses a dark-red (~#6B2026)
    to pale-pink (~#F0B9BC) gradient across the 4 header bars, darkest = highest-value
    segment; colgate-transcend-2025 uses a single deep maroon/red for all 3 tier blocks,
    differentiated by height rather than hue. Treat any specific hex as family-level,
    not a shared token.

    '
typography:
  body: Sans-serif throughout; bold white caps on the colored segment header/block;
    regular weight for descriptor bullets; bold black lead-in phrases for standout
    claims.
iconography: None on the segment blocks themselves in either contributing observation
  — color and geometry (bar darkness, block height) carry the signal instead of icons
  or avatars.
chart_patterns:
- layered pyramid/triangle TAM-SAM-SOM diagram (airtelicreate only)
section_archetypes:
- section_id: sec-title
  section_name: Slide topic banner
  section_archetype: slide-title
  parent_slide_archetype: customer-persona
  relative_position: top-band
  section_purpose: Names the segmentation topic.
  expected_content_type: bold headline
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-segment-blocks
  section_name: Colored segment/tier blocks
  section_archetype: persona-card
  parent_slide_archetype: customer-persona
  relative_position: body-center, stacked
  section_purpose: Names and briefly describes each segment or tier using color and
    geometry alone, with no avatar.
  expected_content_type: solid-colored header bar or proportional block + segment
    name + 1-3 descriptor lines, repeated 3-4 times
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids: []
  section_specific_rules:
  - 'OPEN: color encodes different things across the two members — bar-color darkness
    encodes segment value/priority in airtelicreate; block HEIGHT (not color) encodes
    revenue share in colgate-transcend-2025, with color held constant. Not averaged
    into one convention.'
  - No portrait, icon, or avatar element of any kind — the clearest discriminator
    separating this family from every other persona-card family in this archetype.
- section_id: sec-companion-column
  section_name: Paired action/recommendation column
  section_archetype: recommendation-panel
  parent_slide_archetype: customer-persona
  relative_position: adjacent to each block
  section_purpose: Translates each segment/tier directly into an action (next steps)
    or a prescriptive recommendation, 1:1 with the block beside it.
  expected_content_type: dotted-border 'next steps' bullet box, OR a stack of bordered
    one-sentence recommendation boxes whose count scales with tier value
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Observed as either an insight-card or a recommendation-panel; recorded as recommendation-panel
    because the zone's function is prescriptive (it translates each segment into an
    action). Treat insight-card as an accepted variant.
- section_id: sec-quantification
  section_name: Supporting quantification
  section_archetype: stat-cluster
  parent_slide_archetype: customer-persona
  relative_position: remaining third of canvas
  section_purpose: Quantifies the segment set as a whole (revenue opportunity, or
    product SKUs backing each tier).
  expected_content_type: TAM/SAM/SOM pyramid pair, OR grouped product-package photography
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Observed as either a stat-cluster or an evidence-block; recorded as stat-cluster
    because the zone quantifies the segment set. Treat evidence-block as an accepted
    variant.
block_schemas:
- blk.persona-card.001
- blk.stat-ring-badge.001
content_fit_rules:
- Fits 3-4 named segments/tiers where the segment itself (not an individual person)
  is the unit of analysis, and each needs a directly adjacent action or recommendation.
- Best suited when segment priority/share should be legible from color or block size
  alone, without needing avatar iconography.
replication_rules:
- Keep each segment block avatarless — this is the family's defining anatomy, distinguishing
  it from every avatar- or photo-based persona-card family in this archetype.
- Keep each block paired 1:1 with its own companion action/recommendation content,
  not pooled into a shared list.
flexible_rules:
- Whether color-darkness or block-height carries the value/priority signal is content-driven,
  not fixed by this family.
- Companion-column content type (next-steps box vs. recommendation stack) and the
  supporting-quantification zone both flex by content — the two contributing observations
  show genuinely different choices here.
anti_patterns:
- Do not add a photo, icon, or illustrated avatar to the segment blocks — that shifts
  the design into one of this archetype's avatar- or photo-based families instead.
- Do not treat the two contributing observations' companion-column content as interchangeable
  without checking fit — one is behavioral next-steps guidance, the other is product-tier
  premiumization advice; the underlying subject matter differs even though the block
  treatment matches.
downstream_generation_notes: 'This family''s persona-card variant deliberately omits
  the avatar slot entirely; if a general persona-card block schema requires an avatar
  field, this family''s anatomy should be modeled as a distinct "avatarless" sibling
  variant rather than forcing a null/placeholder avatar into the general schema.

  '
token_overrides:
  note: No shared palette — each contributing deck supplies its own accent colors;
    do not promote any specific hex from this family to shared-tokens.
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

Two observations, from two unrelated decks (Airtel iCREATE and Colgate
Transcend), independently arrive at the same core device: a named
segment or tier is represented by a solid-colored block — a header bar in
one, a proportionally-sized rectangle in the other — with no avatar, icon,
or photograph anywhere. In `airtelicreate`, four behavioral segments
(Loyalists, Migrants, Defectors, Freshers) get header bars fading from dark
red (highest value) to pale pink/grey (lowest), each paired with a
dotted-border "next steps" action box and backed by a ring-diagram size
legend and two TAM/SAM/SOM revenue pyramids. In `colgate-transcend-2025`,
three revenue tiers (Hedonic/Premium, Enhanced Utility, Basic Utility) get
solid maroon blocks whose HEIGHT is proportional to revenue share, each
paired with grouped product-package photography and a shrinking stack of
"how to premiumize" recommendation boxes (3, then 2, then 1, as the tier
gets more commoditized).

## When to use / when not

Use when: the segment or tier itself — not an individual human — is the
unit of analysis, and each segment needs a directly adjacent action or
recommendation rather than a portrait-style profile.

When not to use: the persona needs any avatar element (photo, illustration,
icon) — see this archetype's other families instead, all of which require
some avatar rendering.

## Section composition

Required in both contributing observations: `slide-title`, `persona-card`
(avatarless segment blocks), and a paired companion column
(`insight-card`/`recommendation-panel`, always 1:1 with each block).
Optional: a supporting quantification zone (`stat-cluster` in
airtelicreate; `evidence-block` product imagery in colgate-transcend-2025).
airtelicreate additionally carries `logo-strip` x2 and
`framework-diagram-zone`; colgate-transcend-2025 additionally carries
`evidence-block` and `deck-navigation-tab`. Neither extra set is treated as
required.

Order: title, then down through the stacked blocks, each read alongside
its adjacent companion content; supporting quantification content is read
as context rather than in strict sequence.

## Synthesis decisions

- **OPEN — what the color/size encodes differs between the two members.**
  airtelicreate uses color DARKNESS across 4 hues to encode segment value;
  colgate-transcend-2025 holds color constant and uses block HEIGHT to
  encode revenue share. Recorded as two attested conventions, not merged
  into one rule.
- **OPEN — companion-column subject matter differs substantially.**
  airtelicreate's paired content is behavioral next-steps guidance for a
  telecom audience; colgate-transcend-2025's is product-tier
  premiumization advice for a CPG range. The visual treatment (solid block
  + adjacent paired action content) matches; the underlying subject does
  not — flagged per the instruction to cluster on treatment, not subject
  matter, while being explicit that this is a loose 2-member cluster.
- **THIN EVIDENCE.** Only 2 observations, 2 decks, with looser internal
  consistency than this archetype's other 2-member families (see the two
  OPEN items above). Confidence set to 0.60, review-required — genuinely
  independent sources (different companies/competitions), but the shared
  pattern is thinner than a typical 0.70-tier "2 consistent examples"
  reading.

## Source gallery

- src.marketing-airtelicreate, p.5 — 4 colored behavioral-segment header
  bars + next-steps boxes + ring diagram + TAM/SAM/SOM pyramids.
  Render-verified.
- src.marketing-colgate-transcend-2025, p.4 — 3 proportional colored
  revenue-tier blocks + product imagery + premiumization recommendation
  stacks.
