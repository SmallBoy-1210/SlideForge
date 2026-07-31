---
spec_id: spec.section-divider.bare-label.001
spec_name: "Bare-Label Section Divider"
slide_archetype: section-divider
design_family: bare-label
status: usable
confidence: 0.72
source_references:
  - source_id: src.finance-icici-submission
    pages: [6]
    note: "Plain white canvas, centered single word 'Appendix', corner logo pair only."
  - source_id: src.marketing-asian-paints-canvas-2021
    pages: [8]
    note: "Bold grey 'Appendix' word, top-right logo lockup, thin bottom tri-color accent bar."
  - source_id: src.marketing-asian-paints-canvas-2024
    pages: [22]
    note: "Red diagonal corner-block gradient framing a 3-line stacked 'Q&A with the Jury' headline."
  - source_id: src.marketing-itc-interrobang-2024
    pages: [12]
    note: >-
      Orange/white/burnt-orange tri-band bookend chrome (blk.split-band-bookend.001),
      bold black centered 'APPENDICES', dual-logo top+bottom bands; reused verbatim
      at this deck's p022 'THANK YOU' closer per its own family_hints.
  - source_id: src.marketing-p-g-peakathon
    pages: [7]
    note: >-
      Plain white canvas, left-third navy word 'Appendix' + thin underline + paperclip
      icon, PEAKathon-only logo bottom-right; identical layout reused on this deck's
      closing "Thank You!" slide per its own family_hints.
  - source_id: src.others-renew-2
    pages: [12]
    note: >-
      Full-bleed deep-green background, bold white 'APPENDIX', ReNew wordmark top-left,
      decorative sustainability icon collage right half; single-logo variant of
      blk.split-band-bookend.001 per its own candidate_block_schemas note.
  - source_id: src.strategy-asian-paints-chain-reaction-round-2-2021-submission-1
    pages: [12]
    note: "Plain grey-gradient canvas, bold black 'QnA with the Jury', top-right logo lockup."
  - source_id: src.strategy-binance
    pages: [10]
    note: >-
      White canvas with thin gold top/bottom accent bars, centered logo above bold black
      'Appendix'; byte-for-byte the same bookend template (blk.split-band-bookend.001)
      as this deck's title/closer slides per its own family_hints.
  - source_id: src.strategy-ey-quest
    pages: [13]
    note: >-
      White canvas, persistent dual-logo header/footer rule-line chrome
      (blk.dual-logo-header.001), centered solid-yellow 'APPENDIX' chip
      (blk.section-header-chip.001) + downward chevron.
  - source_id: src.strategy-renew-relead-8-0
    pages: [15]
    note: "Bold green underlined 'Appendix' word, right-half decorative hero-visual globe graphic."
  - source_id: src.test4
    pages: [7]
    note: "Full-bleed deep-blue background, bold yellow centered 'ANNEXURE', no logo, no accent band."
  - source_id: src.test6
    pages: [5]
    note: >-
      White top band (logo strip) over a solid-navy lower field, left-aligned white
      'Annexure'; reuses the split white/navy cover template from this deck's p001
      per its own family_hints/candidate_block_schemas.
  - source_id: src.finance-exchequer-iima-netmeds
    pages: [62]
    note: >-
      White canvas, "APPENDIX" headline reusing the identical typographic/color
      treatment of this deck's own "THANK YOU" closer (p061), tri-stripe header
      chrome, empty teal footer bar — same deck also contributes to
      `section-divider--nav-strip-banner` for its other 7 divider instances.
confidence_note: >
  Mean of 13 contributing observation confidences ≈ 0.875, moderated down to 0.72
  (not bumped further despite 13-deck breadth) because member instances span a wide
  cosmetic-to-structural range (full-bleed brand-color canvas vs. plain white canvas,
  corner-block framing vs. plain underline vs. chip container) that is real variation,
  not merely font/color noise — see Synthesis decisions. A pending, closely related
  logo-only edge case is excluded to its own thin family (`section-divider--brand-bumper`)
  rather than folded in here.
visual_summary: >
  A single large section-name word or short phrase is the entire content of the slide,
  set on an otherwise near-empty canvas — plain white, a light gradient, or (in about a
  third of instances) a full-bleed brand-color background. An optional light accent
  (a thin rule, a tri-color bar, a decorative corner block, a hero illustration, or a
  chip container) and an optional corner/strip logo round out the composition; there is
  never body copy, data, or argument. In roughly half the observed instances, the slide
  is explicitly the deck's own title/closer bookend template reused with the content
  stripped out and the section name swapped in.
use_cases:
  - "Marking a boundary between major deck sections (including the appendix/backup-material boundary) with a single, deliberately unadorned label slide."
  - "Reusing an existing title/closer bookend template as a mid-deck section marker instead of designing a bespoke divider chassis."
canvas:
  aspect_ratio: "16:9"
  margins: "large, often asymmetric negative space; content floats rather than following a strict grid"
layout_zones:
  - zone_id: zone-background
    position: full-bleed
    approx_size: "100% x 100%"
    section_id: sec-background
  - zone_id: zone-title
    position: "center (qualifier: or center-left, or left-aligned — varies by source, see Synthesis decisions)"
    approx_size: "~40-60% width x ~15-25% height"
    section_id: sec-title
  - zone_id: zone-logo
    position: "top-right (qualifier: or top-left, or bottom-right — corner varies by source)"
    approx_size: "small, corner-anchored"
    section_id: sec-logo-strip
  - zone_id: zone-hero-accent
    position: "right-half (qualifier: or bottom-band, or corner-block framing — varies by source)"
    approx_size: "variable"
    section_id: sec-hero-visual
reading_flow: >
  Single-glance read: the eye lands directly on the large section-name text as the
  sole focal point; a corner logo (where present) registers only as a brief secondary
  brand-confirmation glance; any decorative accent is compositional, not read as content.
color_palette:
  full-bleed-brand-color-reading: "deep forest-green #1a5c34 (others-renew-2), deep blue #0F3B96 (test4), tri-band orange #E8792C/#C1421D (marketing-itc) — full-canvas or majority-canvas brand-color fills"
  plain-white-reading: "#FFFFFF background with brand-accent text only — navy #1F3C88 (finance-icici), grey #595959 (marketing-asian-paints-2021), black (strategy-asian-paints-chain-reaction, test6's word on navy), yellow chip #FFC72C (strategy-ey-quest)"
  conflict_note: >
    OPEN — background treatment splits roughly in half between full-bleed/majority
    brand-color canvases and plain-white-or-near-white canvases; this is treated here
    as one family's internal cosmetic range, but it is a larger visual swing (whole-canvas
    color vs. white canvas) than font/spacing variation. See Synthesis decisions.
typography:
  family: "sans-serif in all 13 instances"
  weight_contrast: "bold in most instances; notably regular/non-bold in finance-icici and finance-exchequer-p062 (both explicitly called out in their own records as lighter than the deck's argument-slide headlines)"
iconography: >
  Mostly none beyond a corner logo; a handful of instances add a single thematic
  decorative element (paperclip icon, chevron, globe illustration, sustainability icon
  collage) that is compositional rather than data-bearing.
chart_patterns: []
section_archetypes:
  - section_id: sec-title
    section_name: "Section-name label"
    section_archetype: slide-title
    parent_slide_archetype: section-divider
    relative_position: "center, center-left, or left-aligned (varies by source)"
    section_purpose: "States the single word or short phrase naming the deck section or boundary being marked; carries no argument, evidence, or recommendation of its own."
    expected_content_type: "single bold word or short phrase (e.g. 'Appendix', 'ANNEXURE', 'Q&A with the Jury')"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Present in 13/13 members — the only truly universal element in this family."
      - "Alignment varies (centered, center-left, left-aligned) and is treated as a flexible, deck-specific choice, not standardized here."
  - section_id: sec-logo-strip
    section_name: "Corner or banded logo lockup"
    section_archetype: logo-strip
    parent_slide_archetype: section-divider
    relative_position: "top-right, top-left, bottom-right, or top/bottom band (varies by source)"
    section_purpose: "Maintains brand/competition identification even on an otherwise content-free divider slide."
    expected_content_type: "1-3 logo marks, corner-anchored or in a horizontal band"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Present in 9/13 members; absent in marketing-asian-paints-canvas-2024, strategy-renew-relead-8-0 p015, and test4 — genuinely optional, not merely under-observed."
  - section_id: sec-hero-visual
    section_name: "Decorative hero illustration or icon collage"
    section_archetype: hero-visual
    parent_slide_archetype: section-divider
    relative_position: "right-half or corner"
    section_purpose: "Adds a decorative, non-data-bearing illustration reinforcing brand identity or theme; never carries a label of its own."
    expected_content_type: "globe/network illustration, sustainability icon ring, or similar stock-style vector graphic"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Present in only 2/13 members (others-renew-2, strategy-renew-relead-8-0 p015) — thin, both from ReNew-branded decks; not broadly corroborated across the family."
block_schemas:
  - "blk.split-band-bookend.001"
  - "blk.dual-logo-header.001"
  - "blk.section-header-chip.001"
content_fit_rules:
  - "Fits a single word or short phrase only — no body copy, bullets, data, or argument."
  - "Works equally as a bespoke divider chassis or as the deck's own title/closer bookend template reused with content stripped and the section name swapped in (observed explicitly in 6/13 members — see Synthesis decisions)."
replication_rules:
  - "Keep the section-name label to a single word or short phrase; do not add supporting body text, bullets, stats, or a recap."
  - "Where a deck already has an established title/closer bookend template, prefer reusing its exact background/logo/typography treatment for the divider (swapping only the central word) over designing a new divider chassis from scratch."
flexible_rules:
  - "Background may be full-bleed/majority brand-color or plain white/near-white — both are corroborated readings within this family, not a resolved default (see Synthesis decisions)."
  - "Text alignment (centered, center-left, left-aligned) is a deck-specific choice."
  - "Presence of a corner/banded logo, a decorative accent bar, or a hero-visual illustration all flex independently and are each individually optional."
anti_patterns:
  - "Do not add body content, bullet lists, stats, or data tables — none of the 13 members carry any content beyond the label plus optional light chrome."
  - "Do not treat this family's plain-white-canvas members and full-bleed-color-canvas members as needing to converge on one background choice — both are corroborated, independent readings; picking one as 'the' default would silently discard evidence."
  - "Do not confuse this divider with the `appendix` archetype's dense backup-material pages — per the taxonomy's 2026-07-26 boundary rule, a bare APPENDIX/ANNEXURE label with no backup content of its own is this family, not appendix."
downstream_generation_notes: >
  Six of thirteen members (marketing-itc p012, strategy-binance p010, others-renew-2 p012,
  test6 p005, marketing-p-g-peakathon p007, finance-exchequer-iima-netmeds p062) explicitly
  document that the divider reuses the deck's own title/closer bookend master rather than a
  bespoke divider design. Downstream generation should check whether a target deck already has
  a selected title/closer family (e.g. spec.title.split-band-invert.001,
  spec.title.gradient-brand-stack.001) and reuse its chassis for the divider before designing
  a new one from scratch — this is corroborated replication behavior, not merely one deck's
  idiosyncrasy.
---

## Visual description

A single large word or short phrase is the entire content of the slide. The canvas is either
plain white/near-white with the brand color carried only in the text (and, sometimes, a thin
accent bar or rule), or a full-bleed/majority brand-color fill. An optional corner or banded
logo lockup persists even on this otherwise content-free slide; a small minority of instances
add a decorative hero illustration or icon collage. There is never body copy, data, or an
argument of any kind.

## When to use / when not

**Use when:** the deck needs a clean, single-purpose boundary marker — including for the
appendix/backup-material transition specifically — and does not need (or already has, via its
own title/closer master) a persistent navigation strip carried onto the divider.

**Avoid when:** the deck's divider slides carry a persistent nav-strip/breadcrumb chrome
system (see `section-divider--nav-strip-banner`), or when the "divider" in question is
actually a bare logo with no section-name text at all (see `section-divider--brand-bumper`,
which is deliberately kept separate because it contradicts this archetype's defining "one
large section name" signal).

## Section composition

Required across all 13 members: a single section-name `slide-title`. Optional and frequent:
a corner or banded `logo-strip` (9/13). Optional and thin: a decorative `hero-visual`
illustration (2/13, both ReNew-branded). Typical order: logo/chrome (if present) registers
first as peripheral brand confirmation, then the section-name label as the sole focal read.

## Synthesis decisions

- **OPEN — background treatment spans a real structural range, not just cosmetic variation.**
  Roughly a third of members (marketing-itc p012, others-renew-2 p012, test4 p007, test6 p005)
  use a full-bleed or majority brand-color canvas; the remaining majority use plain white or a
  light gradient with color carried only in the text/accent. Both readings are corroborated
  by multiple decks and neither is treated as canonical — the orchestrator may want to split
  this family further once more evidence accumulates, but at present neither sub-group alone
  clears a comfortable multi-deck threshold on its own.
- **OPEN — bookend-reuse is common but not universal, and cuts across the background split
  above.** Six members (marketing-itc p012, strategy-binance p010, others-renew-2 p012,
  test6 p005, marketing-p-g-peakathon p007, finance-exchequer-iima-netmeds p062) explicitly
  state in their own `family_hints` that this divider reuses the deck's title/closer bookend
  template verbatim (or as a "single-logo variant"). This reuse pattern appears on BOTH sides
  of the background-color split (full-bleed color instances like others-renew-2/test6/
  marketing-itc, and plain-white instances like marketing-p-g-peakathon/finance-exchequer
  p062), which is why bookend-reuse is recorded as a replication rule rather than used as the
  clustering axis itself.
- **OPEN — cross-family, single-deck contradiction.** `finance-exchequer-iima-netmeds` p062
  belongs here (reuses the closer template, no nav strip) while the same deck's other 7
  divider instances (p003/p016/p021/p038/p047/p053/p059) belong to
  `section-divider--nav-strip-banner`. One deck produces two structurally different divider
  treatments depending on which boundary is being marked — recorded, not resolved.
- **Note for the orchestrator — stale final-spec overlap.** The already-published
  `design-library/families/appendix--branded-section-divider.md` (design_family
  `branded-section-divider`, slide_archetype `appendix`) cites `src.test4` page 7 and
  `src.test6` page 5 as its own evidence. Both pages are members of this draft under the
  newly promoted `section-divider` archetype, per the 2026-07-26 boundary rule that reclassified
  bare APPENDIX/ANNEXURE cards out of `appendix`. That final spec was written before the
  archetype existed and now overlaps/conflicts with this draft on two of its three source
  pages — flagging for orchestrator review/deprecation rather than editing it (out of scope
  for this pass).
- Confidence set to 0.72 (usable but modest): 13-deck breadth is unusually strong
  corroboration, but the background-treatment spread above is real enough that it is not
  bumped into the 0.85+ range the raw mean would otherwise suggest.

## Source gallery

- `obs.finance-icici-submission.p006` — plain white, centered 'Appendix', corner logos.
- `obs.marketing-asian-paints-canvas-2021.p008` — bold grey 'Appendix', top-right logo, bottom
  tri-color accent bar.
- `obs.marketing-asian-paints-canvas-2024.p022` — red corner-block gradient framing, 3-line
  'Q&A with the Jury'.
- `obs.marketing-itc-interrobang-2024.p012` — orange/white/burnt-orange bookend chrome,
  'APPENDICES'.
- `obs.marketing-p-g-peakathon.p007` — plain white, navy 'Appendix' + underline + paperclip
  icon.
- `obs.others-renew-2.p012` — full-bleed green, 'APPENDIX', icon collage.
- `obs.strategy-asian-paints-chain-reaction-round-2-2021-submission-1.p012` — plain gradient
  canvas, black 'QnA with the Jury'.
- `obs.strategy-binance.p010` — white canvas, gold accent bars, 'Appendix'.
- `obs.strategy-ey-quest.p013` — white canvas, yellow chip 'APPENDIX' + chevron.
- `obs.strategy-renew-relead-8-0.p015` — green underlined 'Appendix' + hero globe graphic.
- `obs.test4.p007` — full-bleed blue, yellow 'ANNEXURE', no logo.
- `obs.test6.p005` — white/navy split band, left-aligned 'Annexure'.
- `obs.finance-exchequer-iima-netmeds.p062` — white canvas, 'APPENDIX' reusing the deck's
  'THANK YOU' closer treatment.
