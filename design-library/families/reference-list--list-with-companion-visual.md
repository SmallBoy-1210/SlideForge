---
spec_id: spec.reference-list.list-with-companion-visual.001
spec_name: Reference List with Companion Visual
slide_archetype: reference-list
design_family: list-with-companion-visual
source_references:
- source_id: src.finance-exchequer-iima-pharmeasy
  pages:
  - 6
  note: 'obs.finance-exchequer-iima-pharmeasy.p006. Left half: ''Thank You'' closing
    title over a bookend hero illustration reused verbatim from the deck''s opening
    slide (p1); right half: the reference list. The companion zone here is a closing-title
    + hero-visual bookend, not data evidence.'
- source_id: src.marketing-asian-paints-canvas-2020
  pages:
  - 9
  note: 'obs.marketing-asian-paints-canvas-2020.p009. Left half: hyperlink list +
    a bordered secondary-source-name box; right half: an evidence-block reproducing
    an academic citation''s own bar chart and caption as a pasted screenshot. The
    companion zone here is a data chart, not a photo or hero illustration.'
- source_id: src.marketing-asian-paints-canvas-2022-submission
  pages:
  - 4
  note: obs.marketing-asian-paints-canvas-2022-submission.p004. Numbered list occupies
    the upper-left of a single bordered content frame; a small uncaptioned photograph
    is inset bottom-right of the SAME frame, not a dedicated half of the canvas. Geometrically
    the thinnest match to the other two members — see Synthesis decisions.
confidence: 0.6
status: review-required
visual_summary: 'A reference list shares the canvas with a second, substantial visual
  element rather than standing alone: a bookend hero illustration paired with a closing
  "Thank You" title (1 member), an embedded academic citation reproduced with its
  own chart (1 member), or a small inset decorative photograph within the same content
  frame as the list (1 member). All three keep the reference-list zone as required
  content, but disagree sharply on how much canvas the companion visual claims and
  where it sits — recorded as an OPEN conflict rather than averaged.

  '
use_cases:
- A closing reference-list slide that also needs to carry a bookend visual (hero illustration,
  mirrored title treatment) tying it back to the deck's opening slide.
- A reference-list slide that reproduces one specific cited source's own chart/figure
  as evidence alongside the plain citation list, rather than only linking to it.
- A reference-list slide that wants a small decorative human/authenticity photo without
  giving it a dedicated half of the canvas.
canvas:
  aspect_ratio: '16:9'
  margins: Varies by member — two split the canvas into roughly equal halves; one
    keeps a single bordered frame with the photo inset at a corner.
layout_zones:
- zone_id: zone-title
  position: top-band or left-half (varies — see Synthesis decisions)
  approx_size: small to half-canvas
  section_id: sec-title
- zone_id: zone-reference-list
  position: left-half OR upper-left within a shared frame (disagreement — see Synthesis
    decisions)
  approx_size: ~40-50% of canvas
  section_id: sec-reference-list
- zone_id: zone-companion-visual
  position: right-half OR bottom-right inset within a shared frame (disagreement —
    see Synthesis decisions)
  approx_size: ~35-50% of canvas (half-split members) vs. small inset (frame member)
  section_id: sec-companion-visual
reading_flow: Left-to-right in the two half-split members (title/companion read first,
  then the list); top-down through the list then a closing glance at the photo in
  the framed-inset member.
color_palette:
  hyperlink: '#1155CC / #0563C1 standard link blue (consistent with the standalone-list
    family)'
  background: Varies per member's own brand palette — cream/tan bookend (pharmeasy),
    white with purple/lavender accents (asian-paints-2020), white with orange border
    + purple wave decoration (asian-paints-2022) — all family-level overrides, not
    shared tokens.
typography:
  title: 'Varies: bold red display ''Thank You'' (pharmeasy) vs. two-tier maroon kicker
    + black title (asian-paints-2020) vs. bold purple single-line title (asian-paints-2022).'
  body: Regular-weight sans-serif list body in all three; asian-paints-2020's embedded
    chart/citation retains its own source serif typography rather than the deck's
    font.
iconography: None as a content icon system; asian-paints-2020's evidence-block is
  a pasted screenshot retaining the original journal's own chart style.
chart_patterns:
- One member (asian-paints-2020) includes a single embedded (non-native) vertical
  bar chart as part of the companion evidence-block.
section_archetypes:
- section_id: sec-title
  section_name: Slide title / closing label
  section_archetype: slide-title
  parent_slide_archetype: reference-list
  relative_position: top-band or left-half
  section_purpose: Label the slide; in the bookend member this doubles as the deck's
    closing 'Thank You' message rather than a plain 'References' label.
  expected_content_type: ranges from a plain two-tier kicker+title to a large closing
    display headline
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-reference-list
  section_name: Citation list
  section_archetype: reference-list
  parent_slide_archetype: reference-list
  relative_position: left-half or upper-left of a shared frame
  section_purpose: Enumerate the external sources cited, sharing the canvas with the
    companion visual rather than occupying the full body.
  expected_content_type: checkmark-bulleted, plain-hyperlink, or numbered list of
    7 items (all three members happen to show 7 citations)
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
- section_id: sec-companion-visual
  section_name: Companion visual zone
  section_archetype: candidate:reference-list-companion-visual
  parent_slide_archetype: reference-list
  relative_position: right-half, or bottom-right inset within the same frame as the
    list
  section_purpose: 'Carries a second, substantial visual that is not the citation
    list itself: a bookend hero illustration + closing title, a reproduced academic
    chart/citation, or a decorative photo.'
  expected_content_type: hero illustration (pharmeasy), embedded academic figure +
    chart + caption (asian-paints-2020), or an uncaptioned inset photograph (asian-paints-2022)
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Content type disagrees sharply across all 3 members (hero illustration vs. data
    evidence vs. decorative photo) — flagged as a candidate section archetype pending
    orchestrator review rather than force-mapped onto hero-visual or evidence-block
    alone, since it is genuinely one or the other depending on the member.
- section_id: sec-logo-strip
  section_name: Running-header logo lockup
  section_archetype: logo-strip
  parent_slide_archetype: reference-list
  relative_position: top-right corner
  section_purpose: Carry the deck's persistent corner branding.
  expected_content_type: logo + campaign badge or dual-logo lockup
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.dual-logo-header.001
- blk.section-header-chip.001
content_fit_rules:
- Fits a list of roughly 7 citations sharing the canvas with one companion visual
  — not evidenced beyond ~7 items per side, since the companion zone claims 35-50%
  of the canvas.
- Companion-visual content type (hero illustration / embedded chart / decorative photo)
  is not interchangeable without orchestrator guidance — see the OPEN conflict below.
replication_rules:
- Reserve genuine canvas share (not just a small logo) for a second visual alongside
  the reference list — this is the defining trait that separates this family from
  standalone-source-list.
- 'CAVEAT: only 3 corroborating decks, and all 3 disagree on the companion zone''s
  geometry (half-split vs. inset-within-frame) and content type (hero/evidence/photo)
  — do not treat any single member''s specific geometry as the fixed rule without
  orchestrator resolution.'
flexible_rules:
- Companion-visual position (dedicated half vs. small inset) and content type (illustration,
  chart, photo) both flex per the observed disagreement; treat as genuinely open rather
  than a fixed choice.
- List length (7 items across all 3 members) is incidental to this sample, not a confirmed
  constraint.
anti_patterns:
- Do not treat this family as interchangeable with standalone-source-list — the presence
  of a substantial second visual zone is the defining, load-bearing difference, not
  a cosmetic option.
- Do not assume the companion zone is always a hero/decorative image — one member
  uses it for reproduced data evidence (a chart), which changes the slide's function
  from purely bibliographic to partially evidentiary.
downstream_generation_notes: 'Generation should not attempt this family until the
  orchestrator resolves the companion-zone geometry/content-type conflict below —
  with only 3 members and 3 different answers, any single choice risks being unrepresentative.

  '
token_overrides:
  note: All dominant colors and title treatments are deck-specific brand overrides
    (Asian Paints purple/orange/maroon variants across two Canvas-competition submissions;
    PharmEasy's cream/red bookend palette).
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

A reference-list zone shares the canvas with a second, substantial visual
rather than standing alone. In the strongest instance (finance-exchequer
-iima-pharmeasy), the canvas is split into two clean halves: a "Thank You"
closing title over a reused hero illustration on the left, the reference
list on the right. In marketing-asian-paints-canvas-2020, the same
half-split geometry instead pairs the list (plus a bordered secondary-source
box) on the left with a reproduced academic citation and its own bar chart
on the right. In marketing-asian-paints-canvas-2022-submission, the pairing
is much lighter-weight: a single bordered content frame holds the numbered
list in its upper-left with only a small, uncaptioned inset photograph in
the bottom-right corner of the same frame — no dedicated half-canvas split.

## When to use / when not

Use when: a deck wants its reference-list slide to also carry a genuine
second visual — a bookend illustration mirroring the opening slide, a
reproduced source figure functioning as extra evidence, or a decorative
closing photo — rather than a list-only canvas.

When not to use: the slide's only content is the citation list itself
(use `standalone-source-list`) or the source content is a genuine
multi-column table (use `tabular-source-matrix`).

## Section composition

Required: `slide-title`, `reference-list`, a companion visual zone
(provisionally `candidate:reference-list-companion-visual` — see Synthesis
decisions). Optional: `logo-strip`.

Order: disagrees across members — see the OPEN conflict below.

## Synthesis decisions

- **OPEN CONFLICT — companion-zone geometry.** Two members
  (finance-exchequer-iima-pharmeasy, marketing-asian-paints-canvas-2020)
  split the canvas into two roughly equal halves, with the companion visual
  occupying a genuine half. The third member
  (marketing-asian-paints-canvas-2022-submission) keeps everything inside
  one bordered frame with the photo as a small corner inset, not a
  half-canvas element. These are not the same zone geometry and have NOT
  been averaged into a single "half-canvas visual" rule — recorded here as
  an open question for the orchestrator: is the inset-photo member a thin
  variant of this family, or does it actually belong with
  `standalone-source-list` (list-dominant, decorative photo as minor
  chrome) instead? Extraction's own visual_priority for that photo (3,
  "optional") is notably lower than the priority (1, "required") given to
  the companion visual in the other two members, which weakly supports
  reclassifying it — flagged, not decided, here.
- **OPEN CONFLICT — companion-zone content type.** The three members show
  three different kinds of companion content: a decorative bookend hero
  illustration, a reproduced data chart/citation (evidence-block), and a
  plain uncaptioned photo (hero-visual). No existing section archetype
  cleanly covers "whichever of these the family calls for" — a
  `candidate:reference-list-companion-visual` section is proposed above
  pending orchestrator decision on whether to split this family further
  (e.g. bookend-visual vs. evidence-visual vs. decorative-photo variants)
  once more evidence arrives, or to promote/reject the candidate section.
- **Confidence.** Mean classification confidence across the 3 members is
  ~0.93, but the rubric's "+0.05-0.10 for ≥3 consistent sources" bonus is
  withheld because the sources are not consistent on zone geometry or
  content type — the defining open conflicts above. Set to 0.60
  (review-required) rather than capped at the single-source 0.69 ceiling,
  since 3 decks is real (if internally disagreeing) evidence, not n=1.
- Per extraction's cross-cutting note, this family is direct evidence
  against treating `reference-list` as a "pure list" archetype: 3 of 16
  observed decks (19%) pair the list with a substantial second visual.

## Source gallery

- `src.finance-exchequer-iima-pharmeasy`, p.6 — half-split bookend (Thank
  You + hero illustration | reference list).
- `src.marketing-asian-paints-canvas-2020`, p.9 — half-split (list + source
  box | embedded academic chart evidence).
- `src.marketing-asian-paints-canvas-2022-submission`, p.4 — single frame,
  list dominant, small corner-inset photo (thinnest match to the other two).
