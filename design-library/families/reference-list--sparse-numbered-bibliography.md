---
spec_id: spec.reference-list.sparse-numbered-bibliography.001
spec_name: "Sparse Numbered Bibliography"
slide_archetype: reference-list
design_family: sparse-numbered-bibliography
source_references:
  - source_id: src.test3
    pages: [5]
    note: >-
      Single-source spec — thin evidence. obs.test3.p005: the deck's own
      closing "Source" slide, promoted by the orchestrator from
      candidate:reference-list on 2026-07-15 (see
      docs/slide-archetype-taxonomy.md). Only page in the sampled corpus
      classified to `reference-list`.
confidence: 0.69
status: review-required
corpus_generation: v1-9deck
superseded_note: >
  Synthesised from the original 9-deck sample and not re-derived on the
  89-deck corpus. The observation behind it is real, but it is not
  equivalent evidence to a re-derived family. Rank below Phase 9 specs and
  review before use.
visual_summary: >
  A bold black "Source" title sits top-left opposite a small dual-logo
  lockup top-right (this deck's standard running header). Below, a numbered
  list of 7 citations — 2 textbook references in plain text, 5 hyperlinked
  URLs in link-blue underline — occupies roughly the left 60% of the
  content area. The remaining canvas is deliberately empty white space,
  broken only by a faint pink/tan concentric-circle watermark bottom-left
  and the deck's recurring red dashed corner motif. Full design care is
  applied (deliberate generous negative space, consistent header treatment)
  rather than the reduced-care density typical of backup/appendix pages.
use_cases:
  - "A deck's dedicated closing bibliography/source-list slide, distinct from a dense appendix or a recap/conclusion slide."
  - "Decks that want the source list to read as a deliberate, sparse, full-design-care closing beat rather than dumped into the appendix's reduced-care register."
canvas:
  aspect_ratio: "16:9"
  margins: "Generous line spacing between list items; large deliberate negative space fills the lower two-thirds of the canvas."
layout_zones:
  - zone_id: zone-title
    position: top-band
    approx_size: "left-aligned, small"
    section_id: sec-title
  - zone_id: zone-logo-lockup
    position: r1c3
    approx_size: "small"
    section_id: sec-logo-strip
  - zone_id: zone-reference-list
    position: left-two-thirds
    approx_size: "~60% width x ~40% height"
    section_id: sec-reference-list
reading_flow: "Top-down: title, then the numbered list read top-to-bottom."
color_palette:
  body_text: "#000000 black"
  hyperlink: "#0563C1 link blue"
  corner_motif: "#D0202B red dashed corner motif"
  background: "#FFFFFF dominant white"
typography:
  title: "Sans-serif, bold black, single word ('Source')"
  body: "Sans-serif, regular-weight numbered-list body text"
iconography: "No custom icon system; only the recurring decorative dashed-stripe corner motif carried from this deck's other pages."
chart_patterns: []
section_archetypes:
  - section_id: sec-title
    section_name: "Source label"
    section_archetype: slide-title
    parent_slide_archetype: reference-list
    relative_position: top-band
    section_purpose: "Label the slide as the deck's source/bibliography list."
    expected_content_type: "single bold word, 'Source'"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-logo-strip
    section_name: "Header logo lockup"
    section_archetype: logo-strip
    parent_slide_archetype: reference-list
    relative_position: r1c3
    section_purpose: "Recurring brand/case identification, matching the deck's running header."
    expected_content_type: "small dual-logo lockup"
    visual_priority: 4
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.dual-logo-header.001"]
  - section_id: sec-reference-list
    section_name: "Numbered source list"
    section_archetype: reference-list
    parent_slide_archetype: reference-list
    relative_position: left-two-thirds
    section_purpose: "Enumerate the books, papers, and web sources cited across the deck."
    expected_content_type: "numbered list mixing plain-text book citations and hyperlinked URLs"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Hyperlinked items are underlined in standard link-blue; item count (7 observed) will vary by deck."
block_schemas:
  - "blk.dual-logo-header.001"
content_fit_rules:
  - "Fits a short-to-medium numbered citation list (7 items observed) that leaves the majority of the canvas as deliberate negative space — not designed to scale to a dense multi-column bibliography."
  - "Mixes plain-text citations (books/papers) and hyperlinked URLs within the same numbered list without visual differentiation beyond the link-blue underline."
replication_rules:
  - "Keep the list left-aligned within roughly the left 60% of the canvas, leaving the remainder as deliberate white space — the sparseness itself is the distinguishing device versus an appendix treatment."
  - "Retain the deck's running header (title + logo lockup) and corner decorative motif rather than stripping chrome for this closing slide."
  - "CAVEAT: drawn from a single primary source (n=1) — capped at 0.69 confidence per the confidence rubric regardless of the classifier's own 0.85 confidence (orchestrator-assigned, on promotion from candidate:reference-list)."
flexible_rules:
  - "List length (7 items observed) is not a fixed count — will vary per deck's actual citation volume."
  - "Decorative watermark/corner-motif presence is this deck's own chrome choice, not a required structural element of the archetype."
anti_patterns:
  - "Do not pack the reference list densely or fill the remaining canvas with additional content — the family's defining trait (per its own family_hints) is deliberately sparse, full-design-care composition that distinguishes it from a dense, reduced-care appendix slide."
  - "Do not treat this as a conclusion/recap slide — it carries no recap language, no call-to-action, and no thank-you framing, only the citation list itself."
downstream_generation_notes: >
  Generation should preserve the sparse negative-space ratio (list occupies
  roughly 60% width, well under half the vertical canvas) rather than
  auto-filling extra space with additional chrome or content.
token_overrides:
  note: >
    Red dashed corner motif and dual-logo lockup are this deck's own
    competition/institution branding (Asian Paints "Chain Reaction" / IIM
    Mumbai) — family-level override material, not shared-token evidence.
---

## Visual description

A bold black "Source" title sits top-left, opposite a small dual-logo lockup
top-right that matches this deck's running header on every other page.
Below, a numbered list of 7 citations — 2 plain-text textbook references and
5 hyperlinked URLs in link-blue underline — occupies roughly the left 60% of
the content area with generous line spacing. The remaining lower two-thirds
of the canvas is deliberate empty white space, broken only by a faint
pink/tan concentric-circle watermark in the bottom-left corner and the
deck's recurring red dashed corner motif. The composition applies full
design care (deliberate negative space, consistent header) rather than
reading as a dropped-care backup page.

## When to use / when not

Use when: the deck needs a dedicated, standalone bibliography/source-list
closing slide that should read as a deliberate, designed beat — not a
dumping ground inside the appendix, and not folded into a conclusion/
recap/thank-you slide.

When not to use: the source list is long enough to require a dense
multi-column or small-type treatment — that would break this family's
defining sparse, full-design-care composition (see the `appendix` family
specs for denser backup-content registers instead).

## Section composition

Required: `slide-title` ("Source" label), `reference-list` (numbered
citation list). Optional: `logo-strip` (header lockup, matching the deck's
running header).

Order: title (with logo lockup alongside) -> numbered reference list.

## Synthesis decisions

- No within-cluster conflicts to reconcile — this is a single-observation
  cluster (n=1 page, n=1 source). Flagged as thin evidence instead: every
  rule above rests on one slide.
- Per the confidence rubric, single-source specs are capped at 0.69
  regardless of the orchestrator's own 0.85 confidence at promotion time
  (this observation was itself an orchestrator-level escalation resolving a
  `candidate:reference-list` proposal — see
  `docs/slide-archetype-taxonomy.md`). Set to exactly 0.69, `status:
  review-required`.

## Source gallery

- `src.test3`, p.5 — reference-list (primary and only member).
