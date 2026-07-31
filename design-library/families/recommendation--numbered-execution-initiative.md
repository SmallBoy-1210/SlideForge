---
spec_id: spec.recommendation.numbered-execution-initiative.001
spec_name: Numbered Execution Initiative
slide_archetype: recommendation
design_family: numbered-execution-initiative
source_references:
- source_id: src.marketing-p-g-peakathon
  pages:
  - 3
  - 5
  - 6
  note: 'Single-source spec (all 3 pages from src.marketing-p-g-peakathon). Own family_hints
    on all three pages explicitly state: ''identical numbered-execution-section template
    reused across all four initiative deep-dive slides in this deck (this page and
    p004-p006)'' -- implying a 4th sibling page (p004) exists in the deck but was
    not classified into this archetype''s record set. Internally highly consistent
    across the 3 members that ARE in this set: identical slide-title + key-message-banner
    + benefits-panel + numbered gray-header-band/orange-badge execution row + chart(s)
    + risk-mitigation-box + source-footnote-strip skeleton on every page, varying
    only in the specific execution-step content and count (3 steps on p003, 3 on p005,
    3 on p006, though which zone gets which step type varies).'
confidence: 0.69
status: review-required
visual_summary: 'A single-initiative deep-dive template: a bare topic-label slide-title
  plus a one-sentence key-message-banner value proposition, a full-width light-gray
  "benefits checklist" panel (icon + 3 check-marked outcomes), then a 3-column-to-2-row
  grid of numbered execution zones -- each headed by a light-gray band with a bold
  orange circular numeral -- mixing implementation-step, chart-zone (cost breakdown),
  and evidence-block (target-list table) content depending on what the specific step
  needs, closed by a risk-mitigation-box ("Challenges") zone and a tiny hyperlinked
  source-footnote-strip. All 3 members reuse the identical numbered-header-band device
  and navy/gold/gray palette.

  '
use_cases:
- A deck that walks through several concrete initiatives one at a time, each getting
  its own deep-dive page with the same numbered-execution skeleton.
canvas:
  aspect_ratio: '16:9'
  grid: Top header (logo strip + title + claim), full-width benefits banner, then
    a 3-column numbered execution row, then a 2-column numbered execution row, then
    a footer source line.
  margins: Thin header logos flank the title; footer source line sits bottom-strip.
layout_zones:
- zone_id: zone-header
  position: top-band
  approx_size: full-width, ~15%
  section_id: sec-slide-title
- zone_id: zone-claim
  position: top-band
  approx_size: full-width, ~8%
  section_id: sec-key-message
- zone_id: zone-benefits
  position: upper-band
  approx_size: full-width, ~8%
  section_id: sec-benefits-panel
- zone_id: zone-execution-row-1
  position: center (3-col row)
  approx_size: full-width, ~35%
  section_id: sec-execution-steps
- zone_id: zone-execution-row-2
  position: bottom-band (2-col row)
  approx_size: full-width, ~30%
  section_id: sec-execution-steps
- zone_id: zone-footer
  position: bottom-strip
  approx_size: full-width, thin
  section_id: sec-source-footnote
reading_flow: 'Top-down through header/claim/benefits banner, then left-to-right across
  the numbered 3-column execution row, then left-to-right across the numbered 2-column
  row beneath it, finishing at the footnote.

  '
color_palette:
  navy_header: '#14284f navy (headers, numeral text)'
  gold_badge: '#f2a900 gold/orange (circular number badges)'
  gray_band: '#e8e8e8 light gray (section header bands)'
  pale_blue_map: '#dbe6f0 pale blue (map/table background accents)'
  green_accent: '#4caf50 green (naturals/eco-themed icon accents on one page -- a
    deliberate one-off deviation from the deck''s core navy/gold palette)'
typography:
  header: Bold navy sans-serif slide-title; italic-bold key-message-banner sentence;
    bold navy all-caps for each numbered section header band.
  body: Regular sans-serif bullets; bold navy for execution-step headers.
iconography: Flat navy mountain/flag icon for the benefits banner; circular orange
  numeral badges (1-5) for execution steps; small line icons (comb, star, price tag,
  box) for challenge/risk columns; native map-pin markers on location-selection steps.
chart_patterns:
- 100%-stacked horizontal bar chart with inline percentage labels for cost breakdown
- Donut/ring chart with a bold central total figure and radiating category labels,
  sometimes doubled side-by-side for two related cost comparisons
- Single-series horizontal ranked bar chart (0-100% axis) for survey/trigger evidence
section_archetypes:
- section_id: sec-slide-title
  section_name: Initiative name title
  section_archetype: slide-title
  parent_slide_archetype: recommendation
  relative_position: top-band
  section_purpose: Names the specific initiative being detailed on this page.
  expected_content_type: short bold headline, bare topic label
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-key-message
  section_name: Initiative one-line description
  section_archetype: key-message-banner
  parent_slide_archetype: recommendation
  relative_position: top-band
  section_purpose: States the initiative's value proposition as a full descriptive
    claim sentence.
  expected_content_type: one-sentence bold-highlighted description
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-benefits-panel
  section_name: Benefits checklist banner
  section_archetype: recommendation-panel
  parent_slide_archetype: recommendation
  relative_position: upper-band
  section_purpose: States the recommended initiative's key benefits as the boxed statement
    backing the recommendation.
  expected_content_type: icon + 3 short check-marked outcome phrases
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-execution-steps
  section_name: Numbered execution zones
  section_archetype: implementation-step
  parent_slide_archetype: recommendation
  relative_position: 3-column row, then 2-column row beneath
  section_purpose: Walks through the initiative's concrete execution in 5 numbered
    zones (location/design/engagement/financials/challenges, content-dependent).
  expected_content_type: gray header band + bold orange numeral, then mixed bullet/photo/chart/table
    content per zone
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids: []
  section_specific_rules:
  - 'Zone content type varies per step: bullets+map, photo+bullets, bullets+benchmark-callout,
    chart-zone (cost), evidence-block (target list). The numbered gray-band+orange-badge
    header device is the one constant.'
- section_id: sec-challenges
  section_name: Challenges / risk zone
  section_archetype: risk-mitigation-box
  parent_slide_archetype: recommendation
  relative_position: bottom-band
  section_purpose: Names operational risks, sometimes with paired mitigations, sometimes
    mitigation folded into the risk bullet.
  expected_content_type: bulleted challenge statements, or paired challenge/solution
    columns
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-source-footnote
  section_name: Source citation line
  section_archetype: source-footnote-strip
  parent_slide_archetype: recommendation
  relative_position: bottom-strip
  section_purpose: Cites external sources used to justify the recommendation.
  expected_content_type: tiny hyperlinked text line
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.insight-card.001
- blk.staged-sequence-row.001
content_fit_rules:
- Fits initiatives that decompose cleanly into ~4-5 numbered execution facets (location/design/engagement/finance/risk),
  each with distinct content types.
- Benefits banner fits exactly 3 short check-marked outcome phrases in all 3 observed
  members.
replication_rules:
- Gray-header-band + bold-orange-circular-numeral device is the family's one non-negotiable
  signature, applied identically to every execution step across all 3 members.
- Slide-title (bare topic label) + key-message-banner (full claim sentence) + benefits-panel
  is the fixed opening triad on every member.
flexible_rules:
- Execution-zone content type (map, photo, chart, table) flexes per initiative; the
  numbered header device does not.
- Row layout (3-col then 2-col vs. other splits) may flex with content volume, though
  only one split pattern is observed here.
anti_patterns:
- Do not drop the orange-numeral/gray-band header device even when execution-zone
  content type changes -- it is the one constant identifying this family versus argument-chassis.
- Do not assume this template generalizes beyond single-source evidence -- only one
  deck exhibits it in this corpus.
downstream_generation_notes: 'This is a strong candidate for promotion if a second
  deck exhibiting the same numbered-header-band skeleton is found; until then, treat
  as deck-specific.

  '
token_overrides:
  note: Navy/gold/gray palette and orange circular-numeral badges are src.marketing-p-g-peakathon's
    own P&G-style brand system. High internal consistency (identical across all 3
    members) but scoped to this single deck/brand until corroborated elsewhere.
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

Each page opens with a bare topic-label slide-title (the initiative's name) and a
full-sentence key-message-banner beneath it, then a full-width light-gray "benefits"
banner with a leading icon and 3 check-marked outcome phrases. The body below is a
numbered sequence of execution zones -- 3 across the top row, 2 across the bottom row --
each headed by a light-gray band carrying a bold orange circular numeral and a bold navy
title. Zone content is whatever the specific execution step needs: a bulleted list with a
pinned map, a circular photo with bullets, a dashed-border external-benchmark callout, a
100%-stacked cost bar chart, a donut cost chart (sometimes doubled), or a small
outlet/footfall table. The sequence always ends with a "Challenges" risk-mitigation zone
and a tiny hyperlinked source-footnote-strip.

## When to use / when not

Use when: a deck walks through several discrete initiatives one at a time, each needing
the identical numbered-execution skeleton regardless of what specific content each numbered
zone carries.

Do not use for a single dominant recommendation argued through variable evidence (that is
`argument-chassis`) or for parallel matched option panels (that is `multi-panel-grid`).

## Section composition

Required on all 3 members: slide-title, key-message-banner, benefits-panel
(recommendation-panel), numbered execution-step row(s), challenges (risk-mitigation-box).

Optional: source-footnote-strip (present on all 3, but marked optional per schema
convention since it is a citation, not argument content).

Order: slide-title -> key-message-banner -> benefits-panel -> numbered execution zones
(3-col row, then 2-col row) -> challenges -> source-footnote-strip.

## Synthesis decisions

- **Note, not a conflict:** all 3 members' own `family_hints` state this template is
  "reused across all four initiative deep-dive slides in this deck (this page and
  p004-p006)," implying a 4th sibling page (p004) exists in the source deck. It is not
  present in this archetype's 79-observation record set (it may have been classified to a
  different primary archetype, e.g. `implementation`, or excluded upstream) -- flagged for
  the orchestrator to check if a 4th corroborating member should be pulled in.
- No internal conflicts found among the 3 members on file -- unusually clean single-source
  agreement (all 3 confidences = 0.80, identical skeleton, only content varies).
- Confidence set to 0.69 (single-source cap per rubric): despite the strong internal
  consistency, all 3 observations are from one deck (`src.marketing-p-g-peakathon`), so the
  rubric's single-source ceiling applies regardless of internal agreement. `status:
  review-required`.

## Source gallery

- `src.marketing-p-g-peakathon` p.3 -- "Pop-up Hair Care Cafés" initiative.
- `src.marketing-p-g-peakathon` p.5 -- "Salon Partnerships" initiative.
- `src.marketing-p-g-peakathon` p.6 -- "Naturals Aisle and Vending Machine" initiative.
