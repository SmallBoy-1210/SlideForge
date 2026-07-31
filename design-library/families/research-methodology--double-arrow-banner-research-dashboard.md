---
spec_id: spec.research-methodology.double-arrow-banner-research-dashboard.001
spec_name: Double-Arrow Banner Secondary/Primary Research Dashboard
slide_archetype: research-methodology
design_family: double-arrow-banner-research-dashboard
source_references:
- source_id: src.marketing-asian-paints-canvas-2020-2
  pages:
  - 2
  note: obs.marketing-asian-paints-canvas-2020-2.p002 — a single slide combining BOTH
    secondary-research (market-scope table, 2x2 adoption matrix) and primary-research
    (consumer/customer insight bullets, each paired with a lavender purple-quote-mark
    quote box) content under one 5-chevron red/gold deck-nav, closed by a pie/donut
    chart cluster and a methodology-disclosure footnote (n=247 survey, 3+2 interviews,
    2 FGDs of 8).
- source_id: src.marketing-asian-paints-canvas-2020-3
  pages:
  - 2
  - 3
  note: 'obs.marketing-asian-paints-canvas-2020-3.p002 ("Secondary Research Insights")
    and .p003 ("Primary Research Insights") — the SAME chassis (red/gold chevron nav
    + light-blue double-headed-arrow banner + lavender quote boxes) split across two
    matched sibling slides instead of combined onto one: p002 pairs a market table
    with 2 quote boxes and a 2x2 framework matrix (no charts); p003 pairs insight
    bullets with 3 donut/pie charts (no quotes). Identical footnote text verbatim
    on both pages.'
confidence: 0.65
status: review-required
visual_summary: 'A red/gold chevron deck-navigation strip tops every member, with
  the current section(s) gold-highlighted. Directly beneath it, a light-blue double-headed-arrow
  banner shape (visually distinct from the single-direction nav chevrons) either states
  the slide''s specific sub-label ("Secondary Research Insights" / "Primary Research
  Insights") or is absent when secondary and primary content share one combined slide.
  Research findings are organized as bulleted evidence columns, each optionally paired
  with an attributed verbatim quote in a lavender rounded box carrying an oversized
  purple quote-mark glyph. Pie/donut charts cluster in the lower band to quantify
  behavioral/demographic splits. A single-line italic-blue source footnote, reused
  verbatim across sibling pages, discloses exact sample sizes (survey n, interview
  counts, FGD structure) at the bottom of every member.

  '
use_cases:
- Disclosing both desk (secondary) and fieldwork (primary) research on a slide or
  matched slide-pair, with quotes humanizing the desk/survey findings.
- Case-competition decks that want a consistent, reusable 'Research/Insights' section
  chassis spanning 1-2 slides, closed by an explicit methodology footnote.
canvas:
  aspect_ratio: '16:9'
  margins: Standard deck margins; three research columns separated by thin dashed
    vertical rules.
layout_zones:
- zone_id: zone-nav
  position: top-band
  approx_size: full-width, thin band
  section_id: sec-nav
- zone_id: zone-banner
  position: top-band, below nav
  approx_size: full-width, thin band
  section_id: sec-banner
- zone_id: zone-evidence-columns
  position: center, 2-3 columns
  approx_size: ~70-100% width x ~50% height
  section_id: sec-evidence-columns
- zone_id: zone-charts
  position: bottom-band
  approx_size: full-width x ~25% height
  section_id: sec-charts
- zone_id: zone-footnote
  position: bottom-strip
  approx_size: full-width, thin band
  section_id: sec-footnote
reading_flow: 'Nav chevron, then (if present) the double-arrow sub-label banner, then
  left-to-right across the research columns (secondary research; primary consumer
  insight; primary customer/trade insight), each column read top-to-bottom (bullets
  then quote, where present), then down into the chart cluster, then the source footnote.

  '
color_palette:
  primary_red: '#C0272D / #C0202D (nav chevron, banner accents)'
  gold_highlight: '#F2A900 / #F2B705 (current-step chevron highlight)'
  arrow_banner_blue: '#9FD8EE / #A9DDF3 (double-headed-arrow sub-label banner)'
  quote_fill: '#E8DFF5 / #C9C3E8 (lavender quote-box fill, purple quote-mark glyph)'
  footnote_navy: '#1F3864 (italic footnote text)'
typography:
  body: Sans-serif throughout; bold black sub-headings per evidence column; bold italic
    text inside lavender quote boxes; small bold-italic-blue footnote line.
iconography: Small flat decorative glyphs inside donut-chart centers (e.g. a birthday-cake
  icon); large solid-purple decorative quotation-mark glyphs are the only other icon-like
  element.
chart_patterns:
- multiple pie/donut charts, flat saturated wedge colors, percentage labels
- one chart uses a funnel-shaped 'zoom' connector from a summary wedge into an expanded
  detail donut
- one 2x2 axis-labeled quadrant framework matrix (not a data chart)
section_archetypes:
- section_id: sec-nav
  section_name: Five-section deck navigation chevron
  section_archetype: deck-navigation-tab
  parent_slide_archetype: research-methodology
  relative_position: top-band
  section_purpose: Orients the reader within the deck's fixed 5-section flow, gold-highlighting
    the current section(s).
  expected_content_type: 5 chevron labels (Research, Insights, Product Mix, Marketing
    Strategy, Market Landscape)
  visual_priority: 4
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-banner
  section_name: Double-headed-arrow sub-label banner
  section_archetype: key-message-banner
  parent_slide_archetype: research-methodology
  relative_position: top-band, below nav
  section_purpose: Labels the slide's content as secondary (desk) or primary (fieldwork)
    research when the two are split across sibling slides.
  expected_content_type: short italic bold sentence inside a light-blue double-headed-arrow
    shape
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - 'OPEN: present (as key-message-banner) in both canvas-2020-3 pages but ABSENT
    from canvas-2020-2''s single combined-content page per that record''s own sections
    array — not present whenever secondary and primary content are merged onto one
    slide instead of split across two.'
- section_id: sec-evidence-columns
  section_name: Research evidence columns
  section_archetype: evidence-block
  parent_slide_archetype: research-methodology
  relative_position: center
  section_purpose: Presents desk-research and/or fieldwork findings as labeled bullet
    columns, sometimes paired with a 2x2 framework matrix.
  expected_content_type: bold sub-heading + 3-6 bullet findings referencing percentages/demographic
    segments, optionally a linked framework-diagram-zone
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  linked_block_schema_ids:
  - blk.ruled-comparison-table.001
  - blk.two-by-two-matrix.001
  section_specific_rules:
  - '2-3 columns depending on whether secondary and primary research share the slide
    (3 columns: secondary / primary-consumer / primary-customer) or are split across
    sibling slides (2 columns each).'
  - 'Render-verified 2026-07-29 across all 3 member pages. The secondary-research
    column''s "Indian DIY Market Scope" / "Market Insights" table (India vs USA,
    criteria left: Market Size, Largest segment, Competition Landscape, Adoption
    Barriers, Key Global Sectors, Growth Rate; zebra-tinted data cells of mostly
    descriptive fragments, not a figure grid) is present on both p002 pages
    (marketing-asian-paints-canvas-2020-2 and -2020-3) and matches
    blk.ruled-comparison-table.001, not numeric-data-table — the cells compare
    qualitative descriptions ("Building Materials", "Import of DIY goods,
    fragmentation") across 2 entities, with only 2 of 6 rows carrying pure figures.
    The same secondary-research column also nests a 2x2 conceptual quadrant
    ("Cost of Faulty choice" x "Labor availability" -> Pure DIY / Semi DIY / Semi
    DIY / No DIY), present on both p002 pages, matching blk.two-by-two-matrix.001''s
    conceptual variant — confirming the section''s own "optionally a linked
    framework-diagram-zone" expected-content note. The primary-research columns
    ("Current consumer Insights on DIY", "DIY Home Décor Customer" — present on
    all 3 pages) are plain unbordered bullet paragraphs with no per-item icon,
    fill, or divider: this is the section''s own base bulleted-findings content,
    not a separate block — it does not match insight-card (no border/fill),
    icon-label-list (no per-item marker, prose-length bullets not parallel
    short-label rows), or either table block.'
- section_id: sec-quotes
  section_name: Attributed verbatim quote boxes
  section_archetype: quote-block
  parent_slide_archetype: research-methodology
  relative_position: beneath each evidence column
  section_purpose: Adds a verbatim voice-of-customer or voice-of-trade data point
    corroborating the adjacent evidence column.
  expected_content_type: bold italic quote in a lavender rounded box with an oversized
    purple quote-mark glyph and a right-aligned or plain attribution line
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: repeated-variable
  section_specific_rules:
  - 'OPEN: present (2x) on canvas-2020-2 p002 and canvas-2020-3 p002, ABSENT on canvas-2020-3
    p003 (which uses 3 charts in its place instead) — quotes and charts are not both
    present on every member; treat as a fork, not a fixed co-occurrence.'
- section_id: sec-charts
  section_name: Pie/donut chart cluster
  section_archetype: chart-zone
  parent_slide_archetype: research-methodology
  relative_position: bottom-band
  section_purpose: Quantifies behavioral, demographic, or motivational splits underpinning
    the evidence columns above.
  expected_content_type: 2-3 pie/donut charts with percentage labels, one occasionally
    paired with a funnel-shaped zoom-in to a detail donut
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  section_specific_rules:
  - 'OPEN: present (2x) on canvas-2020-2 p002 and (3x) on canvas-2020-3 p003, ABSENT
    on canvas-2020-3 p002 — mirrors the quote-block fork above; charts and quotes
    trade off rather than co-occurring.'
- section_id: sec-footnote
  section_name: Research methodology and sourcing footnote
  section_archetype: source-footnote-strip
  parent_slide_archetype: research-methodology
  relative_position: bottom-strip
  section_purpose: Discloses the exact research methodology and sample sizes underpinning
    every claim on the slide.
  expected_content_type: 'small bold-italic-blue single line: report name(s), survey
    n-size, interview counts, FGD structure'
  visual_priority: 5
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Text is verbatim-identical across sibling pages within the same deck, confirming
    the footnote is authored once per deck section, not per slide.
block_schemas:
- blk.chart-zone.001
- blk.chevron-nav-strip.001
- blk.ruled-comparison-table.001
- blk.two-by-two-matrix.001
content_fit_rules:
- Fits a deck section that must disclose both desk and fieldwork research provenance,
  whether compressed onto one slide or split across a matched sibling pair.
- Assumes the deck maintains one fixed 5-step chevron nav across every content slide.
replication_rules:
- Keep the red/gold chevron nav with gold-for-current highlighting on every member.
- Keep the lavender quote-box + oversized purple quote-mark glyph convention wherever
  a verbatim quote appears.
- Reuse the exact same source-footnote text verbatim across every sibling page in
  the same deck section.
flexible_rules:
- Whether secondary and primary research share one slide or split across two is content-driven,
  not fixed by this family.
- The double-headed-arrow sub-label banner is present only when content is split across
  sibling slides — absent on combined single-slide members.
- Quote-block and chart-zone presence trade off — never confirmed co-occurring on
  the same member in this evidence set.
anti_patterns:
- Do not assume every member has both quotes AND charts — the evidence shows these
  as alternatives, not a fixed pairing.
- Do not drop the verbatim-identical footnote text across sibling pages — both contributing
  multi-page members preserve it exactly.
downstream_generation_notes: 'Generation should treat the secondary/primary research
  content split (one slide vs. two) as a page-budget decision driven by content volume,
  not a fixed rule — but should preserve the chevron-nav + footnote chassis regardless
  of that choice.

  '
token_overrides:
  note: Red/gold/light-blue/lavender palette is specific to the "Asian Paints Canvas
    2020" competition template, shared by two different team submissions within the
    same competition year (see Synthesis decisions for the near-duplicate-template
    caveat) — do not promote to shared-tokens without a third, unrelated-competition
    source.
block_link_basis: 'auto-linked on 1:1 section->block mappings (link_blocks.py) for
  chart-zone and chevron-nav-strip. sec-evidence-columns render-verified 2026-07-29
  across all 3 member pages (marketing-asian-paints-canvas-2020-2 p002,
  marketing-asian-paints-canvas-2020-3 p002 and p003) — see that section''s
  section_specific_rules. Note all 3 pages come from two teams'' submissions to the
  same competition template (already flagged in this spec''s thin-evidence caveat);
  the ruled-comparison-table and two-by-two-matrix links are corroborated on 2 of
  those 3 pages, both from the same "Market Insights" module reused across the
  template, not two independent design voices — treat this link as consistent with,
  not independent additional support beyond, the family''s existing single-template
  confidence ceiling.'
---

## Visual description

Three observations from two different "Asian Paints Canvas 2020" team
submissions share one chassis: a red/gold 5-step chevron deck-nav, a
light-blue double-headed-arrow sub-label banner (when secondary/primary
content is split across sibling slides), lavender rounded quote boxes with
an oversized purple quote-mark glyph, and pie/donut chart clusters
quantifying demographic/behavioral splits. One member (canvas-2020-2 p002)
compresses both secondary and primary research onto a single slide, using
both quotes AND charts; the other member's two pages (canvas-2020-3 p002,
p003) split the same content across a matched sibling pair, with p002
carrying two quotes and no charts, and p003 carrying three charts and no
quotes. Every member closes with a verbatim-identical, methodology-
disclosing source footnote (survey n-size, interview counts, FGD
structure).

## When to use / when not

Use when: a deck section must disclose desk and fieldwork research
provenance with quote-humanized evidence and chart-quantified findings,
under a persistent chevron-nav chassis, whether compressed onto one slide
or split across a matched sibling pair.

When not to use: the deck wants a chip-header modular grammar with a
heavier mix of chart types and word clouds — see
`chip-header-chart-cocktail-dashboard`. Not for a single-page, pure-tabular
methodology disclosure with no quotes or charts at all (compare the
existing single-source spec `badge-table-dashboard`, or the unclustered
`isb-analytics-strategy` observation noted in this synthesis run's report).

## Section composition

Required across all 3 members: `deck-navigation-tab`, `evidence-block`
(2-3 research columns), `source-footnote-strip`. `key-message-banner`
(the double-arrow sub-label) is required only on the two split-slide
members, absent on the combined single-slide member. `quote-block` and
`chart-zone` are both optional and mutually exclusive in this evidence set
(never observed together on the same member). `logo-strip` is attested on
both canvas-2020-3 pages but absent from canvas-2020-2's page.

Order: nav chevron, then (if present) the sub-label banner, then the
evidence columns left-to-right, then the quote or chart band, then the
footnote.

## Synthesis decisions

- **OPEN — quote-block and chart-zone appear to be alternatives, not a
  fixed pairing.** Every member in this cluster has either quotes (2x) or
  charts (2-3x), never both. This is recorded as a genuine fork rather
  than resolved into "always both" or "always one."
- **OPEN — the double-arrow sub-label banner (key-message-banner) is
  present only on 2 of 3 members.** canvas-2020-2 p002's own sections
  array has no key-message-banner even though it visually combines what
  the sibling deck splits into two separately-labeled pages — recorded as
  a genuine structural difference (single combined slide vs. matched
  labeled pair), not an extraction inconsistency to silently correct.
- **THIN EVIDENCE — same-competition-year template risk.** All 3
  observations come from two different teams' submissions to the same
  "Asian Paints Canvas 2020" competition, which plausibly share a
  sponsor-provided template skeleton rather than representing two fully
  independent design choices. Confidence set to 0.65 (below usable
  threshold) rather than the higher end of the "2+ consistent sources"
  band, to reflect this template-sharing risk; flagged for the
  orchestrator alongside the near-duplicate concerns already raised in
  this run's customer-persona families from sibling sources in the same
  competition year.

## Source gallery

- src.marketing-asian-paints-canvas-2020-2, p.2 — combined secondary +
  primary research, 2 quotes, pie/donut chart pair, no double-arrow
  banner section extracted.
- src.marketing-asian-paints-canvas-2020-3, p.2 — "Secondary Research
  Insights," market table + 2x2 matrix + 2 quotes, no charts.
- src.marketing-asian-paints-canvas-2020-3, p.3 — "Primary Research
  Insights," insight bullets + 3 donut/pie charts, no quotes.
