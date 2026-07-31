---
spec_id: spec.appendix.branded-section-divider.001
spec_name: Appendix — Branded Section Divider
slide_archetype: appendix
design_family: branded-section-divider
source_references:
- source_id: src.test4
  pages:
  - 7
  note: obs.test4.p007 — "ANNEXURE" divider on the deck's full-bleed dark-blue circuit-texture
    bookend background; explicitly drops the logo/triangle motif that the cover (p1)
    and closer (p6) carry.
- source_id: src.test8
  pages:
  - 7
  note: obs.test8.p007 — "Annexure" divider reusing the brick-texture bookend chassis
    pixel-identically from p1 (institute + sponsor logo corners, two-line title block),
    only the central word changes.
- source_id: src.test6
  pages:
  - 5
  note: obs.test6.p005 — "Annexure" divider reusing the split white-band/navy-band
    cover template from p1, logo strip retained, title left-aligned rather than centered.
confidence: 0.78
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A single bold section-break word ("Annexure" / "Appendix") is presented
  on the deck''s own title/cover-bookend template — the same full-bleed background
  treatment (photo, texture, gradient, or split color-band) reused verbatim from the
  deck''s opener — rather than on the plain/reduced-care template used by the backup
  content pages that follow. Density is sparse; there is no body content, no data,
  and (in 2 of 3 members) the cover''s institutional/sponsor logo lockup is carried
  over unchanged.

  '
use_cases:
- Marking the transition from a deck's main narrative into its backup/appendix section
  with a single dedicated beat, reusing the deck's own cover/bookend chassis so the
  divider reads as 'on-brand' rather than a dropped-care page.
- Decks that already use a photographic, textured, or color-block bookend template
  for title/closing slides and want a matching mid-deck section break.
canvas:
  aspect_ratio: '16:9'
  margins: Generous, asymmetric — content floats on the reused bookend background
    rather than following a strict grid.
layout_zones:
- zone_id: zone-background
  position: full-bleed
  approx_size: 100% x 100%
  section_id: sec-background-field
- zone_id: zone-logo-left
  position: top-left
  approx_size: small, corner-anchored
  section_id: sec-logo-strip
- zone_id: zone-logo-right
  position: top-right
  approx_size: small, corner-anchored
  section_id: sec-logo-strip
- zone_id: zone-divider-label
  position: 'center (qualifier: or center-left, left-aligned — varies by source, see
    Synthesis decisions)'
  approx_size: ~40% width x 20% height
  section_id: sec-divider-label
reading_flow: 'Corner logos (where present) register institutional/competition context
  first, then the eye lands on the single large section-break word as the slide''s
  sole focal point.

  '
color_palette:
  background: 'Full-bleed reuse of the deck''s own bookend background — deep blue
    with circuit-line texture (test4), photographic brick-wall texture (test8), or
    a solid navy lower band under a white logo band (test6). Not a fixed hex; treat
    as a family-level token_override tied to each deck''s own cover template.

    '
  label_text: High-contrast display color against the reused background — yellow (test4),
    navy (test8), white (test6); deck-specific, not a shared value.
typography:
  display_font: Bold sans-serif caps, large scale, matching each deck's own cover/bookend
    display type.
iconography: None beyond the optional carried-over institutional/sponsor logo pair.
chart_patterns: []
section_archetypes:
- section_id: sec-background-field
  section_name: Reused bookend background
  section_archetype: hero-visual
  parent_slide_archetype: appendix
  relative_position: full-bleed
  section_purpose: Signals continuity with the deck's own cover/bookend chassis rather
    than dropping into the plain-appendix register immediately.
  expected_content_type: full-bleed photographic, textured, or color-block background
    identical to the deck's title/closing slides
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - None of the 3 members itemizes this as its own scored section (all treat it as
    canvas/background texture) — consistent with the same open question raised in
    spec.title.photo-hero-bookend.001 for this same background device on cover slides.
- section_id: sec-logo-strip
  section_name: Institutional / sponsor logo pair or strip
  section_archetype: logo-strip
  parent_slide_archetype: appendix
  relative_position: top-left / top-right (corner pair), or top-band (contiguous strip)
  section_purpose: Maintains the deck-wide brand anchor at the section break, matching
    the cover slide.
  expected_content_type: 1-3 logos, corner-anchored pair (test8) or a horizontal top-band
    strip (test6)
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - 'OPEN CONFLICT: present and pixel-identical to the cover slide in test8 and test6;
    entirely absent in test4, whose own family_hint flags this explicitly as a simpler,
    more minimal divider treatment than its cover/closer bookend. See Synthesis decisions.'
- section_id: sec-divider-label
  section_name: Section-break label
  section_archetype: slide-title
  parent_slide_archetype: appendix
  relative_position: center, or center-left (left-aligned)
  section_purpose: Marks the clean break between main-deck narrative and the backup/appendix
    material that follows.
  expected_content_type: single bold word or short two-line label (competition tagline
    + section word)
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - test6 aligns the label left rather than centered, unlike the other two members
    and unlike test6's own p1/p15 centered title treatment — flagged as a within-source
    inconsistency, not just a cross-source one.
block_schemas:
- blk.split-band-bookend.001
content_fit_rules:
- Fits a single short word or two-line label only ('Annexure', 'Appendix', or a competition
  tagline + section word) — no body copy, no data, no bullets.
- Works as a one-slide transition beat between narrative content and backup material;
  the identical template is also reusable as the deck's own title/closing bookend
  with only the central word swapped (confirmed in all 3 members' sibling cover/closer
  slides).
replication_rules:
- Reuse the exact background field (full-bleed color/gradient/photo-texture) from
  the deck's own title/closing bookend template — do not invent a new background for
  the divider.
- Keep the label to a single bold word or short phrase; do not add supporting body
  text, bullets, stats, or data to this slide.
- Match whichever label alignment (centered vs. left-aligned) the source deck already
  establishes, rather than mixing conventions mid-deck.
flexible_rules:
- Presence and count of corner/strip logos may flex — 2 of 3 members retain the full
  cover-slide logo lockup; 1 of 3 drops all decorative chrome including logos on the
  divider even though the cover keeps it.
- Label alignment (centered vs. left-aligned) and exact background texture/color are
  deck-specific brand choices, not fixed values.
- Word choice ('Annexure' vs 'Appendix' vs a case-specific label) is free.
anti_patterns:
- Do not add body content, bullet lists, stats, or data tables to a divider slide
  — none of the 3 members carry any content beyond the label (+ optional logos).
- Do not silently skip the divider beat and jump straight into the first backup content
  page — all 3 sources treat this as a distinct, deliberate slide, and 2 of 3 reuse
  it as a fixed 3-way template (title/divider/closer) confirmed by sibling observations
  in the same decks.
- Do not invent a new background treatment for the divider that differs from the deck's
  own bookend/cover template — the divider's entire visual identity comes from reusing
  that template, not from a bespoke 'appendix' skin.
- Do not assume this divider carries the same 'reduced design care' as the backup
  content pages that follow it — this family is the one appendix-adjacent treatment
  mode that is fully branded, the opposite of the archetype's usual signal.
downstream_generation_notes: 'Generation should source the divider''s background/logo/typography
  directly from whatever cover-bookend family a downstream deck has already selected
  (e.g. spec.title.photo-hero-bookend.001), swapping only the central word — do not
  treat this as an independent visual system to design from scratch.

  '
token_overrides:
  note: Background texture, label color, and logo presence are deck/competition- specific
    brand furniture inherited from each source's own cover template — score any reuse
    as a family-level override keyed to that specific cover-bookend family, not as
    a shared token.
deprecated_on: '2026-07-26'
superseded_by: section-divider family drafts (see design-library/families/_drafts/)
deprecation_reason: 'All three source pages (test4 p7, test6 p5, test8 p7) are now
  classified `section-divider`, not `appendix`, under the 2026-07-26 boundary ruling:
  a bare ANNEXURE/APPENDIX card carrying no backup material is a divider. This spec
  described that pattern correctly but filed it under the wrong archetype, because
  `section-divider` did not exist when it was written. Its evidence is preserved and
  now belongs to the `section-divider` family drafts.'
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

> **DEPRECATED 2026-07-26.** Every source page cited below has been reclassified to
> `section-divider`. The observed pattern is real — a deck reusing its own bookend chassis
> with the centre word swapped — but it is a divider treatment, not an appendix treatment.
> Retrieval should use the `section-divider` families instead. Kept, not deleted, so the
> reasoning and its `source_references` stay traceable.


## Visual description

A single bold word or short two-line label sits on the deck's own full-bleed
cover-bookend background — deep blue with a faint circuit-line texture and no
other decoration (test4); a photographic white-brick-wall texture with a thin
navy border, institute crest top-left and sponsor wordmark top-right,
identical to the cover slide (test8); or a white logo band over a solid navy
lower field with a left-aligned white title (test6). There is no body
content, no data, and no bullets — the entire slide exists to mark a beat.
Where logos are present they are pixel-identical to the deck's own title
slide; where they are absent (test4) the divider reads as a stripped-down,
more minimal variant of the same bookend chassis.

## When to use / when not

Use when the deck already has an established, branded cover/bookend template
(photographic, textured, or color-block) and wants the appendix/backup
section to open with a matching, on-brand transition beat rather than an
unstyled label. Do not use when the deck has no reusable cover chassis to
draw from, or when the transition into backup material should read as
identical in register to the backup content itself (in that case, see the
`plain-text-reference` or `native-styled-data-table` families, which do carry
the archetype's usual reduced-design-care signal).

## Section composition

Required across all 3 members: a single divider label (`slide-title`),
centered or center-left. The full-bleed background reuse (`hero-visual`) is
present in all 3 but never itemized as its own scored section in any of
them — treated here as implicit canvas texture, consistent with the same
open question already logged for this background device on cover slides
(see `spec.title.photo-hero-bookend.001`). A corner or top-band logo/sponsor
lockup (`logo-strip`) is optional: present and identical to the cover slide
in 2 of 3 members (test8, test6), absent in the third (test4), which its own
extraction explicitly flags as a simpler, more minimal divider sub-treatment.

Typical order: corner/strip logos (if present) -> centered or left-aligned
section-break word. No other content.

## Synthesis decisions

- **OPEN — logo/chrome retention is not settled.** test8 and test6 carry the
  full cover-slide logo lockup onto the divider unchanged; test4 explicitly
  drops it (its own `family_hints` calls this out: "Simpler divider treatment
  than the cover/closer bookend (no triangle motif, no logo) — a third, more
  minimal 'section-break' sub-family"). Rather than silently averaging to
  "logos usually present," both readings are kept and `logo-strip` is scored
  `optional`. The orchestrator may want to split this into a `full-chrome`
  variant (test8, test6) and a `minimal` variant (test4) once a second
  minimal-variant source is found — at n=1 for the minimal reading, that
  split would currently be thin-evidence on its own.
- **OPEN — label alignment.** test6 left-aligns its divider title, breaking
  from its own cover slide's centered convention (p1, p15) as well as from
  test4/test8's centered treatment here. This is recorded as a flexible rule,
  not resolved as "centered is standard."
- **Important framing correction for the orchestrator:** this family is the
  one appendix-adjacent treatment mode that is fully branded and NOT an
  instance of the archetype's usual "reduced design care" — flagging this
  explicitly so it is not folded into anti_patterns or confidence penalties
  meant for the backup-content families.
- Confidence (0.78) reflects 3 consistent-but-not-identical sources (mean of
  member classification confidences 0.70/0.95/0.90 ≈ 0.85, adjusted down for
  the unresolved logo/chrome conflict above) — usable but worth a light
  review pass on the logo question specifically.

## Source gallery

- src.test4, page 7 (obs.test4.p007) — "ANNEXURE" on full-bleed blue
  circuit-texture background, no logos.
- src.test8, page 7 (obs.test8.p007) — "Annexure" on brick-texture bookend
  chassis, dual institute/sponsor logos retained from p1.
- src.test6, page 5 (obs.test6.p005) — "Annexure" on split white-band/navy
  cover template, logo strip retained, left-aligned title.
