---
block_schemas:
- blk.chart-zone.001
- blk.chevron-nav-strip.001
- blk.stat-ring-badge.001
spec_id: spec.financial-projection.unit-economics-policy-hybrid.001
spec_name: Financial Projection — Unit Economics + Policy Hybrid
slide_archetype: financial-projection
design_family: unit-economics-policy-hybrid
source_references:
- source_id: src.test1
  pages:
  - 5
  note: 'Sole contributing observation (obs.test1.p005). Single-source draft — thin
    evidence. Classifier recorded this as a confirmed hybrid: financial-projection
    primary (0.75) with recommendation as a strong secondary, held at pass-1 confidence
    because the two halves are close to equal in visual weight.

    '
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A deck-navigation-tab slide split into an upper half of unit-economics
  evidence (a daily contribution-analysis waterfall chart, space-allocation stats,
  breakeven stats, and a with/without-subsidy IRR comparison across 4 equal columns)
  and a lower half that pivots to a full-width "Policy Recommendations" banner with
  5 offset-grid recommendation tiles — financial viability framed as conditional on
  external policy levers.

  '
use_cases:
- Unit-economics slide whose headline conclusion is conditional on an external lever
  (e.g. subsidy, regulation) and therefore needs to pivot into policy/recommendation
  asks on the same slide
- Closing financial-viability slide in a deck using a 5-tab chevron navigation strip,
  where the financial case and the call-to-action must appear together
canvas:
  aspect_ratio: 16:9 widescreen
  grid: Top-band nav + headline; upper 4-column stat/chart row; bottom full-width
    offset 3-over-2 tile grid
  margins: 4 equal-width upper columns bounded by purple header bars; lower policy
    band uses a looser offset grid than a strict grid
layout_zones:
- zone_id: nav
  position: top-band
  section_id: sec-nav-tabs
- zone_id: headline
  position: top-band
  section_id: sec-key-message
- zone_id: waterfall
  position: left-third (upper half)
  section_id: sec-contribution-waterfall
- zone_id: space-stats
  position: center (upper half, col 2)
  section_id: sec-space-allocation-stats
- zone_id: space-note
  position: center (upper half, below stats)
  section_id: sec-space-allocation-note
- zone_id: breakeven
  position: center-right (upper half, col 3)
  section_id: sec-breakeven-stats
- zone_id: irr
  position: right-third (upper half, col 4)
  section_id: sec-project-irr
- zone_id: policy
  position: bottom-strip (full-width, offset 3-over-2 grid)
  section_id: sec-policy-recommendations
reading_flow: 'Nav strip -> headline -> left-to-right across the 4 upper stat/chart
  panels -> policy recommendations banner -> tiles left-to-right, top row then bottom
  row.

  '
color_palette:
  purple: '#6B2FA0 (nav strip, header bars, waterfall bars, recommendation banner)'
  green: '#3E9142 (positive IRR figure)'
  red: '#C0392B (negative IRR figure)'
  lavender: '#EDE6F7 (policy-recommendation tile background)'
  charcoal: '#231F20 (headline/body text)'
typography:
  body: Corporate sans-serif; high weight contrast — bold white section-header labels
    on purple bars, oversized numeral figures vs. regular small body labels
iconography: 'Colorful two-tone circular badge icons reserved for the 5 policy tiles
  only — a more decorative style distinct from the thin black line-icons used elsewhere
  in this deck, appearing here for the first time as this deck''s "closing-argument"
  icon treatment.

  '
chart_patterns:
- 'Waterfall/bridge bar chart: solid purple bars connected by thin step lines, value
  labels inside/above bars, no axis gridlines'
- 'Paired-scenario stat box: two boxed percentage figures with semantic green/red
  coloring for a with/without comparison'
section_archetypes:
- section_id: sec-nav-tabs
  section_name: Deck section navigation strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: financial-projection
  relative_position: top-band
  section_purpose: Show where this slide sits in the deck's narrative arc
  expected_content_type: short section-name labels in chevron segments, current one
    highlighted
  visual_priority: 4
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-key-message
  section_name: Key message headline
  section_archetype: key-message-banner
  parent_slide_archetype: financial-projection
  relative_position: top-band
  section_purpose: State the slide's single takeaway — healthy unit economics but
    subsidy-dependent viability
  expected_content_type: two-line bold claim sentence
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-contribution-waterfall
  section_name: Daily contribution waterfall chart
  section_archetype: chart-zone
  parent_slide_archetype: financial-projection
  relative_position: left-third (upper half)
  section_purpose: Show the build-up from baseline to per-unit daily contribution
  expected_content_type: 3-step waterfall/bridge bar chart with value labels
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-space-allocation-stats
  section_name: Space allocation figures
  section_archetype: stat-cluster
  parent_slide_archetype: financial-projection
  relative_position: center (upper half, col 2)
  section_purpose: Quantify how much existing capacity converts to the new offering
  expected_content_type: 2 labeled figure rows
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-space-allocation-note
  section_name: Space allocation rationale note
  section_archetype: assumption-note
  parent_slide_archetype: financial-projection
  relative_position: center (upper half, beneath stats)
  section_purpose: State the basis for the limited space-allocation figures
  expected_content_type: short dashed-box explanatory sentence
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-breakeven-stats
  section_name: Breakeven estimate figures
  section_archetype: stat-cluster
  parent_slide_archetype: financial-projection
  relative_position: center-right (upper half, col 3)
  section_purpose: Quantify investment, revenue and time to breakeven per unit
  expected_content_type: 4 labeled figure rows
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-project-irr
  section_name: Project IRR with/without subsidies
  section_archetype: stat-cluster
  parent_slide_archetype: financial-projection
  relative_position: right-third (upper half, col 4)
  section_purpose: Show that project returns depend on an external subsidy/policy
    lever
  expected_content_type: 2 boxed percentage figures, semantic green/red
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Uses semantic color coding — green for the viable figure, red for the negative
    figure
- section_id: sec-policy-recommendations
  section_name: Policy recommendation tiles
  section_archetype: recommendation-panel
  parent_slide_archetype: financial-projection
  relative_position: bottom-strip (full-width, offset 3-over-2 grid)
  section_purpose: Recommend the policy interventions needed to make the industry/project
    viable
  expected_content_type: 5 tiles, each a circular two-tone icon + 2-3 line recommendation
    text
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Introduced by a full-width banner headline
  - Icons here are the deck's colorful two-tone badge style, not the thin black line-icon
    style used elsewhere
content_fit_rules:
- Fits a unit-economics case whose conclusion is explicitly conditional (viable only
  with X)
- Requires a deck already using a 5-tab chevron navigation convention on every content
  page
- Needs both a stat/chart evidence layer (4 columns) and a distinct recommendation-panel
  layer to close — this is a two-purpose slide by design
replication_rules:
- 5-tab chevron nav strip present and correctly highlighted on the current section
- Purple label-chip + white value-box pattern used for all upper stat panels
- Green=viable / red=unviable semantic color always paired for any with/without comparison
- Policy tiles use the deck's reserved two-tone badge icon style, distinct from body
  icons used elsewhere
flexible_rules:
- Number of upper stat/chart columns may flex from the observed 4
- Policy tile count may flex from the observed 5 (offset 3-over-2 grid accommodates
  uneven counts)
anti_patterns:
- Do not treat this as a pure financial-projection template without accounting for
  the recommendation half — this is a confirmed hybrid; downstream generation must
  decide whether both halves are wanted together or should be split into two slides
- Do not drop the nav strip; it is a deck-wide wayfinding device present on every
  content page in this source
downstream_generation_notes: 'Single-source, confirmed hybrid draft (financial-projection
  primary / recommendation secondary). See Synthesis decisions for the open question
  of whether this belongs better filed as a recommendation-archetype variant with
  financial-projection secondary — that re-filing decision is reserved for the orchestrator
  and is explicitly NOT made here.

  '
token_overrides:
  competition: EV-charging case-competition submission (src.test1, anonymized 'XYZ
    Ltd')
  purple: '#6B2FA0'
  green: '#3E9142'
  red: '#C0392B'
  lavender: '#EDE6F7'
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

A 5-tab chevron navigation strip and a bold two-line key-message headline sit top-band.
Below, four equal-width columns run left to right: a purple waterfall/bridge chart showing
daily contribution build-up; a small space-allocation stat panel with an assumption note;
a breakeven-estimate stat panel; and a project-IRR comparison box using green for the
with-subsidy figure and red for the without-subsidy figure. The lower half pivots entirely:
a full-width purple "Policy Recommendations" banner introduces five circular two-tone
badge-icon tiles arranged in an offset 3-over-2 grid, each pairing an icon with 2-3 lines
of recommended policy action.

## When to use / when not

Use when a financial-projection slide's honest conclusion is conditional on something
outside the model's control (e.g., "viable only with subsidy") and the deck wants to pivot
directly into asking for that lever via a recommendation panel, on the same slide, within
a deck that already uses a persistent nav-tab wayfinding system. Do not use as a generic
financial-projection template — this is a deliberately hybrid, two-purpose slide, and its
recommendation half should not be silently treated as decoration.

## Section composition

Required, in observed order: nav strip (deck-navigation-tab) → key-message headline
(key-message-banner) → waterfall chart (chart-zone) → breakeven stats (stat-cluster) →
project-IRR comparison (stat-cluster) → policy recommendation tiles (recommendation-panel).
Optional: space-allocation stats (stat-cluster) and its assumption note. All flags reflect
the sole observation's own required/optional marks — provisional pending corroboration.

## Synthesis decisions

- **Thin evidence (OPEN):** Drawn from exactly one observation (obs.test1.p005). Confidence
  capped at 0.69 (review-required); the source's own classification confidence was already
  only 0.75 and was explicitly held down by the classifier because "the two halves are
  close to equal in visual weight" — a hybrid-awareness signal, not a scoring error.
- **OPEN — archetype-filing question, orchestrator call:** this slide is a confirmed
  hybrid (financial-projection primary / recommendation secondary per the source
  classification rationale). This draft files it under `financial-projection` per the task
  scope (it was in the financial-projection observation set), but it is equally plausible
  this belongs as a `recommendation`-archetype family with financial-projection secondary,
  or as a family present in both archetypes' libraries. That re-filing decision is
  explicitly reserved for the orchestrator and not resolved here.
- No conflicts to average — single record.

## Source gallery

- src.test1, page 5 (obs.test1.p005) — sole source. EV-charging-industry case-competition
  submission; unit-economics + policy-recommendation hybrid slide, "Feasibility & Policy
  Recommendations" nav-tab section.
