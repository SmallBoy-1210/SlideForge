---
spec_id: spec.appendix.native-styled-data-table.001
spec_name: "Appendix — Native-Styled Backup Table / Diagram"
slide_archetype: appendix
design_family: native-styled-data-table
source_references:
  - source_id: src.test8
    pages: [9, 10, 18, 19]
    note: >-
      obs.test8.p009/p010 — "Market Statistics" 2-page pair (native
      donut/bubble charts + framework diagram + category table, light-blue
      outer border retained from the deck's non-bookend chrome).
      obs.test8.p018 — nutrient comparison table, same light-blue border,
      denser/full-bleed. obs.test8.p019 — India facility-network map +
      numbered index/legend, same border and deck font (see Synthesis
      decisions for an unresolved family-placement conflict on this record).
  - source_id: src.test2
    pages: [10]
    note: >-
      obs.test2.p010 — phase-color-coded media-budget table, deck-native
      navy header/zebra styling, no separate slide-title (badge only).
  - source_id: src.test6
    pages: [6, 7]
    note: >-
      obs.test6.p006/p007 — paired health-checkup test-breakdown tables,
      borderless grid, plain black default typography, no icons/cards.
confidence: 0.78
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >
  A plain-to-moderately-styled title (or, in one member, no separate title at
  all beyond a section badge) sits above a data table, chart, or diagram
  built natively in the deck's own authoring tool — not a pasted screenshot.
  Styling ranges from fully retained deck chrome (light-blue outer border,
  deck font, source-footnote citations) to almost entirely stripped-down
  (borderless black-on-white grids with no icons or card framing at all), but
  in every case the content is editable/native rather than a flattened
  external image, distinguishing this family from `pasted-asset-dump`.
use_cases:
  - "Presenting granular backup data (nutrient tables, budget breakdowns, facility/network detail, market-size figures) that was authored directly in the deck rather than imported from another tool."
  - "Providing the detailed evidence behind a summarized claim made earlier in the deck, at a reduced (but still native) level of design polish."
canvas:
  aspect_ratio: "16:9"
  margins: "Thin outer margin; content (table/chart/diagram) fills most of the canvas with little surrounding whitespace, denser than the plain-text-reference family."
layout_zones:
  - zone_id: zone-title
    position: "top-band"
    approx_size: "100% x 8-10%"
    section_id: sec-title
  - zone_id: zone-primary-content
    position: "full-bleed, or left-half/right-half split"
    approx_size: "~85-100% width x 70-85% height"
    section_id: sec-primary-content
  - zone_id: zone-secondary-content
    position: "right-half or left-half (companion panel, split-panel variant only)"
    approx_size: "~48% width x 70-85% height"
    section_id: sec-secondary-content
  - zone_id: zone-footnote
    position: "bottom-strip"
    approx_size: "small"
    section_id: sec-footnote
reading_flow: >
  Title (where present) labels the topic; the eye then scans the dominant
  table/chart/diagram top-to-bottom and left-to-right; in the split-panel
  variant, a framework diagram or chart on one side is read before the
  companion data table on the other; an optional source-footnote closes the
  page.
color_palette:
  background: "Plain white throughout all 7 members."
  chrome: "Light powder-blue outer border retained on test8's pages only; entirely absent on test2 and test6 members — a deck-specific chrome choice, not a fixed family value."
  table_header: "Bold navy or black header text/rows; color-coded row bands used in 2 of 7 members (test8 flag-anchored circles, test2 phase-color rows) but with no shared palette between them."
typography:
  body: "Plain sans-serif; bold reserved for headers and titles; test6 members use unstyled default black text with almost no weight contrast at all."
iconography: "None in most members; a single reused pin-marker-map icon set in test8.p019 (see blk.pin-marker-map.001)."
chart_patterns:
  - "donut / pictogram chart with themed center illustration (test8.p009)"
  - "nested-circle ('bubble-in-bubble') market-size comparison (test8.p009)"
  - "3-circle insight framework around a national-flag roundel (test8.p010)"
  - "pin-marker geographic map with numbered index/legend (test8.p019)"
section_archetypes:
  - section_id: sec-title
    section_name: "Backup-topic title"
    section_archetype: slide-title
    parent_slide_archetype: appendix
    relative_position: top-band
    section_purpose: "Labels the specific backup topic (market stats, nutrient contents, distribution network, test package name)."
    expected_content_type: "short centered or left-set bold title"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "OPEN CONFLICT: test2.p010 has no separate slide-title at all — the page's only header element is its 'Appendix' section badge, confirmed on direct inspection after the pass-1 coarse label wrongly assumed a title zone was present. 6 of 7 members do carry a distinct title; this one does not. Kept as `required` at family level per majority, with this exception flagged rather than silently dropped."
  - section_id: sec-primary-content
    section_name: "Primary data table / chart / diagram"
    section_archetype: evidence-block
    parent_slide_archetype: appendix
    relative_position: "full-bleed, or left-half/right-half (split-panel variant)"
    section_purpose: "Carries the granular backup data or diagram substantiating an earlier claim."
    expected_content_type: "multi-row/column data grid; donut/bubble chart; framework diagram with legend; geographic map with numbered index"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "OPEN placement conflict for obs.test8.p019: its own sibling record (obs.test8.p008) hints that p019 belongs to a 'single-asset-plus-title' sparse sub-family alongside p008/p017/p020. Direct examination of p019 itself (map + numbered legend, light-blue border matching p009/p010/p018, and a shared `blk.pin-marker-map.001` block already cross-referenced against test5/test6/test8) supports the native-table reading used here instead. Both readings are preserved; this is an orchestrator-level call, not resolved by this draft."
  - section_id: sec-secondary-content
    section_name: "Companion diagram or chart (split-panel variant)"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: appendix
    relative_position: "left-half or right-half"
    section_purpose: "Frames the adjacent table/chart with a macro-level diagram or second chart, in the 3 of 7 members that use a two-panel layout."
    expected_content_type: "3-circle insight diagram, donut chart, or geographic map paired with a data table"
    visual_priority: 1
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Present in test8.p009, p010, p019 (split-panel variant); absent in test8.p018, test2.p010, test6.p006/p007 (single-panel variant). Roughly balanced 3-vs-4 split — treat both as equally typical rather than picking one as canonical (see Synthesis decisions)."
  - section_id: sec-footnote
    section_name: "Source citation strip"
    section_archetype: source-footnote-strip
    parent_slide_archetype: appendix
    relative_position: bottom-strip
    section_purpose: "Discloses data source/units for the table or chart above."
    expected_content_type: "small italic citation, optionally with social-media icon row"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Present only in test8.p009/p010; absent in the other 5 members."
  - section_id: sec-assumption-note
    section_name: "Pricing / assumption note"
    section_archetype: assumption-note
    parent_slide_archetype: appendix
    relative_position: "left-third"
    section_purpose: "States pricing or basis figures so the adjacent test/data breakdown can be read against it."
    expected_content_type: "short plain-text pricing/assumption block, no border"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Only present in the test6 pair (p006, p007); absent in test8 and test2 members — a source-specific addition, not a general trait of this family."
block_schemas:
  - "blk.pin-marker-map.001"
content_fit_rules:
  - "Fits granular backup data that was built natively (table, chart, or diagram authored in the deck's own tool) rather than pasted as a flattened image."
  - "Supports either a single full-bleed table/chart panel or a two-panel diagram+table split, roughly evenly observed (4 single-panel vs. 3 split-panel members)."
  - "Tolerates a wide range of retained chrome, from a full border+font system (test8) down to fully unstyled black-on-white grids (test6) — the family's defining trait is native authorship, not a fixed level of polish."
replication_rules:
  - "Keep the primary content as editable native shapes/tables/charts — never flatten into a screenshot; that would move the slide into `pasted-asset-dump` instead."
  - "If a title is present, keep it short and topic-labeling rather than an argumentative 'so-what' sentence — none of the 7 members uses a full action-title on these pages."
  - "If using the split-panel variant, keep the companion diagram/chart to one panel and the primary table/chart to the other, roughly equal width."
flexible_rules:
  - "Retained deck chrome (outer border, font system, source citations) may range from fully present to fully absent — both extremes are attested across 3 different source decks."
  - "Presence of a separate slide-title vs. relying solely on a section badge is unresolved (see OPEN conflict on test2.p010) — treat as flexible, not required, pending more evidence."
  - "Single-panel vs. split-panel (diagram+table) structure may flex; both are roughly equally common in this sample."
anti_patterns:
  - "Do not present this content as a flattened screenshot/scan retaining a foreign font or UI chrome — that is the `pasted-asset-dump` family, a materially different treatment even when the subject matter (a data table) looks similar."
  - "Do not add the deck's full card/banner/icon system back onto these pages — even the more 'chrome-retained' members (test8) keep only a border and font, not cards or icons; the more stripped members (test6) have none of it at all."
  - "Do not treat the light-blue outer border (test8) as a shared cross-deck token — it is that deck's own non-bookend chrome, confirmed absent in the test2 and test6 members of this same family."
downstream_generation_notes: >
  When generating a native-styled backup table for a target deck, first check
  whether that deck already has a non-bookend chrome system (border, table
  header style) to reuse — if so, follow the test8-style "chrome retained"
  variant; if the target deck has no such system, the test6/test2-style
  "chrome stripped" variant is equally valid and better matches the
  archetype's usual reduced-design-care expectation.
token_overrides:
  note: >
    Outer border color, table header color, and any chart palette are
    source-deck-specific and must be scored as family-level overrides, not
    promoted into shared tokens (confirmed inconsistent even within a single
    deck — see test2's funnel-palette caveat in that source's deck-tokens
    record).
---

## Visual description

A short, plainly-styled title (in 6 of 7 members) sits above a data table,
chart, or diagram built directly in the deck's own tool. Three of seven
members split the canvas into two panels — a framework diagram or chart on
one side (a 3-circle insight framework around a national-flag roundel, a
donut/bubble market-share pair, or a pin-marker geographic map) paired with a
companion data table on the other — while the remaining four use a single
full-bleed or near-full-bleed table. Retained design chrome varies widely:
one source (test8) keeps its non-bookend outer border and deck font across
all 4 of its members here; another (test2) keeps only a navy header row and
phase-color-coded row bands, with no separate title; a third (test6) strips
away everything but plain black default text on a borderless grid. What
unifies the family is that in every member the content is native/editable —
never a pasted screenshot.

## When to use / when not

Use when backup data (tables, category breakdowns, market figures, network
maps) needs to be presented as native, editable content — even at a reduced
level of design polish — rather than as a literal external export. Do not
use when the source content is itself an external tool's screenshot, scan,
or creative asset (see `pasted-asset-dump`); do not use for pure list/index/
Q&A content with no tabular structure (see `plain-text-reference`); do not
use for a content-free transition beat (see `branded-section-divider`).

## Section composition

Required in 6 of 7 members: a topic title (`slide-title`); the 7th
(test2.p010) has no separate title, relying solely on its "Appendix" badge —
flagged as an open exception rather than silently normalized away. Required
in all 7: a primary data table/chart/diagram (`evidence-block`). Optional and
roughly evenly split: a companion framework-diagram/chart panel
(`framework-diagram-zone`), present in 3 of 7 (the split-panel variant) and
absent in 4 of 7 (the single-panel variant). Optional and source-specific: a
source-footnote strip (2 of 7, test8 only) and a pricing/assumption note (2
of 7, test6 only).

Typical order (split-panel variant): title -> framework diagram/chart
(left) -> data table (right) -> optional source footnote. Typical order
(single-panel variant): title (or badge only) -> full-bleed table -> nothing
further.

## Synthesis decisions

- **OPEN — is obs.test8.p019 in the right family?** obs.test8.p008's own
  `family_hints` groups p019 with p008/p017/p020 as a "single-asset-plus-
  title" sparse sub-family. On direct inspection, p019 itself (title + map +
  numbered-index/legend, light-blue border matching p009/p010/p018, deck
  font, and an already-cross-referenced `blk.pin-marker-map.001` block
  spanning test5/test6/test8) reads as native-styled evidence content, not a
  single flattened asset. This draft places p019 here on that stronger
  direct-inspection evidence, but the conflicting hint from its sibling
  record is preserved rather than discarded — orchestrator call.
- **OPEN — no separate title on test2.p010.** Pass-1 coarse labeling assumed
  a title zone; the record itself notes this was corrected on inspection —
  the "Appendix" badge is the only header element. This is treated as a
  genuine exception to the "title required" rule rather than smoothed into
  it.
- **OPEN — single-panel vs. split-panel structure.** 4 members use one
  full-bleed content panel; 3 use a two-panel diagram+table split. This is a
  roughly even, unresolved structural choice, not a dominant/minority
  pattern — both are recorded as equally typical.
- Two members (obs.test8.p009, obs.test8.p010) carry a `quality_flags:
  [pass1-rationale-content-mismatch]` note from extraction (the pass-1
  rationale text for each page originally described its neighbor's content);
  both were re-verified directly against renders before inclusion here, per
  their own records.
- Confidence set to 0.78 (usable): 7 observations across 3 independent
  sources, internally consistent on the core "native, not pasted" trait, but
  held below the "solid-plus" range by the two OPEN conflicts above and the
  wide chrome-retention spread (full border+font system down to fully
  unstyled).

## Source gallery

- src.test8, pages 9, 10 (obs.test8.p009, obs.test8.p010) — "Market
  Statistics" 2-page split-panel pair; light-blue border retained.
- src.test8, page 18 (obs.test8.p018) — nutrient comparison table,
  full-bleed single panel, light-blue border retained.
- src.test8, page 19 (obs.test8.p019) — India facility-network map +
  numbered index/legend, light-blue border retained (see OPEN conflict
  above on family placement).
- src.test2, page 10 (obs.test2.p010) — phase-color-coded media-budget
  table, no separate title, badge-only header.
- src.test6, pages 6, 7 (obs.test6.p006, obs.test6.p007) — paired
  health-checkup test-breakdown tables, borderless plain-black grid.
