---
block_schemas:
- blk.numeric-data-table.001
- blk.section-header-chip.001
spec_id: spec.financial-projection.plain-worked-example.001
spec_name: Financial Projection — Plain Worked Example
slide_archetype: financial-projection
design_family: plain-worked-example
source_references:
- source_id: src.test6
  pages:
  - 14
  note: Sole contributing observation (obs.test6.p014). Single-source draft — thin
    evidence.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A plain, low-color appendix slide walking through a single formula-derived
  calculation: a 2-column lookup table (input score -> derived value, with a bolded
  average/total row) sits beside a small boxed table of the named constants and the
  formula that generates it.

  '
use_cases:
- Backup slide demonstrating exactly how a headline unit-economics figure was derived
  from a stated formula and named constants
- Low-density annex content following a branded financial-model slide, providing the
  worked-example detail an annex-reference-tag points to
canvas:
  aspect_ratio: '16:9'
  grid: Top-band plain title; left-third lookup table; right-third formula/constants
    box
  margins: Two simple boxed/table zones side by side, generous right-side whitespace
layout_zones:
- zone_id: title
  position: top-band
  section_id: sec-title
- zone_id: lookup-table
  position: left-third
  section_id: sec-premium-lookup-table
- zone_id: formula-box
  position: right-third
  section_id: sec-formula-box
reading_flow: 'Title, then the left table (the lookup/output) is read alongside the
  right box (the formula/inputs that generate it) — roughly simultaneous left-right
  reading since the right box explains the left table''s derivation.

  '
color_palette:
  background: '#FFFFFF'
  text: '#000000'
  header_shading: '#DCE6F1-ish (light-blue header shading on the lookup table only)'
typography:
  body: Plain default sans-serif, minimal bold — only the header row and total row
  weight_contrast: low
iconography: None
chart_patterns: []
section_archetypes:
- section_id: sec-title
  section_name: Slide Title
  section_archetype: slide-title
  parent_slide_archetype: financial-projection
  relative_position: top-band
  section_purpose: Label this backup slide as the worked-formula example
  expected_content_type: Plain black centered text
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Plain appendix-family title styling — no icon, no color banner
- section_id: sec-premium-lookup-table
  section_name: Lookup Table
  section_archetype: evidence-block
  parent_slide_archetype: financial-projection
  relative_position: left-third
  section_purpose: Show the resulting output value at each input value
  expected_content_type: 2-column table, ~10 input/output row pairs plus a bolded
    average/total row
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Header row shaded light blue, otherwise plain gridlines
  - Bottom row bolded as the summary statistic
- section_id: sec-formula-box
  section_name: Formula and Constants Box
  section_archetype: assumption-note
  parent_slide_archetype: financial-projection
  relative_position: right-third
  section_purpose: State the constants and formula that generate the lookup table's
    values
  expected_content_type: 'small boxed table: named constants beside the formula statement'
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Thin-ruled box, no dashed border or icon — plain appendix styling
content_fit_rules:
- Fits a single formula-derived lookup table with its generating constants — low content
  volume, high derivation transparency
- Best paired with an annex-reference-tag on a front-matter financial-model slide
  that points here
replication_rules:
- Plain appendix title styling (no banner/icon) consistent with sibling appendix pages
- Light-blue header shading on the lookup table only; bolded total/summary row at
  the bottom
- Formula/constants box stays thin-ruled, no dashed border or icon — distinguishing
  it from the deck's branded front-matter card system
flexible_rules:
- Number of lookup rows may flex from the observed ~10
- Number of named constants may flex from the observed 2
anti_patterns:
- Do not apply the deck's branded dashed-card/icon system to this family — this deck's
  appendix pages deliberately drop that system
- Do not add charts, icons, or color beyond the single light-blue header shading —
  that would misrepresent this family's deliberately plain register
downstream_generation_notes: 'Single-source draft. Sits within the same source deck
  (src.test6) as the dashed-card-scenario-model family (obs.test6.p004) but is visually
  and structurally distinct enough (no branding, no dashed cards, plain table+box
  vs. 3-card model) to be kept as a separate family per this task''s clustering rule.

  '
token_overrides:
  competition: Kotak Life Growth Manager Challenge — House Targaryen, JBIMS (src.test6)
  header_shading: '#DCE6F1'
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

A plain black centered title sits top-band. A left-third 2-column table lists roughly ten
input/output row pairs with a bolded average/total row at the bottom, its header row
shaded light blue but otherwise plain-gridlined. A right-third box, thin-ruled with no
dashed border or icon, states the named constants and the formula that generates the
left table's values. Generous whitespace fills the remainder of the canvas.

## When to use / when not

Use for a low-density backup slide whose entire job is to show the arithmetic behind a
headline unit-economics figure quoted elsewhere in the deck — a worked example, not a
narrative or evidence-dense page. Do not use where any branding, charts, or narrative
framing is wanted; this family is deliberately the plainest, most minimal-effort register
observed for this archetype.

## Section composition

Required, in observed order: title (slide-title) → lookup table (evidence-block) →
formula/constants box (assumption-note). All three were marked `required` in the sole
observation — treat as provisional pending corroboration; note that with only three
sections and no optional elements, this is also the structurally simplest family in the
cluster.

## Synthesis decisions

- **Thin evidence (OPEN):** Drawn from exactly one observation (obs.test6.p014). Confidence
  capped at 0.69 (review-required) despite the source's own 0.80 classification confidence.
- **OPEN — within-deck styling gradient noted, not resolved:** the source record's
  `family_hints` state this slide "continues the plain appendix family (matches other
  appendix pages' title and table styling)" in the same deck, but its light-blue header
  shading is "slightly more 'branded'... rather than the fully plain black-gridline tables"
  seen elsewhere in that same deck's appendix. This suggests a spectrum of design care
  within that deck's appendix section rather than one uniform "plain" family — flagged for
  the orchestrator rather than resolved by picking one description.
- No conflicts to average — single record.
- Not merged with the `dashed-card-scenario-model` family from the same source deck
  (obs.test6.p004): despite common provenance, the card/branding/icon system present there
  is entirely absent here, which is a structural (not cosmetic) difference.

## Source gallery

- src.test6, page 14 (obs.test6.p014) — sole source. Kotak Life Growth Manager Challenge
  (House Targaryen, JBIMS) deck; "Premium Calculation" formula worked-example appendix page.
