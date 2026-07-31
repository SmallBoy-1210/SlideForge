---
spec_id: spec.competitive-landscape.rotated-tab-evidence-gallery.001
spec_name: Rotated-Tab Competitor Evidence Gallery
slide_archetype: competitive-landscape
design_family: rotated-tab-evidence-gallery
source_references:
- source_id: src.marketing-asian-paints-canvas-2020-2
  pages:
  - 7
  note: 'obs.marketing-asian-paints-canvas-2020-2.p007: red vertical rotated sidebar
    tabs ("PRODUCT MIX FINANCIALS" / "COMPETITOR INSIGHTS" / "ADDITIONS") anchor the
    left edge of 3 horizontal bands; the competitor-benchmark band groups 3 named-industry
    columns of real competitor social-media/marketing screenshots, closing with dashed-
    orange "ADDITIONS" recommendation callouts. Genuine hybrid (competitive-landscape
    primary 0.72 / financial-projection secondary) — the top financial-table band
    is outside this family''s scope.'
- source_id: src.marketing-asian-paints-canvas-2020-3
  pages:
  - 13
  note: 'obs.marketing-asian-paints-canvas-2020-3.p013: same red rotated sidebar-tab
    device ("COMPETITOR INSIGHTS" / "ADDITIONS") from a companion deck (same brand/competition,
    different submission round — "2020-3" vs "2020-2"). Two competitor-evidence columns
    with screenshots, an extra standalone insight-card medal callout, and an "ADDITIONS"
    recommendation row with arrow-linked evidence citations.'
confidence: 0.68
status: review-required
visual_summary: 'A red rotated (top-to-bottom) vertical sidebar tab runs down the
  far-left edge of a horizontal content band, labeling it ("COMPETITOR INSIGHTS",
  "ADDITIONS"). The competitor-insights band groups named competitors into side-by-side
  columns, each backed by 1-3 real screenshot/photo clippings of their social-media
  or marketing content — not a synthesized matrix or chart. A second rotated tab lower
  on the canvas labels an "ADDITIONS" band that translates the evidence into concrete
  recommended actions, sometimes connected back to specific screenshots by orange
  arrows. A deck-wide 5-tab chevron nav strip (red/gold) runs across the top of both
  members.

  '
use_cases:
- Competitive-landscape slides that substantiate a positioning or strategy claim with
  real competitor social-media/marketing screenshots, organized by named industry
  or category, rather than a synthesized 2x2 or feature table.
- Decks that use a repeating rotated vertical sidebar tab as their standard device
  for labeling stacked or sequential horizontal content bands across multiple slides.
canvas:
  aspect_ratio: '16:9'
  margins: Tight vertical stacking within each screenshot cluster; a hard left margin
    set by the rotated sidebar tab, all content aligned to it.
layout_zones:
- zone_id: zone-nav-strip
  position: top-band
  approx_size: full-width, thin band
  section_id: sec-nav-strip
- zone_id: zone-logo
  position: top-right
  approx_size: small, stacked
  section_id: sec-logo-strip
- zone_id: zone-evidence-band
  position: center
  approx_size: full-width, labeled by a left-edge rotated tab
  section_id: sec-competitor-evidence
- zone_id: zone-additions-band
  position: bottom-band (upper)
  approx_size: full-width or ~3/5 width, labeled by a left-edge rotated tab
  section_id: sec-additions-row
- zone_id: zone-stat-callout
  position: bottom-right
  approx_size: small, dashed-border box
  section_id: sec-market-stat
- zone_id: zone-footnote
  position: bottom-strip
  approx_size: full-width, thin band
  section_id: sec-source-footnote
reading_flow: 'Top nav chevron (landing on the active section) -> left rotated "COMPETITOR
  INSIGHTS" tag -> competitor-evidence columns, left to right -> down (via orange
  arrows where present) into the "ADDITIONS" row, left to right -> optional market-stat
  callout -> bottom source footnote.

  '
color_palette:
  primary_red: '#C0202D-family (nav chevrons, rotated sidebar tabs, competitor-segment
    headers)'
  gold_active: '#F2B705-family (current-step chevron highlight, medal icon)'
  blue_accent: '#1F4FCC-family (underlined ADDITIONS headings, source-citation text)'
  dashed_callout: burnt-orange (#C46A2E-family, market-stat callout border and annotation
    arrows)
typography:
  body: Sans-serif throughout (Arial/Calibri-style); bold heavy weight for nav labels,
    segment headers and 'Key Competitors' lines; regular weight for bullet body copy;
    italic reserved for the bottom source/units footnote strip; underline (not italic)
    used as the emphasis device on ADDITIONS headings.
iconography: Flat single-color glyphs (gold medal/ribbon award icon, small ascending-bar
  trend icon) — simple silhouette style, used sparingly as accents to specific stats,
  not a repeated icon-per-bullet system.
chart_patterns:
- no true charts — market-growth figures are presented as an oversized CAGR percentage
  plus a small decorative (non-axis) ascending-bar icon
section_archetypes:
- section_id: sec-nav-strip
  section_name: 5-step chevron deck-navigation strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: competitive-landscape
  relative_position: top-band
  section_purpose: Shows deck progress across 5 fixed sections, current one recolored
    gold.
  expected_content_type: 5 red arrow-chevron labels, current step gold
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - One member (p007) shows two simultaneously-highlighted tabs, signalling a section-bridging
    slide (closing Product Mix while opening Market Landscape) — an unusual but confirmed
    variant, not an error.
- section_id: sec-logo-strip
  section_name: Brand and competition logo mark
  section_archetype: logo-strip
  parent_slide_archetype: competitive-landscape
  relative_position: top-right
  section_purpose: Persistent brand/competition identification in the deck's fixed
    corner slot.
  expected_content_type: 'stacked logo images: company brand mark + competition/edition
    wordmark badge'
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present on p013; absent from p007's own section list — see Synthesis decisions.
- section_id: sec-competitor-evidence
  section_name: Rotated-tab competitor screenshot evidence
  section_archetype: evidence-block
  parent_slide_archetype: competitive-landscape
  relative_position: center
  section_purpose: Documents named competitors in one or more categories/industries
    using real, sourced screenshot or photo evidence of their marketing/social content.
  expected_content_type: 2-3 columns, each a segment header + bold 'Key Competitors'
    line + 1-3 screenshot images
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - The red rotated 'COMPETITOR INSIGHTS' vertical sidebar tab spanning the full band
    height is the family's defining wayfinding device, confirmed identically worded
    and styled on both members.
- section_id: sec-additions-row
  section_name: Rotated-tab 'ADDITIONS' recommendation row
  section_archetype: insight-card
  parent_slide_archetype: competitive-landscape
  relative_position: bottom-band
  section_purpose: Translates the competitor evidence above into concrete recommended
    actions for the team's own strategy.
  expected_content_type: red rotated 'ADDITIONS' tab beside 3-4 boxed or bulleted
    recommendation callouts
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 'OPEN — section-archetype disagreement: p007 renders this as 4 dashed-orange-bordered
    insight-card callouts; p013 renders the same rotated-tab-labeled row as underlined-heading
    supporting-rationale bullets, some arrow-linked back to specific screenshots above.
    Both readings kept — see Synthesis decisions.'
- section_id: sec-market-stat
  section_name: Market/category growth stat callout
  section_archetype: stat-cluster
  parent_slide_archetype: competitive-landscape
  relative_position: bottom-right or center-bottom
  section_purpose: Adds a quantified market-growth signal supporting entry into the
    benchmarked category.
  expected_content_type: oversized CAGR percentage figure + 1-2 supporting bullets,
    inside a dashed-border box
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-source-footnote
  section_name: Units and source citation strip
  section_archetype: source-footnote-strip
  parent_slide_archetype: competitive-landscape
  relative_position: bottom-strip
  section_purpose: Discloses currency/units basis and the external data source.
  expected_content_type: 'two short italic lines: units/basis note (left), source
    citation (right)'
  visual_priority: 5
  required_or_optional: required
  repeat_behavior: unique
block_schemas:
- blk.chevron-nav-strip.001
- blk.insight-card.001
- blk.ruled-comparison-table.001
- blk.stat-ring-badge.001
content_fit_rules:
- Fits a competitive argument backed by real, citable competitor marketing/social-media
  creative organized by named category or industry — not a synthesized matrix or scorecard.
- Needs a genuine set of recommended actions to fill the 'ADDITIONS' row; the rotated-tab
  device is specifically a two-beat (evidence, then action) structure, not evidence
  alone.
replication_rules:
- 'The red rotated vertical sidebar tab, spanning the full height of the band it labels,
  must repeat identically in styling and must always come in a two-beat pair: a ''COMPETITOR
  INSIGHTS''-type evidence band followed by an ''ADDITIONS''-type action band.'
- Competitor evidence must be real, sourced screenshots/photos, not synthesized icons
  or a designed matrix.
- 'CAVEAT: one member (p007) is a genuine primary/secondary hybrid (competitive-landscape
  0.72 / financial-projection secondary), explicitly flagged in its own record as
  ''just above the review threshold'' — this pulls the family''s confidence down.'
flexible_rules:
- The section-archetype used for the ADDITIONS row (insight-card-style dashed callouts
  vs. supporting-rationale-style underlined bullets) is not fixed — both forms are
  valid within this family.
- Logo-strip presence (top-right corner) is optional — present on one member, absent
  from the other.
- Market-stat callout is optional and only appears when a category-level growth figure
  is available.
anti_patterns:
- Do not replace the real competitor screenshots with icons, mockups, or a synthesized
  comparison grid — the family's evidentiary power depends specifically on showing
  real, recognizable competitor creative.
- Do not use the rotated sidebar tab for a single band with no paired action row beneath
  it — the two-beat evidence-then-action structure is the device's whole point.
downstream_generation_notes: 'Treat the screenshot columns as image-slot content sourced
  externally (actual competitor social/marketing creative), not as generated graphics
  — matching the same generation guidance already established for the existing appendix-evidence-gallery
  family in this archetype.

  '
token_overrides:
  note: Red/gold/white palette matches this source's logo-strip branding (Asian Paints
    Canvas, 2020 cohort) — confirmed deck-wide in both members' own family_hints.
    Do not assume this palette generalizes to the OTHER two Asian Paints Canvas decks
    sampled in this batch (canvas-2024, canvas-round-2), neither of which uses the
    rotated-tab device at all — see Synthesis decisions.
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

A red vertical sidebar tab, its text rotated to read top-to-bottom, runs
down the far-left edge of a horizontal content band and labels it
("COMPETITOR INSIGHTS"). The band groups named competitors into 2-3
side-by-side columns, each backed by 1-3 real screenshot or photo clippings
of their social-media or marketing content, aligned to a common top edge
despite varying aspect ratios. A second identical rotated tab, lower on the
canvas, labels an "ADDITIONS" band that converts the evidence into concrete
recommended actions — rendered as dashed-orange-bordered callout boxes on
one member, or as underlined-heading bullet groups (some arrow-linked back
to a specific screenshot) on the other. Both members share the same
5-step red/gold chevron deck-navigation strip across the top and the same
two-line units/source footnote strip along the bottom.

## When to use / when not

Use when: the competitive argument needs to be grounded in real, citable
competitor marketing or social-media creative, organized by named category
or industry, and the slide's job is to move from evidence to a specific set
of recommended actions in one motion (not evidence alone, and not a
synthesized comparison grid).

When not to use: the comparison needs to be a structured matrix, scorecard,
or feature checklist rather than raw creative evidence — that calls for a
different competitive-landscape treatment in this archetype (see
`feature-matrix-gap-callouts`).

## Section composition

Required: `deck-navigation-tab` (chevron strip), `evidence-block`
(rotated-tab competitor evidence columns), an ADDITIONS-style recommendation
row (`insight-card` or `supporting-rationale`, see Synthesis decisions),
`source-footnote-strip`. Optional: `logo-strip`, `stat-cluster` (market-stat
callout).

Order: nav strip → (logo, if present) → rotated-tab evidence band → rotated-
tab ADDITIONS band → optional market-stat callout → source footnote.

## Synthesis decisions

- **OPEN — the "ADDITIONS" recommendation row's section archetype is
  unresolved.** p007 renders it as 4 dashed-orange-border `insight-card`
  callouts, each with a blue underlined sub-heading. p013 renders the same
  rotated-tab-labeled band as `supporting-rationale` bullets under an
  underlined bold heading, with orange arrows connecting some boxes back to
  their motivating screenshot. Both readings are kept; the rotated-tab-
  labeled recommendation band itself is confirmed as the family's defining
  closing device regardless of which section archetype best fits its
  specific rendering on a given slide.
- **OPEN — logo-strip presence.** Present (brand mark + competition-edition
  wordmark, top-right) on p013; absent from p007's own section list. Scored
  optional.
- p007 is a genuine primary/secondary hybrid (competitive-landscape 0.72 /
  financial-projection secondary) per its own extraction rationale, which
  explicitly flags this as "just above the review threshold" for
  orchestrator awareness. This family's confidence is pulled down
  accordingly.
- Both members are from companion decks of the same brand/competition cohort
  (Asian Paints Canvas 2020, submission rounds "-2" and "-3") — genuinely
  two different source manifests, not one deck re-observed, so this is NOT
  single-source-capped by the letter of the rubric; the 0.68 confidence
  below results from the hybrid-classification adjustment on p007, not from
  the single-source rule.
- **Cross-check, not a merge:** two OTHER Asian Paints Canvas decks sampled
  in this same batch (`canvas-2024` p005, `canvas-round-2` p005) do NOT use
  the rotated-tab device at all — confirming this treatment is specific to
  the 2020 submission cohort's own template, not a brand-wide Asian Paints
  Canvas convention. Both are reported as unclustered singletons in this
  drafting pass, not folded into this family.
- Confidence set to 0.68 (below the 0.70 usable threshold): mean of the two
  member confidences (0.72, 0.82 = 0.77) adjusted down for p007's own
  flagged hybrid ambiguity. `status: review-required`.

## Source gallery

- `src.marketing-asian-paints-canvas-2020-2`, p.7 (obs.marketing-asian-paints-canvas-2020-2.p007) — hybrid, competitive-landscape/financial-projection.
- `src.marketing-asian-paints-canvas-2020-3`, p.13 (obs.marketing-asian-paints-canvas-2020-3.p013).
