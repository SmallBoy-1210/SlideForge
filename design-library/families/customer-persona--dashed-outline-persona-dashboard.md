---
spec_id: spec.customer-persona.dashed-outline-persona-dashboard.001
spec_name: "Dashed-Outline Persona Dashboard"
slide_archetype: customer-persona
design_family: dashed-outline-persona-dashboard
source_references:
  - source_id: src.test2
    pages: [3]
    note: >-
      Single-source spec — thin evidence. obs.test2.p003: three named consumer
      segments (Young Parents / NRI Consumers / Premier Consumers) as rounded
      black dashed-outline cards dominating the top two-thirds, paired with a
      right-column donut/bar chart stack and a bottom-strip of four matching
      dashed-outline "digital channel" columns. Same dense dashboard-infographic
      register as this deck's p002 (problem-framing) and p004-p006 per its own
      family_hints, but this is the only page in the sampled corpus classified
      to `customer-persona`.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >
  A bold grey condensed-caps centered title sits above three parallel persona
  cards, each bounded by a rounded black dashed outline rather than a filled
  card — a lighter-weight container than typical solid persona-card
  treatments. Each card stacks a lifestyle-photo strip, 2-3 bulleted
  descriptors, and a "Triggers" subsection led by a circular navy
  lightning-bolt icon, with the segment name set on a yellow
  highlighter-style text background instead of a header bar. A right-hand
  column of two donut charts plus one bar chart quantifies channel/platform
  usage, backed by a pale-yellow evidence callout. A bottom strip of four
  more dashed-outline columns (one per priority digital channel) echoes the
  persona-card container style, visually binding "who they are" to "how we
  reach them."
use_cases:
  - "Consumer-segmentation slides that must connect named target personas directly to the media/channel plan used to reach them, within one dense dashboard-style slide."
  - "Decks whose established chassis already uses dashed-outline cards as the default repeatable-content container (confirmed elsewhere in this same source's body-slide family)."
canvas:
  aspect_ratio: "16:9"
  margins: "Thin, consistent outer margins; near-zero internal breathing room — content packed edge-to-edge within dashed-outline card boundaries."
layout_zones:
  - zone_id: zone-title
    position: top-band
    approx_size: "full-width, thin band"
    section_id: sec-slide-title
  - zone_id: zone-persona-cards
    position: "top-two-thirds"
    approx_size: "~75% width, 3 equal columns"
    section_id: sec-persona-cards
  - zone_id: zone-channel-charts
    position: right-third
    approx_size: "~25% width x ~55% height"
    section_id: sec-channel-stats
  - zone_id: zone-research-callout
    position: bottom-right
    approx_size: "~25% width x ~15% height"
    section_id: sec-research-callout
  - zone_id: zone-channel-row
    position: bottom-strip
    approx_size: "full-width, 4 equal columns"
    section_id: sec-digital-channels-row
reading_flow: >
  Top headline, then left-to-right across the three persona cards, then the
  right-column charts and callout, then the bottom-strip channel columns
  left-to-right.
color_palette:
  chart_accent_1: "#F4A94C orange (donut segment / highlight fills)"
  chart_accent_2: "#1BADA6 teal (donut segment)"
  trigger_icon: "#1B3A6B navy (trigger icon / accent text)"
  callout_fill: "#FCE9A8 pale-yellow (highlight text background, research callout)"
  card_background: "#FFFFFF white"
typography:
  title: "Bold grey condensed caps, centered, no color banner behind it"
  body: "Standard sans-serif with bold spans for emphasis; segment/channel names in bold black on yellow highlight"
iconography: "Flat circular badge icon (lightning bolt) for triggers; real brand platform logos (Instagram, Facebook, YouTube, Amazon) used as literal channel markers rather than an abstract icon set."
chart_patterns:
  - "flat donut chart with outside percentage labels"
  - "simple vertical bar chart with value labels above bars"
section_archetypes:
  - section_id: sec-slide-title
    section_name: "'Consumer Segments and Communication' headline"
    section_archetype: slide-title
    parent_slide_archetype: customer-persona
    relative_position: top-band
    section_purpose: "States that the slide covers both audience segmentation and the channels used to reach each segment."
    expected_content_type: "single-line bold caps headline"
    visual_priority: 4
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-persona-cards
    section_name: "Segment persona cards"
    section_archetype: persona-card
    parent_slide_archetype: customer-persona
    relative_position: top-two-thirds
    section_purpose: "Profiles each target segment with descriptors and purchase triggers."
    expected_content_type: "photo strip + segment name + 2-3 bullet descriptors + icon-led 'Triggers' list"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.insight-card.001"]
    section_specific_rules:
      - "Rounded black dashed outline, not a filled card — a lighter-weight container than typical solid persona-card treatments (this deck's own recurring signature style, per family_hints)."
  - section_id: sec-channel-stats
    section_name: "Channel/platform usage charts"
    section_archetype: chart-zone
    parent_slide_archetype: customer-persona
    relative_position: right-third
    section_purpose: "Quantifies which platforms the target segments use, supporting the channel choices below."
    expected_content_type: "2 donut charts + 1 bar chart"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-fixed
  - section_id: sec-research-callout
    section_name: "Primary research callout box"
    section_archetype: evidence-block
    parent_slide_archetype: customer-persona
    relative_position: bottom-right
    section_purpose: "Adds a supporting research stat to justify the channel priorities."
    expected_content_type: "short highlighted stat callout, 2-3 lines"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: unique
  - section_id: sec-digital-channels-row
    section_name: "Digital Channels and Platforms row"
    section_archetype: insight-card
    parent_slide_archetype: customer-persona
    relative_position: bottom-strip
    section_purpose: "Translates segment insight into channel rationale, one column per priority channel."
    expected_content_type: "4 columns: platform logo(s) + bold channel-name label + 3-4 supporting bullets"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.insight-card.001"]
    section_specific_rules:
      - "Each column sits inside its own rounded black dashed outline, echoing the persona-card treatment above — a deliberate visual-consistency device linking segments to channels."
block_schemas:
  - "blk.insight-card.001"
content_fit_rules:
  - "Fits exactly 3 named segments and exactly 4 priority channels — the layout is built around these two fixed counts, not a flexible n."
  - "Each persona card needs room for a photo strip, 2-3 bullets, and a 1-2 item trigger list; content beyond that breaks the card's dashed-outline proportions."
replication_rules:
  - "Persona cards and channel columns must share the identical rounded-black-dashed-outline container — this shared container is the family's defining device linking the two content types."
  - "Triggers subsection always led by a circular navy lightning-bolt icon, with the 1-2 strongest triggers bolded in a distinct color."
  - "CAVEAT: drawn from a single primary source (n=1) — capped at 0.69 confidence per the confidence rubric regardless of the classifier's own 0.85 per-slide score."
flexible_rules:
  - "Chart types in the right column (donut vs. bar) may vary by what data is available; the 2-donut-plus-1-bar mix observed here is not a fixed rule."
  - "Research-callout box is optional; its pale-yellow fill is one deck's choice, not a required token value."
anti_patterns:
  - "Do not fill the persona/channel cards solidly — a solid-fill card changes the container from this family's signature lighter-weight dashed treatment to a different, heavier visual family."
  - "Do not treat this family as visually interchangeable with the market-sizing-led customer-persona treatment observed in src.test8 (see spec.customer-persona.infographic-persona-quadrant.001) — that family subordinates persona content to a market-opportunity narrative and uses an entirely different quadrant/pill chassis; the two were deliberately kept as separate families rather than merged, per the orchestrator's cross-deck conflict rule."
downstream_generation_notes: >
  The dashed-outline card is a reusable container; generation should implement
  it as an actual dashed-stroke shape (not an image), since it repeats
  identically for both the persona and channel content types.
token_overrides:
  note: >
    Chart accent colors (orange/teal) and the pale-yellow callout fill are
    drawn from this specific source's ad hoc, non-fixed accent palette (per
    the source's own deck-tokens funnel-palette-inconsistency note) — treat
    as family-level, not shared-token, values.
---

## Visual description

A bold grey condensed-caps title sits centered at the top, undecorated by any
color banner. Below it, three consumer-segment cards (Young Parents, NRI
Consumers, Premier Consumers) are bounded by a rounded black dashed outline —
lighter-weight than a filled card — each combining a lifestyle-photo strip,
2-3 bullet descriptors, and an icon-led "Triggers" subsection with the
strongest triggers bolded in green. Segment names sit on a yellow
highlighter-style text background rather than a header bar. A right-hand
column stacks two donut charts and one bar chart quantifying platform usage,
next to a pale-yellow research-callout box. A bottom strip repeats the
dashed-outline container for four digital-channel columns (Social, Display,
Video, Amazon), each a platform logo plus a bold label plus supporting
bullets — visually binding the persona content above to the channel plan
below through a shared container style.

## When to use / when not

Use when: consumer segments must be connected directly and visually to a
specific channel/media plan on the same slide, and the deck's established
container convention is a light dashed-outline card rather than a solid-fill
one.

When not to use: the deck's persona content needs to share a slide with a
market-sizing or opportunity-sizing narrative — that is a materially
different treatment (see `infographic-persona-quadrant`, drawn from a
different source, kept as a separate family below).

## Section composition

Required: `slide-title` (top), `persona-card` (3, top-two-thirds),
`insight-card`/digital-channels row (4, bottom-strip). Optional:
`chart-zone` (right column) and `evidence-block` research callout
(bottom-right).

Order: title -> persona cards (left to right) -> right-column charts and
callout -> bottom-strip channel columns (left to right).

## Synthesis decisions

- No within-cluster conflicts to reconcile — this is a single-observation
  cluster (n=1 page, n=1 source). Flagged as thin evidence instead: every
  rule above rests on one slide.
- **Cross-deck note (not a merge):** `src.test8` p002 is also classified
  `customer-persona` and also uses a dense dashboard-infographic register,
  but its persona content (a bottom-right trio) is a minor zone subordinate
  to a market-sizing/opportunity narrative, using an entirely different
  navy-circle/pill/quadrant chassis with no dashed-outline cards at all. Per
  task scope, these were kept as two separate families rather than merged
  into one cross-deck cluster — see `spec.customer-persona.infographic-
  persona-quadrant.001` and the anti_patterns entry above. This split is an
  honest reading of genuinely different treatments, not a default to
  splitting; the orchestrator may revisit if more corroborating examples of
  either treatment surface.
- Per the confidence rubric, single-source specs are capped at 0.69
  regardless of the classifier's own high per-slide confidence (0.85 here).
  Set to exactly 0.69, `status: review-required`.

## Source gallery

- `src.test2`, p.3 — customer-persona (primary and only member).
