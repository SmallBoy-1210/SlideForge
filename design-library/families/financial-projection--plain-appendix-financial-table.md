---
block_schemas:
- blk.numeric-data-table.001
- blk.section-header-chip.001
spec_id: spec.financial-projection.plain-appendix-financial-table.001
spec_name: Financial Projection — Plain Appendix Financial Table
slide_archetype: financial-projection
design_family: plain-appendix-financial-table
source_references:
- source_id: src.others-redefine
  pages:
  - 9
  note: Single 3-column itemized cost table with a bolded total row; nav-strip present
    but title/table carry no brand color.
- source_id: src.test6
  pages:
  - 14
  note: Formerly spec.financial-projection.plain-worked-example.001 (deprecated draft).
    Plain lookup table + a small thin-ruled formula/constants box, no dashed cards,
    no icon.
confidence: 0.68
status: review-required
visual_summary: 'A deliberately low-color, low-ornament financial table treatment:
  a plain black title (no banner, chip, or icon) sits over a single, unadorned data
  table (or a table plus a small thin-ruled reference box), with minimal or no header-row
  color. Distinguished from the branded `native-table-financial-model` family by the
  near-total absence of brand chrome — this register signals backup/appendix content
  rather than a front-matter argument.

  '
use_cases:
- Backup or appendix-style financial slide whose entire content is one plain, itemized
  table (cost breakdown, lookup table) with a benchmark or formula rationale alongside
- A worked-example or single-calculation slide following a branded financial-model
  slide, providing the low-density detail an annex-reference-tag points to
canvas:
  aspect_ratio: '16:9'
  grid: Top-band plain title; one or two simple table/box zones filling the remaining
    canvas with generous unused whitespace
  margins: Sparse — no card framing, no dashed borders, minimal color beyond a light
    header-row tint on at most one table
layout_zones:
- zone_id: title
  position: top-band
  section_id: sec-title
- zone_id: primary-table
  position: center or left-third
  section_id: sec-primary-table
- zone_id: reference-box
  position: right-third (when present)
  section_id: sec-reference-box
reading_flow: 'Title, then top-to-bottom down the table rows to a bolded total/summary
  row; a small reference box (formula, constants, or benchmark rationale), when present,
  is read alongside or just after the table.

  '
color_palette:
  background: '#FFFFFF'
  text: '#000000'
  header_tint: 'at most one light tint (e.g. #DCE6F1 pale blue, or plain grey #EDEDED)
    on a single table''s header row; several instances use no color at all'
typography:
  body: Plain default sans-serif; minimal bold, reserved for header and total rows
    only
iconography: None
chart_patterns: []
section_archetypes:
- section_id: sec-title
  section_name: Plain slide title
  section_archetype: slide-title
  parent_slide_archetype: financial-projection
  relative_position: top-band
  section_purpose: Label the backup/appendix content in plain black text with no color
    or icon treatment
  expected_content_type: short plain-text heading
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-primary-table
  section_name: Plain itemized table
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: center or left-third
  section_purpose: Carry the slide's entire quantitative content as a single plain
    table
  expected_content_type: 2-3 column table, alternating light/white or all-white rows,
    bolded total row
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-reference-box
  section_name: Formula / benchmark reference box
  section_archetype: assumption-note
  parent_slide_archetype: financial-projection
  relative_position: right-third
  section_purpose: State the formula, constants, or benchmark rationale generating
    the table's values
  expected_content_type: small thin-ruled box, no dashed border, no icon
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: unique
content_fit_rules:
- Fits a single formula-derived lookup table or itemized cost/benchmark table — low
  content volume, minimal-effort register, appendix placement
- Best paired with an annex-reference-tag on a front-matter financial-model slide
  that points here
replication_rules:
- Plain black title with no banner, chip, or icon — the primary signal distinguishing
  this family from the branded native-table-financial-model treatment
- At most one light header-row tint; no dashed borders anywhere on the slide
flexible_rules:
- Table row count and the presence of a reference/formula box both flex with content
  volume
anti_patterns:
- Do not apply a deck's branded chip/card/icon system to this family — its defining
  trait is the deliberate absence of that chrome
- Do not add a chart; this family is table-only by definition, same boundary as its
  branded sibling
downstream_generation_notes: 'Thin cluster: only 2 corroborating decks (src.others-redefine,
  src.test6), each contributing a single observation. Confidence held at 0.68 (review-required)
  rather than lifted to the ≥0.70 usable threshold, despite each individual observation''s
  higher classification confidence, because two decks is a minimal basis for a distinct
  family versus treating this as the low end of the native-table-financial-model spectrum
  — flagged as an OPEN question below rather than resolved. Absorbs the former single-source
  draft spec.financial-projection.plain-worked-example.001 (src.test6, p014).

  '
token_overrides:
  header_tint_others_redefine: '#EDEDED (light grey)'
  header_tint_test6: '#DCE6F1 (pale blue)'
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

A plain black title with no banner, chip, or icon sits top-band. Below it, a single
unadorned table (2-3 columns, ~10-12 rows, at most one light header-row tint) carries the
slide's entire content, ending in a bolded total or summary row. One observed instance adds a
small thin-ruled box beside the table stating the formula/constants that generate its values.
Generous whitespace fills any remaining canvas — the opposite register from the corpus's
branded, chip-and-card financial pages.

## When to use / when not

Use for backup/appendix financial content — a single itemized cost table, or a worked
formula/lookup-table example — where minimal design effort is a deliberate signal that this
is supporting detail, not the deck's argument. Do not use for a front-matter or standalone
financial-model slide; both contributing sources sit in appendix-adjacent deck positions.

## Section composition

Required, in observed order: plain title (slide-title) → single itemized table
(evidence-block). Optional: a small formula/benchmark reference box (assumption-note). Both
observations mark all present sections `required`, reflecting each source's own low section
count rather than corroborated frequency.

## Synthesis decisions

- **Thin evidence (OPEN):** Only 2 observations, from 2 different decks (src.others-redefine
  p009, src.test6 p014) — a stronger basis than a true single-source spec, but still thin.
  Confidence set to 0.68 (below the 0.70 usable threshold) and status held at
  `review-required` rather than promoted, per this task's instruction to make thin evidence
  loud rather than rounding up.
- **OPEN — is this a distinct family or the low end of a spectrum?** src.test6's own
  family_hints note its lookup table's light-blue header shading is "slightly more 'branded'
  than the fully plain black-gridline tables" seen on its own sibling appendix pages (p006,
  p007, p012), suggesting a *design-care spectrum* within appendix content rather than one
  uniform "plain" family. This draft keeps the two observations clustered together (both share
  plain title + single table + no dashed cards/icons) but flags the boundary against
  `native-table-financial-model` as a judgment call, not a bright line — orchestrator should
  confirm whether merging is more appropriate given only 2 supporting decks.
- **Consolidation note:** absorbs the former single-source draft
  `spec.financial-projection.plain-worked-example.001` (src.test6, p014); its content is
  otherwise unchanged, now paired with a second corroborating deck.

## Source gallery

- src.others-redefine, page 9 (obs.others-redefine.p009) — "Estimated Cost of Each Component
  Required for Digitization" plain 3-column cost table with a bold double-ruled total row.
- src.test6, page 14 (obs.test6.p014) — "Premium Calculation" plain lookup table + formula/
  constants box.
