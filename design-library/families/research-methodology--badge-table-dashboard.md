---
spec_id: spec.research-methodology.badge-table-dashboard.001
spec_name: Research Methodology — Badge & Table Evidence Dashboard
slide_archetype: research-methodology
design_family: badge-table-dashboard
source_references:
- source_id: src.test4
  pages:
  - 3
  note: obs.test4.p003 — dense two-column research-methodology dashboard combining
    primary-research sample sizes, headline confidence stats, a respondent quote,
    a competitor benchmarking table, a secondary-research panel, and a 3-persona synthesis
    row, all under yellow rounded-banner section labels. This is the spec's ONLY contributing
    observation.
confidence: 0.6
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A very dense, fully-branded modular dashboard that proves out a research
  methodology by stacking multiple evidence types on one slide: a numbered sample-size
  list, ring-badge percentage stats, a respondent verbatim quote, a zebra-striped
  competitor benchmark table, a secondary-research panel, and a closing row of 3 persona
  cards. No native charts appear anywhere — all data is communicated through tables,
  numbered badges, and ring-outline stat callouts. Yellow rounded-banner section labels
  (PRIMARY RESEARCH / SECONDARY RESEARCH / COMPETITION BENCHMARKING) organize the
  page; a thin orange footer strip carries competition branding.

  '
use_cases:
- Synthesizing primary research (focus groups/interviews/surveys), secondary research,
  and a competitive benchmark into one 'evidence backbone' slide that also ends in
  target-persona output.
- Case-competition decks that want to show research rigor (sample sizes, confidence
  stats) without relying on native chart objects.
canvas:
  aspect_ratio: '16:9'
  margins: Consistent ~16-24px outer margins on content slides; content organized
    into a tight, bordered modular grid with little breathing room between boxes.
layout_zones:
- zone_id: zone-primary-methods
  position: top-left
  approx_size: ~25% width x ~30% height
  section_id: sec-primary-research-methods
- zone_id: zone-primary-stats
  position: top-left (right of the methods list)
  approx_size: ~20% width x ~30% height
  section_id: sec-primary-research-stats
- zone_id: zone-quote
  position: top-left (below the stat pair)
  approx_size: ~45% width x ~10% height
  section_id: sec-research-quote
- zone_id: zone-benchmark-table
  position: top-right
  approx_size: ~50% width x ~40% height
  section_id: sec-competitor-benchmark-table
- zone_id: zone-secondary-research
  position: center-left
  approx_size: ~50% width x ~20% height
  section_id: sec-secondary-research
- zone_id: zone-persona-row
  position: bottom-strip (full-width)
  approx_size: 100% width x ~30% height
  section_id: sec-persona-row
- zone_id: zone-footer
  position: bottom-strip
  approx_size: 100% width x ~4% height
  section_id: sec-footer-branding
reading_flow: 'Left-to-right across the top row (primary-research evidence -> benchmark
  table), down to the secondary-research band, then left-to-right across the three
  persona cards, with a thin footer lockup last.

  '
color_palette:
  background: '#FFFFFF white content background'
  section_banner: '#FFC220 yellow rounded-banner section labels (bold caps text)'
  heading_table: '#16357A navy table header rows / heading text'
  table_stripe: '#DCE6FA light-blue zebra-striped table rows'
  footer: '#F2662A orange full-width footer strip'
typography:
  body: Regular-weight sans body text; bold navy/black stat numerals; bold caps for
    yellow section banners; italic for the pull-quote.
iconography: 'Ring-outline percentage badges; flat colorful line icons (target, shopping
  cart, social-platform glyphs) for persona attribute rows; small company/app logos
  used as competitor-table row identifiers instead of text names; numbered blue-circle
  badges preceding each primary-research method-count item.

  '
chart_patterns:
- No native chart objects — data is communicated entirely via tables and ring-badge
  stat callouts.
section_archetypes:
- section_id: sec-primary-research-methods
  section_name: Primary research sample-size list
  section_archetype: evidence-block
  parent_slide_archetype: research-methodology
  relative_position: top-left
  section_purpose: Establishes the credibility/scale of the primary research behind
    the findings.
  expected_content_type: 'icon + number list: method type (focus groups, interviews,
    survey) x respondent count'
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 3 methods listed, each preceded by a numbered blue-circle badge.
  - Sits directly beneath the yellow 'PRIMARY RESEARCH' section banner.
- section_id: sec-primary-research-stats
  section_name: Primary research confidence stats
  section_archetype: stat-cluster
  parent_slide_archetype: research-methodology
  relative_position: top-left (right of the sample-size list)
  section_purpose: Surfaces the two headline percentages that justify the research
    problem.
  expected_content_type: 2 ring-badge percentage stats with 1-line captions
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-research-quote
  section_name: Respondent verbatim quote
  section_archetype: quote-block
  parent_slide_archetype: research-methodology
  relative_position: top-left (beneath the stat pair)
  section_purpose: Humanizes the stat findings with a direct customer voice.
  expected_content_type: 1-sentence quotation + name/age/city attribution
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-competitor-benchmark-table
  section_name: Competition benchmarking matrix
  section_archetype: evidence-block
  parent_slide_archetype: research-methodology
  relative_position: top-right
  section_purpose: Benchmarks competitor strategies across key commerce levers to
    frame the market gap.
  expected_content_type: 5-row x 4-column table, company logo per row, strategy text
    per cell
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Navy header row, zebra-striped body rows.
  - Each row identified by a small company/app logo icon rather than a text name.
- section_id: sec-secondary-research
  section_name: Secondary research data panel
  section_archetype: evidence-block
  parent_slide_archetype: research-methodology
  relative_position: center-left (below the primary-research zone)
  section_purpose: Backs the primary findings with third-party/secondary statistics.
  expected_content_type: small pre/post-pandemic comparison table + 2 ring-badge stats
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-persona-row
  section_name: Target group persona trio
  section_archetype: persona-card
  parent_slide_archetype: research-methodology
  relative_position: bottom-strip (full-width)
  section_purpose: Synthesizes the research into three actionable target-user personas.
  expected_content_type: photo + name/age/role header + Goals/Challenges/Shopping-habits
    icon-labeled bullet groups
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Exactly 3 personas, each using the same 4-subhead icon rail.
  - Third persona drops the checkmark bullet glyph used by the other two in favor
    of plain bullets — a minor template inconsistency observed within this single
    source (see Synthesis decisions).
- section_id: sec-footer-branding
  section_name: Deck footer lockup
  section_archetype: logo-strip
  parent_slide_archetype: research-methodology
  relative_position: bottom-strip
  section_purpose: Persistent deck/competition branding.
  expected_content_type: competition + sponsor logo lockup on an accent-colored bar
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.persona-card.001
- blk.ruled-comparison-table.001
- blk.stat-ring-badge.001
content_fit_rules:
- Fits research-methodology content that needs to combine primary research (sample
  sizes + stats + quote), secondary/third-party research, a competitive benchmark,
  and a persona synthesis on a single very-dense slide.
- Assumes no native chart objects will be used — all quantitative evidence is expressed
  as tables, numbered badges, or ring-outline stat callouts.
- Assumes exactly 3 target personas close the slide as the synthesis output of the
  research.
replication_rules:
- Keep the yellow rounded-banner section-label convention for every major zone (PRIMARY
  RESEARCH / SECONDARY RESEARCH / COMPETITION BENCHMARKING).
- Keep navy bold table headers with light-blue zebra striping for any tabular evidence.
- Keep ring-outline percentage badges as the stat-callout unit rather than switching
  to native chart shapes.
- Keep the persona row as a full-width closing band with a shared 4-subhead icon rail
  across all persona cards.
flexible_rules:
- The respondent-quote block is optional — it adds a humanizing layer but is not load-bearing
  for the evidence argument.
- The footer branding lockup is competition-specific chrome and may be swapped or
  dropped without affecting the family's identity.
- Minor per-persona bullet-glyph inconsistency (checkmark vs plain bullet) is tolerable
  but not prescribed — treat as an implementation slip to correct, not a deliberate
  variant.
anti_patterns:
- Do not introduce native bar/pie/line chart objects — this family's identity is table
  + badge based, confirmed as a deliberate deck-wide choice (no charts observed anywhere
  in the source deck).
- Do not drop the yellow section-banner labels in favor of plain headings — they are
  the primary navigational device across the whole zone stack.
- Do not treat the navy/yellow/orange palette as a generalizable shared token without
  cross-deck confirmation — it is flagged by the contributing source's own deck-tokens
  record as competition-organizer brand material (Flipkart WIRED), not an emergent
  design choice.
downstream_generation_notes: 'Highest-density family in this archetype''s draft set:
  expect roughly 6-7 distinct sub-zones on one slide. Generation should treat the
  persona row as a hard full-width closer and keep the evidence stack (methods ->
  stats -> quote | benchmark table) as an intact upper block; avoid compressing this
  family''s content into fewer zones, since the fixed count of sub-zones is part of
  what the single contributing observation records as consistent template structure.

  '
token_overrides:
  note: Per src.test4's deck-tokens institution_specific_flags, the entire blue/navy/yellow/orange
    palette and logo lockup are Flipkart/WIRED competition-organizer brand assets
    tied to this specific case-competition template, not an emergent team design choice
    — do not promote to shared-tokens without cross-deck confirmation from an unrelated
    source using the same palette independently.
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

A single very-dense observation (obs.test4.p003) defines this family: a
two-column research dashboard with no native charts anywhere. The top row
splits left (primary-research sample-size list + two ring-badge confidence
stats + a respondent quote) against right (a 5x4 competitor benchmarking
table with logo-identified rows). A middle band adds a secondary-research
panel (small comparison table + two more ring-badge stats). The bottom band
is a full-width row of exactly three persona cards, each built from the same
photo + name/age/role header + Goals/Challenges/Shopping-Habits icon rail. A
thin orange footer strip carries the competition/team logo lockup. Yellow
rounded-banner labels mark each major zone (PRIMARY RESEARCH / SECONDARY
RESEARCH / COMPETITION BENCHMARKING), and navy bold headers with light-blue
zebra striping style every table.

## When to use / when not

Use when a research-methodology slide needs to carry the *entire* evidence
backbone — primary research, secondary research, competitive benchmarking,
and persona synthesis — on one page, and the deck's convention avoids native
chart objects in favor of tables and ring-badge stat callouts. Do not use for
a slide that only documents a modeling/analytical process (see the chassis
family in this same archetype's draft set, `nav-tab-pill-chassis`) or for a
slide that is simply pasted third-party survey-chart output with no deck
authorship (see `native-survey-chart-grid`).

## Section composition

Required (as observed in the single contributing record): primary-research
method list (`evidence-block`), primary-research stats (`stat-cluster`),
competitor benchmark table (`evidence-block`), secondary-research panel
(`evidence-block`), and the 3-persona closing row (`persona-card`). Optional:
a respondent quote (`quote-block`) and a footer logo lockup (`logo-strip`).
Observed order: primary-research methods -> primary-research stats ->
(quote) -> [in parallel, right column] competitor benchmark table ->
secondary-research panel -> persona row -> (footer).

## Synthesis decisions

- **THIN EVIDENCE — single observation, single source.** This family is
  drawn from exactly one slide (obs.test4.p003). Per the confidence rubric,
  single-source specs are capped at 0.69; confidence is set to 0.60
  (review-required) rather than the observation's own 0.88 classification
  confidence, specifically because there is zero cross-slide or cross-deck
  corroboration for any of the section-composition or token claims above.
  Every "required" designation in this spec reflects "present in the one
  slide observed," not a confirmed cross-deck norm.
- **OPEN — internal template inconsistency, not resolved.** The
  contributing observation itself flags that the third persona card drops
  the checkmark bullet glyph used by the other two, in favor of plain
  bullets. This is preserved here as a noted inconsistency rather than
  silently normalized into "always checkmarks" or "always plain bullets."
- Note for the orchestrator: this family and the archetype's other two
  drafted families (`nav-tab-pill-chassis`, `native-survey-chart-grid`) are
  visually unrelated (different chassis, different color systems, different
  design-care levels) despite sharing a slide archetype — they were kept as
  three separate clusters per task instruction, not merged.

## Source gallery

- src.test4, page 3 (obs.test4.p003) — dense two-column primary/secondary
  research + competitor benchmark + 3-persona synthesis dashboard, Flipkart
  WIRED competition template, no native charts.
