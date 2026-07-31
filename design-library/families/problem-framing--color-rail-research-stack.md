---
spec_id: spec.problem-framing.color-rail-research-stack.001
spec_name: "Color-Rail Research Stack"
slide_archetype: problem-framing
design_family: color-rail-research-stack
source_references:
  - source_id: src.test2
    pages: [2]
    note: >-
      Single-source spec — thin evidence. obs.test2.p002: three stacked
      horizontal content bands (secondary research / primary research /
      objective), each labeled by a rotated-text vertical color rail on the
      left edge, closing with a 3-card objective-translation row. Classified
      problem-framing primary / research-methodology secondary (hybrid).
      Only page in the sampled corpus classified to `problem-framing`.
confidence: 0.6
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >
  A centered grey condensed-caps headline sits at the top, undecorated by a
  color banner. Below it, three horizontal content bands are each labeled by
  a distinct vertical color rail on the left edge carrying rotated white
  text: a purple rail for "Secondary Research" (Google Trends chart + 2
  shaded citation boxes + 5 press-headline clippings), a teal rail for
  "Primary Research" (4 charts, each paired with a bolded 1-2 sentence
  takeaway), and a navy rail for "Objective" (2 labeled paragraphs + a small
  seasonality line chart, plus 3 gradient-fill chevron-connected cards
  translating the objective into concrete targeting decisions). Density is
  very high — tight dashboard-like packing with thin dashed borders
  separating the 3 bands and minimal whitespace.
use_cases:
  - "Problem-framing slides that must externally validate a problem (secondary research/press) before layering in the team's own primary research, then closing with the resulting campaign/strategy objective — all on one slide."
  - "Decks that use a left-edge vertical color-rail convention as their default way to label stacked content bands."
canvas:
  aspect_ratio: "16:9"
  margins: "Tight, dashboard-like packing; thin dashed borders separate the 3 horizontal bands; minimal whitespace margins."
layout_zones:
  - zone_id: zone-title
    position: top-band
    approx_size: "full-width, thin band"
    section_id: sec-slide-title
  - zone_id: zone-secondary-research
    position: top-band
    approx_size: "full-width band"
    section_id: sec-secondary-research
  - zone_id: zone-primary-research
    position: center
    approx_size: "full-width band"
    section_id: sec-primary-research
  - zone_id: zone-objective-text
    position: bottom-left
    approx_size: "~50% width"
    section_id: sec-objective-text
  - zone_id: zone-objective-cards
    position: bottom-right
    approx_size: "~50% width"
    section_id: sec-objective-cards
reading_flow: >
  Top headline -> left rail category labels -> left-to-right within each
  band -> top band to bottom band -> objective cards read left-to-right as a
  sequence.
color_palette:
  rail_secondary: "#8B7FC7 purple (secondary-research rail)"
  rail_primary: "#1BADA6 teal (primary-research rail / gradient cards)"
  rail_objective: "#1B3A6B navy (objective rail)"
  citation_fill: "#DCE6F5 light blue-grey citation box fill"
  chart_accent: "#F4A94C orange donut segment / stat accents"
typography:
  title: "Bold condensed grey caps sans-serif, centered, no color banner behind it"
  body: "Standard sans-serif (Calibri/Arial-like); bold used heavily inline to highlight key numbers and phrases rather than via a distinct heading font"
iconography: "None beyond chart glyphs; flat colored donut/bar chart shapes only, no illustrative icons."
chart_patterns:
  - "flat 2D donut chart with percentage labels outside the ring"
  - "horizontal/vertical bar chart with value labels on/above bars"
  - "thin-stroke line chart (Google Trends style)"
section_archetypes:
  - section_id: sec-slide-title
    section_name: "'Customer Research and Objective' headline"
    section_archetype: slide-title
    parent_slide_archetype: problem-framing
    relative_position: top-band
    section_purpose: "Names the slide's two-part content: research findings and the resulting objective."
    expected_content_type: "single-line bold caps headline"
    visual_priority: 4
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-secondary-research
    section_name: "Secondary research band"
    section_archetype: evidence-block
    parent_slide_archetype: problem-framing
    relative_position: top-band
    section_purpose: "Establishes the problem's external validity using third-party data and press coverage before primary research is introduced."
    expected_content_type: "trend chart + shaded citation text boxes + newspaper headline clippings"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.section-header-chip.001"]
    section_specific_rules:
      - "Left edge carries a purple vertical rail with rotated white text, part of a taller rail spanning both research bands."
  - section_id: sec-primary-research
    section_name: "Primary research charts band"
    section_archetype: chart-zone
    parent_slide_archetype: problem-framing
    relative_position: center
    section_purpose: "Backs the problem claim with the team's own survey data."
    expected_content_type: "2 donut charts + 2 bar charts, each with a short bolded takeaway sentence"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.section-header-chip.001"]
    section_specific_rules:
      - "Left edge carries a teal vertical rail; each chart is paired with a bold takeaway sentence rather than a caption alone — chart-plus-insight-sentence is the repeating unit."
  - section_id: sec-objective-text
    section_name: "Primary/secondary objective statement"
    section_archetype: supporting-rationale
    parent_slide_archetype: problem-framing
    relative_position: bottom-left
    section_purpose: "States the campaign objectives that follow logically from the research findings above."
    expected_content_type: "2 labeled paragraphs + small line chart"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.section-header-chip.001"]
    section_specific_rules:
      - "Left edge carries a dark navy vertical rail, matching the rail treatment of the research bands above."
  - section_id: sec-objective-cards
    section_name: "Objective-translation cards"
    section_archetype: insight-card
    parent_slide_archetype: problem-framing
    relative_position: bottom-right
    section_purpose: "Translates the objective into concrete targeting decisions."
    expected_content_type: "3 teal-gradient rounded cards, each a bold header + 2-3 line justification"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Cards connected left-to-right by white chevron/arrow shapes implying sequence, not just parallel grouping; gradient fill runs light-teal to dark-blue across the 3 cards."
block_schemas:
  - "blk.section-header-chip.001"
content_fit_rules:
  - "Fits a 3-tier evidentiary structure (external validity -> own research -> resulting objective) — needs distinct secondary and primary research content, not just one research type, to justify the 2-rail research stack."
  - "Each primary-research chart needs a short bolded takeaway sentence alongside it, not a bare caption."
replication_rules:
  - "Left-edge vertical color rail with rotated white category text is the family's defining wayfinding device, distinct per band (purple/teal/navy)."
  - "Bold-lead-in-phrase-then-regular-explanation sentence pattern must be used for body copy, per this deck's own family_hints noting it recurs across other body slides too."
  - "CAVEAT: drawn from a single primary source (n=1), and the classifier scored this slide a hybrid (problem-framing primary 0.80 / research-methodology secondary) — both the single-source cap and the hybrid signal pull confidence below the rubric's already-low single-source ceiling."
flexible_rules:
  - "Objective-translation card count (3 observed) and exact chart mix (2 donut + 2 bar observed) may flex with available research data."
  - "Color assignment per rail (purple/teal/navy) is this deck's own choice, not verified as a fixed semantic mapping — the deck's own tokens record flags several colors in this source as reused with drifting meaning slide to slide."
anti_patterns:
  - "Do not compress the secondary-research and primary-research bands into a single unlabeled band — the two-rail separation is the device that visually distinguishes 'external validity' from 'our own evidence,' which is central to the problem-framing argument."
  - "Do not drop the vertical color-rail labels in favor of a horizontal section-header bar — the rail is this family's structural signature, distinct from banner-style headers used elsewhere in the corpus."
downstream_generation_notes: >
  Because this slide is a genuine primary/secondary hybrid (problem-framing/
  research-methodology), downstream retrieval for a pure "frame the problem"
  request should treat this family as a reasonable but not ideal match, and
  flag that roughly half its content (primary-research band) reads as
  methodology evidence rather than problem framing.
token_overrides:
  note: >
    Purple/teal/navy rail palette is drawn from this source's own ad hoc,
    non-fixed accent system (per its deck-tokens funnel-palette-
    inconsistency note covering other pages in the same deck) — treat as
    family-level, not shared-token, values.
---

## Visual description

A centered grey condensed-caps headline sits at the top with no color
banner. Below, three horizontal bands are each labeled by a left-edge
vertical color rail carrying rotated white text: a purple rail for
"Secondary Research" (a Google Trends regional-interest chart, 2 shaded
citation boxes, and 5 newspaper-headline clippings), a teal rail for
"Primary Research" (4 charts — 2 donuts, 2 bars — each paired with a bolded
1-2 sentence takeaway), and a navy rail for "Objective" (2 labeled
paragraphs plus a small seasonality line chart on the left, and 3
teal-to-navy gradient cards connected by chevron arrows on the right,
translating the objective into 3 concrete targeting decisions). The whole
composition is dense and dashboard-like, with thin dashed borders separating
the 3 bands and almost no whitespace margin.

## When to use / when not

Use when: the problem needs to be validated in two evidentiary layers
(external secondary research, then the team's own primary research) before
closing with a resulting objective statement, all on one dense slide, and
the deck already uses a left-edge vertical color-rail convention for
labeling content bands.

When not to use: only one research layer is available (secondary OR
primary, not both) — the two-rail structure specifically depends on having
both to contrast.

## Section composition

Required: `slide-title`, `evidence-block` (secondary research band),
`chart-zone` (primary research band), `supporting-rationale` (objective
text). Optional: `insight-card` (objective-translation cards).

Order: title -> secondary-research band -> primary-research band ->
objective text + objective cards (side by side).

## Synthesis decisions

- No within-cluster conflicts to reconcile — single-observation cluster
  (n=1 page, n=1 source). Flagged as thin evidence instead.
- Confidence set to 0.60, below the rubric's 0.69 single-source ceiling:
  this record's own classification confidence (0.80) already reflects a
  genuine primary/secondary hybrid (problem-framing / research-methodology),
  and the confidence rubric directs an additional downward adjustment for
  single-source specs on top of that hybrid weakness. `status:
  review-required`.

## Source gallery

- `src.test2`, p.2 — problem-framing (primary and only member; hybrid,
  secondary research-methodology).
