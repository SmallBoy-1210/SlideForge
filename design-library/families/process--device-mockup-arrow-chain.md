---
spec_id: spec.process.device-mockup-arrow-chain.001
spec_name: "Device/Product-Mockup Callout Walkthrough"
slide_archetype: process
design_family: device-mockup-arrow-chain
status: review-required
confidence: 0.68
source_references:
  - source_id: src.test4
    pages: [11]
    note: "Flipkart Friends feature walkthrough -- 5 phone mockups in a single row, yellow banner title, blue chevron arrows, orange footer logo strip. Placeholder-corpus source."
  - source_id: src.test9
    pages: [3]
    note: >
      Myntra E-Wardrobe customer decision journey -- two rows of phone mockups (~4 + ~5), purple
      vertical stage-label tabs, pink arrows, no footer. secondary_archetype: solution-overview.
      Placeholder-corpus source.
  - source_id: src.others-rb-global-challenge
    pages: [8]
    note: >
      REAL-CORPUS CORROBORATION. "Dettol ProtecDoor - How it Works": an annotated exploded-view
      physical-product render (not a UI screen) with 7 pointer-line callouts explaining mechanism,
      mounting, and refill logic, plus 2 italic state labels. Uses blk.product-mockup-flow.001's
      pointer-line-callout variant, the same block already linked from test4/test9.
confidence_note: >
  This family previously rested entirely on 2 placeholder-corpus pages (test4, test9). It is now
  corroborated by one real-corpus source (others-rb-global-challenge), which independently
  confirms blk.product-mockup-flow.001's pointer-line-callout treatment and extends the family
  from UI-screen mockups to physical-product renders. Held at 0.68 (below the 0.70 usable
  threshold) because real structural conflicts remain across all three sources (see Synthesis
  decisions) and two of the three sources are still the lower-fidelity placeholder corpus.
visual_summary: >
  A step-by-step mechanism told through one or more chained device/product renders: full-width
  row(s) of phone-frame mockups (test4, test9) or a central photorealistic product render with
  radiating callouts (rb-global-challenge). A title zone sits above; the "arrow-chain" variant
  connects mockups left-to-right with directional arrows and per-screen highlight callouts, while
  the "annotated-render" variant instead surrounds one dominant render with magenta pointer-line
  callouts explaining each functional detail. Both are recorded as valid instances of this family
  because they share the same core evidentiary logic: the device/product image itself IS the
  mechanism explanation, with no separate diagram.
use_cases:
  - "Walking an audience through a proposed app/feature's user flow screen-by-screen, where the interface is the evidence"
  - "Explaining how a physical product works via an annotated exploded/mounted render with callouts, rather than an abstract diagram"
canvas:
  aspect_ratio: "16:9"
  grid: "top-band title zone + either 1-2 full-width rows of device mockups (arrow-chain variant) or one large central render surrounded by callouts (annotated-render variant)"
  margins: "generous whitespace framing the render(s); even spacing between mockups within a row"
layout_zones:
  - zone_id: title-zone
    position: "top-band"
    approx_size: "100% x ~10-15%"
    section_id: sec-slide-title
  - zone_id: device-render-zone
    position: "center"
    approx_size: "~70-100% x ~60-75%"
    section_id: sec-device-render
  - zone_id: callout-layer
    position: "overlaid on / surrounding the render(s)"
    approx_size: "varies"
    section_id: sec-callout-layer
  - zone_id: footer
    position: "bottom-strip"
    approx_size: "100% x ~5%"
    section_id: sec-footer-branding
reading_flow: >
  Title names the feature/product; in the arrow-chain variant the eye follows the mockup row
  strictly left-to-right; in the annotated-render variant the eye lands on the dominant central
  render first, then follows pointer lines/arrows outward to each callout roughly clockwise.
color_palette:
  test4_reading: "#FFFFFF background / #FFC220 yellow title banner / blue connector arrows / #F2662A orange footer"
  test9_reading: "#FFFFFF background / #5B2C8C purple stage-label tabs and arrows / #EC1279 pink accents"
  rb_global_challenge_reading: "#E5197D magenta pointer-line callouts / #4B2D72 deep purple title gradient / #4E9A51 product-brand green"
  conflict_note: "OPEN -- no shared accent color across the three sources. Do not average into one canonical hue."
typography:
  family: "sans-serif in all three sources"
  weight_contrast: "bold caps banner/title headlines in all instances; regular-weight callout/caption text"
iconography: >
  Realistic phone-frame mockups (test4, test9) or a photorealistic physical-product render
  (rb-global-challenge); real in-app UI or product-brand chrome reproduced inside the image
  itself, not a standalone decorative icon set.
chart_patterns:
  - "None -- the mechanism is communicated entirely through the device/product image(s), not axis charts or frameworks"
section_archetypes:
  - section_id: sec-slide-title
    section_name: "Walkthrough/topic title"
    section_archetype: slide-title
    parent_slide_archetype: process
    relative_position: top-band
    section_purpose: "Names the interface/feature/product before the render is shown."
    expected_content_type: "full-width filled banner (test4), plain title + category tag (test9), or gradient topic bar (rb-global-challenge)"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-device-render
    section_name: "Device/product render"
    section_archetype: product-mockup
    parent_slide_archetype: process
    relative_position: "center, full-width or full-bleed"
    section_purpose: "Carries the mechanism entirely through the rendered device/product image(s)."
    expected_content_type: "4-5 chained phone mockups in a row (arrow-chain variant) or 1 primary + 2-3 supporting close-up renders (annotated-render variant)"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.product-mockup-flow.001"]
    section_specific_rules:
      - "OPEN structural variant: arrow-chain (test4, test9 -- multiple discrete mockups connected left-to-right by directional arrows) vs. annotated-render (rb-global-challenge -- one dominant render with radiating pointer-line callouts, no arrow chain between multiple screens). Both are valid readings of the block; not merged into one canonical shape."
  - section_id: sec-callout-layer
    section_name: "Mechanism callouts"
    section_archetype: annotation-layer
    parent_slide_archetype: process
    relative_position: "overlaid on / surrounding the render(s)"
    section_purpose: "Directs attention to the specific UI control or product detail relevant to each step."
    expected_content_type: "per-screen highlight box (test4), single entry-point marker (test9), or 7 pointer-line callouts + 2 state labels (rb-global-challenge)"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "OPEN: callout density and connector style vary widely -- red rectangle per screen (test4), single dashed circle (test9), magenta pointer lines + blue directional arrows (rb-global-challenge). Not normalized to one style."
  - section_id: sec-footer-branding
    section_name: "Deck/sponsor footer lockup"
    section_archetype: logo-strip
    parent_slide_archetype: process
    relative_position: bottom-strip
    section_purpose: "Persistent deck/sponsor branding."
    expected_content_type: "logo lockup on a colored bar or in a corner"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Present in test4 and rb-global-challenge; absent in test9."
block_schemas:
  - "blk.product-mockup-flow.001"
content_fit_rules:
  - "Fits a UI/app feature walkthrough with 4-9 discrete screen states, OR a single physical product whose mechanism is best shown via an annotated render"
  - "Works whether the mechanism needs a discrete arrow-chained sequence or one dominant annotated render"
replication_rules:
  - "Keep the device/product render as the entire evidentiary content -- no separate abstract diagram alongside it"
  - "Use exactly one connector style (arrows or pointer-lines) per instance -- do not mix styles within a single flow"
flexible_rules:
  - "Render count/rows may flex from a single dominant render to 2 rows of ~5 mockups each"
  - "Connector/callout style (arrow-chained boxes vs. pointer-line callouts) may vary by content type (UI screens vs. physical product)"
  - "Content type may be a UI screen sequence or a physical product exploded/mounted view"
anti_patterns:
  - "Do not silently pick one connector/callout style as canonical for this family -- both arrow-chain and pointer-line-annotation variants are recorded as OPEN, source-specific readings"
  - "Do not add axis charts or abstract framework diagrams -- this family's defining trait is that the mechanism is shown purely via the device/product image(s)"
downstream_generation_notes: >
  blk.product-mockup-flow.001 now carries corroborating source_references spanning src.test4,
  src.test9, and src.others-rb-global-challenge (its "pointer-line callout" variant, previously
  seen only on that same deck's p007), plus finance-idfc-fame-2024 p004's triple-mockup row (not
  included as a full family member here because that page's overall composition is a much denser
  multi-diagram composite -- see multi-diagram-mechanism-composite -- but noted for block-level
  traceability).
---

## Visual description

A feature/product mechanism communicated entirely through device or product renders. A title zone
sits at the top. Below it, either (a) one or two full-width rows of chained phone mockups
connected by directional arrows and per-screen highlight callouts (test4, test9), or (b) one
dominant photorealistic product render surrounded by pointer-line callouts explaining each
functional detail (rb-global-challenge). An optional footer/logo strip may close the composition.

## When to use / when not

**Use when:** the slide's entire argument is "here is what the interface/product actually looks
like and how it works" -- no chart, framework, or table is needed because the rendered
image(s) themselves are the evidence.

**Avoid when:** the process being explained is not device/product-mediated, or requires an
abstract diagram of relationships rather than a literal rendering -- see `annotated-node-network`
or `chevron-step-sequence` instead.

## Section composition

Required across all three observations: `slide-title`, the device/product render
(`product-mockup`), and a callout layer (`annotation-layer`). Optional: a footer/logo strip
(present in 2/3). Observed ordering agrees: title, then render(s), with callouts overlaid on or
surrounding the render.

## Synthesis decisions

- **OPEN -- title treatment.** No shared chrome across the three sources (filled banner vs. plain
  text + tag vs. gradient topic bar). Not averaged.
- **OPEN -- arrow-chain vs. annotated-render structural variant.** test4/test9 chain multiple
  discrete device mockups with directional arrows; rb-global-challenge instead surrounds one
  dominant render with pointer-line callouts and carries no multi-screen arrow chain. Both are
  kept as valid readings of `blk.product-mockup-flow.001` rather than merged into one shape.
- **OPEN -- connector/callout styling.** No shared color or convention; see `color_palette`.
- Confidence held at 0.68, below the usable threshold: real cross-source corroboration now exists
  (a genuine improvement over the placeholder-only prior version of this family), but the
  structural variant above plus the continued reliance on 2 placeholder-corpus sources keep this
  below 0.70. Orchestrator review recommended, particularly to judge whether the arrow-chain and
  annotated-render variants should eventually split into two families as more real-corpus evidence
  accumulates.

## Source gallery

- `obs.test4.p011` -- Flipkart Friends feature walkthrough: single row, 5 phone mockups, yellow
  banner title, blue arrows, red per-screen callouts, orange footer.
- `obs.test9.p003` -- Myntra E-Wardrobe journey: two rows (~4 + ~5 mockups), purple stage tabs,
  pink arrows, single entry-point annotation, no footer.
- `obs.others-rb-global-challenge.p008` -- Dettol ProtecDoor "How it Works": annotated exploded
  product render, 7 magenta pointer-line callouts, 2 italic state labels, sponsor/competition
  footer.
