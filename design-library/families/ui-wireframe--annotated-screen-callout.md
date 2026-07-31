---
spec_id: spec.ui-wireframe.annotated-screen-callout.001
spec_name: "Annotated Screen-Callout Wireframe"
slide_archetype: ui-wireframe
design_family: annotated-screen-callout
status: review-required
confidence: 0.68
source_references:
  - source_id: src.marketing-itc-interrobang-2024
    pages: [13, 14, 15, 16, 17, 18]
    note: >-
      Six near-identical pages: a full-width solid-orange title band naming the
      feature/screen, a two-column layout (one phone-mockup + its own leader-line
      callouts per column), a decorative center-gutter "WIREFRAMES" word, and a
      dark-orange footer logo band. The strongest, most internally consistent
      block of evidence in this family (blk.section-header-chip.001 +
      blk.product-mockup-flow.001 + blk.dual-logo-header.001 linked throughout).
  - source_id: src.strategy-mmt-young-turks
    pages: [7, 8]
    note: >-
      "APPENDIX - WIREFRAMES" red banner + phone mockups with red-boxed
      leader-line callouts, asymmetric column split (1 mockup left / 2 mockups
      right on p007; 1 mockup left / a reference-list zone right on p008, the
      latter a flagged hybrid with reference-list, confidence 0.65).
  - source_id: src.strategy-asianpaintschainreaction
    pages: [5]
    note: >-
      Single desktop-monitor dashboard mockup with 7 numbered, color-keyed pin
      callouts radiating to matching dashed-border caption boxes — same
      "device + pointer-callout" grammar generalized from a phone screen to a
      desktop dashboard. Secondary archetype: solution-overview.
  - source_id: src.strategy-kotak
    pages: [16]
    note: >-
      Zoomed single-screen expansion of a product/payment quadrant (web-card
      style, not phone-bezel) carrying one pointer-line popup callout ("Money
      Back"), surrounded by non-mockup sections (payment panel, benefits list,
      testimonials). Secondary archetype: solution-overview, confidence 0.73.
confidence_note: >
  Mean of contributing observation confidences ≈ 0.79 (0.82x5, 0.80, 0.85, 0.65,
  0.76, 0.73). Held down to 0.68 rather than bumped for "4 consistent sources"
  because the four decks disagree materially on device type (phone bezel vs.
  desktop monitor vs. web-card panel), callout geometry (boxed leader-line vs.
  radial numbered pin vs. inline popup), and banner color/shape (orange chip vs.
  red band vs. none) — see Synthesis decisions. The 6-observation marketing-itc
  run is internally very strong on its own; the other three decks each
  contribute a single, structurally distinct instance.
visual_summary: >
  One or two hero screens (a phone mockup, a desktop dashboard, or a web-style
  card panel) dominate the canvas, each explained by pointer/leader-line
  callouts that connect a specific on-screen element to a short caption. Unlike
  a data-heavy solution pitch, the callouts name UI elements and behaviors, not
  arguments. A title/banner zone sits above naming the screen or feature; deck
  chrome (logo strip, footer band) is common but not universal.
use_cases:
  - "Documenting one or two specific app/web screens in enough annotated detail that a reviewer can see exactly which control does what, without walking a multi-step journey."
  - "Grounding a solution pitch's UI claims in a real or high-fidelity mockup with numbered/pointed callouts rather than a bare screenshot."
canvas:
  aspect_ratio: "16:9"
  grid: "top-band title/banner + 1-2 hero device/screen zones with adjacent or overlaid callouts; optional footer chrome"
  margins: "generous whitespace around each device frame; callouts placed in adjacent gutters or directly overlaid, never crowding the screen edge-to-edge"
layout_zones:
  - zone_id: title-band
    position: "top-band"
    approx_size: "100% x ~10-15%"
    section_id: sec-title
  - zone_id: mockup-primary
    position: "left-column (qualifier: or full-width center for a single desktop/card screen)"
    approx_size: "~45-100% x ~60-75%"
    section_id: sec-mockup
  - zone_id: mockup-secondary
    position: "right-column"
    approx_size: "~45% x ~60-75%"
    section_id: sec-mockup
  - zone_id: annotation-overlay
    position: "adjacent to or overlaid on mockup zone(s)"
    approx_size: "variable, per-callout"
    section_id: sec-annotation
  - zone_id: footer-chrome
    position: "bottom-strip"
    approx_size: "100% x ~5%"
    section_id: sec-logo-footer
reading_flow: >
  Title/banner first, then the eye settles on the hero screen(s) left-to-right
  (or, for a single desktop dashboard, radially around the numbered pins);
  each callout is read off its pointer line rather than in a fixed scan order.
color_palette:
  marketing-itc-reading: "#E8792C chrome orange (banner, callout borders) / #000000 text / #FFFFFF canvas"
  strategy-mmt-reading: "#C41E24 deep red (banner, callout borders, leader lines) / #000000 text / #FFFFFF canvas"
  strategy-asianpaintschainreaction-reading: "#4B2683 purple / #F7941E orange / #E63329 red / #2E9E4F green / #1F9BD8 blue — 5 distinct callout-pin colors on one slide, no single accent"
  strategy-kotak-reading: "#7B2D8E purple in-app chrome / #4B2E83 popup header / #D9D9D9 grey card headers"
  conflict_note: "OPEN — no shared accent color across the 4 decks; each deck's own brand token drives the callout-border/banner color. Do not average into one canonical hue."
typography:
  family: "sans-serif in all four decks"
  weight_contrast: "bold banner/title text in all sources; callout caption weight ranges from bold (kotak popup) to regular (marketing-itc, strategy-mmt)"
iconography: >
  Realistic in-app/on-screen UI chrome (buttons, form fields, status bars, nav
  icons) reproduced inside the mockups themselves — this is screenshot content,
  not the deck's own icon vocabulary. Deck-level iconography, where present, is
  limited to small corner glyphs (home icon on marketing-itc) or none at all.
chart_patterns:
  - "None as standalone chart-zones — any chart-like element (e.g. kotak's embedded PQS trend line) is screenshot content inside a mockup, not a slide-level chart"
section_archetypes:
  - section_id: sec-title
    section_name: "Screen/feature name banner"
    section_archetype: slide-title
    parent_slide_archetype: ui-wireframe
    relative_position: top-band
    section_purpose: "Names the specific screen or feature documented on this slide — a topic label, not a claim sentence."
    expected_content_type: "short heading, e.g. 'HOME PAGE KUNDLI SCREEN', 'APPENDIX - WIREFRAMES', 'ColourTrack360 Prototype & Technology Integration'"
    visual_priority: 1
    linked_block_schema_ids: ["blk.section-header-chip.001"]
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Chrome differs materially by source: solid-orange full-width band (marketing-itc), solid-red full-width band (strategy-mmt), plain header + purple chip (strategy-asianpaintschainreaction), plain claim-style line (strategy-kotak). Not merged into one canonical treatment — see Synthesis decisions."
  - section_id: sec-mockup
    section_name: "Hero device/screen mockup"
    section_archetype: product-mockup
    parent_slide_archetype: ui-wireframe
    relative_position: "left-column and/or right-column (qualifier: or full-width center for a single desktop/card screen)"
    section_purpose: "Shows the actual interface — the slide's primary evidence — as one or two hero screens rather than a longer connected sequence."
    expected_content_type: "1-2 phone-bezel, desktop-monitor, or bezel-less device frames with a full UI screenshot"
    visual_priority: 1
    linked_block_schema_ids: ["blk.product-mockup-flow.001"]
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Device type is NOT fixed: phone bezel (marketing-itc, strategy-mmt), desktop monitor frame (strategy-asianpaintschainreaction), bezel-less web/card panel (strategy-kotak p016). This spans a wider visual register than typical 'cosmetic' variation — flagged OPEN."
      - "Column count is 1 (strategy-asianpaintschainreaction, strategy-kotak p016) or 2 (marketing-itc, strategy-mmt) — do not assume two columns is the default."
  - section_id: sec-annotation
    section_name: "Pointer/leader-line callouts"
    section_archetype: annotation-layer
    parent_slide_archetype: ui-wireframe
    relative_position: "adjacent to or overlaid on the mockup zone"
    section_purpose: "Explains specific on-screen UI elements or behaviors, each tied to a precise point on the screen rather than to a general argument."
    expected_content_type: "1-7 bordered caption boxes connected by leader lines, or numbered color-keyed pins radiating from the screen"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Geometry varies: boxed leader-line callouts pointing from a caption to a screen region (marketing-itc: 1-4 per column; strategy-mmt: 1 per mockup); 7 numbered, color-matched radial pins (strategy-asianpaintschainreaction); a single inline popup-style callout (strategy-kotak p016). Kept as one section archetype but the geometry difference is flagged OPEN, not smoothed into 'boxes with leader lines' as the default."
      - "Callout count flexes with screen complexity (observed range: 1-7)."
  - section_id: sec-logo-footer
    section_name: "Footer/deck-chrome logo band"
    section_archetype: logo-strip
    parent_slide_archetype: ui-wireframe
    relative_position: bottom-strip
    section_purpose: "Persistent deck-chrome branding, present even on a content-dense annotated screen."
    expected_content_type: "single small logo mark on a colored full-width band"
    visual_priority: 5
    linked_block_schema_ids: ["blk.dual-logo-header.001"]
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Present in marketing-itc (all 6 pages) and absent/unclear in the other three decks — thin evidence for this section beyond the marketing-itc run."
  - section_id: sec-context-panel
    section_name: "Surrounding rationale/evidence/proof panel"
    section_archetype: supporting-rationale
    parent_slide_archetype: ui-wireframe
    relative_position: "flanking the mockup (top-left intro paragraph, right-third evidence table, or bottom testimonial/benefit cards)"
    section_purpose: "Frames or backs up the mockup with descriptive text, a feasibility table, or social proof, when the slide is doing double duty as a solution pitch."
    expected_content_type: "italic intro paragraph, capability-to-vendor table, benefit list, or testimonial cards"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Observed only in strategy-asianpaintschainreaction (intro paragraph + tech-stack table) and strategy-kotak p016 (benefits list + testimonials) — thin, single-deck-each evidence; not present at all in the marketing-itc or strategy-mmt members. Included for traceability, not as a required composition element."
block_schemas:
  - "blk.product-mockup-flow.001"
  - "blk.section-header-chip.001"
  - "blk.dual-logo-header.001"
content_fit_rules:
  - "Fits documenting 1-2 screens in depth with 1-7 UI-element callouts — not a multi-screen journey (see spec.ui-wireframe.multi-screen-flow.001 for that case)."
  - "Works whether the device shown is a phone, a desktop dashboard, or a bezel-less web/card panel."
replication_rules:
  - "Every callout must originate from a specific on-screen element (leader line, pointer, or numbered pin) and terminate in a short caption — never a freestanding comment unconnected to the screen (this is the archetype's defining signal per the taxonomy)."
  - "Do not substitute a bare 'Wireframes' heading with no device frame for this family — the taxonomy explicitly rules that out as non-evidence."
flexible_rules:
  - "Device type may be a phone bezel, a desktop monitor frame, or a bezel-less photo/card panel."
  - "Column count may be 1 or 2."
  - "Callout geometry may be boxed leader-lines, radial numbered pins, or a single inline popup — this spec keeps all three as valid within the family (see Synthesis decisions) rather than picking one as canonical."
  - "An optional surrounding rationale/evidence/proof panel may appear when the slide also functions as a solution pitch."
anti_patterns:
  - "Do not use this family for 3+ screens connected in a left-to-right narrative sequence — that is spec.ui-wireframe.multi-screen-flow.001, a structurally distinct pattern."
  - "Do not treat a callout as valid annotation-layer content if it is not tied to a specific screen element by a visible pointer/line/pin."
  - "Do not silently pick one device type (e.g. phone bezel) as 'the' canonical mockup shape for this family — four sources give four different device types."
downstream_generation_notes: >
  This family shares blk.product-mockup-flow.001 with spec.ui-wireframe.multi-screen-flow.001;
  the discriminator for which spec to retrieve is screen count and connection style
  (1-2 independently annotated screens here vs. 3+ arrow/sequence-connected screens there),
  not the block schema itself.
---

## Visual description

One or two hero screens — a phone mockup, a desktop dashboard, or a bezel-less web/card
panel — occupy most of the canvas, each explained by pointer or leader-line callouts tied to
specific UI elements. A title/banner zone names the screen or feature above; deck chrome
(logo footer, surrounding rationale text) is common but source-specific. The four contributing
decks agree on this core "device + pointed callout" grammar but disagree substantially on
device type, callout geometry, and banner treatment (see Synthesis decisions) — this is a
looser cluster than its sibling `multi-screen-flow` family, held at review-required
accordingly.

## When to use / when not

**Use when:** the slide's job is to show exactly what one or two screens look like and to
explain specific controls or behaviors on them, without walking a multi-step user journey.

**Avoid when:** the slide is showing 3+ screens in a connected left-to-right sequence
depicting a journey or flow — see `spec.ui-wireframe.multi-screen-flow.001` for that pattern.
Avoid also when there is no actual device frame or annotated screen (a bare "Wireframes"
heading over empty space is explicitly excluded by the taxonomy).

## Section composition

Required across all 4 sources: a title/banner (`slide-title`) and at least one hero
`product-mockup`. `annotation-layer` callouts are present in all 4 but vary in geometry
(boxed leader-line vs. radial numbered pin vs. inline popup). Optional: `logo-strip` footer
(marketing-itc only, thin beyond that one deck) and a `supporting-rationale` context panel
(asianpaintschainreaction and kotak only, thin). Typical order: title/banner, then mockup(s)
with adjacent callouts, then optional footer/context content.

## Synthesis decisions

- **OPEN — device type is not one thing.** marketing-itc and strategy-mmt use phone-bezel
  mockups; strategy-asianpaintschainreaction uses a desktop monitor frame; strategy-kotak
  p016 uses a bezel-less web/card panel. This is a bigger structural spread than a typical
  single-family "cosmetic" variation (color, font) — flagged loudly rather than folded into
  one "device mockup" description. The orchestrator may want to split a phone-specific
  sub-family once more phone-only corroboration accumulates.
- **OPEN — callout geometry disagreement.** Boxed leader-line callouts (marketing-itc,
  strategy-mmt) vs. 7 numbered color-keyed radial pins (strategy-asianpaintschainreaction) vs.
  a single inline popup box (strategy-kotak) are three different annotation grammars, not
  cosmetic variants of one convention. Kept as three valid readings under one
  `annotation-layer` section rather than averaged.
- **OPEN — banner/title chrome disagreement.** Solid-orange full-width band (marketing-itc)
  vs. solid-red full-width band (strategy-mmt) vs. a plain header + accent chip
  (strategy-asianpaintschainreaction) vs. a plain claim-style line (strategy-kotak). No shared
  color or fill convention across the four decks.
- strategy-mmt p008 is itself a flagged 50/50 hybrid with `reference-list` (confidence 0.65,
  `escalation_reason` recorded in the observation) — included here for traceability but its
  low confidence and hybrid status pull down this family's overall score rather than being
  smoothed over.
- strategy-asianpaintschainreaction p005 and strategy-kotak p016 both carry
  `secondary_archetype: solution-overview` — this family sits close to the ui-wireframe /
  solution-overview boundary for single-screen instances; not resolved here.
- Confidence set to 0.68 (review-required): mean of the 10 contributing observation
  confidences is ≈0.79, but the device-type and callout-geometry spread above, plus one
  member's sub-0.70 hybrid classification, argue against bumping for "4 consistent sources."
  Orchestrator review recommended, specifically on whether desktop-dashboard and web-card
  instances belong in this family at all or warrant their own thin sub-family.

## Source gallery

- `obs.marketing-itc-interrobang-2024.p013` through `.p018` — six-page two-column dual-screen
  wireframe run, orange chrome, boxed leader-line callouts, footer logo band.
- `obs.strategy-mmt-young-turks.p007` — red "APPENDIX - WIREFRAMES" banner, 1+2 phone mockups,
  red-boxed leader-line callouts.
- `obs.strategy-mmt-young-turks.p008` — same red-banner treatment, 1 phone mockup + a
  reference-list zone (flagged 50/50 hybrid, confidence 0.65).
- `obs.strategy-asianpaintschainreaction.p005` — single desktop-dashboard mockup, 7 numbered
  color-keyed pin callouts, flanking tech-feasibility table.
- `obs.strategy-kotak.p016` — zoomed single web/card screen with one inline popup callout,
  flanked by payment panel, benefits, and testimonials.
