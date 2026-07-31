---
spec_id: spec.go-to-market.campaign-launch-financial-hybrid.001
spec_name: Go-to-Market — Campaign-Launch / Financial-Impact Hybrid
slide_archetype: go-to-market
design_family: campaign-launch-financial-hybrid
source_references:
- source_id: src.test4
  pages:
  - 5
  note: 'Sole contributing observation (obs.test4.p005). Single-source draft — thin
    evidence. Classifier recorded `secondary_archetype: financial-projection` on this
    record, reflecting the embedded cost/impressions/ROI panel; this family spec captures
    the slide as a go-to-market campaign-launch page whose right-hand third carries
    a condensed financial-projection payload rather than treating it as a separate
    archetype.

    '
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A yellow full-width campaign-title banner tops a very dense, three-column
  launch page: the left column stacks key-message/goals text, mixed-format audience
  stat callouts, and a 3-panel TVC storyboard plus offline/social activation cards;
  the top-right holds a colored-cell monthly implementation timeline; the right column
  stacks financial cost/impressions/revenue mini-tables beneath a bold highlighted
  ROI badge. An italic footnote + logo lockup closes the slide.

  '
use_cases:
- A single-page 'full campaign' pitch that must show the creative concept, audience
  rationale, phased rollout schedule, and the campaign's financial payoff together
- Competition/brand-template decks where a fixed yellow-banner + orange-footer chrome
  system must wrap a go-to-market campaign narrative
canvas:
  aspect_ratio: 16:9 widescreen
  grid: 'Top band: title banner (~70% width) + implementation timeline (~30% width);
    left third stacked; right third stacked; bottom strip footnotes'
  margins: Dotted-border sub-boxes group bullet lists; tight table rows; among the
    densest layouts observed for this archetype
layout_zones:
- zone_id: title-banner
  position: top-band
  approx_size: 70% x band-height
  section_id: sec-campaign-title-banner
- zone_id: implementation-timeline
  position: top-right
  approx_size: 30% x band-height
  section_id: sec-implementation-timeline
- zone_id: key-message
  position: left-third (upper)
  section_id: sec-campaign-key-message
- zone_id: audience-stats
  position: left-third (mid)
  section_id: sec-audience-stats
- zone_id: tvc-storyboard
  position: left-third/center (lower)
  section_id: sec-tvc-storyboard
- zone_id: offline-social-cards
  position: bottom-left / bottom-center
  section_id: sec-offline-social-cards
- zone_id: financial-panel
  position: right-third (mid)
  section_id: sec-financial-impact-panel
- zone_id: roi-badge
  position: right-third (bottom)
  section_id: sec-roi-callout
- zone_id: footer
  position: bottom-strip
  section_id: sec-footer-branding
reading_flow: 'Top banner first, then the left column read top-to-bottom (message
  -> evidence -> creative) with the right column (timeline -> financials -> ROI) read
  in parallel.

  '
color_palette:
  banner_yellow: '#FFC220'
  background: '#FFFFFF'
  table_navy: '#16357A'
  footer_orange: '#F2662A'
typography:
  font_tendencies: Bold caps yellow banner headers; bold navy text on highlighted
    total/ROI rows; regular body text; italic footnotes
iconography: Pie-slice icon, ring-badge percentage, person-icon crowd row, arrow connectors
  in the storyboard
chart_patterns:
- Colored-cell month-by-task timeline table instead of a native chart
- financials shown as plain tables with bold highlighted total rows
section_archetypes:
- section_id: sec-campaign-title-banner
  section_name: Marketing campaign title banner
  section_archetype: key-message-banner
  parent_slide_archetype: go-to-market
  relative_position: top-band, full-width
  section_purpose: Names the campaign and states its core behavioral goal
  expected_content_type: yellow full-width banner headline + 1-sentence subtitle claim
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-campaign-key-message
  section_name: Campaign key message & goals
  section_archetype: supporting-rationale
  parent_slide_archetype: go-to-market
  relative_position: left-third, upper
  section_purpose: Explains the campaign's core message and the underlying strategic
    aims
  expected_content_type: boxed 'Key message' tagline + AIM bullet list + campaign
    goals checklist
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-audience-stats
  section_name: Target audience stat callouts
  section_archetype: stat-cluster
  parent_slide_archetype: go-to-market
  relative_position: left-third, mid
  section_purpose: Quantifies the target segment and their attitudes to justify the
    campaign angle
  expected_content_type: 3 mixed-format stats (pie icon, ring-badge %, icon-row count)
    with captions
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-variable
- section_id: sec-tvc-storyboard
  section_name: TVC & YouTube storyboard
  section_archetype: framework-diagram-zone
  parent_slide_archetype: go-to-market
  relative_position: left-third/center, lower
  section_purpose: Walks through the ad narrative concept scene by scene
  expected_content_type: 3 photo + caption panels connected by arrows, plus a supporting
    line about the media plan
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  linked_block_schema_ids: []
  section_specific_rules:
  - 'Render-verified 2026-07-29 (test4 p005) against all five framework-diagram-zone
    candidate blocks: this zone is a 3-panel photo storyboard (woman with bag ->
    woman on a train facing "darr"/fear -> illustrated flying superhero figure),
    each panel captioned with 1-2 lines of narrative and joined by straight red
    directional arrows left-to-right, closed by a supporting line about the media
    plan below the strip. Not a funnel (no tapering width), not a pyramid (no
    widening base), not a flywheel (straight arrows, no closed loop back to the
    start), not an issue-tree (no root+branches decomposition), not a two-by-two
    (no axes/grid). None of the five parametric diagram blocks fit; left unlinked
    (see block_gap_note). Structurally closest to blk.staged-sequence-row.001''s
    labelled-segments-with-direction-arrows form, but that block''s content slots
    expect a stage name + business-process supporting lines, not photographs
    narrating an ad concept, and framework-diagram-zone is not among its
    typical_section_archetypes — noted as a near-relative, not linked.'
- section_id: sec-offline-social-cards
  section_name: Offline & social activation idea cards
  section_archetype: insight-card
  parent_slide_archetype: go-to-market
  relative_position: bottom-left / bottom-center
  section_purpose: Presents two supporting channel-activation concepts
  expected_content_type: 2 bordered boxes, each with a heading + short description
    + optional image
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: repeated-fixed
- section_id: sec-implementation-timeline
  section_name: Campaign implementation timeline
  section_archetype: timeline-band
  parent_slide_archetype: go-to-market
  relative_position: top-right
  section_purpose: Shows the phased rollout schedule for each channel
  expected_content_type: 3-row x monthly-column colored-cell schedule
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-financial-impact-panel
  section_name: Financial impact tables
  section_archetype: evidence-block
  parent_slide_archetype: go-to-market
  relative_position: right-third, mid
  section_purpose: Quantifies campaign cost, reach, and revenue
  expected_content_type: '3 stacked mini-tables: marketing cost, impressions, revenue'
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-roi-callout
  section_name: Campaign ROI badge
  section_archetype: stat-cluster
  parent_slide_archetype: go-to-market
  relative_position: right-third, bottom
  section_purpose: Delivers the single headline payoff number for the whole campaign
  expected_content_type: 'large bold ''ROI of Campaign: X.XX'' on a highlighted bar'
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-footer-branding
  section_name: Deck footer lockup + annexure notes
  section_archetype: source-footnote-strip
  parent_slide_archetype: go-to-market
  relative_position: bottom-strip
  section_purpose: Persistent branding plus pointers to backup detail
  expected_content_type: two italic footnote lines + logo lockup
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.insight-card.001
- blk.staged-sequence-row.001
- blk.stat-ring-badge.001
content_fit_rules:
- Fits a launch campaign that must justify itself with audience stats, show its creative
  concept, state its schedule, AND prove its financial payoff — all on one very dense
  page
- Requires a competition/brand chrome system (banner + footer lockup) to anchor the
  page; not a bare-canvas family
replication_rules:
- Keep the full-width yellow title banner and orange footer strip as fixed chrome
- Keep the bold-navy-highlighted total/ROI bar convention for both the financial panel
  and the ROI badge
- Keep the left-column (creative/audience) vs. right-column (schedule/financial) split
flexible_rules:
- Number of audience stats and offline/social cards may flex from the observed 3 and
  2
- Storyboard panel count may flex from the observed 3
anti_patterns:
- Do not drop the ROI badge or financial mini-tables to 'simplify' this family — the
  financial payoff is a required, not optional, element of this specific go-to-market
  treatment
- Do not treat this as a pure financial-projection slide — the financial content is
  subordinate to (and smaller than) the campaign-launch narrative that occupies most
  of the canvas
downstream_generation_notes: 'Single-source draft. The source classifier recorded
  financial-projection as a secondary_archetype for this exact reason (embedded cost/impressions/ROI
  panel); this family spec treats that panel as one of several required sections within
  a go-to-market slide rather than splitting the page across two archetype specs.
  Flag for orchestrator review if a future corroborating source suggests the financial
  panel should instead be factored out as its own reusable section-level pattern shared
  across archetypes.

  '
token_overrides:
  competition: Flipkart WIRED 6.0 Campus Case Challenge — Team Battlestars, SIBM Pune
    (src.test4)
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log. sec-tvc-storyboard
  render-verified 2026-07-29 against test4 p005 (see that section's
  section_specific_rules) — no framework-diagram-zone block link found.
block_gap_note: 'sec-tvc-storyboard (test4 p005) is a 3-panel photo-plus-caption
  storyboard connected by straight directional arrows, narrating an ad concept
  scene by scene — not represented by any of the five parametric diagram blocks.
  Single-observation evidence (this family rests on one page total), so this gap
  note itself is thin; do not treat it as confirming a pattern beyond this one
  slide. A future "storyboard-strip" block (photo/caption panels + straight
  connectors, narrative rather than business-process content) would need
  corroboration from further decks before authoring.'
---

## Visual description

A full-width yellow banner names the campaign ("Pehla Kadam Utha") and states its behavioral
goal, with a colored-cell monthly implementation timeline occupying the remaining top-right
band. The left column stacks a boxed key-message/AIM/goals block, three mixed-format audience
stat callouts (pie icon, ring-badge %, icon-row count), a 3-panel TVC storyboard with arrow
connectors, and two offline/social activation cards. The right column stacks three financial
mini-tables (cost, impressions, revenue) beneath a bold navy-highlighted ROI badge. Two
italic footnote lines and a logo lockup close the bottom strip.

## When to use / when not

Use for a "full campaign pitch" page that must simultaneously justify the audience insight,
show the creative concept, state the rollout schedule, and prove the financial payoff — the
densest and most self-contained of this archetype's observed families. Do not use where the
financial payoff is not yet known or not central to the argument; the required ROI badge and
financial-impact panel make this family a poor fit for an early-stage or purely
channel-mix-focused go-to-market slide (see this archetype's other, financial-light sibling
families).

## Section composition

Required, in observed order: title banner (key-message-banner) → key message (supporting-
rationale) → audience stats (stat-cluster) → TVC storyboard (framework-diagram-zone) →
implementation timeline (timeline-band, read in parallel with the left column) → financial
panel (evidence-block) → ROI badge (stat-cluster). Offline/social activation cards and the
footer branding strip are optional. All core sections were marked `required` in the sole
observation — treat as provisional pending corroboration.

## Synthesis decisions

- **Thin evidence (OPEN):** Drawn from exactly one observation (obs.test4.p005). Confidence
  capped at 0.69 (review-required) despite the source's own 0.82 classification confidence,
  per the single-source cap rule.
- **OPEN — archetype-boundary note (orchestrator-relevant, not resolved here):** the source
  observation itself carries `secondary_archetype: financial-projection`. This draft treats
  the financial panel as an in-family required section rather than splitting the slide; an
  orchestrator reviewing cross-archetype overlap may instead want to register the
  cost/impressions/revenue + ROI-badge block as a shared section pattern usable by both
  archetypes. Flagged, not decided, here.
- No conflicts to average — single record.
- Not merged with test6, test8, or test2's go-to-market observations: distinct color system
  (yellow/orange competition chrome vs. those decks' navy-red, light-blue-navy, or
  orange-blue-purple systems), distinct section composition (financial-hybrid 9-section page
  vs. 3-column card grid, 2-band dual-timeline, or phase-rail matrix) — structural, not
  cosmetic, differences.

## Source gallery

- src.test4, page 5 (obs.test4.p005) — sole source. Flipkart WIRED 6.0 Campus Case Challenge
  (Team Battlestars, SIBM Pune) deck; "Pehla Kadam Utha" campaign-launch page.
