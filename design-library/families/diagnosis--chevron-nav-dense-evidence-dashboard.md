---
spec_id: spec.diagnosis.chevron-nav-dense-evidence-dashboard.001
spec_name: "Chevron-Nav Dense Evidence Dashboard"
slide_archetype: diagnosis
design_family: chevron-nav-dense-evidence-dashboard
source_references:
  - source_id: src.finance-exchequer-iima-netmeds
    pages: [4, 5, 7, 8, 9, 10, 11, 12, 14, 18, 19, 20, 25, 28, 32, 33, 36, 37, 63, 64, 65, 66, 67, 68]
    note: >-
      25 diagnosis observations. Persistent teal breadcrumb chevron nav (pp004-037)
      confirms the chassis; the p063-068 PESTEL macro-factor mini-series drops the
      nav strip while keeping the same teal banner/palette (see Synthesis decisions).
  - source_id: src.finance-exchequer-iima-round-1
    pages: [2, 4]
    note: >-
      Same "IIMA Exchequer" competition template; crimson/red palette instead of
      teal. p002's key-message-banner text ("Indian Healthcare witnessing positive
      transformation") is near-verbatim identical to src.finance-exchequer-iima-netmeds
      p004, strongly suggesting the same team/base template reused across rounds.
  - source_id: src.finance-exchequer-iima-pharmeasy
    pages: [4]
    note: >-
      Same competition family; red/black/salmon palette, dashed-red-border chassis,
      no key-message-banner (title text embedded in nav only) — thinnest-evidenced
      member, folded in rather than split out (see Synthesis decisions OPEN item).
  - source_id: src.marketing-airtelicreate
    pages: [2, 4]
    note: "8-tab chevron nav, maroon/charcoal palette, dense evidence + insight-card grids."
  - source_id: src.marketing-itc-interrobang-2024
    pages: [3, 5, 8]
    note: "10-tab chevron nav, burnt-orange/maroon palette, yellow key-message-banner."
  - source_id: src.marketing-asian-paints-canvas-2018
    pages: [2]
    note: "5-tab chevron nav, navy palette, competitive digital-analysis table + 2x2 bubble matrix."
  - source_id: src.marketing-asian-paints-canvas-2021
    pages: [5]
    note: "4-tab chevron nav (2-segment progress variant), true ~50/50 hybrid with recommendation, confidence 0.65 (below usable threshold) in its own observation."
  - source_id: src.strategy-tatasteel
    pages: [2]
    note: "6-tab chevron nav, deep-purple palette, primary-research + insight-card synthesis."
  - source_id: src.strategy-lodha
    pages: [3]
    note: "Chevron nav ('OPP. ASSESSMENT' active), gold palette, funnel + SWOT 2x2 + Porter's radar all on one slide."
  - source_id: src.strategy-flipkart-wired-7-0-hr-track
    pages: [6, 11]
    note: "8-tab chevron nav, deep-blue palette, 3x3 priority grid + mirrored two-column card grid."
  - source_id: src.strategy-sparsh-iimb-submission
    pages: [3, 7]
    note: >-
      6-tab chevron nav, navy palette. Both members are near-50/50 diagnosis/solution-overview
      hybrids scored below the usable threshold in their own observations (0.60, 0.62)."
  - source_id: src.strategy-ashok-leyland
    pages: [10]
    note: "6-tab chevron nav, navy palette, SDG/SASB ESG framework mapping; 0.70-floor hybrid with recommendation."
  - source_id: src.prod-analytics-winzoboss5-national
    pages: [5, 6]
    note: "8-tab chevron nav, purple/orange-red palette, four-quadrant dashboard tiling."
confidence: 0.74
status: usable
visual_summary: >
  A persistent chevron- or breadcrumb-style deck-navigation strip runs across the
  top of every slide (tab count and color vary 4-10 per deck), immediately below a
  slide-title (bare topic label) or key-message-banner (full claim sentence) —
  which of the two appears is a deck-level choice, not a per-slide one. Below that,
  the canvas fills edge-to-edge with a dense, gridded stack of evidence-block,
  chart-zone, framework-diagram-zone, and risk-mitigation-box panels, each usually
  introduced by its own small colored header chip or bold label. Canonical
  consulting frameworks recur throughout (PESTLE grids, Porter's Five Forces
  tables, 2x2 matrices, funnels, SWOT quadrants) alongside native bar/line/pie/donut
  charts and icon-labeled evidence lists. Density is uniformly dense to very-dense;
  whitespace is minimal. Brand color (teal, crimson, red, maroon, navy, gold,
  burnt-orange, purple, deep-blue, purple/orange-red) differs by source deck, but
  the chassis — nav strip + banner + dense evidence grid — repeats across every
  member.
use_cases:
  - "Multi-page case-competition or industry-analysis decks that need a persistent wayfinding strip across a long analytical section (Industry Overview, Market Research, Company Analysis, etc.)."
  - "Diagnosis slides that must fit several distinct evidentiary sub-arguments (PESTLE/Porter's/SWOT/funnel/2x2) onto one dense canvas rather than spreading them across multiple slides."
canvas:
  aspect_ratio: "16:9"
  margins: "Minimal outer margin; nav strip and banner run full-bleed width; interior grid gutters are thin (near-zero in the densest members)."
layout_zones:
  - zone_id: zone-nav-strip
    position: top-band
    approx_size: "full-width, thin band"
    section_id: sec-nav-strip
  - zone_id: zone-banner
    position: top-band
    approx_size: "full-width, ~8-15% height"
    section_id: sec-title-banner
  - zone_id: zone-evidence-grid
    position: center (full-bleed)
    approx_size: "~75-85% of remaining canvas"
    section_id: sec-evidence-grid
  - zone_id: zone-footnote
    position: bottom-strip
    approx_size: "full-width, thin band"
    section_id: sec-source-footnote
reading_flow: >
  Nav strip orients the reader in the deck, then the banner states the topic or
  claim, then the eye works left-to-right / top-to-bottom across the dense
  evidence grid (column-by-column or panel-by-panel depending on deck), typically
  closing on a source-footnote or executive-takeaway line at the bottom edge.
color_palette:
  note: >
    Deliberately not fixed — this is the family's central open question. Observed
    per-deck accents: teal #2CA9A6 (netmeds), crimson/red #C00000 (round-1), red/black/salmon
    (pharmeasy), maroon #6B2026 (airtelicreate), burnt-orange #B5451D (itc-interrobang-2024),
    navy #1B4B66 (asian-paints-canvas-2018), crimson (asian-paints-canvas-2021), deep-purple
    #5B2C8C (tatasteel), gold #A9822E (lodha), deep-blue #1464B4 (flipkart-wired-7-0-hr-track),
    navy (sparsh-iimb-submission), navy (ashok-leyland), purple/orange-red (winzoboss5-national).
typography:
  general: "Sans-serif throughout every member; bold white-on-color for banners/chip headers; regular body with inline bold/colored emphasis on key figures — consistent across all 13 decks despite palette differences."
iconography: "Flat colored pictograms and line icons, denotative (one icon per evidence item); icon *style* varies by deck (illustrative vs. thin-line vs. flat-color) — not a fixed family trait."
chart_patterns:
  - "PESTLE / Porter's Five Forces grids and tables"
  - "2x2 and SWOT quadrant matrices"
  - "Funnel / tapering-tier diagrams"
  - "Bar, line, combo bar+line, pie, and donut charts, native/editable"
  - "Issue-tree and radial/petal root-cause diagrams"
section_archetypes:
  - section_id: sec-nav-strip
    section_name: "Deck chevron/breadcrumb navigation strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: diagnosis
    relative_position: top-band
    section_purpose: "Orients the reader within a multi-part analytical narrative; highlights the active section/tab."
    expected_content_type: "4-10 chevron or plain-rectangle tab labels, one highlighted; tab count and highlight color vary by deck"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
    section_specific_rules:
      - "Present on the large majority of member observations but absent on a 6-page sub-series within src.finance-exchequer-iima-netmeds (pp063-068) that otherwise keeps the same banner/palette chassis — recorded as optional, not required, to reflect this."
  - section_id: sec-title-banner
    section_name: "Topic label or claim banner"
    section_archetype: key-message-banner
    parent_slide_archetype: diagnosis
    relative_position: top-band
    section_purpose: "Names the slide topic (bare label) or states its so-what claim (full sentence) — the choice is fixed per deck, not per slide."
    expected_content_type: "full-width colored banner or plain heading text"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Roughly half of member decks (netmeds, tatasteel, winzoboss5, salesforce-adjacent) use a bare topic label (slide-title archetype) rather than a claim sentence; the rest (round-1, itc-interrobang-2024, airtelicreate) use a genuine key-message-banner claim. Recorded under key-message-banner as the more visually dominant of the two but flagged OPEN below."
  - section_id: sec-evidence-grid
    section_name: "Dense multi-panel evidence grid"
    section_archetype: evidence-block
    parent_slide_archetype: diagnosis
    relative_position: center
    section_purpose: "Carries the slide's analytical payload as 2-6 parallel panels of charts, tables, framework diagrams, and icon-labeled facts."
    expected_content_type: "mixed grid of chart-zone, framework-diagram-zone, stat-cluster, and risk-mitigation-box sub-panels, each under its own header chip"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.section-header-chip.001", "blk.insight-card.001", "blk.icon-label-list.001"]
    section_specific_rules:
      - "Panel count and specific framework used (PESTLE, Porter's Five Forces, 2x2/SWOT, funnel, issue-tree, radial/petal) flex per slide's topic; not a fixed template."
  - section_id: sec-risk-callouts
    section_name: "Challenges / risk callouts"
    section_archetype: risk-mitigation-box
    parent_slide_archetype: diagnosis
    relative_position: "varies (often bottom-band or right column)"
    section_purpose: "Names structural risks, gaps, or challenges surfaced by the diagnosis, usually in the mitigation-less caveat-list variant."
    expected_content_type: "3-8 short bordered statements, sometimes icon-led"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
  - section_id: sec-source-footnote
    section_name: "Source citation strip"
    section_archetype: source-footnote-strip
    parent_slide_archetype: diagnosis
    relative_position: bottom-strip
    section_purpose: "Cites the data sources backing the evidence grid."
    expected_content_type: "small italic citation line(s)"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
block_schemas:
  - "blk.chevron-nav-strip.001"
  - "blk.section-header-chip.001"
  - "blk.insight-card.001"
  - "blk.icon-label-list.001"
  - "blk.stat-ring-badge.001"
  - "blk.funnel-diagram.001"
  - "blk.issue-tree.001"
  - "blk.two-by-two-matrix.001"
content_fit_rules:
  - "Fits diagnosis content with 3+ distinct evidentiary sub-arguments that need simultaneous, side-by-side visibility rather than sequential slides."
  - "Needs a deck long enough (typically 6+ analytical slides) to justify the persistent nav strip's wayfinding cost."
replication_rules:
  - "The nav-strip-plus-banner top chassis must persist on every content slide within a deck once introduced — confirmed across every member that has it."
  - "Header chips (blk.section-header-chip.001) or bold labels must introduce every distinct evidence panel — the device that lets 4-8 mixed panels coexist legibly on one dense canvas."
flexible_rules:
  - "Choice of framework device (PESTLE vs. Porter's vs. 2x2/SWOT vs. funnel vs. issue-tree vs. radial/petal) flexes entirely with slide topic."
  - "Banner type (bare topic label vs. full claim sentence) is fixed per deck but flexes across the family as a whole."
  - "Nav-strip tab count (4-10) and highlight color flex per deck; some sub-series within a deck (netmeds pp063-068) drop the nav strip entirely while keeping the rest of the chassis."
anti_patterns:
  - "Do not introduce a new evidence panel without its own header chip or bold label — every member confirms panels are always individually labeled, never bare."
  - "Do not drop the nav strip only on isolated slides within an otherwise nav-strip deck without a clear content reason (netmeds' pp063-068 drop is a deliberate mini-series exception, not evidence that dropping it ad hoc is safe)."
downstream_generation_notes: >
  Charts should be generated as native/editable chart objects (bar, line, combo,
  pie, donut) per every member's own token_readings — none of the 13 source decks
  use flattened chart images. Header chips and the nav strip should be editable
  vector shapes so tab/segment count can flex per deck.
token_overrides:
  note: >
    This family is defined by a shared chassis, not a shared palette. Each member
    deck should carry its own token_overrides block (brand color, chip fill,
    banner fill) rather than forking a new family per color — see Synthesis
    decisions for the full list of observed per-deck accents.
---

## Visual description

Every slide opens with a persistent chevron or breadcrumb-style navigation strip
(4-10 tabs, one highlighted) immediately beneath, or built into, a title zone that
either states a bare topic label or a full claim sentence. Below this chassis, the
canvas is filled edge-to-edge with a dense, gridded stack of evidence panels —
charts, tables, framework diagrams (PESTLE, Porter's Five Forces, 2x2/SWOT,
funnels, issue trees), and icon-labeled fact lists — each introduced by its own
small colored header chip. Risk/challenge callouts and a source-footnote strip
round out the bottom of the canvas. Brand color varies completely by source deck
(teal, crimson, red, maroon, burnt-orange, navy, gold, deep-blue, deep-purple,
purple/orange-red) but the nav-strip-plus-banner-plus-dense-grid skeleton repeats
identically across all 13 member decks.

## When to use / when not

Use when: a deck needs a persistent wayfinding device across a long
industry/company/market analysis section and each diagnosis slide must carry
several distinct evidentiary sub-arguments (frameworks, charts, risk lists)
simultaneously on one dense canvas.

When not to use: the diagnosis is a single, focused argument that would read
better as one clean chart or framework per slide (see the sparser single-source
families in this batch, e.g. `diagnosis--statistical-hypothesis-dashboard` or
`diagnosis--journey-pain-point-mapping`) — forcing a thin argument into this dense
multi-panel chassis wastes its wayfinding overhead.

## Section composition

Required on nearly all members: `key-message-banner` (or its bare-label
`slide-title` sibling), `evidence-block` (the dense multi-panel grid).
Optional-but-frequent: `deck-navigation-tab` (present in the large majority of
observations; absent on one 6-page sub-series within a single source deck),
`risk-mitigation-box`, `source-footnote-strip`.

Order: nav strip -> banner -> dense evidence grid (panel order and count flex per
topic) -> optional risk callouts -> footnote.

## Synthesis decisions

- **OPEN — palette is not unified.** 13 distinct brand-color schemes are folded
  into one family here because the layout skeleton, section vocabulary, and block
  IDs (`blk.chevron-nav-strip.001`, `blk.section-header-chip.001`,
  `blk.insight-card.001`, `blk.icon-label-list.001`) are shared, but this is an
  orchestrator-level call: it is plausible some of these decks (e.g. the three
  "IIMA Exchequer" decks, which share near-verbatim banner text across
  `src.finance-exchequer-iima-netmeds` p004 and `src.finance-exchequer-iima-round-1`
  p002) are the *same* team/template with a recolor, while others (e.g.
  `src.strategy-lodha`, `src.strategy-tatasteel`) are independently-designed decks
  that happen to converge on the same generic consulting chassis. Recommend the
  orchestrator confirm whether this should stay one family with per-deck
  `token_overrides`, or split by provenance.
- **OPEN — banner type varies by deck, not by slide.** Roughly half of the member
  decks title diagnosis slides with a bare topic label (`slide-title`); the other
  half use a full claim sentence (`key-message-banner`). Both are recorded under
  one `sec-title-banner` entry above rather than forced to a single choice — no
  averaging.
- **OPEN — nav-strip presence is not universal even within one source deck.**
  `src.finance-exchequer-iima-netmeds` pp063-068 (6 of its 25 observations) drop
  the chevron/breadcrumb nav strip entirely while keeping the same banner/palette
  chassis. Recorded as `optional` rather than `required` for this reason, and
  flagged rather than silently normalized.
- Two members (`src.marketing-asian-paints-canvas-2021` p005, confidence 0.65;
  `src.strategy-sparsh-iimb-submission` p003 confidence 0.60 and p007 confidence
  0.62) score below the 0.70 usable threshold in their own observation records as
  near-50/50 diagnosis/solution-overview or diagnosis/recommendation hybrids.
  Included here as evidence of the chassis's reuse across hybrid content, but
  their low per-slide confidence is not smoothed into this spec's confidence
  score beyond the standard single-source-mix discount already applied.
- `src.finance-exchequer-iima-pharmeasy` (1 observation) lacks the `key-message-banner`/
  `slide-title` banner seen elsewhere and uses a dashed-red-border chassis with
  salmon circular icon nodes not seen on any other member. Folded in as the
  thinnest-evidenced member rather than split into its own single-observation
  family, since its nav-strip + dense-evidence-grid skeleton still matches;
  flagged here as an OPEN item rather than silently absorbed.

## Source gallery

- `src.finance-exchequer-iima-netmeds`, pp.4-37 (24 pages, various) — teal chassis,
  PESTLE/Porter's/SWOT/value-chain/value-net diagnosis run.
- `src.finance-exchequer-iima-netmeds`, pp.63-68 — teal chassis, no-nav-strip
  PESTEL macro-factor mini-series.
- `src.finance-exchequer-iima-round-1`, pp.2, 4 — crimson chassis, near-duplicate
  structure/text to the netmeds deck.
- `src.finance-exchequer-iima-pharmeasy`, p.4 — red/black/salmon chassis.
- `src.marketing-airtelicreate`, pp.2, 4 — maroon/charcoal chassis.
- `src.marketing-itc-interrobang-2024`, pp.3, 5, 8 — burnt-orange/maroon chassis.
- `src.marketing-asian-paints-canvas-2018`, p.2 — navy chassis.
- `src.marketing-asian-paints-canvas-2021`, p.5 — crimson chassis, hybrid.
- `src.strategy-tatasteel`, p.2 — deep-purple chassis.
- `src.strategy-lodha`, p.3 — gold chassis.
- `src.strategy-flipkart-wired-7-0-hr-track`, pp.6, 11 — deep-blue chassis.
- `src.strategy-sparsh-iimb-submission`, pp.3, 7 — navy chassis, hybrids.
- `src.strategy-ashok-leyland`, p.10 — navy chassis, ESG hybrid.
- `src.prod-analytics-winzoboss5-national`, pp.5, 6 — purple/orange-red chassis.
