---
spec_id: spec.competitive-landscape.appendix-evidence-gallery.001
spec_name: "Appendix Evidence Gallery"
slide_archetype: competitive-landscape
design_family: appendix-evidence-gallery
source_references:
  - source_id: src.test2
    pages: [8, 9]
    note: >-
      Single-source spec (both pages from src.test2, filed inside the deck's
      appendix section). obs.test2.p008 ("Competition Snapshot - I"): 3
      claim-labeled columns of real competitor ad screenshots, closed by a
      9-logo competitor strip. obs.test2.p009 ("Competition Snapshot - II"):
      direct sequel using the identical header block (Appendix badge + title
      + teal statement banner) but an unlabeled mosaic of screenshots and no
      closing logo strip — an OPEN structural difference, see Synthesis
      decisions.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >
  A dashed navy "Appendix" badge (top-left, identical across every appendix
  page in this deck) sits above a centered bold navy title and a full-width
  teal statement banner stating the exhibit's so-what. The slide's main body
  is entirely photographic: real competitor ad/social-post screenshot
  clippings, either grouped into three italic-quoted claim-type columns with
  thin dashed vertical rules (p008) or left as a looser, unlabeled mosaic
  (p009). p008 alone closes with a full-width row of 9 evenly-spaced
  competitor wordmark logos. No native charts, icons, or illustrative
  iconography anywhere — the evidentiary weight is entirely raw ad-creative
  imagery.
use_cases:
  - "Backup/appendix exhibits that substantiate a competitive-positioning claim with real, unedited competitor advertising creative rather than a synthesized 2x2 or feature matrix."
  - "Multi-part competitive exhibits spanning 2+ consecutive slides that need a stable, repeating header block (badge + title + statement banner) to signal continuity."
canvas:
  aspect_ratio: "16:9"
  margins: "Generous white margins around the screenshot gallery; screenshots are irregularly sized (real ad crops), not forced into a uniform grid."
layout_zones:
  - zone_id: zone-appendix-badge
    position: top-left
    approx_size: "small"
    section_id: sec-appendix-tag
  - zone_id: zone-title
    position: top-band
    approx_size: "centered"
    section_id: sec-slide-title
  - zone_id: zone-statement-banner
    position: top-band
    approx_size: "full-width, thin band"
    section_id: sec-key-message-banner
  - zone_id: zone-evidence-gallery
    position: center
    approx_size: "~80% height"
    section_id: sec-claims-columns
  - zone_id: zone-logo-strip
    position: bottom-strip
    approx_size: "full-width, thin band"
    section_id: sec-logo-strip
reading_flow: >
  Appendix badge -> title -> banner statement -> screenshot gallery (left to
  right across labeled columns on p008; loose top-to-bottom scan on p009) ->
  closing logo strip (p008 only).
color_palette:
  title_text: "#1B3A6B navy"
  banner_fill: "#4A8B96 teal"
  background: "#FFFFFF"
  evidence_content: "brand-native colors within each ad screenshot (not deck-controlled)"
typography:
  title: "Bold navy caps, centered, matching other appendix pages in this deck"
  banner: "White bold caps sentence on the teal banner"
  column_headers: "Italic serif-leaning quoted style (p008 only), distinct from the sans-serif used elsewhere in the deck"
iconography: "None — content is entirely photographic ad-screenshot evidence plus wordmark logos."
chart_patterns: []
section_archetypes:
  - section_id: sec-appendix-tag
    section_name: "'Appendix' section badge"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: competitive-landscape
    relative_position: top-left
    section_purpose: "Marks this slide's position within the deck's backup/appendix section."
    expected_content_type: "small dashed-outline rounded rectangle, bold navy 'Appendix' label"
    visual_priority: 5
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.appendix-badge.001"]
    section_specific_rules:
      - "Identical badge (position, style, wording) recurs on every appendix page in this deck (p008-p014) — a stable wayfinding marker, present and unchanged on both members."
  - section_id: sec-slide-title
    section_name: "'Competition Snapshot' exhibit title"
    section_archetype: slide-title
    parent_slide_archetype: competitive-landscape
    relative_position: top-band
    section_purpose: "Names the specific competitive-analysis exhibit and its sequence number within a multi-part series."
    expected_content_type: "bold centered navy caps title"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-key-message-banner
    section_name: "Market context statement banner"
    section_archetype: key-message-banner
    parent_slide_archetype: competitive-landscape
    relative_position: top-band
    section_purpose: "States the so-what of the exhibit."
    expected_content_type: "full-width teal banner, single bold white caps sentence"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Header block (badge + title + banner) repeats pixel-identically across both members, confirmed as a reusable competitive-landscape header pattern."
  - section_id: sec-claims-columns
    section_name: "Competitor ad-creative evidence"
    section_archetype: evidence-block
    parent_slide_archetype: competitive-landscape
    relative_position: center
    section_purpose: "Groups real competitor ad creative as evidence of positioning/marketing tactics."
    expected_content_type: "either 3 labeled claim-type columns of 2-4 screenshots each (p008), or an unlabeled mosaic of 10+ screenshots (p009)"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "OPEN CONFLICT: p008 groups screenshots under 3 italic claim-type column headers with dashed vertical rules; p009 drops all column structure for a looser, unlabeled mosaic. Both readings are kept — see Synthesis decisions."
  - section_id: sec-logo-strip
    section_name: "Competitor brand logo row"
    section_archetype: logo-strip
    parent_slide_archetype: competitive-landscape
    relative_position: bottom-strip
    section_purpose: "Establishes the full competitive set at a glance beyond the brands featured in the ad clippings above."
    expected_content_type: "evenly-spaced competitor wordmark logo row"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "OPEN CONFLICT: present on p008, entirely absent on p009 (its own extraction notes 'No closing logo strip on this page, unlike p008'). Scored optional rather than required — see Synthesis decisions."
block_schemas:
  - "blk.appendix-badge.001"
content_fit_rules:
  - "Fits raw, uncropped-to-uniform-size competitor ad/social screenshots as the primary evidentiary content — not a substitute for a synthesized comparison matrix."
  - "Column-grouping variant needs 2-4 screenshots per claim-type column (3 columns observed); mosaic variant scales more loosely to 10+ screenshots with no column constraint."
replication_rules:
  - "The header block — dashed Appendix badge, centered bold navy title, full-width teal statement banner — must repeat pixel-identically across every slide in a multi-part exhibit series, confirmed identical between both members."
  - "Evidence must remain real, unedited competitor screenshots (not stylized icons or a synthesized matrix) — this is the family's defining evidentiary register."
  - "CAVEAT: both members are from a single source deck (src.test2) — capped at 0.69 confidence per the confidence rubric regardless of the classifiers' own 0.85/0.85 per-slide scores."
flexible_rules:
  - "Internal gallery structure flexes between a labeled 3-column grid and an unlabeled mosaic — both are valid within this family; downstream generation should pick based on whether the source evidence naturally clusters into claim types."
  - "Closing logo strip is optional — present in 1 of 2 members, absent in the other with no stated reason beyond visual pacing across the 2-part series."
anti_patterns:
  - "Do not synthesize or stylize the competitor ad creative into icons or a designed matrix — the family's evidentiary power comes specifically from showing real, recognizable ad clippings."
  - "Do not drop the Appendix badge / header-block repetition partway through a multi-part exhibit series — both members confirm it must stay pixel-identical across every part."
downstream_generation_notes: >
  Treat the screenshot gallery as image-slot content sourced externally
  (actual competitor ads), not as generated/synthesized graphics — this
  family's identity depends on the evidence being visibly "real."
token_overrides:
  note: >
    Navy title color and teal banner fill are this deck's own body-slide
    palette (see src.test2 deck-tokens primary/accent colors); not verified
    against other decks' competitive-landscape treatments.
---

## Visual description

A dashed navy "Appendix" badge sits top-left, identical across every
appendix page in this deck. Below it, a centered bold navy caps title names
the specific exhibit part, followed by a full-width teal banner stating the
exhibit's so-what in bold white caps. The slide body is entirely
photographic evidence: on p008, competitor ad/social-post screenshots are
grouped into three italic-quoted claim-type columns (Efficiency, Virus/
Health, Leadership) separated by thin dashed vertical rules, closing with a
row of 9 evenly-spaced competitor wordmark logos. On p009, the same header
block repeats exactly, but the body drops the column structure for a looser,
unlabeled mosaic of 10+ screenshots packed with thin white gutters, and there
is no closing logo strip.

## When to use / when not

Use when: a competitive-positioning claim needs to be substantiated with
real, recognizable competitor advertising creative across one or more
appendix/backup exhibit slides, and a stable repeating header device (badge +
title + banner) is needed to signal a multi-part series.

When not to use: the comparison needs to be synthesized into a structured
matrix, scorecard, or 2x2 rather than shown as raw ad evidence — that calls
for a different competitive-landscape treatment (framework-diagram-zone /
comparison-criterion-row led) not covered by this family.

## Section composition

Required across both members: `deck-navigation-tab` (Appendix badge),
`slide-title`, `key-message-banner` (statement banner), `evidence-block`
(screenshot gallery). Optional: `logo-strip` (closing competitor row) —
present on p008, absent on p009.

Order: appendix badge -> title -> statement banner -> evidence gallery ->
logo strip (if present).

## Synthesis decisions

- **OPEN — gallery internal structure is not settled.** p008 groups
  screenshots into 3 labeled claim-type columns with dashed dividers; p009
  drops all grouping for a looser mosaic. Both readings are kept rather than
  averaged; `evidence-block`'s `expected_content_type` documents both forms
  and `repeat_behavior` is scored `repeated-variable` to reflect this.
- **OPEN — closing logo strip presence is not settled.** Present on p008,
  explicitly absent on p009 (p009's own extraction notes the omission).
  Scored `optional` rather than silently assumed required. With only 2
  members, the orchestrator may want a third example before deciding whether
  logo-strip presence correlates with column-grouped vs. mosaic galleries.
- Both members are from a single source deck (`src.test2`) — per the
  confidence rubric, capped at 0.69 despite 2 internally consistent
  observations (mean member confidence 0.85). `status: review-required`.

## Source gallery

- `src.test2`, p.8 (obs.test2.p008) — "Competition Snapshot - I", 3-column
  claim gallery + closing logo strip.
- `src.test2`, p.9 (obs.test2.p009) — "Competition Snapshot - II", unlabeled
  mosaic, no logo strip.
