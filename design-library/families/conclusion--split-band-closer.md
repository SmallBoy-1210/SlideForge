---
spec_id: spec.conclusion.split-band-closer.002
spec_name: Split-Band Color-Block Closer (broadened)
slide_archetype: conclusion
design_family: split-band-closer
source_references:
- source_id: src.test6
  pages:
  - 15
  note: Existing corpus member (see final spec .001), carried forward. Single-source
    cap no longer applies.
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 22
  note: Pixel-identical reuse of the p012 appendix-divider master (orange top band
    + white center + burnt-orange bottom band); only the center text changes ('APPENDICES'
    -> 'THANK YOU'). Explicit corpus confirmation of blk.split-band-bookend.001's
    'one master, three uses' rule at the divider+closer beats.
- source_id: src.strategy-unstop-talent-park
  pages:
  - 10
  note: Pixel-identical yellow-circle-on-navy left column + white/navy right field,
    reused verbatim from the title slide; only the message text changes.
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 12
  note: Purple-gradient top band + white center + purple bottom band framing the Thank
    You message and team credit — a band-frame variant (gradient rather than flat
    fill in the bands, still structurally a band-split around a plain center field).
confidence: 0.73
status: usable
visual_summary: Two or more FLAT (or, in one variant, gradient) color bands frame
  a plain white/near-white center field holding the closing message. The band geometry
  (horizontal top+bottom pair, or a vertical column) and the specific field colors
  are reused verbatim from the deck's own title-slide or divider-slide master in every
  member, with only the center text swapped for a closing phrase.
use_cases:
- Deck closers for decks whose title/divider chassis is a flat (or gradient) color-block
  band split, reused here with a closing message in place of the title/divider text.
- Sign-off slides needing a plain, high-contrast field with no photography or bounded
  illustration, echoing an internal divider or cover template.
canvas:
  aspect_ratio: '16:9'
  margins: Generous whitespace within the center field; band geometry (horizontal
    pair vs. vertical column) varies by source but is fixed within each deck's own
    chassis.
layout_zones:
- zone_id: zone-band-a
  position: top-band, or left-column
  approx_size: ~15-40% of canvas
  section_id: sec-logo-strip
- zone_id: zone-center-field
  position: center
  approx_size: remaining canvas
  section_id: sec-closing-message
- zone_id: zone-band-b
  position: bottom-band (where a third field exists)
  approx_size: ~10-15% of canvas
reading_flow: Eye goes immediately to the closing message in the center field; the
  flanking colour bands are framing chrome that bound the field rather than content
  to be read in sequence.
color_palette:
  primary: Two-to-three flat (or gradient, in one variant) brand colors per source,
    reused verbatim from the title/divider chassis — never a shared cross-deck value.
typography:
  style: Bold sans-serif display weight throughout, matching whatever the title/divider
    chassis established.
iconography: Logos only, reused from the title/divider chassis.
section_archetypes:
- section_id: sec-logo-strip
  section_name: Sponsor/institute logo strip (in the band)
  section_archetype: logo-strip
  parent_slide_archetype: conclusion
  relative_position: top-band, or within a color field
  section_purpose: Repeats the sponsor/brand strip as the deck's closing bookend,
    identical to the title/divider slide.
  expected_content_type: 1-3 logos, identical to the title/divider chassis
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-closing-message
  section_name: Thank You / closing message
  section_archetype: executive-takeaway
  parent_slide_archetype: conclusion
  relative_position: center
  section_purpose: Closes the deck with a simple thank-you, no recap content.
  expected_content_type: single bold word/phrase, on the plain center field
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
block_schemas:
- blk.split-band-bookend.001
content_fit_rules:
- Fits a single bold word/phrase; not designed to carry recap/data content or team
  photos.
replication_rules:
- Two or more flat/gradient color bands framing a plain center field, reused verbatim
  from the deck's own title/divider chassis, is the defining structural device.
flexible_rules:
- Band geometry (horizontal pair vs. vertical column) and fill type (flat vs. gradient)
  vary per source but are fixed within a given deck's own chassis.
anti_patterns:
- Do not introduce a photographic or bounded-illustration element into the bands or
  center field — that would collapse this family's identity into photo-hero-closer
  or hero-panel-asymmetric-closer.
- Do not add recap content or data — no member shows this family carrying body-slide
  density.
downstream_generation_notes: Treat this family as the closer-role variant of the same
  underlying block as the corresponding `title` archetype's `split-band-invert` family
  — generation should reuse the deck's own band geometry and colors verbatim.
token_overrides:
  note: Band colors and any logo lockup are fixed competition-submission brand furniture,
    tied to each source's specific competition template — never a shared token.
---

## Visual description

Four members (1 existing + 3 new) all confirm, independently and
explicitly, that the closer's band geometry and colors are a verbatim reuse
of the deck's own title or divider master, with only the center text
changed. `marketing-itc-interrobang-2024`'s own record states this is
"pixel-identical" to its own appendix-divider page. `strategy-unstop-talent-
park`'s own record calls this "the same one-master-three-uses pattern the
block was built on." `prod-analytics-winzoboss5-national` introduces a
gradient-fill variant of the band device (purple gradient bands rather than
flat color), which is retained here as a structural cousin since the
overall device — bands framing a plain center field — is identical.

## When to use / when not

Use when: the deck's title or divider chassis is a color-block band split
(flat or gradient) and the closer should reuse it with only the message
swapped.

When not to use: the title chassis is photographic (`photo-hero-closer`),
a single flat/gradient full-bleed field with no distinct bands
(`gradient-brand-closer`), or a bounded asymmetric hero
(`hero-panel-asymmetric-closer`).

## Section composition

Required across all 4 members: `executive-takeaway` (the closing message,
centered on the plain field). `logo-strip` is present but optional, reused
chrome from the title/divider chassis rather than closer-specific content.

Order: band(s)/logo -> closing message on the plain center field.

## Synthesis decisions

- **Directly confirms `title--split-band-invert.md`'s Synthesis-decisions
  note about `marketing-itc-interrobang-2024`** — this closer-side record is
  the independent corroboration cited there for treating a same-color
  top+bottom band pair as belonging to the split-band family rather than
  reading it as mere "white canvas with a color frame."
- **OPEN — gradient-fill band variant.** `prod-analytics-winzoboss5-
  national`'s purple-gradient bands are a structural cousin of the flat-fill
  bands used by the other three members, not an identical device. Retained
  here on the shared "bands frame a plain center field" logic, but flagged
  since the title-side family (`split-band-invert`) explicitly excludes
  gradients as a defining anti-pattern. This is a live tension between the
  title-side and closer-side sibling families that the orchestrator should
  resolve — either by admitting gradient-filled bands into both, or by
  keeping the title-side rule strict and treating this closer as a
  boundary case.
- Confidence: mean of member confidences is high (~0.94-0.95), discounted
  to 0.73 — just above the usable threshold — to reflect n=4 (still a
  modest sample) and the gradient-fill open question above.
  `status: review-required`.

## Source gallery

See `source_references` above for the full list of 4 members (1 existing
corpus + 3 new).
