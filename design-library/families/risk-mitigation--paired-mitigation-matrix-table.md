---
spec_id: spec.risk-mitigation.paired-mitigation-matrix-table.001
spec_name: Paired Risk/Mitigation Matrix Table
slide_archetype: risk-mitigation
design_family: paired-mitigation-matrix-table
source_references:
- source_id: src.finance-exchequer-iima-netmeds
  pages:
  - 39
  - 40
  - 41
  - 42
  - 43
  - 44
  - 45
  - 46
  note: SINGLE-DECK ONLY -- 8 observations, all from one deck's internal 8-slide risk-analysis
    sub-section (p039-046), sharing one literal template with only the named risk,
    severity colours, embedded-exhibit choice, and External/Internal tag varying page
    to page. High observation count is NOT independent corroboration; per the confidence
    rubric this is a single-source spec and capped at 0.69 regardless of internal
    consistency. Every zone/position claim below rests on one deck's own template
    repeating, not on cross-deck agreement.
confidence: 0.69
status: review-required
visual_summary: 'A persistent 7-tab deck-navigation strip sits above a full-width
  teal key-message-banner whose wording is identical across the whole 8-slide sequence
  (it names the analysis type, not the individual risk). The slide body is a single
  bordered 2-row x 5-column table: a risk-name cell, demand-side and supply-side impact-narrative
  cells, and two colour-filled severity cells (Low/Medium/High, pale-cream to amber
  to coral heat scale) make up the risk row; a mint-fill mitigation row directly beneath
  repeats the same column structure. A rotated vertical pill tag ("External" or "Internal")
  sits to the table''s left, categorising the risk. The mitigation row''s cells flex
  between plain prose, a nested sub-bullet list, or an embedded proof exhibit (a product
  screenshot, app-menu image, or FAQ card) -- the table''s height and the presence
  of an exhibit both vary page to page, but the 5-column grid itself never changes.

  '
use_cases:
- A recurring multi-slide risk-analysis section within one deck, where each slide
  argues exactly one named risk against a fixed comparison structure (demand impact
  / supply impact / severity / mitigation).
- Decks that want severity communicated purely through cell-fill colour (a mini heat-map)
  rather than a numeric score or chart.
canvas:
  aspect_ratio: '16:9'
  grid: Full-width single table body; no multi-column macro-grid -- the table IS the
    slide.
  margins: Generous internal cell padding; risk/mitigation rows separated only by
    a fill-colour change, no rule line.
layout_zones:
- zone_id: zone-nav
  position: top-band
  approx_size: full-width, thin
  section_id: sec-nav-tabs
- zone_id: zone-title-banner
  position: top-band
  approx_size: full-width, ~10% height
  section_id: sec-title
- zone_id: zone-category-pill
  position: center-left, narrow
  approx_size: ~5% width x table height, rotated text
  section_id: sec-risk-table
- zone_id: zone-risk-table
  position: center
  approx_size: ~90% width, variable height (content-driven)
  section_id: sec-risk-table
reading_flow: 'Nav strip -> title banner -> left-to-right across the table header
  row -> top-to-bottom through the risk row, then the mitigation row.

  '
color_palette:
  title_teal: '#1AA3A3 -- title band + table header teal'
  high_impact: '#E8607A -- high-impact red/coral severity fill'
  medium_impact: '#F2C230 -- medium-impact amber/gold severity fill'
  low_impact: '#FBE9A6 -- low-impact pale cream-yellow severity fill'
  mitigation_fill: '#D8F1F0 -- mitigation-row pale-mint fill'
  risk_fill: '#FFFFFF -- risk-row white fill'
typography:
  body: Sans-serif throughout; bold for the table header row and the risk name; regular
    weight for narrative cells.
iconography: None beyond occasional embedded product/app/FAQ screenshots inside a
  mitigation cell -- not a deck icon set.
chart_patterns:
- None -- severity is communicated purely through solid cell-fill colour (a mini heat-map),
  no chart or axis anywhere in this family.
section_archetypes:
- section_id: sec-nav-tabs
  section_name: Deck navigation tab strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: risk-mitigation
  relative_position: top-band
  section_purpose: Confirms deck position within the multi-slide risk-analysis section.
  expected_content_type: 7 section labels with chevron separators + 3-segment colour
    progress bar
  visual_priority: 5
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-title
  section_name: Risk-analysis title banner
  section_archetype: key-message-banner
  parent_slide_archetype: risk-mitigation
  relative_position: top-band
  section_purpose: States the topic scope of the section-level risk analysis; functions
    as the recurring header for the whole multi-slide sequence rather than a per-slide
    claim -- the individual risk name lives inside the table instead.
  expected_content_type: single-line, full-sentence topic headline, white text on
    a solid colour band
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Wording is identical across all 8 sibling slides in this deck's sequence -- confirmed
    deck furniture, not a per-slide claim.
- section_id: sec-risk-table
  section_name: Risk/mitigation matrix
  section_archetype: risk-mitigation-box
  parent_slide_archetype: risk-mitigation
  relative_position: center
  section_purpose: Presents one named risk alongside its demand-side and supply-side
    impact narratives, a colour-coded severity read, and a paired mitigation-strategy
    row.
  expected_content_type: '2-row x 5-column grid: risk name, demand-side impact text,
    supply-side impact text, two colour-coded severity cells (Low/Medium/High), then
    a mitigation row repeating the same column structure'
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - A vertical rotated pill tag (External/Internal) sits to the table's left, categorising
    the risk -- observed order across the 8-slide sequence is External, External,
    External, Internal, Internal, Internal, Internal, External, which does not track
    any obvious topical grouping (see Synthesis decisions).
  - Mitigation-row cells flex freely between plain prose, a nested sub-bullet list,
    and an embedded proof exhibit (promo banner, app-menu screenshot, FAQ card) --
    table height flexes with content rather than being fixed.
block_schemas:
- blk.chevron-nav-strip.001
- blk.insight-card.001
content_fit_rules:
- Fits exactly one named risk per slide, argued through a fixed demand-side/supply-side/severity/mitigation
  column structure -- does not fit multiple risks on one page (see risk-mitigation--matrix-anchored-card-dashboard
  for that composition instead).
- Mitigation content may be pure prose, a short sub-bulleted list, or a single embedded
  screenshot/exhibit -- all three are attested within this one deck's own sequence.
replication_rules:
- The 2-row x 5-column table structure (risk name / demand impact / supply impact
  / severity x2 / mitigation row) is the family's one fixed constant.
- Severity is communicated through cell-fill colour alone, never a numeric score or
  chart.
- The rotated category pill sits to the table's left in every instance.
flexible_rules:
- 'Table height/density flexes freely with prose length (observed: moderate density
  on the shortest instance, dense on the rest).'
- Mitigation-cell content type (prose / sub-bullets / embedded exhibit) is confirmed
  intentional variation, not a fixed per-slide rule.
anti_patterns:
- Do not treat this 8-page run as 8 independent corroborating sources -- it is one
  deck's internal template repeated, and confidence must reflect single-deck evidence
  regardless of the page count.
- Do not add a chart or numeric score to the severity cells -- the corpus convention
  here is solid-fill colour only.
downstream_generation_notes: 'No existing corpus block schema captures this exact
  2-row x 5-column shaded risk/mitigation table (the nearest analogue, blk.colored-cell-gantt.001,
  is a task x time-period shaded table for schedules, not a risk x demand/supply/severity/mitigation
  table -- a different content shape). Flagging as a possible new block candidate
  for the orchestrator rather than engineering one here.

  '
token_overrides:
  note: Teal/coral/amber/cream/mint palette is this one deck's own theme, unverified
    against any other deck's risk-mitigation treatment.
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

A 7-tab deck-navigation strip sits above a full-width teal key-message-banner
whose wording is identical across the whole 8-slide sequence. The slide body
is a single bordered 2-row x 5-column table: risk name, demand-side and
supply-side impact narratives, and two colour-filled severity cells (Low
pale-cream, Medium amber, High coral) form the risk row; a pale-mint
mitigation row beneath repeats the same column structure. A rotated
"External"/"Internal" category pill sits to the table's left. Mitigation
cells flex between plain prose, a nested sub-bullet list, or an embedded
proof exhibit (product screenshot, app-menu image, FAQ card); table height
flexes with content, from a short "moderate density" instance (p044) to
denser 8-line prose instances.

## When to use / when not

Use when a deck argues one risk per slide, in sequence, through a fixed
demand-side/supply-side/severity/mitigation comparison table -- especially
when severity should read as a heat-map colour rather than a score.

Do not use when multiple risks need to appear on one slide alongside a
dedicated positioning matrix or numbered risk-category cards (see
`risk-mitigation--matrix-anchored-card-dashboard`), or when the slide has no
mitigation content at all (see `risk-mitigation--heterogeneous-challenge-grid`).

## Section composition

Required: `deck-navigation-tab` (nav strip), `key-message-banner` (recurring
section-level title), `risk-mitigation-box` (the paired risk/mitigation
table, unique per slide).

Order: nav strip -> title banner -> table (category pill left, risk row,
mitigation row).

## Synthesis decisions

- **Thin evidence (OPEN) -- confidence capped despite n=8.** All 8
  observations come from one deck's own repeating internal template
  (`src.finance-exchequer-iima-netmeds` p039-046). Per CLAUDE.md guidance,
  "several pages per deck ... usually means one deck's internal template
  repeated, which is thin evidence wearing a high page count." Confidence is
  set to the single-source cap (0.69) rather than any page-count-driven
  boost, and `status: review-required`.
- **Not a conflict, but flagged:** the External/Internal category-tag
  sequence across the 8 slides (External x3, Internal x4, External x1) does
  not follow any topical or severity grouping visible in the content itself
  -- one member's own `family_hints` notes this explicitly. Recorded as an
  open observation, not resolved, since a single deck cannot establish
  whether the tag is assigned by some upstream classification not visible
  on the slide or is simply per-risk arbitrary.
- No genuine within-cluster disagreement on zone geometry or section
  ordering -- all 8 members share one page template near-exactly. This
  itself is the evidentiary weakness recorded above, not a strength.

## Source gallery

- `src.finance-exchequer-iima-netmeds` p.39 -- "Penguin problem" (External); embedded promo-banner exhibit.
- `src.finance-exchequer-iima-netmeds` p.40 -- "Catch-22 problem" (External); paired app-menu screenshots (content-overlap quality flag).
- `src.finance-exchequer-iima-netmeds` p.41 -- "Business stealing risk" (External); pure-prose mitigation, no exhibit.
- `src.finance-exchequer-iima-netmeds` p.42 -- "Stranding/abandonment risk" (Internal); nested sub-bullet mitigation cell.
- `src.finance-exchequer-iima-netmeds` p.43 -- "Integration risk" (Internal); embedded FAQ/policy-disclosure exhibit.
- `src.finance-exchequer-iima-netmeds` p.44 -- "Hold-up risk" (Internal); shortest/lowest-density instance in the sequence.
- `src.finance-exchequer-iima-netmeds` p.45 -- "Favouritism risk" (Internal); longest prose mitigation row.
- `src.finance-exchequer-iima-netmeds` p.46 -- "Relationship risk" (External); closes the sequence, longest single mitigation paragraph.
