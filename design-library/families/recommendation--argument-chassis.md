---
spec_id: spec.recommendation.argument-chassis.001
spec_name: Argument Chassis
slide_archetype: recommendation
design_family: argument-chassis
source_references:
- source_id: src.finance-bikajifoods-stockpitch
  pages:
  - 4
  - 5
  note: 'Stock-pitch style: repeated chart+supporting-rationale triplets, no boxed
    recommendation-panel; the recommendation lives in prose, not a container.'
- source_id: src.finance-exchequer-iima-pharmeasy
  pages:
  - 3
- source_id: src.finance-hdfc-life-aspire
  pages:
  - 10
  note: No recommendation-panel or key-message-banner at all -- pure framework-diagram
    + chart body.
- source_id: src.finance-hul-finace-finals-2024-watermarked
  pages:
  - 4
  - 7
  note: key-message-banner + chart/evidence/assumption body, no recommendation-panel.
- source_id: src.finance-icici-submission
  pages:
  - 4
- source_id: src.marketing-asian-paints-canvas-2022-submission
  pages:
  - 3
- source_id: src.marketing-asian-paints-canvas-2023
  pages:
  - 2
- source_id: src.marketing-asian-paints-canvas-round-2
  pages:
  - 6
  - 9
  note: p009 has no panel and no key-message-banner (4 sparse sections).
- source_id: src.marketing-drl-ac-dc
  pages:
  - 4
- source_id: src.marketing-rebel-foods
  pages:
  - 7
  - 11
- source_id: src.others-asian-paints-chain-reaction
  pages:
  - 3
  - 8
  - 9
  - 10
  note: p009 classified at 0.6 (below usable threshold) with only 3 sparse sections
    -- weakest member, kept in for pattern but not load-bearing.
- source_id: src.others-jsw-2023
  pages:
  - 2
- source_id: src.others-pwc
  pages:
  - 9
  note: Only 2 sections (key-message-banner, insight-card) -- thinnest structural
    member in the family.
- source_id: src.others-redefine
  pages:
  - 3
  - 5
  - 6
- source_id: src.others-renew
  pages:
  - 4
  - 10
  note: p004 uses option-column instead of recommendation-panel -- comparison-flavored
    variant.
- source_id: src.others-renew-2
  pages:
  - 8
  - 9
- source_id: src.prod-analytics-makemytripyoungturks
  pages:
  - 6
- source_id: src.prod-analytics-publicis-sapient-prod-spotlight
  pages:
  - 4
- source_id: src.prod-analytics-winzo-boss-2024
  pages:
  - 5
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 7
  - 8
  - 9
  note: p008 and p009 each carry two slide-title sections -- composite/continued-page
    artifact, see Synthesis decisions.
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 6
  note: Same deck as the mockup-solution-stack family (p005/p007-p010) but this page
    is evidence/chart-dominant with only one incidental product-mockup -- different
    treatment, kept separate.
- source_id: src.strategy-asianpaintschainreaction
  pages:
  - 6
  note: Two slide-title sections -- composite-page artifact (see Synthesis decisions).
- source_id: src.strategy-avalon-suntzu
  pages:
  - 15
- source_id: src.strategy-bcg-redeisign
  pages:
  - 4
  note: Highest-confidence (0.92) member; treated as the clearest textbook exemplar.
- source_id: src.strategy-flipkart-wired-7-0-hr-track
  pages:
  - 8
- source_id: src.strategy-jsw-challenge
  pages:
  - 3
- source_id: src.strategy-kotak
  pages:
  - 6
- source_id: src.strategy-lodha
  pages:
  - 8
  - 15
  - 16
  note: p008 is 5 stacked evidence-blocks with a single key-message-banner and no
    panel at all -- an extreme narrative-only variant.
- source_id: src.strategy-natwest-2022
  pages:
  - 2
- source_id: src.strategy-rb
  pages:
  - 4
- source_id: src.strategy-renew-relead-8-0
  pages:
  - 8
  - 9
  - 10
  - 11
  - 12
  - 13
  note: 6-page run from one deck; only p012 carries a recommendation-panel, the other
    5 do not -- strong internal evidence for the panel-optionality conflict.
- source_id: src.strategy-sparsh-iimb-submission
  pages:
  - 2
  - 8
- source_id: src.strategy-tvs
  pages:
  - 2
- source_id: src.strategy-vodafone-2020
  pages:
  - 3
  - 4
- source_id: src.strategy-wipro-round-2
  pages:
  - 5
  note: Uses option-column instead of recommendation-panel -- comparison-flavored
    variant, same pattern as others-renew p004.
confidence: 0.72
status: usable
visual_summary: 'The dominant, majority treatment for `recommendation` in this corpus
  (57 observations, 34 decks): a header claim zone (a slide-title and/or a key-message-banner
  "so-what" sentence) sitting over a dense analytical body built from whatever mix
  of evidence-block, chart-zone, framework-diagram-zone and supporting-rationale the
  argument needs, closed by an optional source-footnote-strip or logo-strip. Per-deck
  brand chrome (color, icon set, header-chip style) varies completely -- that variation
  is cosmetic and belongs in `token_overrides`, not in this spec. What is NOT cosmetic,
  and is left OPEN below, is that a boxed `recommendation-panel` is present in only
  about 24 of the 57 members; in the rest the recommendation is carried entirely by
  prose/evidence with no dedicated container.

  '
use_cases:
- The deck's core 'here is what we recommend and why' slide, built from whatever evidence/chart/framework
  mix the argument needs.
- Stock-pitch or financial-analysis recommendation pages where the case is made through
  repeated chart+rationale evidence rather than a boxed panel.
- Multi-page recommendation runs within one deck (e.g. a 6-page strategy sequence)
  where only some pages need an explicit boxed recommendation statement.
canvas:
  aspect_ratio: '16:9'
  grid: Variable -- most members use a top header band plus a 2-4 zone body grid;
    no single fixed grid holds across all 57 members.
  margins: Deck-specific; several members carry a persistent deck-navigation-tab or
    logo-strip chrome band that is not part of this family's own contribution.
layout_zones:
- zone_id: zone-nav
  position: top-band
  approx_size: full-width, thin
  section_id: sec-nav
- zone_id: zone-header
  position: top-band
  approx_size: full-width, ~10-20% height
  section_id: sec-header-claim
- zone_id: zone-body
  position: center
  approx_size: ~60-80% of canvas height
  section_id: sec-argument-body
- zone_id: zone-footer
  position: bottom-strip
  approx_size: full-width, thin
  section_id: sec-footnote
reading_flow: 'Nav (if present) -> header claim -> argument body, generally left-to-right
  / top-to-bottom across whatever evidence/chart/framework/rationale/panel zones are
  present -> optional footnote/logo footer. Internal body reading order is genuinely
  content-dependent and not standardized across members.

  '
color_palette:
  note: 'No shared palette -- every member uses its own deck''s brand colors (navy/teal,
    red/salmon, purple/blush, green, gold, etc.). Record deck-specific palettes under
    `token_overrides` at the point of use; do not promote any single deck''s hex values
    into this spec.

    '
typography:
  header: Bold sans-serif claim sentence or short topic headline, deck-specific weight/size.
  body: Regular sans-serif with bold-lead-in or bold-inline emphasis on key figures/phrases
    -- this bold-lead convention recurs across the large majority of members regardless
    of brand.
iconography: Deck-specific flat icon sets; no cross-deck icon convention identified
  for this family beyond the general bold-lead-in text emphasis.
chart_patterns:
- Stacked/grouped bar charts for trend or mix evidence
- Donut/ring charts with a central total figure
- Radar/spider charts (rare, one member)
- 'Framework diagrams: hub-and-spoke, 2x2 positioning matrices, sequential icon-node
  flows'
section_archetypes:
- section_id: sec-nav
  section_name: Deck navigation strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: recommendation
  relative_position: top-band
  section_purpose: Orients the audience within the deck when this family is used inside
    a longer sequence.
  expected_content_type: chevron or tab strip, one segment highlighted
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: unique
  linked_block_schema_ids:
  - blk.chevron-nav-strip.001
- section_id: sec-header-claim
  section_name: Header claim (slide-title and/or key-message-banner)
  section_archetype: key-message-banner
  parent_slide_archetype: recommendation
  relative_position: top-band
  section_purpose: States the slide's topic and/or its imperative so-what claim.
  expected_content_type: short topic label and/or one full-sentence claim
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - 'OPEN: some members carry a separate slide-title above the key-message-banner,
    some carry only one of the two, and a handful (winzo-boss-2024-2 p008/p009, strategy-asianpaintschainreaction
    p006) carry TWO slide-title sections on one page -- an apparent composite/continued-slide
    artifact. Not resolved; see Synthesis decisions.'
- section_id: sec-argument-body
  section_name: Analytical argument body
  section_archetype: evidence-block
  parent_slide_archetype: recommendation
  relative_position: center
  section_purpose: Carries the substance of the argument via whichever mix of evidence,
    charts, framework diagrams, and rationale prose the specific recommendation needs.
  expected_content_type: '1-6 zones drawn from: evidence-block, chart-zone, framework-diagram-zone,
    supporting-rationale, insight-card'
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
- section_id: sec-recommendation-panel
  section_name: Boxed recommendation statement
  section_archetype: recommendation-panel
  parent_slide_archetype: recommendation
  relative_position: center
  section_purpose: When present, gives the recommendation its own emphasized container
    distinct from the surrounding evidence.
  expected_content_type: bordered/filled box stating the chosen action
  visual_priority: 1
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - 'OPEN CONFLICT -- MAJOR: present in only ~24 of 57 members; the other ~33 (including
    all 6 of the strategy-renew-relead-8-0 pages except p012, both strategy-vodafone-2020...
    [corrected: vodafone DOES have one] entries, all of finance-hul-finace-finals-2024-watermarked,
    most of others-redefine/others-renew/others-renew-2/strategy-lodha) carry the
    recommendation entirely in prose/evidence with no dedicated container. The taxonomy''s
    prior marks recommendation-panel ''(R)'' for this archetype; this corpus does
    not support that as a hard requirement for this family. See Synthesis decisions
    -- kept OPEN, not resolved toward either reading.'
- section_id: sec-footnote
  section_name: Source footnote / logo footer
  section_archetype: source-footnote-strip
  parent_slide_archetype: recommendation
  relative_position: bottom-strip
  section_purpose: Cites sources or closes with deck-standard branding chrome.
  expected_content_type: tiny source citation line and/or logo strip
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.section-header-chip.001
- blk.chevron-nav-strip.001
- blk.two-by-two-matrix.001
content_fit_rules:
- Fits recommendations that can be argued through a variable mix of 1-6 evidence/chart/framework
  zones -- does not assume a fixed number or type of supporting zones.
- Does not assume a boxed recommendation-panel is present; downstream generation must
  treat that as a per-instance decision, not a family default.
replication_rules:
- Header claim zone (slide-title and/or key-message-banner) at the top is the one
  universal constant across all 57 members.
- Bold-lead-in-phrase-then-regular-body-text emphasis convention recurs across the
  large majority of members regardless of deck brand.
- Body zone composition (which of evidence-block/chart-zone/framework-diagram-zone/rationale/panel
  appear, and in what count) is content-driven, not fixed by this family.
flexible_rules:
- Recommendation-panel presence, count (0 or 1 in this family -- 2+ belongs to the
  multi-panel-grid family), and position all flex freely.
- Deck navigation strip and footer chrome are optional and deck-template-dependent,
  not family-defining.
- Palette, icon set, and header-chip styling are family-level token_overrides per
  deck, never shared tokens.
anti_patterns:
- Do not force a recommendation-panel into every instance of this family -- roughly
  58% of the observed members have none, and inventing one where the source has plain
  prose/evidence instead would misrepresent the corpus.
- Do not treat the two-slide-title composite pattern (winzo-boss-2024-2 p008/p009;
  strategy-asianpaintschainreaction p006) as a normal single-slide layout without
  checking whether it is actually two logical half-slides merged during extraction
  -- flagged, not resolved.
- Do not borrow any one deck's palette/icon set as if it were this family's palette;
  each deck's colors are its own token_overrides.
downstream_generation_notes: 'Because recommendation-panel presence is unresolved,
  a downstream generator targeting this family should expose "include boxed recommendation
  statement: yes/no" as an explicit per-slide flag rather than assuming either default.
  The double-slide-title composite pages should be treated as a signal to re-check
  whether the source content actually spans two logical slides before reproducing
  the pattern.

  '
token_overrides:
  note: 'No cross-deck palette recorded. Each of the 34 source decks carries its own
    brand colors (examples seen: navy/teal chip system, red/salmon Airtel system,
    purple/blush NatWest system, forest-green ReNew system, navy/gold P&G-style badge
    system). Family consumers must supply per-deck token_overrides at generation time.

    '
source_decks: 35
effective_source_decks: 33
lineage_note: 'Deck count overstates independent evidence: winzo-boss-2024 (2 decks
  -> 1 voice); renew (2 decks -> 1 voice). These are rounds or draft/final versions
  of a single submission, not independent design voices. Confidence must follow effective
  voices, not deck count.'
---

## Visual description

A header claim (slide-title and/or a full-sentence key-message-banner) sits at the top of
the canvas. Below it, the slide's argument is built from whatever combination of
evidence-block, chart-zone, framework-diagram-zone and supporting-rationale zones the
specific recommendation needs -- anywhere from a single dense evidence stack (5 stacked
evidence-blocks, no other zone, on `strategy-lodha` p008) to a very-dense multi-zone
composition combining a radial operating-model diagram, a KPI table, budget figures and
partner logos on one page (`strategy-bcg-redeisign` p004). Roughly 40% of members add a
boxed `recommendation-panel` somewhere in the body to give the recommendation its own
emphasized container; the rest carry the recommendation in prose or embedded within the
evidence itself, with no dedicated box. An optional source-footnote-strip or logo-strip
closes the slide. Per-deck branding (color, icon set, chip styling) is completely
deck-specific and does not belong to this family's own definition.

## When to use / when not

Use when: the recommendation slide's argument is carried by a variable-composition
evidence/chart/framework body rather than by repeated matched option panels
(see `recommendation--multi-panel-grid`), a numbered multi-step execution template
(see `recommendation--numbered-execution-initiative`), a mockup-dominant UI walkthrough
(see `recommendation--mockup-solution-stack`), or a single full-canvas feature table
(see `recommendation--feature-value-table`).

Do not use when 2 or more parallel, matched recommendation-panel blocks ARE the slide's
dominant visual device (that is `multi-panel-grid`), or when product-mockup screens
dominate the canvas (that is `mockup-solution-stack`).

## Section composition

Required: header claim zone (slide-title and/or key-message-banner); argument body
(1-6 zones from evidence-block / chart-zone / framework-diagram-zone / supporting-rationale
/ insight-card).

Optional: deck-navigation-tab (top), recommendation-panel (body, present in ~42% of
members only -- see Synthesis decisions), source-footnote-strip / logo-strip (bottom).

Order: nav (if present) -> header claim -> argument body -> footer (if present). Internal
body-zone ordering is content-dependent.

## Synthesis decisions

- **OPEN CONFLICT -- recommendation-panel required vs. absent.** The slide archetype
  taxonomy lists `recommendation-panel` as typically required (R) for `recommendation`
  slides. Across this family's 57 members, only ~24 carry a boxed recommendation-panel;
  the remaining ~33 -- including 5 of 6 consecutive pages from a single deck
  (`strategy-renew-relead-8-0` p008-p011, p013; only p012 has one) -- carry the
  recommendation entirely through prose/evidence with no dedicated container. This is
  recorded as OPEN and left unresolved rather than declaring either reading standard;
  downstream generation must treat panel presence as a per-instance choice.
- **OPEN -- composite two-slide-title pages.** `prod-analytics-winzo-boss-2024-2` p008
  and p009, and `strategy-asianpaintschainreaction` p006, each carry two separate
  `slide-title` sections on what extraction recorded as one observation. This looks like
  two logical half-slides merged into a single page during classification/extraction
  rather than a genuine single-slide design convention. Kept in the corpus as observed,
  flagged for the orchestrator rather than silently treated as normal.
- **Thin members flagged, not excluded.** `others-asian-paints-chain-reaction` p009
  (classification confidence 0.6, only 3 sections) and `others-pwc` p009 (only 2
  sections) are the weakest structural fits in this family. They corroborate the
  "narrative-only, no panel" reading but should not be treated as strong evidence on
  their own.
- Confidence set to 0.72: mean member confidence is high (~0.79, 34 corroborating decks
  would normally support a +0.05-0.10 bump), but the magnitude of the recommendation-panel
  conflict (roughly 58% of members disagree with the taxonomy's "required" prior) warrants
  a larger downward adjustment than a simple minor-mixed-signal case. `status:
  review-required` -- this family should not be promoted to `usable` until the orchestrator
  rules on whether `recommendation-panel` should be marked optional in the taxonomy's own
  typical-sections prior, or whether this family should be split into panel-present /
  panel-absent sub-families.

## Source gallery

- `src.finance-bikajifoods-stockpitch` pp.4-5 -- chart+rationale stock-pitch recommendation, no panel.
- `src.finance-exchequer-iima-pharmeasy` p.3 -- panel + dense evidence/mockup body.
- `src.finance-hdfc-life-aspire` p.10 -- pure framework+chart, no panel, no key-message-banner.
- `src.finance-hul-finace-finals-2024-watermarked` pp.4,7 -- key-message-banner + chart/evidence body, no panel.
- `src.finance-icici-submission` p.4 -- classic panel-embedded argument chassis.
- `src.marketing-asian-paints-canvas-2022-submission` p.3 -- minimal single-panel variant.
- `src.marketing-asian-paints-canvas-2023` p.2 -- very dense 10-zone argument body.
- `src.marketing-asian-paints-canvas-round-2` pp.6,9 -- p6 single panel; p9 sparse, no panel.
- `src.marketing-drl-ac-dc` p.4 -- dense evidence + panel + risk.
- `src.marketing-rebel-foods` pp.7,11 -- p7 no panel; p11 single panel.
- `src.others-asian-paints-chain-reaction` pp.3,8,9,10 -- p9 low-confidence thin member.
- `src.others-jsw-2023` p.2.
- `src.others-pwc` p.9 -- thinnest structural member (2 sections).
- `src.others-redefine` pp.3,5,6.
- `src.others-renew` pp.4,10 -- p4 uses option-column, not recommendation-panel.
- `src.others-renew-2` pp.8,9.
- `src.prod-analytics-makemytripyoungturks` p.6.
- `src.prod-analytics-publicis-sapient-prod-spotlight` p.4.
- `src.prod-analytics-winzo-boss-2024` p.5.
- `src.prod-analytics-winzo-boss-2024-2` pp.7,8,9 -- p8/p9 composite two-slide-title artifact.
- `src.prod-analytics-winzoboss5-national-2` p.6 -- evidence-dominant sibling page to the mockup-solution-stack family from the same deck.
- `src.strategy-asianpaintschainreaction` p.6 -- composite two-slide-title artifact.
- `src.strategy-avalon-suntzu` p.15.
- `src.strategy-bcg-redeisign` p.4 -- highest-confidence (0.92) textbook exemplar.
- `src.strategy-flipkart-wired-7-0-hr-track` p.8.
- `src.strategy-jsw-challenge` p.3.
- `src.strategy-kotak` p.6.
- `src.strategy-lodha` pp.8,15,16 -- p8 is 5 stacked evidence-blocks, no panel.
- `src.strategy-natwest-2022` p.2.
- `src.strategy-rb` p.4.
- `src.strategy-renew-relead-8-0` pp.8-13 -- only p12 has a recommendation-panel.
- `src.strategy-sparsh-iimb-submission` pp.2,8.
- `src.strategy-tvs` p.2.
- `src.strategy-vodafone-2020` pp.3,4.
- `src.strategy-wipro-round-2` p.5 -- uses option-column, not recommendation-panel.
