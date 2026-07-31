---
spec_id: spec.solution-overview.plain-appendix-backup.001
spec_name: Plain-Title Appendix Backup with Pasted Mechanism Diagram
slide_archetype: solution-overview
design_family: plain-appendix-backup
source_references:
- source_id: src.test6
  pages:
  - 8
  note: THIN EVIDENCE — single observation. Classification itself was a narrow-margin
    call (0.72, escalation history noted in the observation record); this family draft
    inherits that upstream uncertainty.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A visually plain, low-design-care backup page: a centered black title
  with no icon or branding sits above a flattened, grayscale, externally-sourced 3-column
  mechanism diagram, with two side-by-side dashed-border precedent/evidence boxes
  (each a different accent color) beneath it. None of this deck''s front-matter chrome
  (dashed-navy cards, red pill headers, annex-tag) is present.'
use_cases:
- Appendix/backup solution-overview slides that need to name a concept and show one
  supporting mechanism diagram plus market precedent, with no design-system investment
- Slides built from pasted external reference material (e.g. an industry report's
  process graphic) rather than authored in-house
canvas:
  aspect_ratio: '16:9'
  grid: top-band (plain title) / upper-half (pasted diagram) / lower-half (2 precedent
    boxes side by side)
  margins: no consistent margin system; two flat zones stacked with no card headers
layout_zones:
- zone_id: plain-title
  position: top-band
  approx_size: 100% x ~10%
  section_id: sec-title
- zone_id: pasted-diagram
  position: upper-half
  approx_size: 100% x ~40%
  section_id: sec-mechanism-diagram
- zone_id: precedent-boxes
  position: lower-half
  approx_size: 100% x ~40%
  section_id: sec-precedent-evidence
reading_flow: Title -> grayscale mechanism diagram (left-to-right/top-to-bottom) ->
  two precedent boxes left-to-right.
color_palette:
  background: '#FFFFFF'
  title-text: '#000000 (plain black, no accent)'
  diagram: grayscale/monochrome (distinct from the deck's own navy/red palette — likely
    pasted from an external source)
  precedent-box-1: ~#4C7A3E green dashed border (Japan example)
  precedent-box-2: ~#B5651D brown/orange dashed border (South Africa example)
typography:
  family: plain sans-serif for title and precedent-box prose; small native-label fonts
    inside the pasted diagram
  weight_contrast: low-moderate — bold keywords in precedent prose only
iconography: Circular icon vignettes within the pasted diagram only (wearable device,
  running figures) — no deck-native iconography.
chart_patterns:
- None native — the 'diagram' is a flattened/rasterized externally-sourced process
  graphic, not an editable chart or deck-drawn diagram
section_archetypes:
- section_id: sec-title
  section_name: Plain slide title
  section_archetype: slide-title
  parent_slide_archetype: solution-overview
  relative_position: top-band
  section_purpose: Name the proposed product concept on this backup slide.
  expected_content_type: plain black centered text, no icon/kicker
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Styling is consistent with this deck's post-Annexure appendix pages generally,
    not the branded front-matter template (see solution-overview--dashed-card-mechanism-flow
    for contrast).
- section_id: sec-mechanism-diagram
  section_name: Pasted mechanism diagram
  section_archetype: framework-diagram-zone
  parent_slide_archetype: solution-overview
  relative_position: upper-half
  section_purpose: Explain the feedback loop or mechanism behind the concept using
    externally-sourced material.
  expected_content_type: 3-column grayscale process diagram with icon vignettes and
    directional arrows
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  linked_block_schema_ids: []
  section_specific_rules:
  - Pasted as a flattened image in a different (grayscale) visual system than the
    host deck — likely sourced from an external reference deck rather than authored
    in-house.
  - 'Render-verified 2026-07-29 (test6 p008) against all five framework-diagram-zone
    candidates. The diagram is actually a two-row rectilinear feedback loop, not a
    simple one-way 3-column flow as the expected_content_type text below implies:
    a top row (Policy Holder -> User Interface -> Insurance/Data, arrows pointing
    right) and a bottom row (Insurance/CRM -> User Interface -> Policy Holder, arrows
    pointing left, captioned "Policy-holder changes behaviour for improved health
    outcomes and lower premiums") together close a genuine cycle between the policy-holder
    and insurer nodes. Despite that real cyclical content, it does not match blk.flywheel-diagram.001:
    that block requires arc/radial nodes around a shared center with curved connectors,
    and this diagram is rectilinear (two straight horizontal rows), which is the exact
    rejected form in that block''s own anti_patterns (the strategy-ab-inbev p006 case:
    "a rectangular... box-and-arrow flow is not this block even when its content is
    explicitly cyclical"). Not a funnel (3 equal-width column zones, no taper), not
    a pyramid (no widening base), not an issue-tree (a loop, not a root+branches decomposition),
    not a two-by-two (no axis grid). None of the five fit; left unlinked (see block_gap_note).'
- section_id: sec-precedent-evidence
  section_name: Global precedent evidence boxes
  section_archetype: evidence-block
  parent_slide_archetype: solution-overview
  relative_position: lower-half
  section_purpose: Validate the concept with real-world market precedents.
  expected_content_type: 2 side-by-side dashed-border paragraph boxes, each naming
    a country/company precedent
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  linked_block_schema_ids:
  - blk.insight-card.001
  section_specific_rules:
  - Each box uses a distinct dashed-border accent color (green, orange/brown) rather
    than a uniform system — an internal inconsistency, not a deliberate categorical
    code (no evident meaning to the color choice).
  - 'Render-verified 2026-07-29 (test6 p008): exactly 2 equal-size, aligned-edge dashed-border
    boxes side by side, each a single 2-3 sentence paragraph with a bold country-name
    lead-in ("Japan:", "South Africa:") and inline-bold key phrases ("dynamic pricing",
    "lower premiums" / "rewards people and make people healthier") — a clean textbook
    match for blk.insight-card.001''s "single 1-2 sentence paragraph with an inline-bold
    lead figure" variant, deployed as the block''s typical 2-card horizontal grid
    (unlike the scattered-singleton form noted on the market-sizing family''s hdfc-life-aspire
    page). Not a table (no criteria/option grid), not a figure grid, and no per-item
    icon marker, so ruled-comparison-table, numeric-data-table and icon-label-list
    are all ruled out.'
block_schemas:
- blk.insight-card.001
- blk.process-flow-diagram.001
- blk.section-header-chip.001
content_fit_rules:
- Precedent boxes fit exactly 2 short paragraphs with one bolded key fact each — more
  than 2 would need a different layout.
replication_rules:
- Title stays plain black, centered, unbranded — do not apply the deck's branded-family
  chrome (dashed cards, red pills, annex tag) to this treatment.
flexible_rules:
- Pasted diagram's exact visual system (grayscale vs. lightly recolored) may vary
  depending on the external source material.
- Precedent-box accent colors are ad hoc per example and not a fixed palette.
anti_patterns:
- 'Do not treat the pasted diagram''s grayscale palette as this family''s token system
  — it is explicitly a foreign, externally-sourced visual system pasted into an otherwise
  plain host page (quality_flag: low-resolution on the source observation).'
- Do not silently upgrade this into the deck's branded front-matter look when reproducing
  — the plainness appears deliberate (appendix-tier design effort), and conflating
  the two would erase a real, observed density/care distinction within the same deck.
downstream_generation_notes: 'Flag to orchestrator: this may be better modeled as
  a "low design-care backup" variant attached to *any* solution-overview family (a
  density/quality axis) rather than as its own independent design family. Drafted
  as a separate family here only because its visual treatment (plain title + pasted
  grayscale diagram + ad hoc dashed precedent boxes) is genuinely distinct from every
  other cluster in this archetype, per task instructions to cluster by observed visual
  treatment rather than by inferred intent.'
token_overrides: {}
block_link_basis: framework-diagram-zone resolved to blk.process-flow-diagram.001,
  authored 2026-07-29 from the render verification that produced this spec's gap note
  (rectilinear feedback loop — the form flywheel rejects). The zone was previously
  unresolvable because the library had only five parametric diagram blocks and none
  of them was a flowchart.
block_gap_note: sec-mechanism-diagram (test6 p008) is a two-row rectilinear feedback
  loop (Policy Holder <-> User Interface <-> Insurance, arrows running right on the
  top row and left on the bottom row) pasted as a flattened grayscale image. It is
  genuinely cyclical in content but rectilinear in shape, which is the specific form
  blk.flywheel-diagram.001's anti_patterns already reject (arc/radial with curved
  connectors required; rectangular box-and-arrow loops are declined even when cyclical).
  No block in the library currently covers a rectilinear two-row feedback-loop diagram;
  single-observation evidence only — do not treat as a corroborated gap pattern without
  further sightings.
---

## Visual description

An unbranded, low-design-care backup page: a plain centered black title (no icon, no pill, no
kicker) sits above a flattened grayscale mechanism diagram that reads as pasted from an
external source (different visual language than the rest of the deck), with two side-by-side
dashed-border precedent boxes beneath it, each using a different, seemingly ad hoc accent
color.

## When to use / when not

**Use when:** the slide's job is to document a mechanism/precedent for backup purposes without
investing in the deck's front-matter design system — appropriate for appendix-tier pages that
still classify as `solution-overview` because they name and visualize a concept before detail.

**Avoid when:** the slide is deck-facing/primary content — this treatment is explicitly lower
design care than the deck's branded pages and would read as inconsistent if used for a
main-body pitch slide.

## Section composition

Required (single-observation order): slide-title -> framework-diagram-zone (pasted mechanism)
-> evidence-block (precedent boxes, fixed at 2). No optional sections observed.

## Synthesis decisions

- **THIN EVIDENCE:** single observation; confidence capped at 0.69 per the confidence rubric,
  status `review-required`.
- **Inherited upstream uncertainty:** the source observation's own slide-archetype
  classification (`solution-overview` vs. `process`) was a narrow-margin call — the extractor
  recorded confidence 0.72 with an explicit note that "the solution-overview vs. process call
  is a reasonable place for the orchestrator to double-check." This family spec is only as
  solid as that classification; if the orchestrator reclassifies the source slide, this family
  should be retired or reassigned.
- **Open question for the orchestrator (not a data conflict, a scoping question):** should this
  be a standalone design family, or a "low design-care backup" density/quality variant that can
  attach to any of this archetype's other families? No conflicting evidence exists to resolve
  this from the observation alone — flagging for orchestrator judgment rather than deciding
  unilaterally.
- Precedent-box accent-color choice (green vs. orange/brown) has no evident semantic pattern
  across the two boxes — recorded as an inconsistency, not a hidden categorical code.

## Source gallery

- obs.test6.p008 — "Shared Value Life Insurance Product" backup/precedent page — the family's sole observation, `quality_flags: [low-resolution]`.
