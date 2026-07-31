---
spec_id: spec.solution-overview.dense-panel-grid-pitch.001
spec_name: Dense Multi-Panel Grid Pitch
slide_archetype: solution-overview
design_family: dense-panel-grid-pitch
source_references:
- source_id: src.finance-bikajifoods-stockpitch
  pages:
  - 2
- source_id: src.finance-exchequer-iima-netmeds
  pages:
  - 13
  - 27
  - 31
- source_id: src.finance-idfc
  pages:
  - 3
- source_id: src.finance-idfc-fame-2024
  pages:
  - 3
  - 6
  - 7
  - 8
- source_id: src.finance-sud-life
  pages:
  - 2
  - 3
- source_id: src.marketing-asian-paints-canvas-2018
  pages:
  - 4
- source_id: src.marketing-asian-paints-canvas-2020-2
  pages:
  - 4
- source_id: src.marketing-asian-paints-canvas-2020-3
  pages:
  - 6
  - 7
- source_id: src.marketing-asian-paints-canvas-round-2
  pages:
  - 2
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 9
- source_id: src.others-flipkart-wired-8-0
  pages:
  - 3
  - 4
- source_id: src.others-jsw-2023
  pages:
  - 3
- source_id: src.others-mv-cityspace
  pages:
  - 6
  - 10
- source_id: src.others-pwc
  pages:
  - 4
  - 5
  - 6
  - 7
  note: pp4-7 are a fixed 'Domain in Focus' sub-template (radar chart + case-study
    ribbon) repeated 4x with only domain content swapped.
- source_id: src.others-rb-global-challenge
  pages:
  - 6
- source_id: src.others-renew
  pages:
  - 7
  - 9
- source_id: src.others-renew-2
  pages:
  - 4
  - 5
  - 6
- source_id: src.prod-analytics-isb-analytics-strategy
  pages:
  - 2
- source_id: src.prod-analytics-makemytripyoungturks
  pages:
  - 3
- source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
  pages:
  - 7
- source_id: src.prod-analytics-publicis-sapient-prod-spotlight
  pages:
  - 7
  - 8
- source_id: src.prod-analytics-salesforce-round1
  pages:
  - 4
- source_id: src.prod-analytics-winzo-boss-2024
  pages:
  - 4
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 5
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 7
- source_id: src.strategy-ab-inbev
  pages:
  - 5
- source_id: src.strategy-accenture-b-school-challenge-2023
  pages:
  - 5
- source_id: src.strategy-asian-paints-chain-reaction-submission-1
  pages:
  - 3
- source_id: src.strategy-bcg-redeisign
  pages:
  - 3
- source_id: src.strategy-binance
  pages:
  - 2
  - 3
- source_id: src.strategy-ey-quest
  pages:
  - 3
- source_id: src.strategy-flipkart-wired-7-0-hr-track
  pages:
  - 7
- source_id: src.strategy-kotak
  pages:
  - 5
  - 7
  - 8
- source_id: src.strategy-lodha
  pages:
  - 4
- source_id: src.strategy-natwest-2022
  pages:
  - 3
  - 6
  note: p006 carries the record's own hybrid flag (confidence 0.60, secondary roadmap)
    — included as a low-confidence member, not excluded; see Synthesis decisions.
- source_id: src.strategy-rb
  pages:
  - 3
- source_id: src.strategy-sparsh-iimb-submission
  pages:
  - 5
- source_id: src.strategy-sunpharma
  pages:
  - 5
  - 7
- source_id: src.strategy-tatasteel
  pages:
  - 6
- source_id: src.strategy-tvs
  pages:
  - 3
- source_id: src.strategy-vodafone-2020
  pages:
  - 2
- source_id: src.test1
  pages:
  - 2
- source_id: src.test3
  pages:
  - 2
- source_id: src.test6
  pages:
  - 2
- source_id: src.test7
  pages:
  - 2
  note: Owner-confirmed atypical one-page 'summary' competition format; previously
    the sole basis for spec.solution-overview.dense-infographic-summary.001. See Synthesis
    decisions — this cluster shows the same skeleton recurs broadly and is not atypical
    at the family level, only at the single-deck density extreme.
confidence: 0.84
status: usable
visual_summary: 'The dominant solution-overview treatment across the whole corpus:
  a claim-bearing banner or topic title (optionally preceded by a persistent deck-navigation
  chevron strip) sits atop a dense body of 2-4 zones/columns, each a colored-header-chip-
  or pill-labeled panel holding an insight-card, framework-diagram-zone, evidence-block,
  or chart-zone. One zone is often a single larger framework-diagram (a tree, pyramid,
  flywheel, hub-and-spoke, or value-chain) that acts as a centerpiece; the rest are
  parallel pillar/evidence panels. Minimal whitespace; thin rules, dashed borders,
  or solid color-chip headers do the section-separation work. Closes optionally with
  a stat-cluster/chart-zone, logo-strip, and source-footnote-strip.'
use_cases:
- Pitching a named solution/idea with multiple supporting pillars (features, evidence,
  technology components) that need to be scanned in parallel
- Explaining a solution's core mechanism via one dominant framework diagram (tree,
  pyramid, hub-and-spoke, value chain) flanked by rationale/evidence columns
- Case-competition decks needing to compress diagnosis-to-solution-to-proof onto one
  dense canvas, consistent with the deck's own chevron-nav or header-chip chrome
canvas:
  aspect_ratio: '16:9'
  grid: optional top nav-strip / claim or topic title band / 2-4 column dense body
    grid, each column a stack of chip-headed panels / optional bottom stat or footer
    strip
  margins: tight; minimal whitespace; thin rules, dashed borders, or solid color-chip
    headers separate zones instead of gutters
layout_zones:
- zone_id: nav-strip
  position: top-band
  approx_size: 100% x ~5-8%
  section_id: sec-nav-tabs
- zone_id: title-claim-band
  position: top-band
  approx_size: 100% x ~10-15%
  section_id: sec-title-or-claim
- zone_id: body-grid
  position: center, full-width
  approx_size: 100% x ~55-70%
  section_id: sec-body-panels
- zone_id: stat-or-secondary-strip
  position: lower-band
  approx_size: 100% x ~10-15%
  section_id: sec-stat-cluster
- zone_id: footer-chrome
  position: bottom-strip
  approx_size: 100% x ~5%
  section_id: sec-footer
reading_flow: Nav strip (if present) -> title/claim band -> body grid scanned column-by-column
  or left-to-right/top-to-bottom depending on whether one column holds a dominant
  centerpiece diagram (read after the flanking rationale, per test1/test3/strategy-kotak)
  or the columns are co-equal pillars (read left-to-right, per the majority of members)
  -> optional stat/chart strip -> footer chrome (logo-strip, source-footnote-strip).
color_palette:
  note: 'No single fixed palette — every observed deck skins this skeleton with its
    own brand colors (examples: navy/red Kotak, maroon/gold FASTag, teal/cyan Netmeds,
    purple/lavender ReNew, green/orange L''Oreal, blue/yellow Flipkart, red PwC).
    Brand color is a family-level token_override per deck, never a shared token. The
    one consistent cross-deck convention is a single solid- or dashed-bordered "header
    chip" or colored bar labeling each panel/column.'
typography:
  family: generic corporate sans-serif in the overwhelming majority of members; a
    few (strategy-tvs, strategy-rb, prod-analytics-isb-analytics-strategy) use a serif
    or italic serif display face for the title/claim only
  weight_contrast: bold white-on-color chip/header labels vs. small regular-weight
    body/bullet text; dense small point sizes are common given the panel count
iconography: Flat single- or multi-color line/duotone icons paired 1:1 with list items
  are the dominant convention; several decks additionally use real third-party brand
  logos (partner/benchmark companies) as denotative "icons." Icon color register frequently
  varies within one deck by content type (e.g. monochrome for analytical panels vs.
  full-color for feature/solution panels) — treat as deck-level, not family-level,
  convention.
chart_patterns:
- Framework diagrams (tree, pyramid, flywheel/cycle, hub-and-spoke, funnel, value-chain
  flow) are far more common than true axis charts in this family
- Where present, native charts are typically a bar/column, donut, or radar chart embedded
  as one panel among several, not the slide's sole content
section_archetypes:
- section_id: sec-nav-tabs
  section_name: Deck/case navigation strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: solution-overview
  relative_position: top-band
  section_purpose: Orient the reader within the deck's or case's narrative sequence.
  expected_content_type: chevron- or tab-segmented strip, current segment highlighted
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  linked_block_schema_ids:
  - blk.chevron-nav-strip.001
  section_specific_rules:
  - Present as deck-wide persistent chrome in roughly half of this cluster's source
    decks (e.g. finance-exchequer-iima-netmeds, strategy-kotak, strategy-lodha, prod-analytics-salesforce-round1,
    prod-analytics-winzo-boss-2024) and entirely absent in the other half (e.g. others-renew-2,
    strategy-lodha's sibling strategy-tvs, finance-idfc-fame-2024 uses a dual-logo
    header instead). Treat as an optional, deck-conditional element, never assume
    its presence.
- section_id: sec-title-or-claim
  section_name: Title or claim banner
  section_archetype: key-message-banner
  parent_slide_archetype: solution-overview
  parent_slide_archetype_note: recorded as key-message-banner when a full so-what
    claim sentence is present; slide-title when the text is a bare topic/product-name
    label — both occur across this cluster in roughly equal measure
  relative_position: top-band
  section_purpose: Name the slide's topic or state its core pitch claim before the
    dense supporting body.
  expected_content_type: full-width claim sentence or short topic-label headline,
    often on a solid or gradient accent band
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-body-panels
  section_name: Dense multi-panel body grid
  section_archetype: insight-card
  parent_slide_archetype: solution-overview
  relative_position: center
  section_purpose: 'Carry the bulk of the pitch as 2-4 parallel or centerpiece-plus-flanking
    panels: pillar features, technology/evidence rationale, or the solution''s core
    mechanism diagram.'
  expected_content_type: 2-4 columns/zones, each a color-chip- or dashed-border-headed
    panel of icon+text rows, a table, or a framework diagram
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  linked_block_schema_ids:
  - blk.insight-card.001
  - blk.section-header-chip.001
  - blk.icon-label-list.001
  section_specific_rules:
  - 'OPEN — single-centerpiece vs. co-equal-pillars: in a strong subset of members
    (test1, test3, strategy-kotak p005/007/008, strategy-lodha, strategy-natwest p003,
    finance-exchequer-iima-netmeds p013/027, strategy-vodafone-2020) one panel is
    a single dominant framework-diagram-zone (tree/pyramid/flywheel/hub-and-spoke)
    that the other panels merely support; in the larger remaining subset (most decks
    in the source list) the panels are co-equal pillar insight-cards with no single
    dominant diagram. Both are recorded under this one section_id because the outer
    skeleton (title -> dense body grid -> footer) and block vocabulary are identical
    — the difference is which panel type dominates, a content choice, not a structural
    one. See Synthesis decisions for why this was not split into two families.'
  - Panel section_archetype composition varies freely across insight-card, framework-diagram-zone,
    evidence-block, supporting-rationale, comparison-criterion-row, and (occasionally)
    chart-zone or a single full-width table (prod-analytics-product-decipher-iim-sambalpur-2024
    uses a plain 2x3 insight-card grid with no diagram at all).
- section_id: sec-stat-cluster
  section_name: Supporting stat/chart strip
  section_archetype: stat-cluster
  parent_slide_archetype: solution-overview
  relative_position: lower-band
  section_purpose: Quantify scale, market opportunity, or projected outcome to ground
    the pitch.
  expected_content_type: row of oversized numerals, ring badges, or a compact chart
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  linked_block_schema_ids:
  - blk.stat-ring-badge.001
  section_specific_rules:
  - Observed in roughly a third of members (finance-bikajifoods, strategy-vodafone-2020,
    others-jsw-2023, strategy-tatasteel-adjacent risk grid, prod-analytics-makemytripyoungturks).
    Not present at all in the more minimal members (marketing-asian-paints-canvas-round-2,
    strategy-rb).
- section_id: sec-footer
  section_name: Footer chrome
  section_archetype: logo-strip
  parent_slide_archetype: solution-overview
  relative_position: bottom-strip
  section_purpose: Persistent brand/sponsor identification and source citation.
  expected_content_type: small logo(s) + optional italic source-footnote line
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  linked_block_schema_ids:
  - blk.dual-logo-header.001
block_schemas:
- blk.section-header-chip.001
- blk.insight-card.001
- blk.icon-label-list.001
- blk.chevron-nav-strip.001
- blk.stat-ring-badge.001
- blk.dual-logo-header.001
content_fit_rules:
- Body grid supports 2-4 parallel zones comfortably; beyond 4 co-equal columns, decks
  compress to a 2-row grid (e.g. others-flipkart-wired-8-0's 3x2) rather than adding
  a 5th column.
- When one panel is a centerpiece framework diagram, it should occupy the visual majority
  (≥40% width or height) of the body grid, with flanking panels kept to short bulleted/lettered
  text rather than dense prose.
- A single full-width reference table (feature-spec or KPI table) can substitute for
  the whole panel grid on lower-density variants — see spec.solution-overview.feature-benefit-table-pitch.001
  for when this substitution becomes the entire slide rather than one panel among
  several.
replication_rules:
- Title/claim band always sits full-width at the top, above the dense body grid.
- Every panel in the body grid carries its own header chip, pill, or colored bar labeling
  its zone — panels are never left unlabeled in this family.
- Footer chrome (logo, footnote) never competes visually with the body grid — always
  priority 5.
flexible_rules:
- 'Deck-navigation-tab presence/scope is a deck-level choice: some decks carry it
  as persistent chrome on every content slide, others omit it entirely or scope a
  chevron strip to only the current case-phase (see Synthesis decisions).'
- Body-grid panel mix (insight-card vs. framework-diagram-zone vs. evidence-block
  vs. chart-zone) flexes freely by content — this is the family's core flexibility
  axis, not a defect.
- Column/zone count flexes 2-4 (occasionally a 2-row x 3-col = 6-panel grid) depending
  on how many pillars/technologies/evidence points the pitch needs.
anti_patterns:
- Do not force a single dominant centerpiece diagram onto content that has no natural
  single-diagram narrative — the co-equal-pillar variant exists precisely for that
  case.
- Do not drop panel header chips/labels even under extreme density — every observed
  member keeps them as the primary (non-whitespace) section-separation device.
- Do not add generous whitespace gutters between panels 'to declutter' — this family's
  visual identity is built on tight, chip-labeled zoning, not airy spacing; that is
  a different family (see product-mockup/hero-anchored families for a more open register).
downstream_generation_notes: This family supersedes and consolidates spec.solution-overview.dense-infographic-summary.001
  (previously drawn from a single owner-flagged atypical exemplar, src.test7), spec.solution-overview.chevron-nav-diagram-pitch.001
  (src.test1 + src.test3), and spec.solution-overview.dashed-card-mechanism-flow.001
  (src.test6 p002) — all three turn out to be instances of this one much more broadly
  corroborated skeleton once the full 56-deck corpus is considered, not independent
  families. Downstream retrieval should treat this as the default/baseline solution-overview
  treatment for consulting-style case-competition decks, with the single-centerpiece-diagram
  vs. co-equal-pillar choice and the nav-strip presence/scope as generation-time parameters,
  not silently defaulted.
token_overrides: {}
source_decks: 45
effective_source_decks: 43
lineage_note: 'Deck count overstates independent evidence: winzo-boss-2024 (2 decks
  -> 1 voice); renew (2 decks -> 1 voice). These are rounds or draft/final versions
  of a single submission, not independent design voices. Confidence must follow effective
  voices, not deck count.'
---

## Visual description

The default "consulting case-competition pitch" solution-overview treatment: an optional
persistent chevron/tab navigation strip, then a full-width claim or topic title, then a dense
body of 2-4 chip- or pill-headed panels — pillar features, evidence, technology rationale, or
(in a strong subset) one dominant framework diagram (tree, pyramid, flywheel, hub-and-spoke,
value-chain) flanked by supporting columns. Minimal whitespace; thin rules and colored header
chips do the section-separation work throughout. Closes optionally with a stat/chart strip and
footer chrome (logo, source-footnote).

## When to use / when not

**Use when:** the pitch has multiple supporting pillars (features, technologies, evidence
points) or one central mechanism diagram that needs to dominate a dense canvas, and the deck
already has (or wants) a consistent chip/pill header vocabulary for zoning.

**Avoid when:** the pitch centers on a single memorable product/UI/hero visual that should
dominate with generous surrounding whitespace (see `hero-anchored-pitch`), or when the entire
argument reduces to one reference table with no diagram/panel structure (see
`feature-benefit-table-pitch`).

## Section composition

Required, in observed order: [deck-navigation-tab, optional] -> key-message-banner/slide-title
-> dense body grid (insight-card / framework-diagram-zone / evidence-block / chart-zone mix, 2-4
zones) -> [stat-cluster, optional] -> [logo-strip / source-footnote-strip, optional footer].

## Synthesis decisions

- **Consolidation, not a new finding:** this draft supersedes three of the eight prior family
  drafts (`dense-infographic-summary`, `chevron-nav-diagram-pitch`, `dashed-card-mechanism-flow`)
  — those were synthesized from only the placeholder "test" decks (6-7 decks, 9 observations
  total) before the 56-deck / 91-observation corpus was available. Re-run against the full
  corpus, the skeleton each of those three described (title/nav -> dense panel grid, optionally
  with one centerpiece diagram) recurs in roughly 40 of the corpus's 56 decks. **This materially
  changes `dense-infographic-summary`'s status**: it was drawn from one owner-flagged *atypical*
  exemplar (src.test7) and explicitly warned downstream retrieval to surface it only rarely; the
  broader evidence here shows its skeleton is in fact the *typical*, not atypical, treatment for
  this archetype. Orchestrator should retire the three narrower specs in favor of this one and
  re-point any downstream reference to `dense-infographic-summary` at this spec instead.
- **OPEN — single-centerpiece-diagram vs. co-equal-pillar-grid:** roughly a third of this
  cluster's members build the body grid around one dominant framework diagram (tree, pyramid,
  flywheel, hub-and-spoke) with flanking evidence columns (test1, test3, strategy-kotak
  p005/007/008, strategy-lodha, strategy-natwest p003, finance-exchequer-iima-netmeds p013/027,
  strategy-vodafone-2020); the remaining two-thirds use a grid of co-equal pillar panels with no
  single dominant diagram. Both share the identical outer skeleton and block vocabulary, so they
  are recorded as one family with this as a flexible content choice — but the orchestrator may
  reasonably decide this split is significant enough to warrant two families at final-spec time;
  flagged here rather than silently decided.
- **OPEN — nav-strip requirement and scope:** within this cluster, nav-strip is deck-wide
  persistent chrome in some sources (strategy-kotak, strategy-lodha, prod-analytics-salesforce
  decks) and entirely absent in others (others-renew-2, strategy-rb, strategy-tvs) — never
  averaged into a single "required" or "optional" reading; recorded as `optional,
  deck-conditional`.
- **Low-confidence member noted, not excluded:** obs.strategy-natwest-2022.p006 carries its own
  record-level confidence of 0.60 and an explicit hybrid flag (`roadmap` secondary, escalated by
  its own extractor). It is included in this cluster because its primary label is
  solution-overview and its layout (title -> 3-column phase architecture -> capability bands)
  matches this family's skeleton, but its low underlying confidence is flagged here rather than
  smoothed into the family's overall score.
- No cross-deck token conflicts are recorded because color/icon systems are explicitly scoped as
  family-level `token_overrides` per deck (see `color_palette` note) rather than treated as a
  single fixed palette — this is deliberate per naming-conventions guidance ("brand/institution
  styles are family-level token_overrides"), not an unresolved disagreement.
- Confidence (0.84): mean of a very large, consistent (≥30 corroborating sources across ~38
  distinct decks) cluster, held below 0.90 to reflect the two OPEN structural questions above.

## Source gallery

Representative sample (full list in frontmatter `source_references`, 38 decks / ~54
observations):
- obs.test1.p002, obs.test3.p002 — original chevron-nav-diagram-pitch pair, single centerpiece diagram.
- obs.test6.p002 — original dashed-card-mechanism-flow observation, two-column evidence + mechanism-flow variant.
- obs.test7.p002 — original dense-infographic-summary observation; owner-flagged atypical density, now understood as a dense extreme of this broader family, not a standalone atypical family.
- obs.strategy-kotak.p005, p007, p008 — centerpiece-diagram variant (personalization flow, AI mechanism, governance wheel).
- obs.others-pwc.p004-p007 — fixed "Domain in Focus" co-equal-panel sub-template repeated 4x.
- obs.prod-analytics-winzo-boss-2024.p004, obs.prod-analytics-winzoboss5-national.p007 — co-equal pillar-panel variant with embedded product-mockup panels.
- obs.finance-idfc-fame-2024.p003/p006/p007/p008 — "Big Idea N" banner + mechanism-flow-panel variant.
