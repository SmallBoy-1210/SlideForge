---
block_id: blk.product-mockup-flow.001
provenance: corpus
block_name: Product mockup / screen flow
block_purpose: Demonstrate an app or product via device-frame screenshots, either
  as a single annotated mockup or a sequence chained by arrows.
typical_section_archetypes:
- product-mockup
anatomy:
- 1-6 device frames containing UI screenshots the team itself designed (not third-party/competitor
  screenshots — see anti_patterns). Phone bezels are the corpus default, but desktop-monitor
  frames (strategy-asianpaintschainreaction p004) and bezel-less flat screen rectangles
  with no device chrome at all (strategy-kotak p009's 2x2 grid of full web/app screens)
  are both corroborated; hold one frame style constant within a single flow.
- 'Connector arrows between frames for two distinct purposes, both corpus-confirmed:
  (a) sequential/chronological flow between screens a user moves through, and (b)
  before/after comparison between a current-state and a modified-state screen, usually
  paired with a border-color legend (green=current, red=modified) rather than implying
  chronology (prod-analytics-winzoboss5-national-2 p005; prod-analytics-winzo-boss-2024-2
  p009''s clubbing pair).'
- 'Stage labels above/beside each frame, in two corpus-confirmed forms: a short text
  caption naming the screen, or a numbered badge (circle or square) fixed to the frame''s
  corner marking its position in a sequence. Badge shape can be semantically meaningful
  within a deck — squares for genuinely sequential steps vs. circles for parallel/non-sequential
  components has been observed as a deliberate distinction in one deck (strategy-asianpaintschainreaction
  p002 vs p004).'
- 'Feature callouts: short labels placed beside frames (proximity) or linked by pointer
  lines from a specific in-screen element to an external caption box. Pointer-line
  callouts of the latter kind are corpus-consistently recorded as a separate, paired
  `annotation-layer` section rather than folded into this block''s own anatomy — see
  the note below on that boundary.'
content_slots:
- slot_id: screens
  content_type: image
  constraints: 1-6 UI screenshots the team designed, in phone, desktop-monitor, or
    bezel-less flat-rectangle frames
  required: true
- slot_id: callouts
  content_type: short-label
  constraints: 1-4 per screen; benefit-phrased or explanatory; when a callout points
    at a specific in-screen element via a leader line, record it as a paired annotation-layer
    section rather than this slot
  required: false
- slot_id: stage-labels
  content_type: short-label-or-numeral-badge
  constraints: for sequential or before/after flows; either a short text caption or
    a numbered circle/square badge fixed to the frame's corner
  required: false
visual_rules:
- 'Callout placement style is a family trait: proximity-based (test7) vs pointer-line
  (test9''s stage tabs) — pick one per family.'
- Device frame need not be a phone (test9 p7 uses a full-bleed AR frame; desktop-monitor
  and bezel-less flat screens are also corroborated) but frames must be consistent
  within one flow.
- Pointer-line callouts that target a specific in-screen element are consistently
  modeled in the corpus as a separate but paired `annotation-layer` section, not this
  block's own anatomy — keep the two linked in retrieval but distinct when extracting.
- Before/after comparison pairs (current vs. modified, one connecting arrow, a border-color
  legend) are a distinct corpus-confirmed variant from forward sequential flows —
  same block, a comparison semantic rather than chronology.
- Real competitor or third-party marketplace screenshots used as research evidence
  are not this block even when shown inside screen-like chrome — the test is authorship
  (did the team design this screen), not visual similarity to a device frame. Keep
  those as evidence-block.
- A faint diagonal distributor watermark surviving in some Compendium-deck rasters
  (e.g. "Crack Tank") is never part of the mockup's design; exclude it from anatomy,
  callouts, and token readings.
variants:
- single hero mockup with side callouts (test7)
- screen-flow chain with arrows + vertical stage tabs (test9 pp3/5/7)
- storyboard filmstrip of app panels (test4 pp10-11)
- before/after paired mockups with a border-color state legend (green=current, red=modified)
  and a single connecting arrow (prod-analytics-winzoboss5-national-2 p005; prod-analytics-winzo-boss-2024-2
  p009's clubbing pair, using dotted connector arrows tying matching elements across
  the pair)
- 2x2 grid gallery of four full-screen mockups with no connecting arrows at all, one
  claim banner above and no sequencing implied (strategy-kotak p009)
- desktop-monitor frames chained by numbered square badges through a 4-stage mechanism
  row, each paired with a bold "From X -> To Y" summary caption (strategy-asianpaintschainreaction
  p004)
- numbered-circle-badge sequence (1-6) spanning multiple stage-header columns, each
  badge numbering the whole frame rather than pointing at a specific element inside
  it (prod-analytics-makemytripyoungturks p005)
- twin device frames, each with its own multi-callout annotation-layer (orange leader-line
  boxes), split left/right by a decorative center gutter (marketing-itc-interrobang-2024
  p013/p014)
source_references:
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 8
  - 13
  - 14
  - 15
  - 16
  - 17
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 5
  - 6
  - 7
  - 8
  - 9
  - 10
- source_id: src.strategy-kotak
  pages:
  - 9
  - 14
  - 15
  - 16
  - 17
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 3
  - 5
  - 9
- source_id: src.strategy-asianpaintschainreaction
  pages:
  - 4
  - 5
  - 6
- source_id: src.others-rb-global-challenge
  pages:
  - 7
  - 8
- source_id: src.prod-analytics-winzo-boss-2024
  pages:
  - 2
  - 4
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 7
  - 8
- source_id: src.strategy-binance
  pages:
  - 2
  - 4
- source_id: src.strategy-mmt-young-turks
  pages:
  - 7
  - 8
- source_id: src.strategy-unstop-talent-park
  pages:
  - 5
  - 6
- source_id: src.others-renew
  pages:
  - 9
- source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
  pages:
  - 9
- source_id: src.strategy-asian-paints-chain-reaction-submission-1
  pages:
  - 3
confidence: 0.87
confidence_basis: 15 independent voices (mean 0.80, +0.07)
corpus_evidence:
  occurrences: 71
  decks: 17
  voices: 15
  attaches_to_sections:
    product-mockup: 68
    annotation-layer: 2
    implementation-step: 1
  parent_archetypes:
    ui-wireframe: 26
    solution-overview: 19
    recommendation: 14
    go-to-market: 5
    process: 2
anti_patterns:
- 'Real competitor/third-party marketplace or app-store screenshots used as research
  evidence do not belong here even when displayed inside screen-like chrome — see
  strategy-ab-inbev p014''s Beats-vs-Red-Bull search-result comparison, correctly
  kept as evidence-block. The discriminator is authorship: a screen the team designed
  vs. a captured screenshot of someone else''s live product.'
- Do not fold a pointer-line callout to a specific in-screen element into this block's
  own content_slots — the corpus consistently records that as a separate, paired annotation-layer
  section (see visual_rules).
anatomy_verified: 2026-07-28, 7 pages across 7 decks (a targeted sample against 71
  total corpus occurrences across 17 decks; not exhaustive)
---

# Block: product-mockup-flow

Implements the promoted `product-mockup` section archetype. Editable-output note: keep
screenshots as image fills inside real shapes so callouts stay editable text.

**On the "numbered circular badge with pointer lines" candidate device flagged from
prod-analytics-big-basket-now-2024 and prod-analytics-makemytripyoungturks:** render
inspection found these are actually two different devices, resolved two different ways. (1)
prod-analytics-makemytripyoungturks p005 uses a numbered red-circle badge fixed to each
frame's corner as a whole-frame sequence marker (1-6) — no leader line to any specific screen
content. This is a stage-label variant and now lives in this block's own anatomy and
content_slots. (2) prod-analytics-big-basket-now-2024 p006 uses a plain red leader line from
a highlighted in-screen element (a red rectangle around one specific UI row) to an external
green-bordered caption box — no numbered badge at all on this render, contrary to a
same-deck token-report description that conflated it with (1). This is a pointer-line-to-a-
specific-element device, and per every sampled corpus observation record (including
marketing-itc-interrobang-2024 p013/p014), that pattern is consistently extracted as its own
paired `annotation-layer` section, not merged into the mockup section itself.
Recommendation for synthesis: keep both readings distinct — do not force the pointer-line
form into this block's own anatomy, and do not lose the numbered-badge form by treating it
as identical to the pointer-line form.
