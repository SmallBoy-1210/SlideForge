---
spec_id: spec.competitive-landscape.feature-matrix-gap-callouts.001
spec_name: "Feature Matrix with Gap Callouts"
slide_archetype: competitive-landscape
design_family: feature-matrix-gap-callouts
source_references:
  - source_id: src.prod-analytics-big-basket-now-2024
    pages: [2]
    note: >-
      obs.prod-analytics-big-basket-now-2024.p002: plain topic-label title
      ("Competitive Landscape"); left ~70% a 9-criterion x 6-competitor
      check/cross feature table with competitor logos as column headers and
      one red circular "GAP" badge overlapping a weak cell; right ~30% a
      fixed stack of 4 bordered recommendation insight-cards.
  - source_id: src.prod-analytics-product-decipher-iim-sambalpur-2024
    pages: [2]
    note: >-
      obs.prod-analytics-product-decipher-iim-sambalpur-2024.p002: same
      plain "Competitive Landscape" title, same ~68/32 split, same check/
      cross feature table (12 criteria x 5 competitor-logo columns) with 3
      red circular "GAP" badges — each explicitly cross-referenced 1:1 to
      one of 3 insight cards stacked on the right. Independent deck, no
      shared authorship signal with the member above, yet converges on the
      identical device down to the "GAP" badge naming convention.
confidence: 0.85
status: usable
visual_summary: >
  A plain topic-label title ("Competitive Landscape") sits above a
  two-column body: roughly the left two-thirds holds a check/cross feature-
  comparison table with native competitor logos as column headers, and a
  small red circular badge labeled "GAP" overlaps the table's right border
  at any row that flags a competitive weakness. The remaining right column
  is a vertical stack of insight cards (icon + bold heading + short body)
  elaborating the flagged gaps, cross-referenced 1:1 to the badges. No
  charts anywhere — this family is entirely table- and card-driven.
use_cases:
  - "Competitive-landscape slides whose primary argument is 'here is exactly where we lose to competitors on named features' rather than a broad positioning map — the GAP badge makes specific weaknesses the visual focal point."
  - "Product/feature-level competitive analysis (as opposed to brand- or market-level positioning) where competitors are best represented as column headers in a checklist rather than as logos on a 2-axis map."
canvas:
  aspect_ratio: "16:9"
  margins: "Two-column split, roughly 70/30 or 68/32; table rows and card stack share a consistent vertical rhythm."
layout_zones:
  - zone_id: zone-title
    position: top-band
    approx_size: "full-width or left-aligned, thin band"
    section_id: sec-slide-title
  - zone_id: zone-feature-matrix
    position: left-two-thirds
    approx_size: "~68-70% width, full body height"
    section_id: sec-feature-matrix
  - zone_id: zone-gap-badges
    position: left-two-thirds (overlay, right edge)
    approx_size: "small, overlaid at flagged rows"
    section_id: sec-gap-badges
  - zone_id: zone-insight-stack
    position: right-third
    approx_size: "~30-32% width, full body height"
    section_id: sec-insight-stack
reading_flow: >
  Title first, then down the feature-comparison table row by row scanning
  across competitor columns, with the red GAP badges pulling the eye right
  toward the corresponding insight card.
color_palette:
  note: >
    No shared hue across members (olive-green table header in one, dark-teal
    full-bleed background in the other) — the one fixed color is the GAP
    badge itself, red in both (#8B1E1E-family / #E63329-family). Record
    panel/table accent colors as token_overrides.
typography:
  body: "Bold sans-serif headings/table headers; regular-weight sans body and table cells; both members use flat black or white line icons inside the insight cards, no illustrative icon set."
iconography: "Flat single-weight line icons (clock, speech-bubble, clipboard-check, microphone, bookmark-star), one per insight card, denotative rather than decorative."
chart_patterns: []
section_archetypes:
  - section_id: sec-slide-title
    section_name: "Plain 'Competitive Landscape' topic label"
    section_archetype: slide-title
    parent_slide_archetype: competitive-landscape
    relative_position: top-band
    section_purpose: "Names the slide's topic; a bare label, not a claim sentence, in both members."
    expected_content_type: "short topic headline, 2-3 words"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Both members independently correct a pass-1 key-message-banner mislabel to slide-title — corroborating evidence that this family's title is always a bare topic label, never a claim."
  - section_id: sec-feature-matrix
    section_name: "Competitor-logo-header check/cross feature table"
    section_archetype: comparison-criterion-row
    parent_slide_archetype: competitive-landscape
    relative_position: left-two-thirds
    section_purpose: "Benchmarks the subject against named competitors across concrete, granular feature criteria (not brand-level positioning)."
    expected_content_type: "9-12 criterion rows x 5-6 competitor-logo columns, check/cross glyphs per cell"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Competitor identity is always carried by native brand logos as column headers, kept at native brand colors rather than recolored to the deck palette, in both members."
      - "No existing corpus block schema covers this exact checklist-matrix-plus-GAP-badge pattern per both members' own candidate_block_schemas notes — flagged as a strong new-block candidate, not created here."
  - section_id: sec-gap-badges
    section_name: "Red circular 'GAP' annotation badges"
    section_archetype: annotation-layer
    parent_slide_archetype: competitive-landscape
    relative_position: left-two-thirds (overlay, right edge of table)
    section_purpose: "Flags the specific rows that represent a competitive weakness and visually cross-references them to the elaboration cards on the right."
    expected_content_type: "small red circular badge, text 'GAP', 1-3 instances overlapping the table's right border"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "OPEN — treated as a dedicated annotation-layer section in product-decipher (3 badges, each 1:1 cross-referenced to an insight card) but folded into the feature-matrix section's own rules rather than split out in big-basket (1 badge). Both are the same visual device; recorded here as its own optional section per the cleaner taxonomy fit."
  - section_id: sec-insight-stack
    section_name: "Gap-elaboration insight-card stack"
    section_archetype: insight-card
    parent_slide_archetype: competitive-landscape
    relative_position: right-third
    section_purpose: "Elaborates on flagged competitive gaps (or general recommended fixes) with a short icon-led justification."
    expected_content_type: "3-4 cards, each icon + bold heading + 2-3 line body, stacked full-height"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: ["blk.insight-card.001"]
    section_specific_rules:
      - "OPEN — required_or_optional disagrees between members: big-basket scores its 4-card stack optional (general recommended-fix callouts, not all row-anchored); product-decipher scores its 3-card stack required (each card 1:1 cross-referenced to a specific GAP badge row). Recorded here as required, on the reasoning that when GAP badges are used the cards exist specifically to explain them — but both readings are preserved, see Synthesis decisions."
      - "product-decipher's cards use an icon-below-heading, centered layout on a dark canvas — a variant of blk.insight-card.001's more common icon-beside-heading form, not a new block."
block_schemas:
  - "blk.insight-card.001"
content_fit_rules:
  - "Fits a feature-level (not brand-level) competitive argument: needs a defined criteria list (9-12 observed) that a checkmark/cross grid can score per competitor, plus at least one genuine weakness worth flagging with a GAP badge."
  - "Requires exactly enough named competitors (5-6 observed) to fit as logo column headers without shrinking below legibility."
replication_rules:
  - "Competitor identity must be carried by real brand logos as column headers, not text labels or a deck-recolored icon set."
  - "The red circular 'GAP' badge and its 1:1 cross-reference to an insight card is the family's defining device — both members converged on it independently, with no shared authorship, which is unusually strong corroboration for a 2-source family."
flexible_rules:
  - "Insight-card count (3-4 observed) and whether the card stack is scored required or optional flexes with whether every card is anchored to a specific GAP badge or serves as general commentary."
  - "Table background (light with olive header vs. full-bleed dark teal) is deck-specific; record as token_overrides."
anti_patterns:
  - "Do not replace the native competitor logos with generic text labels or recolored icons — both members treat brand-authentic logos as essential to the comparison's credibility."
  - "Do not scatter gap-flagging annotations loosely across the table — the family's convention is a single consistent badge shape/label ('GAP') and a clean 1:1 mapping to an elaboration card."
downstream_generation_notes: >
  This is the highest-confidence new competitive-landscape family in this
  batch: two structurally near-identical decks from unrelated teams/
  companies (a delivery-app brand vs. a student case-competition entry)
  converged on the same table+badge+card device independently, which reads
  as genuine convergent evolution of a strong consulting convention rather
  than one team's template being reused.
token_overrides:
  note: >
    Table/panel accent colors (olive-green vs. dark-teal full-bleed) are
    deck-specific; the red GAP badge color is the one element both members
    share and is treated as this family's fixed accent.
---

## Visual description

A plain topic-label title reads "Competitive Landscape" (or an equivalent
short label) at the top of the canvas. Below it, roughly the left
two-thirds holds a dense feature-comparison table: competitor brand logos
serve as column headers, criterion names run down the left as row labels,
and each cell holds a check or cross glyph. Any row that represents a
specific competitive weakness carries a small red circular badge labeled
"GAP", overlapping the table's right border. The remaining right third of
the canvas is a full-height vertical stack of insight cards — an icon, a
bold heading, and 2-3 lines of body text — each elaborating on one of the
flagged gaps. There are no charts anywhere on either member; the argument
is carried entirely by the table and the card stack.

## When to use / when not

Use when: the competitive argument is granular and feature-specific (this
product has/lacks X, Y, Z relative to named competitors) rather than a
broad brand-positioning story, and there is at least one clear, specific
weakness worth calling out with its own annotation and elaboration card.

When not to use: the competitive story is about market position, scale, or
brand perception rather than discrete features — use a positioning-matrix
or benchmark-chart treatment instead. Also avoid if there is no genuine gap
to flag; the GAP badge device loses its force if applied indiscriminately.

## Section composition

Required: `slide-title` (plain topic label), `comparison-criterion-row`
(feature matrix), `insight-card` (gap-elaboration stack). Optional:
`annotation-layer` (GAP badges) — present in both members as the visual
device, but the taxonomy-level split into its own section is an editorial
choice rather than a settled requirement; see Synthesis decisions.

Order: title → feature matrix (left, full height) → insight-card stack
(right, full height), with GAP badges overlaid on the matrix cross-
referencing into the stack.

## Synthesis decisions

- **OPEN — insight-card stack required_or_optional disagrees.** big-basket
  scores its 4-card stack `optional` (general recommended-fix callouts, not
  every card anchored to a specific row); product-decipher scores its
  3-card stack `required` (each card 1:1 cross-referenced to a GAP badge).
  This spec records `required` as the primary reading (cards exist to
  explain the badges when badges are present) but keeps both readings on
  record rather than silently picking one.
- **OPEN — GAP badge section-archetype split.** product-decipher extracts
  the badges as their own `annotation-layer` section; big-basket folds the
  same visual device into `section_specific_rules` on the feature-matrix
  section instead of giving it a separate section. Both are the same
  device; this spec follows product-decipher's cleaner split.
- No existing corpus block schema covers the checklist-matrix-plus-GAP-
  badge-plus-cross-referenced-card pattern as a single reusable unit — both
  members independently flag this in their own `candidate_block_schemas`.
  Recommending it as a strong new-block candidate; not created here (out of
  this agent's scope).
- Confidence set to 0.85 (usable): mean of the two independent member
  confidences (0.88, 0.90 = 0.89) held just below that raw mean to reflect
  the two open disagreements above, but not discounted to review-required
  since the members are genuinely independent decks (different companies,
  no shared template lineage) converging on the same device — unusually
  strong corroboration for a 2-source family.

## Source gallery

- `src.prod-analytics-big-basket-now-2024`, p.2 (obs.prod-analytics-big-basket-now-2024.p002).
- `src.prod-analytics-product-decipher-iim-sambalpur-2024`, p.2 (obs.prod-analytics-product-decipher-iim-sambalpur-2024.p002).
