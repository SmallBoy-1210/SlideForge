---
spec_id: spec.go-to-market.gradient-banner-channel-brief.001
spec_name: "Go-to-Market — Gradient-Banner Sequential Channel Brief"
slide_archetype: go-to-market
design_family: gradient-banner-channel-brief
source_references:
  - source_id: src.others-rb-global-challenge
    pages: [9, 10, 11, 12, 13, 14, 15]
    note: >
      All 7 observations share one source deck (src.others-rb-global-challenge). Deck-internal
      repetition across 7 consecutive pages, not cross-deck corroboration — per the confidence
      rubric's single-source rule this spec is capped at 0.69 (review-required) despite strong
      internal chrome consistency and 0.85 classification confidence on every contributing page.
confidence: 0.69
status: review-required
visual_summary: >
  A magenta-to-purple gradient full-width title banner (bare topic label, no claim sentence)
  with an rb-brand corner logo (top-right) and a "Global Challenge 2020 / Entrepreneurs with
  purpose" footer lockup (bottom-right) frame every page. Below the banner, the body flexes
  between two structural modes: a two-column argument split (evidence/rationale left, a denser
  evidence or campaign-detail block right) and a vertically stacked evidence sequence (corner
  quadrant clusters, phase-pill + detail box, or a single dominant network/flow diagram). Three
  consecutive pages additionally anchor a repeating 3-stage consumer-journey chevron
  (Problem Recognition -> Info Search -> Purchase) that is dropped entirely on the B2B-facing
  page, confirming the chevron is content-tied rather than universal chrome.
use_cases:
  - "A multi-page go-to-market sub-sequence (B2C activation, B2B activation, distribution
     channel map) that needs one consistent chrome wrapper across topically different pages"
  - "Case-competition decks whose go-to-market section is built page-by-page rather than as one
     consolidated slide, each page carrying its own dense self-contained brief"
canvas:
  aspect_ratio: "16:9"
  grid: "Top-band gradient title (magenta->purple); flexible body — two-column split OR stacked
    evidence zones; optional bottom-strip source/legend"
  margins: "Dense; box-bordered sub-sections throughout, minimal outer whitespace"
layout_zones:
  - zone_id: title-band
    position: "top-band (full-width)"
    section_id: sec-topic-title
  - zone_id: corner-logo
    position: "top-right corner"
    section_id: sec-chrome-logo
  - zone_id: journey-chevron
    position: "top-strip"
    section_id: sec-journey-phase
  - zone_id: body-primary
    position: "left-half or left-third (when two-column) / center (when stacked)"
    section_id: sec-primary-evidence
  - zone_id: body-secondary
    position: "right-half or right-two-thirds (when two-column) / lower zones (when stacked)"
    section_id: sec-secondary-evidence
  - zone_id: footer
    position: "bottom-right corner"
    section_id: sec-chrome-logo
reading_flow: >
  Banner sets the topic; when two-column, left column read top-to-bottom then right column;
  when stacked, a loose Z-pattern or top-to-bottom scan across evidence clusters. The
  3-stage journey chevron, when present, anchors which buying-journey stage the rest of the
  page argues for.
color_palette:
  magenta: "#E5197D / #C2136E (banner gradient start, rotated tabs)"
  purple: "#4B2D72 / #4B2A6E (banner gradient end)"
  steel_blue: "#2E5C8A / #3E7BC4 (bordered-box outlines, chevron/table blue)"
  slate_footer: "#3B4652 (footer rule)"
typography:
  font_tendency: "Sans-serif throughout; bold white caps on the gradient banner; bold caps for
    category/phase headers; regular body with bold lead-ins"
iconography: >
  Icon sourcing is inconsistent across the 7 pages — at least 5 distinct icon families/styles
  appear (full-color buildings, black line-art, mixed line icons, uniform solid-plum, flat
  monochrome-blue) — flagged in Synthesis decisions rather than presented as one custom set.
chart_patterns:
  - "Converging multi-column supply-chain/channel network diagram with % mix labels (p015)"
  - "No axis-based data charts observed on any of the 7 pages"
section_archetypes:
  - section_id: sec-topic-title
    section_name: "Gradient topic-label banner"
    section_archetype: slide-title
    parent_slide_archetype: go-to-market
    relative_position: "top-band (full-width)"
    section_purpose: "Names the page's topic as a bare label — never a claim sentence."
    expected_content_type: "bold white caps text on a magenta-to-purple gradient fill"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Pass-1 repeatedly mis-tagged this key-message-banner on 5 of 7 pages; corrected to
         slide-title on render re-check since none of the banners carry a verb/claim."
  - section_id: sec-chrome-logo
    section_name: "rb corner logo + competition footer lockup"
    section_archetype: logo-strip
    parent_slide_archetype: go-to-market
    relative_position: "top-right corner + bottom-right corner"
    section_purpose: "Persistent sponsor/competition branding, identical across all 7 pages."
    expected_content_type: "rb swoosh logo mark + small 'Global Challenge 2020' text lockup"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: repeated-fixed
  - section_id: sec-journey-phase
    section_name: "Consumer decision-journey chevron"
    section_archetype: phase-row
    parent_slide_archetype: go-to-market
    relative_position: "top-strip"
    section_purpose: "Anchors the page to one stage of a 3-stage consumer buying journey."
    expected_content_type: "3 chevron segments, one highlighted"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Present on 3 of 7 pages (p011-p013, the B2C track); absent on p009/p010 (product
         synergy/venue pages) and explicitly dropped on p014 (the B2B track) — confirmed
         content-tied, not universal chrome."
  - section_id: sec-primary-evidence
    section_name: "Primary evidence/argument zone"
    section_archetype: evidence-block
    parent_slide_archetype: go-to-market
    relative_position: "left-half / left-third / center, varies by page"
    section_purpose: "Carries the page's main quantified or channel-specific argument."
    expected_content_type: "varies: icon-labeled category rows, nested strategy tables, a
      distribution/network diagram, or paired touchpoint + takeaway boxes"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
  - section_id: sec-secondary-evidence
    section_name: "Secondary/supporting evidence zone"
    section_archetype: supporting-rationale
    parent_slide_archetype: go-to-market
    relative_position: "right-half / right-two-thirds / lower zones, varies by page"
    section_purpose: "Supports or extends the primary zone — campaign detail, execution
      mechanics, or a paired tactic list."
    expected_content_type: "varies: campaign creative + media-strategy table, execution
      mechanics box, or a second content column"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: repeated-variable
block_schemas: ["blk.chevron-nav-strip.001", "blk.icon-label-list.001", "blk.section-header-chip.001"]
content_fit_rules:
  - "Fits a go-to-market sub-sequence spanning several distinct topics (product synergy,
     test-market plan, B2C activation stages, B2B channel plan, distribution network) that all
     need to share one consistent chrome wrapper"
  - "Body composition flexes between two-column argument-splits and stacked evidence clusters
     depending on whether the page's content naturally divides into two parallel halves"
replication_rules:
  - "Keep the magenta-to-purple gradient title banner and rb-corner-logo/footer-lockup chrome
     identical across every page in the sequence"
  - "Keep plain topic-label titles — never upgrade to a claim/key-message banner"
flexible_rules:
  - "Body layout (two-column split vs. stacked evidence) flexes per page's content shape"
  - "The 3-stage journey chevron appears only on pages addressing the B2C consumer journey and
     is correctly dropped elsewhere — do not force it onto every page"
  - "Icon style/family is not fixed — at least 5 distinct icon sets were observed across the 7
     pages (see Synthesis decisions)"
anti_patterns:
  - "Do not treat the journey chevron as universal deck chrome — it is tied to B2C-journey
     content specifically and is absent from 4 of 7 observed pages"
  - "Do not assume one consistent icon family — icon sourcing reads as assembled from multiple
     stock packs, not one custom set"
downstream_generation_notes: >
  Strong deck-internal candidate for a reusable 'gradient-banner chrome' component (title +
  corner logo + footer lockup) independent of body content, since that chrome is the one truly
  invariant element across all 7 pages while body composition flexes freely.
token_overrides:
  competition_brand: "rb (Reckitt Benckiser) Global Challenge 2020 brand kit — magenta/purple
    gradient + rb swoosh logo (src.others-rb-global-challenge)"
---

## Visual description

Every page opens with a full-width magenta-to-purple gradient banner carrying a bare topic
label (never a claim sentence), an rb swoosh logo top-right, and a matching footer lockup
bottom-right. Below the banner, three pages (p011-p013) run a repeating 3-stage consumer-
journey chevron; the B2B page (p014) drops it entirely; the two opening pages (p009-p010) and
the closing distribution-map page (p015) never had it. Body content is dense and varies freely:
two-column argument splits (evidence left, campaign/execution detail right), a symmetric 2x2
corner-quadrant grid, a phase-pill-plus-detail-box center column, or one large converging
network diagram flanked by a small legend.

## When to use / when not

Use for a multi-page go-to-market sub-sequence inside a case-competition deck that needs one
consistent chrome wrapper (gradient banner + sponsor logo + footer) across several topically
different briefs. Do not use where a single, consolidated go-to-market slide is wanted — this
family is built for a *sequence* of dense, self-contained pages, not one synthesis slide.

## Section composition

Required, in observed order: topic-title banner (slide-title) -> [optional journey-phase
chevron, present on 3/7 pages] -> primary evidence zone (repeated-variable in content, varies
page to page) -> optional secondary evidence zone. Chrome logo/footer is optional but present
on every page (repeated-fixed). Body zone count and arrangement (two-column vs. stacked) is the
family's main flex point, not a violation of structure.

## Synthesis decisions

- **Thin evidence (OPEN).** All 7 observations share one source deck. Confidence capped at
  0.69 (review-required) per the single-source rule despite strong internal consistency.
- **OPEN — no stable icon family.** At least 5 distinct icon styles/sourcing conventions
  appear across the 7 pages (full-color buildings on p... through uniform solid-plum and flat
  monochrome-blue) — the source record itself flags this as "assembled from multiple stock
  packs." No single icon convention should be inferred as this family's signature.
- **OPEN — two coexisting box-header devices.** Pages p011/p013 use an unfilled black-outlined
  rounded-rectangle mini-header ("WHERE?", "User Touchpoints"); pages p014 use a filled
  light-blue-panel-plus-header-bar device ("Leveraging Existing Network"). Both recur multiple
  times within this same deck and are recorded here unreconciled — an orchestrator call on
  whether these are one family's two variants or two distinct traits.
- Body-layout variation (two-column split on p009/p011/p014 vs. stacked/quadrant on
  p010/p012/p013/p015) is treated as `flexible_rules`, not a structural conflict, since the
  chrome (banner, logo, footer, topic-label title convention) is the invariant signature.

## Source gallery

- src.others-rb-global-challenge, p9 — Dettol ProtecDoor product-fit / brand-synergy rationale.
- src.others-rb-global-challenge, p10 — Test-marketing venue clusters + Phase 1 pilot detail.
- src.others-rb-global-challenge, p11 — B2C activation, Problem Recognition journey stage.
- src.others-rb-global-challenge, p12 — B2C activation, Info Search/Evaluation journey stage.
- src.others-rb-global-challenge, p13 — B2C activation, Purchase & Post-Purchase journey stage.
- src.others-rb-global-challenge, p14 — B2B channel activation (no journey chevron).
- src.others-rb-global-challenge, p15 — Distribution channel network diagram.
