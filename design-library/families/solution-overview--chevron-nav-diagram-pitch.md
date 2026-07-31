---
spec_id: spec.solution-overview.chevron-nav-diagram-pitch.001
spec_name: Chevron-Nav Consulting Pitch with Centerpiece Diagram
slide_archetype: solution-overview
design_family: chevron-nav-diagram-pitch
source_references:
  - source_id: src.test1
    pages: [2]
    note: "EV-charging partnership pitch: XYZ Ltd value-proposition + customer-journey icon-flow."
  - source_id: src.test3
    pages: [2]
    note: "Asian Paints K-means clustering pitch: cluster-tree diagram + characteristics/chart column."
confidence: 0.62
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >-
  A dense, purple-chrome consulting-style pitch page: a deck-wide (or case-phase) chevron
  navigation strip sits above a full-width key-message banner stating the pitch's claim. The
  body is organized around one large centerpiece framework-diagram (a customer-journey icon
  flow in one observation, a K-means cluster tree in the other) flanked by a left-hand
  evidence/rationale column and, in one observation, a right-hand stat/chart column. Multiple
  bordered boxes and thin rule dividers segment the dense canvas; whitespace is minimal.
use_cases:
  - "Pitching a partnership- or method-based solution where a single diagram is the clearest way to convey the mechanism"
  - "Decks that already carry a persistent chevron nav/wayfinding device and want the solution-overview slide to inherit it"
  - "Cases where the pitch needs both a supporting-rationale argument and a quantified stat/chart column alongside the core diagram"
canvas:
  aspect_ratio: "16:9"
  grid: "top-band (nav + banner) / left-third (evidence-rationale column) / center (framework diagram, dominant) / right-third (stat/chart column, test3 only)"
  margins: "tight; boxes packed edge-to-edge with thin rule dividers"
layout_zones:
  - zone_id: nav-strip
    position: "top-band"
    approx_size: "100% x ~6%"
    section_id: sec-nav-tabs
  - zone_id: key-message
    position: "top-band"
    approx_size: "100% x ~10%"
    section_id: sec-key-message
  - zone_id: left-evidence-column
    position: "left-third"
    approx_size: "33% x ~75%"
    section_id: sec-evidence-rationale
  - zone_id: centerpiece-diagram
    position: "center"
    approx_size: "~40-50% x ~75%"
    section_id: sec-centerpiece-diagram
  - zone_id: right-stat-column
    position: "right-third"
    approx_size: "33% x ~75%"
    section_id: sec-stat-chart-column
reading_flow: >-
  Nav strip -> key-message banner -> left column top-to-bottom (evidence/rationale) in
  parallel with the centerpiece diagram -> (test3 only) right column stat grid + chart ->
  optional footnote.
color_palette:
  purple-primary: "test1 #6B2FA0 deep purple (nav strip, header bars, box borders); test3 #4B2E83 deep indigo/purple (banner, cluster-tree accents) — same family hue, different exact hex per deck"
  secondary-accents: "test1 uses per-country/entity data accents (olive, gold, slate navy, red-for-emphasis); test3 uses red #D0202B (kicker/insight box), gold #F0B90B (active chevron), teal #1E7A8C (step icons) — accent systems do not match across sources"
  neutral: "white canvas, near-black/charcoal body text in both"
typography:
  family: "generic corporate sans-serif in both (Arial/Calibri-class)"
  title_style: "test1: full-sentence 'so-what' action title; test3: short kicker tag + full-width claim statement — both function as a claim-bearing banner but differ in sentence form"
  weight_contrast: "bold white-on-purple header labels vs. small regular body text; dense small point sizes"
iconography: >-
  test1: thin monochrome black line-icons for the journey/feature flow (no color fills).
  test3: flat teal numbered-shield step icons, small product-can icons in the cluster tree,
  colored up/down arrow icons in the characteristics grid. Icon systems do not match — treat
  as family-level/deck-level choice, not a fixed token.
chart_patterns:
  - "test1: no native chart — diagram/flow-led page"
  - "test3: grouped/clustered vertical bar chart (5 metric series x 4 cluster groups) in the right-third column — this whole zone is absent from test1"
section_archetypes:
  - section_id: sec-nav-tabs
    section_name: "Nav / phase chevron strip"
    section_archetype: deck-navigation-tab
    parent_slide_archetype: solution-overview
    relative_position: top-band
    section_purpose: "Orient the reader within the deck's narrative arc or the case's solution phases."
    expected_content_type: "chevron-segmented strip, one segment highlighted"
    visual_priority: 4
    required_or_optional: required
    repeat_behavior: repeated-fixed
    linked_block_schema_ids: ["blk.chevron-nav-strip.001"]
    section_specific_rules:
      - "OPEN: test1 marks this required and deck-wide (5-tab breadcrumb repeated on every content page); test3 marks it optional and case-phase-scoped (3-stage chevron tied to the case's own 3 solution phases, repeated top and bottom of its own slide only). See Synthesis decisions."
  - section_id: sec-key-message
    section_name: "Key message / claim banner"
    section_archetype: key-message-banner
    parent_slide_archetype: solution-overview
    relative_position: top-band
    section_purpose: "State the slide's core pitch claim before the supporting detail."
    expected_content_type: "full-width one-line bold claim (test1) or kicker-tag + claim sentence (test3)"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-evidence-rationale
    section_name: "Left-column evidence/rationale"
    section_archetype: supporting-rationale
    parent_slide_archetype: solution-overview
    relative_position: left-third
    section_purpose: "Ground the pitch in either partnership-resource logic or clustering-factor evidence."
    expected_content_type: "heading + bulleted sub-lists (test1) or bulleted factor list + method-insight callout (test3)"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.insight-card.001"]
    section_specific_rules:
      - "OPEN: test1 records this zone's purpose as supporting-rationale (alliance-model resource logic); test3 splits the equivalent zone into evidence-block (factor list) + insight-card (method-insight callout) — the two sources disagree on which section archetype owns the left column's argument-support role. See Synthesis decisions."
  - section_id: sec-centerpiece-diagram
    section_name: "Centerpiece framework diagram"
    section_archetype: framework-diagram-zone
    parent_slide_archetype: solution-overview
    relative_position: center
    section_purpose: "Carry the slide's single largest visual explanation of how the solution works or is derived."
    expected_content_type: "horizontal icon-flow sequence (test1: customer journey) or vertical cluster-tree diagram (test3: K-means output)"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Both observations assign this zone visual_priority 1, tied with the key-message banner in test1 — two co-equal focal points rather than one clear hierarchy; worth flagging as a design tension, not resolved by either source."
  - section_id: sec-stat-chart-column
    section_name: "Right-column stat/chart"
    section_archetype: chart-zone
    parent_slide_archetype: solution-overview
    relative_position: right-third
    section_purpose: "Quantify the diagram's output for at-a-glance comparison."
    expected_content_type: "2x2 characteristics grid over a grouped bar chart"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: unique
    section_specific_rules:
      - "Observed on test3 only (1/2) — thin signal; test1 has no equivalent right-hand column (its two insight-card lists sit center-right, feeding the diagram rather than reporting on it)."
  - section_id: sec-logo-strip
    section_name: "Logo strip"
    section_archetype: logo-strip
    parent_slide_archetype: solution-overview
    relative_position: "left-third (bottom) or r1c3"
    section_purpose: "Evidence partner breadth (test1) or recurring brand identification (test3)."
    expected_content_type: "4 labeled partner-logo groups (test1) or a small dual-logo lockup (test3)"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.dual-logo-header.001"]
  - section_id: sec-source-footnote
    section_name: "Source footnote"
    section_archetype: source-footnote-strip
    parent_slide_archetype: solution-overview
    relative_position: "bottom-strip"
    section_purpose: "Cite sourcing for figures used elsewhere on the slide."
    expected_content_type: "tiny italic citation text"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
block_schemas:
  - "blk.chevron-nav-strip.001"
  - "blk.insight-card.001"
  - "blk.dual-logo-header.001"
content_fit_rules:
  - "The centerpiece diagram needs to be the single largest visual element in the body — both observations reserve roughly the center 40-50% width for it."
  - "Left-column evidence/rationale content should fit as short bulleted or lettered statements, not paragraphs — both sources keep this column text-dense but terse."
  - "A right-hand stat/chart column is only appropriate when the centerpiece diagram itself produces categorical output (e.g. clusters) that benefits from a companion comparison chart — not a fixed requirement."
replication_rules:
  - "Key-message banner always sits full-width immediately below the nav/chevron strip."
  - "Centerpiece framework-diagram-zone is always the visual anchor at priority 1."
flexible_rules:
  - "Nav/chevron strip scope (deck-wide breadcrumb vs. case-phase-specific chevron) flexes by deck — see OPEN conflict."
  - "Left-column argument-support section archetype flexes between supporting-rationale and evidence-block+insight-card."
  - "Right-column stat/chart zone is optional and only lightly evidenced (1/2)."
  - "Accent-color system beyond the shared purple-family primary is a full family-level/deck-level override, not a fixed token."
anti_patterns:
  - "Do not let the key-message banner and the centerpiece diagram compete for equal visual priority without a clear secondary cue (both observations show this tension unresolved)."
  - "Do not drop the nav/chevron strip only on some slides within a deck that uses it deck-wide — breaks wayfinding (per blk.chevron-nav-strip.001's replication rule)."
downstream_generation_notes: >-
  Treat the nav-strip scope and the left-column section-archetype choice as generation-time
  parameters the downstream orchestrator must pick explicitly per project — do not default
  silently to either observed variant.
token_overrides:
  test1: "deep purple #6B2FA0 chrome; per-entity data-accent system (not a fixed palette)"
  test3: "purple #4B2E83 + red #D0202B + gold #F0B90B + teal #1E7A8C — Asian Paints case-specific accent set"
---

## Visual description

A dense, purple-chrome, box-and-diagram-heavy consulting pitch: a chevron nav/progress strip
tops the slide, followed by a full-width claim banner. The body's dominant element is a single
large framework diagram occupying the visual center — a customer-journey icon flow in one
observation, a K-means cluster tree in the other — flanked by a left-hand column of
evidence/rationale content and, in one instance, a right-hand stat-and-chart column. Both
observations favor tight grids of bordered boxes over whitespace, with thin rules and pill
headers doing the zone-separation work.

## When to use / when not

**Use when:** the pitch's core justification lives in one big diagram (a process flow, a
derivation tree) that needs to dominate the canvas, and the deck already carries (or wants) a
chevron-style wayfinding device.

**Avoid when:** the deck has no persistent nav convention to inherit (forcing a chevron strip
onto an otherwise nav-free deck breaks consistency), or when the pitch's evidence is better
served by a table/matrix than a diagram — this family's whole visual logic depends on the
diagram being the single largest, most legible element.

## Section composition

Required, in observed order: deck-navigation-tab -> key-message-banner -> [left-column
evidence/rationale content, archetype disputed] in parallel with framework-diagram-zone
(centerpiece). Optional: chart-zone (right column, 1/2 observations), logo-strip,
source-footnote-strip.

## Synthesis decisions

- **OPEN — nav-strip requirement and scope:** test1 treats the chevron nav as `required` and
  deck-wide (identical 5-tab strip on every content page, dropped only on the closer). test3
  treats it as `optional` and slide/case-scoped (a 3-stage chevron tied specifically to this
  case's 3 solution phases, reused verbatim on only one other slide in that deck). These are
  materially different design decisions, not cosmetic variation. **Orchestrator call needed**
  on whether "required" in this family spec should mean "required if the deck has any
  deck-wide nav system" (a conditional rule) rather than a flat requirement.
- **OPEN — left-column section archetype:** test1 labels its left-column argument-support zone
  `supporting-rationale`; test3 labels the analogous zone as a `evidence-block` +
  `insight-card` pair. Both slides use the zone for essentially the same job (justify the
  center diagram), but the extraction records disagree on which section archetype owns it.
  Recorded here under a merged `sec-evidence-rationale` id pending orchestrator resolution —
  **do not treat this merge as settled taxonomy**; it is a synthesis-time placeholder.
- **Two competing visual_priority-1 elements:** both observations independently assign
  priority 1 to *both* the key-message banner (or, in test1, tied with the diagram) and the
  centerpiece diagram. Neither slide fully commits to one dominant focal element — flagged as
  an observed design tension rather than resolved into a single hierarchy.
- Confidence set below the 0.70 usable threshold (0.62) because this is a 2-observation,
  cross-deck spec with two unresolved structural (not merely cosmetic) disagreements — per the
  rubric's "hybrid/mixed-signal, review-required" band, not because of a single-source cap.

## Source gallery

- obs.test1.p002 — EV-charging XYZ Ltd partnership pitch — deck-wide 5-tab chevron nav, customer-journey icon-flow centerpiece, no right-hand chart column.
- obs.test3.p002 — Asian Paints K-means clustering pitch — case-phase 3-stage chevron, cluster-tree diagram centerpiece, right-third characteristics grid + grouped bar chart.
