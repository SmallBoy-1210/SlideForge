---
spec_id: spec.section-divider.nav-strip-banner.001
spec_name: Nav-Strip Banner Section Divider
slide_archetype: section-divider
design_family: nav-strip-banner
status: review-required
confidence: 0.62
source_references:
- source_id: src.finance-exchequer-iima-netmeds
  pages:
  - 3
  - 16
  - 21
  - 38
  - 47
  - 53
  - 59
  - 62
  note: 'Eight pages from one deck. Seven (p003, p016, p021, p038, p047, p053, p059)
    share a recurring divider template: a persistent deck-navigation chevron strip
    up top, a large teal section-name headline, and (in some but not all instances)
    a distinct bottom accent band. The eighth (p062, "APPENDIX") drops the nav strip
    entirely and instead reuses the deck''s "THANK YOU" closer template — included
    here for traceability but its own family_hints flag it as structurally different
    (see Synthesis decisions) and it does not corroborate this family''s nav-strip
    signal.'
confidence_note: 'Single-source spec (one deck, src.finance-exchequer-iima-netmeds)
  — capped per the confidence rubric regardless of internal repetition. Set at 0.62
  (below the 0.69 cap) to reflect the additional internal disagreement on how the
  bottom accent band is labeled and whether it is split out as its own section at
  all (see Synthesis decisions).

  '
visual_summary: 'A section-boundary slide built on the deck''s own persistent navigation
  chrome: a chevron/breadcrumb nav strip stays visible at the top even though the
  slide carries no argument, a single large section-name headline sits left-of-center
  in the lower-middle of an otherwise empty canvas, and a full-width accent-color
  band (present in most, but not all, instances) closes the composition at the bottom.
  Distinct from this archetype''s other drafted families by the persistent nav strip,
  which content slides elsewhere in the same deck also carry.

  '
use_cases:
- Marking a transition between major deck sections in a deck that already uses a persistent
  chevron/breadcrumb navigation strip on its content slides, so the divider stays
  wayfinding-consistent rather than switching to a bare template.
canvas:
  aspect_ratio: '16:9'
  margins: large empty white field surrounding the headline; nav strip flush to the
    top edge, accent band (where present) flush to the bottom edge
layout_zones:
- zone_id: zone-nav-strip
  position: top-band
  approx_size: 100% x ~8%
  section_id: sec-nav-strip
- zone_id: zone-headline
  position: 'center-left (qualifier: lower-middle third)'
  approx_size: ~40% x ~15%
  section_id: sec-title
- zone_id: zone-accent-band
  position: bottom-band
  approx_size: 100% x ~15-20%
  section_id: sec-accent-band
- zone_id: zone-logo
  position: top-right
  approx_size: small, corner-anchored
  section_id: sec-logo-strip
reading_flow: 'Nav strip registers deck position first (peripheral, confirms "where
  am I"), then the eye drops to the centered-low headline as the sole focal point;
  the bottom accent band (where present) is read as a closing visual beat, not text.

  '
color_palette:
  reading: '#2CA8A6/#2CAFA6/#2CA9A6 teal (headline text and accent band, near-identical
    hex across all 7 nav-strip instances) / #FFFFFF background / #1E9C98,#A9E0DA,#3FAE49
    tri-color nav-strip progress segments'
typography:
  family: sans-serif, same family as the deck's body/title-banner text
  weight_contrast: large scale substitutes for bold weight — headline is regular/light
    weight but 4-5x body size
iconography: none beyond the small corner logo mark
chart_patterns: []
section_archetypes:
- section_id: sec-nav-strip
  section_name: Deck navigation chevron strip
  section_archetype: deck-navigation-tab
  parent_slide_archetype: section-divider
  relative_position: top-band
  section_purpose: Confirms the deck's current position via the same 7-label chevron
    breadcrumb + tri-color progress bar used on content slides, even though this slide
    has no content of its own.
  expected_content_type: 7 chevron labels + tri-segment progress bar, current section
    bolded/highlighted
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present in 6/7 nav-strip-family instances (absent only in p003); drops the chevron
    breadcrumb text row (keeping only the plain tri-color bar) in p053/p059 — a sub-variant
    within this one deck.
- section_id: sec-title
  section_name: Section-name headline
  section_archetype: slide-title
  parent_slide_archetype: section-divider
  relative_position: center-left, lower-middle third
  section_purpose: States the name of the deck section beginning here; carries no
    argument, evidence, or recommendation.
  expected_content_type: single short all-caps phrase in large teal type
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Vertically centered in the lower-middle of the canvas rather than pinned to a
    conventional top title band, consistent across all 7 instances.
- section_id: sec-accent-band
  section_name: Bottom accent-color band
  section_archetype: candidate:divider-accent-band
  parent_slide_archetype: section-divider
  relative_position: bottom-band
  section_purpose: Provides a bold color-block visual mass beneath the headline purely
    to mark the boundary; carries no text or data of its own.
  expected_content_type: full-width (or near-full-width) solid-teal fill rectangle,
    no text
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - 'OPEN — this element is inconsistently modeled across the 7 instances. Split out
    as its own section under three different section_archetype labels depending on
    the observation: candidate:divider-visual (p003), candidate:divider-accent-band
    (p016, p021), and key-message-banner reused empty (p059). In p038, p047, and p053
    it is NOT split out at all — merely noted as a section_specific_rule attached
    to sec-title. Recorded here as candidate:divider-accent-band (the plurality reading)
    but the labeling and even the presence-as-a-section question are both unresolved
    — see Synthesis decisions.'
- section_id: sec-logo-strip
  section_name: Corner logo mark
  section_archetype: logo-strip
  parent_slide_archetype: section-divider
  relative_position: top-right
  section_purpose: Brand identification, consistent placement across the deck.
  expected_content_type: single small logo image
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in only 2/7 instances (p003, p053) — thin within an already single-deck
    family.
block_schemas:
- blk.chevron-nav-strip.001
content_fit_rules:
- Fits a deck that already carries a persistent chevron/breadcrumb navigation strip
  on content slides and wants that same wayfinding element retained on divider slides.
- Fits a single short all-caps section-name phrase only — no body content.
replication_rules:
- Retain the deck's persistent nav strip on the divider even though it carries no
  content of its own on this slide type — do not strip it purely because the slide
  is a divider (see p062 for the contrasting case where the same deck's Appendix marker
  drops the nav strip entirely and reuses the closer template instead).
- Vertically center the headline in the lower-middle of the canvas rather than a conventional
  top title band.
flexible_rules:
- The bottom accent band may or may not be present, and where present may or may not
  be modeled as its own section (see the OPEN labeling conflict below) — do not assume
  it is a fixed, always-present element.
- The nav strip may drop its chevron text row and show only the tri-color progress
  bar (p053, p059).
- Corner logo presence flexes (2/7 instances).
anti_patterns:
- Do not assume every divider in a nav-strip deck keeps the strip — this same deck's
  p062 (Appendix) drops it in favor of reusing the closer/THANK YOU template; check
  which pattern a given deck-section transition actually follows rather than defaulting
  to this family for the whole deck.
- Do not silently pick one of the three competing section-archetype labels (candidate:divider-visual
  / candidate:divider-accent-band / key-message-banner-emptied) for the accent band
  as canonical — the raw evidence disagrees and that disagreement is preserved here.
downstream_generation_notes: This family is corroborated by only one deck. Do not
  treat it as a broadly reusable cross-brand divider pattern until a second deck with
  a persistent nav-strip chrome system is observed reusing that same strip on its
  dividers.
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

A section-boundary slide that keeps the deck's persistent chevron/breadcrumb navigation
strip visible at the top even though the slide itself carries no content. A single large
teal section-name headline sits left-of-center in the lower-middle of an otherwise empty
white canvas. Most (but not all) instances close with a full-width solid-teal accent band at
the bottom, carrying no text. A small corner logo appears in 2 of 7 instances.

## When to use / when not

**Use when:** the deck already uses a persistent nav-strip/breadcrumb chrome system on its
content slides and the section-break slide should keep that same wayfinding element visible
for consistency.

**Avoid when:** the deck has no persistent nav-strip convention to begin with, or when the
divider in question is really reusing the deck's title/closer bookend template instead (see
`section-divider--bare-label` and the p062 note above) — those are structurally different
choices even within the same source deck.

## Section composition

Required: a single large section-name headline (`slide-title`), vertically centered
lower-middle. Frequent-but-not-universal: the nav strip (`deck-navigation-tab`, 6/7) and a
bottom accent band (`candidate:divider-accent-band`, inconsistently modeled — present as its
own section in 4/7, attached as a note to the title in the other 3/7). Optional and thin:
corner `logo-strip` (2/7). Order: nav strip (if present) at top, headline centered-low,
accent band (if present, and if modeled as its own section) at the bottom.

## Synthesis decisions

- **OPEN — accent-band section-archetype label disagreement.** The same visual element (a
  full-width empty teal band beneath the headline) is labeled `candidate:divider-visual` in
  p003, `candidate:divider-accent-band` in p016/p021, and `key-message-banner` (an existing
  archetype's block reused empty) in p059. In p038/p047/p053 it is not split out as a section
  at all, only noted as a rule attached to the title section. Four different readings across
  seven instances of what looks, visually, like the same recurring template element. Not
  resolved into one canonical label — the orchestrator should decide whether this warrants
  promoting `candidate:divider-visual`/`candidate:divider-accent-band` as a genuine section
  archetype, or whether "empty reused key-message-banner" is the more accurate framing.
- **OPEN — p062 is a same-deck contradiction, not corroboration.** p062 ("APPENDIX") comes
  from the identical source deck but drops the nav strip entirely and instead reuses the
  deck's own "THANK YOU" closer template (per its own `family_hints`: "this deck reuses one
  divider template for both the closer and the appendix marker"). Included in
  `source_references` for full traceability of this deck's divider evidence, but it does NOT
  corroborate this family's nav-strip signal — it belongs conceptually with
  `section-divider--bare-label`'s bookend-reuse pattern instead. One deck therefore produces
  two structurally different divider treatments depending on which section boundary is being
  marked; this is recorded, not resolved.
- Confidence capped at 0.62, below the single-source 0.69 ceiling, reflecting both the
  single-deck evidence base and the unresolved accent-band labeling conflict above.

## Source gallery

- `obs.finance-exchequer-iima-netmeds.p003` — "Industry Overview," accent band as
  `candidate:divider-visual`, corner logo present, no nav strip.
- `obs.finance-exchequer-iima-netmeds.p016` — "Network Structure," nav strip + accent band as
  `candidate:divider-accent-band`.
- `obs.finance-exchequer-iima-netmeds.p021` — "Company Overview," identical template to p016.
- `obs.finance-exchequer-iima-netmeds.p038` — "Network Mobilization," nav strip, accent band
  attached to title (not split out).
- `obs.finance-exchequer-iima-netmeds.p047` — "Business Model," identical template to p038.
- `obs.finance-exchequer-iima-netmeds.p053` — "Competitor Analysis," nav strip (no chevron
  text row), corner logo, accent band attached to title.
- `obs.finance-exchequer-iima-netmeds.p059` — "Recommendations," accent band reused as an
  empty `key-message-banner`.
- `obs.finance-exchequer-iima-netmeds.p062` — "Appendix," no nav strip, reuses the deck's
  "THANK YOU" closer template instead — included for traceability, not corroboration.
