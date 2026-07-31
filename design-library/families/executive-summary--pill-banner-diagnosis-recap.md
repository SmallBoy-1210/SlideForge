---
spec_id: spec.executive-summary.pill-banner-diagnosis-recap.001
spec_name: "Pill-Banner Diagnosis Recap"
slide_archetype: executive-summary
design_family: pill-banner-diagnosis-recap
source_references:
  - source_id: src.test9
    pages: [1]
    note: >-
      Single-source spec — thin evidence. obs.test9.p001: a "Recap - Round 1
      submission" slide condensing customer profile, a dual-category
      phygital-gap journey diagnosis, 4 numbered problems, a unifying
      strategy statement, and a 3-idea preview into one dense slide.
      Classified executive-summary primary / diagnosis secondary (hybrid —
      the journey-diagnosis content is itself the slide's single largest
      zone by visual_priority). Only page in the sampled corpus classified
      to `executive-summary`.
confidence: 0.6
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >
  A full-width rounded purple-pill title banner ("Recap - Round 1
  submission") sits at the top with a thin gold/orange rule spanning the
  full canvas width just below it. A left-third panel summarizes the target
  customer as an unboxed icon+trait list inside a purple-bordered box,
  followed by an "Intent to buy" behavior sub-list. The center holds two
  stacked dual-line (offline/online) customer-journey diagrams — one per
  product category — each flanked on the right by purple-pill-labeled
  "PROBLEM n" prose callouts, with red-outline highlight boxes marking the
  specific journey stages under diagnosis. A bottom-strip reuses the same
  purple-pill banner treatment for a one-sentence strategy statement, then
  previews the deck's 3 solution ideas as purple+pink pill chips with small
  themed icons. A small brand-logo watermark closes the bottom-right corner.
use_cases:
  - "A 'Round 1 recap' or condensed-argument slide that must summarize customer, diagnosis, strategy, and upcoming solution ideas in a single dense beat before a Round 2 deck proceeds."
  - "Decks that reuse the same rounded-pill banner device for both the slide title and a mid-page strategy claim, unifying the two as one visual grammar."
canvas:
  aspect_ratio: "16:9"
  margins: "Tight, dense grid with thin horizontal rule separating header from body; consistent small-padding boxes for problem callouts."
layout_zones:
  - zone_id: zone-title-pill
    position: top-band
    approx_size: "full-width, thin band"
    section_id: sec-slide-title
  - zone_id: zone-customer-panel
    position: left-third
    approx_size: "~33% width, full height"
    section_id: sec-target-customer-persona
  - zone_id: zone-journey-diagrams
    position: center
    approx_size: "~45% width, 2 stacked rows"
    section_id: sec-journey-maps
  - zone_id: zone-problem-callouts
    position: right-third
    approx_size: "~22% width, aligned to journey rows"
    section_id: sec-problem-callouts
  - zone_id: zone-strategy-banner
    position: bottom-strip
    approx_size: "full-width, thin band"
    section_id: sec-strategy-banner
  - zone_id: zone-idea-chips
    position: bottom-strip
    approx_size: "full-width, 3 evenly-spaced chips"
    section_id: sec-idea-preview-chips
reading_flow: >
  Top title -> left persona context -> center journey diagnosis read
  top-to-bottom with right-hand problem call-outs read alongside each row ->
  bottom strategy claim -> idea preview chips left-to-right.
color_palette:
  primary: "#5B2C8C deep purple (title pills, diagram nodes, problem-label pills)"
  secondary: "#EC1279 myntra pink/magenta (category tags, online-journey markers)"
  background: "#FFFFFF white canvas"
  rule: "#D98F35 thin gold/orange header rule"
  text: "#1A1A1A near-black body text"
typography:
  title: "Bold white text on a purple rounded-pill banner, full-width, centered"
  body: "Sans-serif throughout; regular-weight dark body text; italic used for behavioral/emphasis phrases"
iconography: "Small flat, multi-color line/glyph icons (pin, person, phone, mobile-notification) inside the persona list; no icon fills or shadows."
chart_patterns:
  - "custom dumbbell/dot-and-line journey diagram with dashed vertical 'phygital gap' connectors (not a native axis chart)"
section_archetypes:
  - section_id: sec-slide-title
    section_name: "'Recap - Round 1 submission' title banner"
    section_archetype: slide-title
    parent_slide_archetype: executive-summary
    relative_position: top-band
    section_purpose: "Names the slide as a recap of the team's Round 1 submission, orienting the reader before the condensed recap content."
    expected_content_type: "short kicker/title phrase"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.section-header-chip.001"]
    section_specific_rules:
      - "Full-width rounded-pill purple banner, centered white bold text, thin orange rule spans the full canvas width just below it."
  - section_id: sec-target-customer-persona
    section_name: "Target Customer / Intent-to-buy profile"
    section_archetype: persona-card
    parent_slide_archetype: executive-summary
    relative_position: left-third
    section_purpose: "Summarizes the target customer segment that grounds the rest of the recap."
    expected_content_type: "labeled icon list of traits + short behavioral bullet clusters"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "No portrait/photo; icon + short trait label pairs stacked inside a purple-bordered box, followed by an unboxed behavior sub-list."
  - section_id: sec-journey-maps
    section_name: "Phygital-gap journey maps"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: executive-summary
    relative_position: center
    section_purpose: "Diagnoses the offline-vs-online experience gap across product categories that motivates the strategy below."
    expected_content_type: "dual-line node-and-connector journey diagram (offline row / online row) with vertical gap markers and stage labels"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Repeats exactly twice, one row per product category; highlighted red-outline callout boxes mark the specific journey stages the ideas below will address."
  - section_id: sec-problem-callouts
    section_name: "Problem 1-4 diagnosis boxes"
    section_archetype: insight-card
    parent_slide_archetype: executive-summary
    relative_position: right-third
    section_purpose: "States the discrete customer problems uncovered by the journey diagnosis, feeding directly into the strategy statement."
    expected_content_type: "purple label pill + 2-3 line prose explanation"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-variable
  - section_id: sec-strategy-banner
    section_name: "Strategy statement"
    section_archetype: key-message-banner
    parent_slide_archetype: executive-summary
    relative_position: bottom-strip
    section_purpose: "States the single unifying takeaway that ties the diagnosis to the three ideas below."
    expected_content_type: "one-sentence claim, full width"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.section-header-chip.001"]
    section_specific_rules:
      - "Same rounded purple-pill banner treatment as the slide title, reused as a mid-page divider/claim — the title-banner and strategy-banner devices are visually identical."
  - section_id: sec-idea-preview-chips
    section_name: "IDEA 1/2/3 preview badges"
    section_archetype: insight-card
    parent_slide_archetype: executive-summary
    relative_position: bottom-strip
    section_purpose: "Previews the three solution ideas that the following slides will each pitch in detail."
    expected_content_type: "purple 'IDEA n' pill + pink name pill + small themed icon"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Exactly 3 chips, evenly spaced along the bottom edge."
block_schemas:
  - "blk.section-header-chip.001"
content_fit_rules:
  - "Fits a fixed 4-part recap structure — customer, diagnosis (2 category journey rows + up to 4 numbered problems), strategy statement, and exactly 3 idea previews — not a flexible-length executive summary."
  - "Journey-diagnosis content occupies the visual majority of the slide (center + right-third), meaning this family works best when the diagnosis narrative genuinely needs equal or greater weight than the summary framing itself."
replication_rules:
  - "Title banner and mid-page strategy banner must share the identical rounded-pill purple treatment — this repetition is the device that visually links 'what we're recapping' to 'so what.'"
  - "Idea-preview chips must sit in the bottom strip immediately after the strategy banner, previewing exactly as many ideas as the deck will pitch in following slides."
  - "CAVEAT: drawn from a single primary source (n=1), and the classifier scored this slide a hybrid (executive-summary primary 0.72 / diagnosis secondary) — both the single-source cap and the hybrid signal pull confidence below the rubric's already-low single-source ceiling."
flexible_rules:
  - "Number of journey-map category rows (2 observed) and numbered problems (4 observed) may flex with case content, provided each problem stays visually paired with its journey row."
  - "Icon style within the persona list is a mixed flat multi-color set per this deck's own tokens record, not a fixed icon system."
anti_patterns:
  - "Do not treat this family as a lightweight/sparse executive-summary template — it is deliberately dense, and its diagnosis content is substantial enough that the classifier itself flagged it as a primary/secondary hybrid with `diagnosis`."
  - "Do not separate the title banner and strategy banner into visually distinct styles — both members of this slide's own composition confirm they must read as the same device reused twice."
downstream_generation_notes: >
  Because this slide is a genuine primary/secondary hybrid (executive-summary
  / diagnosis), downstream retrieval for a pure "condense the whole deck"
  request should treat this family as carrying unusually heavy diagnosis
  content and flag it as a partial match rather than a clean executive-
  summary exemplar.
token_overrides:
  note: >
    Purple/pink palette and the Myntra "M" logo mark are the target company's
    (Myntra's) own brand colors adopted wholesale for this deck (per its own
    deck-tokens competition_vs_team_brand note) — family-level override
    material, not shared-token evidence.
---

## Visual description

A full-width rounded purple-pill title banner reading "Recap - Round 1
submission" sits at the top, white bold centered text, with a thin gold/
orange rule spanning the full canvas width just beneath it. A left-third
panel lists the target customer's traits as an icon+label list inside a
purple-bordered box, followed by an unboxed "Intent to buy" behavior
sub-list. The center holds two stacked dual-line customer-journey diagrams —
one for Fashion & Accessories, one for Cosmetics — each a row of connected
offline/online nodes with dashed vertical "phygital gap" markers and
red-outline highlight boxes on the stages under diagnosis; each row is
flanked on the right by purple-pill-labeled "PROBLEM n" prose callouts (3
beside Fashion, 1 beside Cosmetics). A bottom strip reuses the identical
purple-pill banner device for a one-sentence strategy statement, then closes
with 3 evenly-spaced "IDEA n" preview chips (purple pill + pink name pill +
small icon) and a small Myntra logo watermark bottom-right.

## When to use / when not

Use when: the deck needs a single dense slide that recaps customer,
diagnosis, and strategy together with a preview of upcoming solution ideas —
particularly for a "Round 1 recap" beat opening a follow-on submission — and
the deck already reuses one rounded-pill banner device for both titles and
mid-page claims.

When not to use: the executive summary needs to stay visually light/sparse,
or the diagnosis content is thin enough that it shouldn't occupy the visual
majority of the slide — this family's diagnosis zone (journey maps + problem
callouts) dominates the composition by design.

## Section composition

Required: `slide-title` (pill banner), `persona-card` (customer profile),
`framework-diagram-zone` (journey maps, repeated 2x), `insight-card`
(problem callouts + idea-preview chips), `key-message-banner` (strategy
banner).

Order: title banner -> customer panel (left) + journey-diagnosis center/right
(read together) -> strategy banner -> idea-preview chips.

## Synthesis decisions

- No within-cluster conflicts to reconcile — this is a single-observation
  cluster (n=1 page, n=1 source). Flagged as thin evidence instead: every
  rule above rests on one slide.
- Confidence set to 0.60, below the rubric's 0.69 single-source ceiling:
  this record's own classification confidence (0.72) already reflects a
  genuine primary/secondary hybrid (executive-summary / diagnosis), and the
  confidence rubric directs an additional downward adjustment for
  single-source specs on top of that hybrid weakness. `status:
  review-required`.
- Flagging for the orchestrator: because the diagnosis content here is so
  visually dominant, a future corroborating example that is a *cleaner*
  (non-hybrid) executive-summary might warrant a second, separate family
  rather than folding into this one.

## Source gallery

- `src.test9`, p.1 — executive-summary (primary and only member; hybrid,
  secondary diagnosis).
