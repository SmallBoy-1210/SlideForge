---
spec_id: spec.reference-list.standalone-source-list.001
spec_name: "Standalone Source List"
slide_archetype: reference-list
design_family: standalone-source-list
source_references:
  - source_id: src.test3
    pages: [5]
    note: "obs.test3.p005. Bare 'Source' title + numbered list on a mostly-empty canvas. Same page underlies the existing single-source spec.reference-list.sparse-numbered-bibliography.001 — see Synthesis decisions."
  - source_id: src.others-jsw-2023
    pages: [6]
    note: "obs.others-jsw-2023.p006. Centered maroon banner title, numbered list, sparse density."
  - source_id: src.prod-analytics-big-basket-now-2024
    pages: [11]
    note: "obs.prod-analytics-big-basket-now-2024.p011. Bulleted (unnumbered) hyperlink list, sparse."
  - source_id: src.prod-analytics-makemytripyoungturks
    pages: [11]
    note: "obs.prod-analytics-makemytripyoungturks.p011. Numbered list inside a light bordered box, sparse."
  - source_id: src.prod-analytics-winzo-boss-2024-2
    pages: [13]
    note: "obs.prod-analytics-winzo-boss-2024-2.p013. Small 'Appendix' badge + flat hyperlink list, sparse, thin top/bottom accent bars only."
  - source_id: src.strategy-binance
    pages: [8]
    note: "obs.strategy-binance.p008. 'References' title + italic hyperlinked numbered list, sparse."
  - source_id: src.strategy-wipro-round-2
    pages: [8]
    note: "obs.strategy-wipro-round-2.p008. Categorized list (4 labeled groups) + persistent footer strip, moderate density."
  - source_id: src.finance-idfc-fame-2024
    pages: [14]
    note: "obs.finance-idfc-fame-2024.p014. Maroon 'APPENDIX (4/4): REFERENCES' banner, numbered list mixing hyperlinks and formal citations, sparse relative to the rest of its own appendix run."
  - source_id: src.marketing-drl-ac-dc
    pages: [13]
    note: "obs.marketing-drl-ac-dc.p013. Purple-bordered box, 'REFERENCES:' heading + numbered prose citations, moderate density."
  - source_id: src.strategy-avalon-suntzu
    pages: [24]
    note: "obs.strategy-avalon-suntzu.p024. Full-width red banner title, roman-numeral (I-X) list, moderate density."
  - source_id: src.marketing-airtelicreate
    pages: [12]
    note: "obs.marketing-airtelicreate.p012. Full-width black-ruled frame, numbered list plus a labeled 'TAM SAM SOM' sub-list, dense — densest member of the cluster."
  - source_id: src.prod-analytics-winzoboss5-national-2
    pages: [15]
    note: "obs.prod-analytics-winzoboss5-national-2.p015. Dark purple/gold bookend chrome, categorized list ('Primary Research:' / 'Secondary Research:'), dense."
confidence: 0.88
status: usable
visual_summary: >
  A slide-title (a bare word like "Source"/"References" or an "Appendix N:
  References" banner) sits at the top, and the entire remaining canvas is
  given over to a single reference-list zone: a numbered, roman-numeraled,
  bulleted, or category-labeled list of citations, sometimes inside a
  bordered box or full-width ruled frame. No second content-bearing visual
  (photo, chart, illustration) shares the canvas — the list, plus optional
  running-header chrome (corner logo, footer strip), is the entire body.
  Density genuinely ranges from very sparse (list occupies the upper third,
  rest is deliberate white space) to dense (bordered frame with an embedded
  sub-list, or 10+ categorized citations) — this range is treated as
  cosmetic/content-driven variation within the family, not a family split.
use_cases:
  - "A deck's dedicated closing or appendix-run bibliography/source-list slide whose entire body is citations, with no competing visual element."
  - "Decks that want the source list broken into labeled categories (by topic, or Primary/Secondary Research) rather than one flat sequence."
  - "Both true closing pages (last or near-last slide) and mid-appendix-run reference pages that share the run's chrome but drop its content density."
canvas:
  aspect_ratio: "16:9"
  margins: "Generous; list may occupy anywhere from the top third (sparse) to nearly the full body (dense/bordered variants)."
layout_zones:
  - zone_id: zone-title
    position: top-band
    approx_size: "small to full-width, depending on whether it is a bare word or a full banner"
    section_id: sec-title
  - zone_id: zone-logo
    position: "top-left or top-right corner"
    approx_size: "small"
    section_id: sec-logo-strip
  - zone_id: zone-reference-list
    position: "center (full-width body)"
    approx_size: "from ~upper-third (sparse variants) to near-full-canvas (bordered/framed dense variants)"
    section_id: sec-reference-list
  - zone_id: zone-footer
    position: bottom-strip
    approx_size: "thin"
    section_id: sec-footer
reading_flow: "Top-down: title/banner first, then straight through the list (top-to-bottom, or category-by-category where labeled sub-groups are used)."
color_palette:
  hyperlink: "#1155CC standard link blue (near-universal across members; one deck's default-blue is itself flagged as likely unintentional/un-restyled — see Synthesis decisions)"
  body_text: "#000000 / #1A1A1A near-black (dominant across members)"
  background: "#FFFFFF dominant white canvas (all sparse/moderate members); 2 members use a dark bookend background instead (deep indigo/purple) — family-level override territory, not a shared-token default."
typography:
  title: "Sans-serif, bold, ranges from a single bare word to a full-sentence banner; several members use a distinct accent color (maroon, red, purple, gold) for the title that ties to that deck's own chrome."
  body: "Regular-weight sans-serif list body; hyperlinked entries underlined in link-blue, plain citations in body-text black; 2 members mix roman numerals or numbered-with-subheading formats."
iconography: "None as a rule; where present, icons are the deck's own running-header logo marks, not content icons."
chart_patterns: []
section_archetypes:
  - section_id: sec-title
    section_name: "Source/References label"
    section_archetype: slide-title
    parent_slide_archetype: reference-list
    relative_position: top-band
    section_purpose: "Label the slide as the deck's bibliography/source list, sometimes tying it explicitly into an appendix-page run."
    expected_content_type: "single word ('Source', 'References') up to a full appendix-run banner ('APPENDIX (4/4): REFERENCES')"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-reference-list
    section_name: "Numbered/bulleted/categorized source list"
    section_archetype: reference-list
    parent_slide_archetype: reference-list
    relative_position: "center (full-width body)"
    section_purpose: "Enumerate every external source cited across the deck as the slide's sole content-bearing zone."
    expected_content_type: "list of 5-15 citations, numbered (Arabic or Roman), bulleted, or grouped under labeled sub-categories; mixes plain-text citations and hyperlinked URLs"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    linked_block_schema_ids: []
    section_specific_rules:
      - "Item count varies 5-15 across observed members; not a fixed count."
      - "May be presented flat, inside a bordered/framed box, or split into labeled categories (2 of 12 members: Primary/Secondary Research; 4 named topic groups) — a content-organization option, not a required structural element."
      - "One member (marketing-airtelicreate) nests a second, differently-labeled sub-list ('TAM SAM SOM') inside the same zone — an extension of the categorized variant, not a separate section."
  - section_id: sec-logo-strip
    section_name: "Running-header logo lockup"
    section_archetype: logo-strip
    parent_slide_archetype: reference-list
    relative_position: "top-left or top-right corner"
    section_purpose: "Carry the deck's persistent corner branding onto the closing/appendix page."
    expected_content_type: "single or dual logo/wordmark lockup"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.dual-logo-header.001"]
  - section_id: sec-footer
    section_name: "Persistent footer strip"
    section_archetype: source-footnote-strip
    parent_slide_archetype: reference-list
    relative_position: bottom-strip
    section_purpose: "Carry the deck's standard footer/brand strip onto this slide, when the deck applies one deck-wide."
    expected_content_type: "thin footer band with competition/team name"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
block_schemas:
  - "blk.dual-logo-header.001"
  - "blk.appendix-badge.001"
content_fit_rules:
  - "Fits 5-15 citations as a single flat or categorized list; scales from a sparse 6-item list with generous surrounding white space to a dense bordered/framed list with a nested sub-list, without changing the fundamental one-zone-body structure."
  - "Mixes plain-text citations and hyperlinked URLs within the same list without requiring separate visual treatment beyond the standard link-blue underline."
  - "Does not fit a companion photo, chart, or hero illustration sharing the canvas — that pattern is out of scope for this family (see design-family standalone-source-list's sibling, list-with-companion-visual)."
replication_rules:
  - "Keep the reference list as the single dominant content zone; any secondary chrome (corner logo, footer strip) must stay peripheral (visual_priority 4-5), never competing with the list for canvas share."
  - "Preserve whatever list-formatting device the source deck already uses (flat numbered, roman-numeral, bulleted, bordered-box, or categorized-with-subheadings) rather than normalizing all instances to one format — these are legitimate content-driven variants of the same family."
  - "CAVEAT: even at 12 corroborating decks, within-cluster density spread is wide (sparse-to-dense) and 2/12 members introduce a categorized/labeled-subgroup variant not present in the other 10 — see Synthesis decisions for what is treated as cosmetic vs. worth future re-splitting."
flexible_rules:
  - "List length (5-15 items observed) flexes with the deck's actual citation volume."
  - "Density (sparse to dense) and container style (bare list, bordered box, full-width ruled frame) flex per deck without breaking the family."
  - "Corner logo and footer-strip chrome are each independently optional and reflect the source deck's own running-header choices, not required structural elements."
anti_patterns:
  - "Do not add a substantial companion visual (photo, chart, hero illustration) that shares canvas space with the list — 3 observed decks do this and are drafted as a separate, distinct family (list-with-companion-visual) rather than folded in here."
  - "Do not treat this as a conclusion/recap slide — no member carries recap language, a call-to-action, or thank-you framing paired with the list itself (one bookend-style member pairs a 'Thank You' title with the list, but that pairing is itself the trigger for the companion-visual family, not this one)."
  - "Do not force every member's list format (roman numeral, categorized, flat) into one normalized visual style during generation — preserve the deck's own citation-list convention."
downstream_generation_notes: >
  Generation should size the reference-list zone to the actual citation count
  rather than defaulting to a fixed box height; sparse decks deliberately
  leave the lower canvas empty and that negative space should not be
  auto-filled with additional chrome or content.
token_overrides:
  note: >
    Per-deck accent colors on the title (maroon, red, purple, gold, teal) and
    background treatments (2 dark-bookend members vs. 10 white-canvas
    members) are family-level/brand overrides, not shared-token defaults.
    The near-universal #1155CC/#0563C1 hyperlink blue is the one token that
    reads as a genuine cross-deck default (standard Office/browser hyperlink
    styling left unedited in most members).
---

## Visual description

A slide-title zone at the top — anywhere from a single bare word ("Source",
"References") to a full "APPENDIX (N): REFERENCES" banner — sits above a
single dominant body zone: a numbered, roman-numeraled, bulleted, or
category-labeled list of citations. No second content-bearing visual (photo,
chart, hero illustration) shares the canvas in this family; where a corner
logo or footer strip appears, it stays peripheral running-header chrome.
Density ranges widely — from a 6-item list with the lower two-thirds of the
canvas left deliberately empty, to a bordered/framed list with a nested
sub-list occupying nearly the full body — but in every member the list is
the slide's entire argument.

## When to use / when not

Use when: the deck needs a dedicated bibliography/source-list slide (closing
page or a page within an appendix run) whose entire content is the citation
list itself, with only optional peripheral chrome (corner logo, footer
strip) — regardless of whether that list is sparse or dense, flat or
categorized.

When not to use: a substantial second visual (photo, chart, illustration)
needs to share the canvas with the list — use the companion-visual variant
instead; or the source content needs a genuine multi-column table with a
header row (Topic/Source/Link) — use the tabular-source-matrix variant
instead.

## Section composition

Required: `slide-title`, `reference-list` (the citation list itself).
Optional: `logo-strip` (corner brand lockup), `source-footnote-strip`
(persistent deck-wide footer, 1 member).

Order: title (top-band) -> reference list (full body). Corner logo, if
present, sits alongside the title zone; footer strip, if present, closes the
bottom edge.

## Synthesis decisions

- **Relationship to the existing spec.** `src.test3` p.5 is a member of this
  cluster and is also the sole source behind the existing final spec
  `spec.reference-list.sparse-numbered-bibliography.001`. With 11 further
  corroborating decks now in evidence, that existing spec's "sparse" framing
  no longer describes the full cluster (density genuinely ranges sparse to
  dense across the 12 members). This draft is offered as the broader
  superset; the orchestrator should decide whether to merge/rename the final
  spec or keep both as distinct scoped variants.
- **Density and container-style spread treated as cosmetic, not a split.**
  Members range from bare sparse lists (test3, jsw-2023, big-basket-now,
  binance, winzo-boss-2024-2) through bordered-box/moderate (makemytrip,
  drl-ac-dc, wipro-round-2, idfc-fame-2024, avalon-suntzu) to dense/framed
  (airtelicreate, winzoboss5-national-2). No member introduces a second
  competing visual zone, so this spread is treated as one family — flagged
  here in case future evidence justifies re-splitting sparse vs. dense.
- **Categorized/labeled sub-groups (2/12 decks: strategy-wipro-round-2,
  prod-analytics-winzoboss5-national-2) and a nested sub-list
  (marketing-airtelicreate's "TAM SAM SOM" block) are content-organization
  options**, not observed in the other 9 members. Recorded as optional
  content-fit behavior rather than a separate family since the zone
  geometry (title-then-full-body-list) is unchanged.
- **OPEN — hyperlink styling inconsistency.** Most members use standard
  #1155CC/#0563C1 link-blue underline. `prod-analytics-big-basket-now-2024`'s
  own family_hints flag its blue hyperlink text as likely *unstyled default*
  PowerPoint formatting rather than an intentional deck token (the rest of
  that deck uses a green palette) — kept in the cluster since the structural
  treatment matches, but not treated as confirming evidence for a
  "hyperlink-blue" shared token from that particular source.
- Confidence set to 0.88 (usable): 12 corroborating decks is strong, but the
  density/container spread and the 2-deck categorized-subgroup variant are
  real (if judged cosmetic) internal variation, so this is held below the
  0.90+ "unambiguous" band.

## Source gallery

- `src.test3`, p.5
- `src.others-jsw-2023`, p.6
- `src.prod-analytics-big-basket-now-2024`, p.11
- `src.prod-analytics-makemytripyoungturks`, p.11
- `src.prod-analytics-winzo-boss-2024-2`, p.13
- `src.strategy-binance`, p.8
- `src.strategy-wipro-round-2`, p.8
- `src.finance-idfc-fame-2024`, p.14
- `src.marketing-drl-ac-dc`, p.13
- `src.strategy-avalon-suntzu`, p.24
- `src.marketing-airtelicreate`, p.12
- `src.prod-analytics-winzoboss5-national-2`, p.15
