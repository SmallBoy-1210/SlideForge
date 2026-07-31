---
spec_id: spec.appendix.plain-text-reference.001
spec_name: Appendix — Plain-Text Reference / Index
slide_archetype: appendix
design_family: plain-text-reference
source_references:
- source_id: src.test4
  pages:
  - 12
  note: obs.test4.p012 — "FAQs" banner over two plain-text Q&A columns, no borders/boxes;
    inline bracketed citation links ([1], [2], [22]).
- source_id: src.test5
  pages:
  - 13
  note: obs.test5.p013 — "APPENDIX" title over a 2-row grid of Excel-file-icon + caption
    tiles indexing 9 linked backup workbooks, plus a Drive Link footnote.
- source_id: src.test9
  pages:
  - 9
  note: obs.test9.p009 — plain title over a vertically stacked list of 5 bold-label
    + hyperlinked-URL entries pointing to external backup artifacts.
confidence: 0.62
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A plain, undecorated title sits over a sparse, left- or center-set
  body that presents purely textual or icon-plus-caption reference content with no
  bordered boxes, cards, tables, or color-block framing — the deck''s usual banner/pill/card
  chrome is dropped entirely. Whitespace is generous; the page reads as a directory
  or Q&A reference rather than a designed slide.

  '
use_cases:
- Directing readers to external backup artifacts (shared drive files, prototype links,
  round-1 submissions) via a plain link/label list.
- Indexing a set of linked backup workbooks/files via a repeated icon + caption tile
  grid.
- Answering anticipated reviewer/judge questions in a plain Q&A format with inline
  citation markers, without a bordered FAQ-card treatment.
canvas:
  aspect_ratio: '16:9'
  margins: Generous; content is left- or center-set with substantial unused whitespace
    to one side or below.
layout_zones:
- zone_id: zone-title
  position: top-band
  approx_size: 100% x 10%
  section_id: sec-title
- zone_id: zone-content
  position: center, or left-two-thirds
  approx_size: ~60-100% width x 60-70% height
  section_id: sec-content-zone
- zone_id: zone-footer
  position: bottom-strip, or bottom-center
  approx_size: small
  section_id: sec-footer
reading_flow: 'Title first, then top-to-bottom (or left-column-then-right-column)
  through the plain-text or icon-tile content, closing on an optional small footer/logo
  mark.

  '
color_palette:
  background: Plain white (test5, test9) or white with a yellow topic banner (test4)
    — background/banner color is deck-specific, not fixed.
  body_text: Near-black/navy body text throughout, no color-blocking on content.
  link_color: Standard hyperlink blue (#1155CC-ish) for URLs where present (test9);
    bracketed numeric citation markers in link-blue on test4.
typography:
  body: Plain sans-serif; bold used only for question stems, file captions, or link
    labels — no display banner typography on the content zone itself.
iconography: None (test4, test9) or a single repeated file-type icon (Excel green
  icon x9, test5) — never the deck's own custom icon set.
chart_patterns: []
section_archetypes:
- section_id: sec-title
  section_name: Topic / section label
  section_archetype: slide-title
  parent_slide_archetype: appendix
  relative_position: top-band
  section_purpose: Labels the page's backup topic or names its contents.
  expected_content_type: short bold word or phrase; may sit on a colored banner (test4)
    or plain white ground (test5, test9)
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - 'OPEN CONFLICT: test4 keeps a full-width colored banner (yellow ''FAQs'' bar,
    matching the deck''s other section banners) while test5 and test9 use plain black/navy
    text with no fill at all — test4''s title treatment is arguably NOT reduced-design-care,
    only its body content is. See Synthesis decisions.'
- section_id: sec-content-zone
  section_name: Plain-text or icon-tile reference content
  section_archetype: reference-list
  parent_slide_archetype: appendix
  relative_position: center, or left-two-thirds
  section_purpose: Presents backup reference material as plain text or repeated icon
    tiles rather than as a styled table or card grid.
  expected_content_type: 2-column stacked Q&A pairs (test4); 2-row grid of file-icon
    + 2-line-caption tiles (test5); vertically stacked bold-label + hyperlink-URL
    entries (test9)
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - 'OPEN CONFLICT (section-archetype level): the 3 members'' own extractions do not
    agree on which section archetype best fits this zone — test9 and test5 read as
    `reference-list`/`evidence-block`-style index content (pointing outward to files/links),
    while test4''s own record classifies its Q&A columns as `supporting-rationale`
    (prose reasoning, not a reference index). `reference-list` is used here as the
    majority/best-fit label for 2 of 3 members; test4''s `supporting-rationale` reading
    is preserved as the dissenting classification, not overwritten. Orchestrator should
    decide whether test4 belongs in this family at all or forms its own thin FAQ-specific
    family.'
- section_id: sec-footer
  section_name: Footer branding or drive-link footnote
  section_archetype: logo-strip
  parent_slide_archetype: appendix
  relative_position: bottom-strip, or bottom-center / bottom-right
  section_purpose: Persistent deck branding, or a pointer to the full backup file
    set.
  expected_content_type: logo mark (test4, test9) or a cloud 'Drive Link' icon + usage
    note (test5)
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.dual-logo-header.001
- blk.section-header-chip.001
content_fit_rules:
- Fits content that is inherently a list — Q&A pairs, linked file directory, or link/URL
  directory — rather than tabular or chart-based data.
- Works best when the number of list items is small enough to read as generous vertical
  stack (3-9 items observed) without needing multi-column density.
replication_rules:
- Drop bordered boxes, cards, and color-block framing entirely on the content zone,
  regardless of what the deck's body slides use elsewhere.
- Keep to one content type per page (all-Q&A, all-file-icons, or all-links) — none
  of the 3 members mixes list types on the same slide.
- Preserve generous whitespace; do not compress the list to fill the canvas edge-to-edge.
flexible_rules:
- Title styling may retain a colored banner (test4) or drop to plain text (test5,
  test9) — both are attested.
- Content-zone item type (Q&A pair vs. file-icon tile vs. hyperlink line) flexes with
  what the backup material actually is.
- Footer element (logo vs. drive-link icon) is optional and content-dependent.
anti_patterns:
- Do not add bordered cards, tables, or colored fills to the content zone — that would
  move a slide into the `native-styled-data-table` family instead.
- Do not use this family for dense multi-column data — it is a reference/index treatment,
  not a table treatment.
- Do not assume all 3 members represent one settled visual system — see the OPEN section-archetype
  conflict above before treating `reference-list` as a fixed label for this zone.
downstream_generation_notes: 'This family is intentionally the sparsest, plainest
  appendix treatment observed. Generation should resist the temptation to "improve"
  it with cards/borders/icons beyond what each specific content type (Q&A, file index,
  link list) already carries in its member observations.

  '
token_overrides:
  note: Banner color (test4's yellow) and link-blue are deck-specific; treat as family-level
    overrides, not shared tokens.
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

A plain title — sometimes on a colored topic banner (test4's yellow "FAQs"
bar, matching the rest of that deck's section banners), sometimes bare black
text on white (test5's "APPENDIX", test9's plain centered title) — sits over
a sparse body with no bordered boxes, cards, or color-block framing at all.
The body is one of three plain-text/icon patterns: two stacked columns of
bold-question-plus-answer paragraphs with inline bracketed citation links
(test4); a 2-row grid of identical Excel file-type icons, each captioned,
plus a small cloud "Drive Link" icon and usage note (test5); or a vertical
stack of bold labels each followed by an underlined blue hyperlink, with no
boxes, icons, or dividers at all (test9, described in its own record as "the
sparsest, plainest slide in the deck"). A small logo mark or footnote may sit
in a corner. Whitespace is generous throughout, and the deck's usual pill/
banner/card system is otherwise absent.

## When to use / when not

Use when the appendix content itself is a list — reviewer Q&A, a directory
of linked backup files, or a bibliography/link directory — and the deck
wants to signal reduced formality by dropping its usual card/banner chrome
entirely. Do not use when the backup content is tabular/numeric data (see
`native-styled-data-table`) or when it is a pasted external screenshot/scan
(see `pasted-asset-dump`); do not use for a pure section-transition beat with
no content (see `branded-section-divider`).

## Section composition

Required across all 3 members: a topic/section title (`slide-title`) and a
plain-text or icon-tile content zone. The content zone's best-fit section
archetype is contested (see Synthesis decisions) — `reference-list` is used
here as the majority reading. A footer element (`logo-strip`, or a
drive-link icon serving the same footnote role) is optional and present in
all 3 members in some form, though its content differs (brand logo vs.
access instructions).

Typical order: title -> content list (Q&A / icon grid / hyperlink stack) ->
optional footer mark.

## Synthesis decisions

- **OPEN — is this really one family?** The 3 members share a strong
  cosmetic signature (plain text, no borders/cards, generous whitespace,
  dropped chrome) but differ in content type (prose Q&A vs. file index vs.
  link directory) more than the task's target granularity would ideally
  allow. Per the task's explicit "treatment mode, not polished visual
  system" framing for this archetype, they are kept as one family, but this
  is flagged loudly rather than smoothed over: the orchestrator may prefer
  to split test4 (FAQ/prose) from test5+test9 (index/directory) once a
  further corroborating source appears for either half.
- **OPEN — content-zone section archetype.** test9's own record classifies
  its zone as `reference-list`; test5's own record classifies its icon grid
  as `evidence-block`; test4's own record classifies its Q&A columns as
  `supporting-rationale`. No single section archetype was picked by 2 of 3
  members independently in the same way — `reference-list` is used here as
  the best available umbrella label (closest existing taxonomy match for
  "outward-pointing reference content"), but this is a synthesis choice, not
  a corroborated finding, and is recorded as such rather than presented as
  settled.
- **OPEN — title chrome.** test4 keeps a full colored banner matching its
  deck's other section headers; test5 and test9 use bare text. This means
  test4's page is only partially "reduced design care" (title still
  branded, body content stripped) while test5/test9 strip both title and
  body — a real difference in degree that a future split could capture.
- Confidence set to 0.62 (review-required): 3 sources is enough to avoid the
  single-source 0.69 cap, but the two OPEN conflicts above (family
  boundary, content-zone archetype) keep this below the "solid" band per
  the confidence rubric.

## Source gallery

- src.test4, page 12 (obs.test4.p012) — "FAQs" banner, 2-column plain-text
  Q&A with inline citation links.
- src.test5, page 13 (obs.test5.p013) — "APPENDIX" title, 9-file Excel-icon
  index grid + Drive Link footnote.
- src.test9, page 9 (obs.test9.p009) — plain title, 5-entry hyperlink
  directory list.
