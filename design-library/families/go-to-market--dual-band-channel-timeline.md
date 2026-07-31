---
spec_id: spec.go-to-market.dual-band-channel-timeline.001
spec_name: Go-to-Market — Dual-Band Retail/Media Channel-Timeline Infographic
slide_archetype: go-to-market
design_family: dual-band-channel-timeline
source_references:
- source_id: src.test8
  pages:
  - 5
  note: 'Sole contributing observation (obs.test8.p005). Single-source draft — thin
    evidence. Same dashed-zone/light-blue-border infographic-poster family as this
    deck''s p002/p003 per the source''s own family_hints, here reorganized as 2 stacked
    strategy bands (retail, media) instead of 3.

    '
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A light-blue-bordered, dashed-sage-divided poster split into two
  horizontal bands. "RETAIL STRATEGY" (top) pairs B2B-partner icon-columns with a
  phased (Phase 1 -> Phase 2) channel-mix row. "MEDIA STRATEGY" (bottom) pairs a persona/campaign-tagline
  list with two stacked navy timeline-bands, each sequencing one named campaign''s
  pre-launch/launch/ post-launch tactics with icon-labeled waypoints. A small source-citation
  strip closes the slide.

  '
use_cases:
- Go-to-market slides that need to show both a distribution/channel-partner plan and
  a parallel media/campaign rollout on one page, each with its own internal phasing
- Decks that already use a dashed-zone infographic-poster convention for dense strategy
  slides and want a two-band (rather than three-band) variant for retail+media content
canvas:
  aspect_ratio: '16:9'
  grid: Light-blue outer frame; 2 stacked horizontal bands divided by a dashed sage-green
    rule, each band further split into left/right sub-zones
  margins: Tight grid within the dashed zone divider; timeline bands use evenly spaced
    circular waypoints
layout_zones:
- zone_id: retail-band-b2b
  position: top-band (left)
  section_id: sec-b2b-collaboration
- zone_id: retail-band-channels
  position: top-band (right)
  section_id: sec-phase-channel-mix
- zone_id: media-band-personas
  position: center-left
  section_id: sec-target-persona-taglines
- zone_id: media-band-timeline-family
  position: center-right
  section_id: sec-campaign-timeline-family
- zone_id: media-band-timeline-self
  position: bottom-right
  section_id: sec-campaign-timeline-self
- zone_id: source-footnote
  position: bottom-strip
  section_id: sec-source-footnote
reading_flow: 'Retail band establishes distribution partners and their phased expansion
  first; media band then maps target personas to taglines and finally to two parallel
  timed campaign sequences.

  '
color_palette:
  background: '#FFFFFF'
  outer_border: '#A9C9E8'
  content_panel: '#DCEBF9'
  timeline_banner: '#1B4F91'
  body_text: '#1A1A1A'
typography:
  font_tendencies: Sans-serif; bold caps for zone headers ('RETAIL STRATEGY', 'MEDIA
    STRATEGY'); bold campaign taglines in dashed-outline boxes; regular body text
iconography: Brand/partner logo marks (gym, health-app, e-commerce icons); social/media-channel
  icons (TV, newspaper, Facebook/Twitter/YouTube/Instagram)
chart_patterns:
- none — timelines are marker-and-connector bands, not axis charts
section_archetypes:
- section_id: sec-b2b-collaboration
  section_name: B2B collaboration channels
  section_archetype: insight-card
  parent_slide_archetype: go-to-market
  relative_position: top-band
  section_purpose: List the B2B partner channels (gyms, health apps, corporate offices)
    and their specific tactics for reaching consumers pre-retail
  expected_content_type: 3 icon-labeled columns, each with a channel-partner logo/icon
    and a short bulleted tactic list
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-phase-channel-mix
  section_name: Retail channel phased rollout
  section_archetype: phase-row
  parent_slide_archetype: go-to-market
  relative_position: top-band
  section_purpose: Show how modern-trade and e-commerce retail channels expand from
    Phase 1 to Phase 2
  expected_content_type: 2 labeled rows (Modern Trades, E-commerce) each listing Phase
    1 vs Phase 2 channel-partner names, plus a POS-promotion tactic column
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
- section_id: sec-target-persona-taglines
  section_name: Target personas and campaign taglines
  section_archetype: insight-card
  parent_slide_archetype: go-to-market
  relative_position: left-third
  section_purpose: Pair each target audience segment with its matching campaign tagline
    and preferred media channel
  expected_content_type: 4 icon-labeled persona rows each paired with a dashed-box
    campaign tagline; grouped by which media (print/broadcast vs digital) targets
    them
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-variable
- section_id: sec-campaign-timeline-family
  section_name: Family-care campaign timeline
  section_archetype: timeline-band
  parent_slide_archetype: go-to-market
  relative_position: center-right
  section_purpose: Sequence the 'Invest in your Family' campaign's media tactics across
    the launch window
  expected_content_type: full-width tagline banner over a 3-point horizontal timeline
    (before/after/post launch) with icon-labeled tactic boxes
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-campaign-timeline-self
  section_name: Self-upgrade campaign timeline
  section_archetype: timeline-band
  parent_slide_archetype: go-to-market
  relative_position: bottom-right
  section_purpose: Sequence the 'Upgrade your life' campaign's digital/social tactics
    across the launch window
  expected_content_type: full-width tagline banner over a 3-point horizontal timeline
    (2-3wk before/1-2wk before/post launch) with icon-labeled tactic boxes
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-source-footnote
  section_name: Sources citation strip
  section_archetype: source-footnote-strip
  parent_slide_archetype: go-to-market
  relative_position: bottom-strip
  section_purpose: Disclose the reference sources for the media strategy
  expected_content_type: small italic one-line citation list
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.insight-card.001
- blk.staged-sequence-row.001
content_fit_rules:
- Fits a go-to-market plan with genuinely separable retail-channel and media-campaign
  work-streams, each needing its own internal phasing
- The paired timeline-band-with-tagline-header pattern fits exactly 2 parallel named
  campaigns; more would need a restructured grid
replication_rules:
- Keep the light-blue outer border and dashed sage-green band divider — this deck's
  signature dense-infographic-poster frame
- Keep the timeline-band-with-tagline-header block identical in structure across both
  campaign timelines (banner + 3-point waypoint sequence)
flexible_rules:
- Number of B2B-channel columns and persona rows may flex from the observed 3 and
  4
- Waypoint count per timeline may flex from the observed 3, provided the tagline-banner-over-timeline
  structure is kept
anti_patterns:
- Do not collapse the retail and media bands into a single unified layout — the deck's
  own convention keeps them as clearly separated horizontal bands with a dashed divider
- Do not restyle the paired campaign timelines to look identical in content — they
  represent 2 distinct named campaigns aimed at different tactics/windows
downstream_generation_notes: 'Single-source draft. family_hints on the source record
  note this is the same dashed-zone/light-blue-border infographic-poster family as
  this deck''s p002/p003 (already drafted elsewhere for other archetypes), reorganized
  here into 2 bands instead of 3 — worth checking at orchestrator review whether a
  shared "infographic-poster" block family should be extracted across archetypes for
  this deck.

  '
token_overrides:
  competition: Saffola Super Oats, Marico case — House Targaryen, JBIMS (src.test8)
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

Within a light-blue outer frame, a dashed sage-green rule splits the canvas into two bands.
"RETAIL STRATEGY" (top) shows 3 icon-labeled B2B-partner columns beside a 2-row phased
channel-mix table (Modern Trades / E-commerce, Phase 1 -> Phase 2). "MEDIA STRATEGY"
(bottom) pairs 4 persona/tagline rows (left) with two stacked navy timeline-banners (right),
each sequencing a named campaign's tactics across a 3-point launch window with icon-labeled
waypoints. A small citation strip closes the slide.

## When to use / when not

Use when a go-to-market plan has two genuinely distinct work-streams — retail/distribution
channel expansion and media/campaign sequencing — that both warrant their own phased
sub-structure on a single dense page. Do not use for a single unified channel-mix argument;
that is better served by this archetype's phase-rail-matrix sibling family (single matrix,
not two independent bands).

## Section composition

Required, in observed order: B2B-collaboration cards + phase-channel-mix row (retail band) →
target-persona/tagline list + 2 timeline-bands (media band). Source-footnote-strip is
optional. All six content sections were marked `required` in the sole observation — treat as
provisional pending corroboration; the two-timeline pairing is itself a distinctive
repeated-unique pattern (not a repeated-fixed group) since each timeline covers a different
named campaign.

## Synthesis decisions

- **Thin evidence (OPEN):** Drawn from exactly one observation (obs.test8.p005). Confidence
  capped at 0.69 (review-required) despite the source's own 0.86 classification confidence,
  per the single-source cap rule.
- No conflicts to average — single record.
- Not merged with test6, test2, or test4's go-to-market observations: distinct color system
  (light-blue/navy vs. those decks' navy-red, orange/blue/purple, or yellow), distinct section
  composition (2-band dual-timeline vs. 3-column card grid, phase-rail matrix, or
  financial-hybrid) — structural, not cosmetic, differences.

## Source gallery

- src.test8, page 5 (obs.test8.p005) — sole source. "Over the Wall" (Saffola Super Oats,
  Marico case, JBIMS Mumbai) deck; dual retail/media go-to-market strategy page.
