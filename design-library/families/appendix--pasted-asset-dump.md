---
spec_id: spec.appendix.pasted-asset-dump.001
spec_name: Appendix — Pasted / Screenshot Asset Dump
slide_archetype: appendix
design_family: pasted-asset-dump
source_references:
- source_id: src.test8
  pages:
  - 8
  - 20
  note: obs.test8.p008 — claymation-ad video-still screenshot mounted on a TV-stand
    mockup graphic. obs.test8.p020 — a single flattened print-ad poster image. Both
    single-asset-plus-title, sparse.
- source_id: src.test5
  pages:
  - 14
  - 15
  note: obs.test5.p014 — full-bleed geographic demand heat-map, a raw web-map tool
    export with no template chrome at all. obs.test5.p015 — Anylogistix network-diagram
    screenshot (per this source's own deck-tokens page-reference index) with hand-added
    crimson callouts and an "Educational use only" watermark; no title, no chrome.
- source_id: src.test2
  pages:
  - 11
  - 12
  - 13
  - 14
  note: obs.test2.p011 — 3 raw Facebook Ads Manager UI screenshots with a red-circle
    annotation and a restated stat-cluster, plus 2 word-cloud graphics. obs.test2.p012/p013/p014
    — a fixed 3-page raw document-facsimile spread of a Qualtrics survey export, native
    tool styling and pagination retained verbatim.
- source_id: src.test6
  pages:
  - 12
  note: obs.test6.p012 — 3 unrelated pasted third-party table screenshots (IRDAI regulatory
    table, an ML-cost table, an influencer-pricing table), each retaining its own
    distinct foreign styling.
- source_id: src.test3
  pages:
  - 4
  note: obs.test3.p004 — pasted-Excel segment-scoring and K-means iteration tables
    plus a native-look cluster scatter chart and an embedded Excel-worksheet icon;
    deck's own dashed-corner motif and logo lockup persist around the pasted content.
confidence: 0.55
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'Content that was authored by an external tool, not the deck itself,
  is pasted in largely unedited — a UI screenshot, a document/survey-instrument scan,
  a creative advertisement asset, a raw map/network-diagram export, or a multi-table
  collage of third-party sources — and presented under a plain (sometimes entirely
  absent) deck title. Foreign fonts, foreign colors, native pagination/watermarks,
  and mismatched UI chrome are retained verbatim rather than restyled to the deck''s
  own system. This is the archetype''s clearest "reduced design care" signal, but
  it spans at least 5 structurally distinct sub-treatments (see Synthesis decisions)
  rather than one uniform layout.

  '
use_cases:
- Presenting a creative/advertising asset (poster, video still) as a literal reference
  image rather than a redesigned exhibit.
- Documenting research/analytical methodology via unedited tool screenshots (ad-platform
  UI, survey-export scans, modeling-tool network diagrams, web-map exports) as proof
  of process.
- Citing multiple third-party source tables/reports as backup evidence without normalizing
  their formatting to the deck's own style.
canvas:
  aspect_ratio: '16:9'
  margins: Highly variable — from zero chrome/zero margin (full-bleed raw exports)
    to generous whitespace around a single centered asset; no consistent margin discipline
    across members.
layout_zones:
- zone_id: zone-title
  position: top-band, or absent
  approx_size: 0-100% width x 0-10% height
  section_id: sec-title
- zone_id: zone-pasted-asset
  position: center, full-bleed, top-two-thirds, or split multi-panel — varies by sub-treatment
  approx_size: varies widely; see Synthesis decisions
  section_id: sec-pasted-content
- zone_id: zone-added-annotation
  position: adjacent to the pasted asset
  approx_size: small
  section_id: sec-added-annotation
reading_flow: 'Where a title exists, it labels the asset first; otherwise the pasted
  image itself is the sole focal point. Multi-element members (screenshot collages,
  annotated screenshots) are read left-to-right or top-to-bottom across the pasted
  pieces, with any deck-added annotation/callout read last as an overlay on top of
  the foreign content.

  '
color_palette:
  background: Plain white or the deck's own default canvas in all 10 members; the
    pasted content itself carries its own unrelated palette in every case.
  foreign_styling: Each pasted asset retains its own source palette/font verbatim
    — Qualtrics native sans-serif and black/white form fields (test2), Facebook Ads
    Manager UI chrome (test2), Google Sheets/Statista/ML-report default palettes (test6,
    test3), web-map choropleth greens/yellows/reds (test5), claymation/print-ad creative
    colors (test8). None of these should be read as deck-level or shared tokens.
typography:
  body: Deck's own plain title font where a title exists; otherwise no deck typography
    appears on the page at all — the pasted content's native font is the only type
    present.
iconography: None deck-authored; native UI icons (radio buttons, checkboxes, sliders,
  browser chrome) appear unstyled inside the pasted screenshots themselves (test2).
chart_patterns:
- choropleth/heat-map web-tool export (test5.p014)
- node-link network-topology tool export (test5.p015)
- frequency-weighted word-cloud graphic (test2.p011)
- pasted third-party bar/pie charts and tables with default source-tool palettes (test6.p012,
  test3.p004)
section_archetypes:
- section_id: sec-title
  section_name: Asset label (where present)
  section_archetype: slide-title
  parent_slide_archetype: appendix
  relative_position: top-band
  section_purpose: Names the pasted asset or backup topic, when a title is present
    at all.
  expected_content_type: short centered or left-set bold title
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - 'OPEN CONFLICT: present in 8 of 10 members (test8 both, test2 all 4, test6, test3);
    entirely absent in test5''s 2 members, which have zero template chrome of any
    kind (''the most reduced design care page in the appendix'' per obs.test5.p014''s
    own family_hints). Scored optional at family level rather than required, to honor
    this real split.'
- section_id: sec-pasted-content
  section_name: Pasted / flattened external content
  section_archetype: evidence-block
  parent_slide_archetype: appendix
  relative_position: center, full-bleed, top-two-thirds, or split multi-panel
  section_purpose: Presents externally authored content (screenshot, scan, creative
    asset, map/diagram export, third-party table) as backup evidence without redesigning
    it.
  expected_content_type: single flattened image (creative asset, mockup screenshot,
    map/diagram export); multi-page document facsimile; or 2-3 unrelated pasted tables/screenshots
    on one slide
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Structural variance across members is high, not merely cosmetic — see the 5 named
    sub-treatments under Synthesis decisions. Some members' own extraction records
    classify this zone as `hero-visual` (test8.p020), `product-mockup` (test8.p008,
    test2.p011), `chart-zone` (test5.p014), `framework-diagram-zone` (test5.p015),
    or `evidence-block` (test2.p012-014, test6.p012, test3.p004) rather than one consistent
    archetype. `evidence-block` is used here as the umbrella label; the alternate
    readings are preserved, not discarded.
- section_id: sec-added-annotation
  section_name: Deck-added callout on pasted content
  section_archetype: annotation-layer
  parent_slide_archetype: appendix
  relative_position: adjacent to the pasted asset
  section_purpose: Highlights or restates a specific figure/detail within the otherwise-unedited
    pasted content, making it legible or emphasized.
  expected_content_type: red circle + leader line pointing at a UI element (test2.p011);
    hand-added crimson callout labels on a network diagram (test5.p015)
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Only 2 of 10 members add any annotation at all (test2.p011, test5.p015); the other
    8 present the pasted content with zero added emphasis.
block_schemas:
- blk.ruled-comparison-table.001
- blk.section-header-chip.001
content_fit_rules:
- Fits content whose authoritative form already exists outside the deck (a survey
  export, an ad-platform screenshot, a modeling-tool diagram, a third-party report
  table, a finished creative asset) and where re-authoring it natively would lose
  fidelity or is not worth the effort for backup-only material.
- Tolerates a title zone or its complete absence — both are attested, roughly 8:2.
- Accommodates 1 to 3 pasted elements per slide; more than 3 unrelated sources on
  one page (test6.p012) is the observed upper bound.
replication_rules:
- Preserve the pasted content's native font, color, and chrome (UI elements, pagination,
  watermarks) verbatim — do not restyle it to match the deck's own system; doing so
  would misrepresent the source and is explicitly called out as inauthentic across
  every contributing observation.
- If a title is present, keep it plain (no banner/pill/card fill) — none of the 8
  titled members uses the deck's full branded-title treatment here.
- Keep any added annotation minimal (a single circle/leader-line or restated figure)
  rather than layering a full interpretive framework onto the pasted content.
flexible_rules:
- Title presence/absence flexes entirely by source deck convention — some decks label
  every appendix page, others (test5) drop all chrome including a title.
- Number and arrangement of pasted elements (single asset vs. 2-3 table collage vs.
  fixed multi-page spread) flexes with the underlying backup material's own shape.
- Whether a restated/legible callout accompanies illegible screenshot detail (test2.p011's
  restated 137.3M stat) is optional and content-dependent.
anti_patterns:
- Do not redesign or re-skin the pasted content to match the deck's brand system —
  every contributing observation treats verbatim retention of foreign styling as the
  defining, deliberate signal of this family, not a flaw to fix.
- Do not treat any single sub-treatment (single-asset, document-facsimile, screenshot-collage,
  chrome-free export, annotated-screenshot) as representative of the whole family
  without checking which one a target case actually needs — see Synthesis decisions.
- Do not confuse this family with `native-styled-data-table` — if the content was
  authored directly in the deck's own tool (even plainly), it belongs there instead,
  not here.
- Do not assume a title/badge is always present — 2 of 10 members have literally zero
  deck-authored chrome on the page.
downstream_generation_notes: 'This is the least design-specifiable family in the appendix
  archetype by construction: its entire identity is "insert the external asset as-is."
  Generation should treat retrieval of this family as a signal to embed the target
  content as a flattened image/scan rather than attempt to re-author it as editable
  native shapes — the opposite generation strategy from `native-styled-data-table`.

  '
token_overrides:
  note: 'No token values should be drawn from this family for shared-token synthesis
    — every contributing deck-tokens record for these sources explicitly flags pasted/appendix
    content as noise, not signal (see e.g. src.test8''s deck-tokens: "Pasted external-tool
    screenshots (p014, p016) are noise, not signal — flag for exclusion from typography/color
    token synthesis," and src.test6''s: "appendix pages should not be used to infer
    shared visual tokens for this source").'
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

Ten observations across five decks share one defining trait: the slide's
main content was made by a tool other than the deck's own authoring
software, and is presented largely unedited. Concretely this takes at least
five distinct shapes: (1) a single flattened creative/product asset under a
plain title (a print-ad poster; a claymation-ad video still on a TV-stand
mockup graphic) — sparse, generous whitespace; (2) a chrome-free raw tool
export with no title and no deck styling at all (a web-map heat-map image; a
supply-chain modeling tool's network diagram, watermarked "Educational use
only"); (3) a fixed 3-page document facsimile of a survey instrument,
retaining the source tool's own fonts, pagination ("Page X of 6"), and a
black spine-divider convention, unchanged across all 3 pages; (4) a
multi-source screenshot collage, where 2-3 completely unrelated pasted
tables (a regulatory report, a cost-model table, a pricing-tier grid) sit on
one slide with no shared formatting between them; and (5) an annotated
screenshot set, where raw ad-platform UI screenshots carry a deck-added red
circle + leader line pointing at a key figure, which is then restated in
deck-native bold type for legibility, alongside supplementary word-cloud
graphics. All five sub-treatments share the "insert as-is" identity but
differ substantially in structure, element count, and whether any deck
chrome survives at all.

## When to use / when not

Use when the backup material's authoritative form is external to the deck
(a completed creative asset, a tool export, a survey/document scan, a
third-party report) and preserving that source's own presentation is more
valuable or more honest than re-authoring it. Do not use when the content
was built in the deck itself, however plainly (see
`native-styled-data-table`); do not use for pure text/list reference content
with no pasted visual element (see `plain-text-reference`); do not use for a
content-free transition beat (see `branded-section-divider`).

## Section composition

Optional across the family as a whole: a plain asset-label title
(`slide-title`), present in 8 of 10 members, entirely absent in 2 (the
chrome-free raw-export sub-treatment). Required: one or more pasted/flattened
external elements (`evidence-block`, though individual members' own records
alternatively classify this zone as `hero-visual`, `product-mockup`,
`chart-zone`, or `framework-diagram-zone` — see Synthesis decisions).
Optional: a deck-added annotation/callout layer (`annotation-layer`),
present in only 2 of 10 members.

No single typical order applies across all five sub-treatments; within each
sub-treatment the order is: (title, if present) -> pasted asset(s) -> (added
annotation/restated stat, if present).

## Synthesis decisions

- **OPEN — this family is a deliberately broad treatment-mode bucket, not a
  tight visual family.** Per the task's own framing for this archetype
  ("raw screenshot dumps" as one of the expected treatment modes), the 5
  sub-treatments identified above are kept unified rather than split into 4
  additional single-source families. This is a legitimate reading of the
  brief, but it is flagged loudly: the internal variation here (single image
  vs. 3-page document spread vs. 3-table collage vs. chrome-free full-bleed
  export vs. annotated screenshot-with-restated-stat) is structural, not
  cosmetic, and the confidence score below is set low specifically to
  reflect that. If the orchestrator wants tighter families, ready-made
  splits are:
  - `flattened-creative-asset` — test8.p020, test8.p008 (single-source,
    would cap at 0.69)
  - `raw-tool-export` — test5.p014, test5.p015 (single-source, would cap at
    0.69)
  - `document-facsimile-spread` — test2.p012, test2.p013, test2.p014
    (single-source, would cap at 0.69)
  - `multi-source-screenshot-collage` (incl. annotated screenshots) —
    test6.p012, test3.p004, test2.p011 (3 sources, not single-source-capped)
- **OPEN — content-zone section archetype disagreement.** No single section
  archetype was used consistently across members for the pasted-content
  zone: `hero-visual` (test8.p020), `product-mockup` (test8.p008,
  test2.p011), `chart-zone` (test5.p014), `framework-diagram-zone`
  (test5.p015), `evidence-block` (test2.p012-014, test6.p012, test3.p004).
  `evidence-block` is used here only as an umbrella label for the frontmatter
  schema; the alternate per-member readings are the more precise truth and
  are preserved in this note rather than overwritten.
- **OPEN — title presence.** 8 of 10 members carry a plain title; test5's 2
  members carry none, which its own record calls "the most 'reduced design
  care' page in the appendix ... consistent with a raw tool-export backup
  slide." This is a real, not cosmetic, structural difference.
- Confidence set to 0.55 (review-required) — deliberately below the
  "solid" band despite 5 corroborating sources, because the family's
  internal structural heterogeneity (documented above) is higher than any
  other appendix family drafted in this batch. This is an honest reflection
  of thin cohesion, not thin observation count.

## Source gallery

- src.test8, page 8 (obs.test8.p008) — claymation-ad video-still on a
  TV-stand mockup graphic.
- src.test8, page 20 (obs.test8.p020) — flattened print-ad poster image.
- src.test5, page 14 (obs.test5.p014) — full-bleed geographic heat-map, no
  chrome.
- src.test5, page 15 (obs.test5.p015) — Anylogistix network-diagram
  screenshot with hand-added callouts, no chrome.
- src.test2, page 11 (obs.test2.p011) — annotated Facebook Ads Manager
  screenshots + word clouds.
- src.test2, pages 12, 13, 14 (obs.test2.p012, obs.test2.p013,
  obs.test2.p014) — 3-page raw Qualtrics survey-instrument facsimile.
- src.test6, page 12 (obs.test6.p012) — 3-source pasted table collage
  (IRDAI, ML-cost, influencer-pricing).
- src.test3, page 4 (obs.test3.p004) — pasted-Excel scoring/iteration
  tables + native-look cluster chart + embedded workbook icon.
