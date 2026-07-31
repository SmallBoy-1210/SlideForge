---
spec_id: spec.conclusion.content-recap-pillars.002
spec_name: Dense Recap / Framework-Diagram Closer (broadened, no longer single-source)
slide_archetype: conclusion
design_family: content-recap-pillars
source_references:
- source_id: src.test1
  pages:
  - 6
  note: Existing corpus member (see final spec .001). Previously the only content-bearing
    (non-bookend) conclusion observation; now corroborated by 2 additional sources
    below, so the single-source cap no longer applies.
- source_id: src.strategy-sparsh-iimb-submission
  pages:
  - 9
  note: '''Conclusion'' title over a 5-segment convergence-wheel diagram (5 pillar
    approaches feeding a forward arrow), each wedge paired with a heading + short
    description. Dense, data/argument-recapping content, not a sparse sign-off.'
- source_id: src.strategy-accenture-b-school-challenge-2023
  pages:
  - 7
  note: 'Top half recaps the deck''s solution as a 5-stage process-flow diagram with
    a feedback loop, definition callout, and a 3-step mini-loop; bottom half is a
    full-width ''THANK YOU / ANY QUESTIONS???'' banner. A genuine hybrid: dense recap
    PLUS a sign-off banner, both present on one slide.'
confidence: 0.71
status: usable
visual_summary: A dense, data-and-recap closing slide rather than a sparse sign-off.
  Each member recaps the deck's core argument (quantified impact + strategic pillars
  in test1; a 5-approach convergence wheel in sparsh; a 5-stage process-flow-with-feedback-loop
  in accenture) via a bespoke diagram or card layout, distinct from a plain "Thank
  You" valediction. Two of the three members additionally close with an explicit sign-off
  phrase (accenture's bottom banner; test1 has none). The deck-wide navigation strip,
  present on every other page, is dropped in at least two members, marking this as
  the deliberate final beat.
use_cases:
- Deck closers that need to restate the recommendation's quantified impact, recap
  each strategic pillar/approach as a diagram, or summarize an end-to-end solution
  flow — rather than a plain valediction.
- Decks whose final slide must double as an executive summary of the argument instead
  of a sparse 'Thank You' bookend.
canvas:
  aspect_ratio: 16:9 widescreen
  margins: Consistent slim outer margins; noticeably more open/generous than the deck's
    own dense analytical body pages in every member (a deliberate closing 'exhale'),
    while still carrying real diagrammatic content.
layout_zones:
- zone_id: zone-key-message
  position: top-band
  approx_size: full-width, headline or nav-strip band
  section_id: sec-key-message
- zone_id: zone-recap-diagram
  position: 'center (varies: grey band, wheel, or process-flow zone)'
  approx_size: full-width x ~40-60% height
  section_id: sec-recap-diagram
- zone_id: zone-sign-off
  position: bottom-band (where present)
  approx_size: full-width, thin-to-moderate band
  section_id: sec-sign-off-banner
reading_flow: Headline/nav-strip -> the central recap diagram (stats+cards, wheel,
  or process-flow with feedback loop), read left-to-right or radially -> an optional
  bottom sign-off banner.
color_palette:
  primary: Source-specific brand accent used for diagram connectors/headers — purple
    (test1, accenture), blue/teal (sparsh's wheel segments) — never a shared cross-deck
    token.
  secondary: Light grey or lavender backdrop panels behind the diagram in 2 of 3 members.
typography:
  weight_contrast: High — bold numerals/headings for the diagram vs. regular-weight
    supporting text, consistent across all 3 members.
  notes: Noticeably larger type and more whitespace than the deck's dense content
    pages in every member, despite carrying more content than a typical sparse closer.
iconography: Thin line-icons integrated into the diagram (target/footprint/solar icons
  in test1; molecule/flask/tank/robot icons in accenture's process flow); no icons
  in sparsh's wheel beyond a central logo hub.
chart_patterns:
- framework-diagram-zone (convergence wheel)
- framework-diagram-zone (linear stage-flow with feedback loop)
section_archetypes:
- section_id: sec-key-message
  section_name: Conclusion / recap headline
  section_archetype: key-message-banner
  parent_slide_archetype: conclusion
  relative_position: top-band
  section_purpose: States the slide's role as the deck's closing recap, distinct from
    a plain sign-off.
  expected_content_type: single-word or short headline ('Conclusion') or a retained
    deck-navigation strip
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - test1's version doubles as both title and takeaway with no separate slide-title
    zone and the deck-nav strip dropped; accenture's version instead RETAINS the deck-nav
    strip through to this final slide, contradicting the corpus-wide 'nav strip dropped
    at the close' pattern documented in blk.chevron-nav-strip.001 — see Synthesis
    decisions.
- section_id: sec-recap-diagram
  section_name: Argument/pillar recap diagram
  section_archetype: framework-diagram-zone
  parent_slide_archetype: conclusion
  relative_position: center
  section_purpose: Recaps the deck's strategic pillars, approaches, or end-to-end
    solution flow as a diagram rather than a data chart.
  expected_content_type: a wheel, process-flow-with-feedback-loop, or stat-cluster-plus-card-row
    diagram, each unique in form across the 3 members
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 'OPEN CONFLICT: the three members use three visually distinct diagram forms (3-stat-band-plus-3-pillar-cards
    in test1; a 5-segment convergence wheel in sparsh; a 5-stage linear flow with
    a feedback loop in accenture). All three share the underlying PURPOSE (recap the
    argument densely, not a sign-off) but not a shared diagram grammar. See Synthesis
    decisions — not averaged into one canonical diagram shape.'
- section_id: sec-sign-off-banner
  section_name: Sign-off / Q&A banner
  section_archetype: executive-takeaway
  parent_slide_archetype: conclusion
  relative_position: bottom-band
  section_purpose: Closes the presentation with an explicit thank-you/Q&A invitation,
    additive to the recap content above it.
  expected_content_type: large centered display text on a solid-color band
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - Present in accenture (full-width purple banner); absent in test1 and sparsh, both
    of which end on the diagram itself with no explicit sign-off phrase.
block_schemas:
- blk.insight-card.001
- blk.pyramid-diagram.001
- blk.section-header-chip.001
content_fit_rules:
- Fits a closing recap of 3-5 pillars/approaches/stages, each expressed via icon+heading+short
  text or a diagram wedge/segment; smaller or larger counts are unconfirmed beyond
  this 3-5 range.
- Needs either a quantified vision/impact statement (test1) or a structured process/approach
  recap (sparsh, accenture) to anchor the slide — a slide with neither has not been
  observed in this family.
replication_rules:
- A dense, diagrammatic recap of the deck's core argument — not a sparse valediction
  — is the family's defining, non-negotiable device; this is the boundary against
  every other conclusion family in this batch, all of which are sparse sign-offs.
- 'CAVEAT: even with 3 sources, the specific diagram FORM is not fixed (see the OPEN
  conflict above) — only the density/recap PURPOSE is confirmed across members.'
flexible_rules:
- Diagram form (stat-band+cards, convergence wheel, linear-flow-with-feedback) flexes
  entirely; not confirmed as a hard rule beyond 'some data-bearing diagram.'
- Presence of an explicit sign-off banner beneath the recap diagram is optional and
  additive (accenture only).
anti_patterns:
- Do not treat this as a plain bookend 'Thank You' closer — this family carries a
  full data/diagram-bearing argument and should not be conflated with the sparse sign-off
  families in this batch (photo-hero-closer, gradient-brand-closer, split-band-closer,
  minimal-text-closer, hero-panel-asymmetric-closer).
- Do not drop the deck-navigation-tab strip and assume that is a fixed rule for this
  family — accenture's member explicitly keeps it, contradicting the sparse-closer
  norm; treat nav-strip presence as source-specific, not fixed either way.
downstream_generation_notes: Pillar/approach/stage titles and counts must echo the
  specific deck's own earlier section content (defined per-deck at generation time),
  not a static placeholder set.
token_overrides:
  note: Each member's accent palette is its own deck's generic or client theme — treat
    as family-level candidate material, not corroborated shared-token evidence.
---

## Visual description

Three members now populate what was previously a single-source, capped-at-
0.69 family. `test1`'s closer stacks a "Conclusion:" headline, a full-width
grey stat band (3 icon-linked numerals fed by arrows from a central vision
icon), and a 3-card pillar-recap row. `strategy-sparsh-iimb-submission`'s
closer centers a 5-segment "convergence wheel" — five color-coded wedges,
each an approach recap, converging around a team-logo hub into a one-way
forward arrow. `strategy-accenture-b-school-challenge-2023`'s closer stacks
a 5-stage process-flow-with-feedback-loop diagram (recapping the deck's
"Digital Twin" solution end-to-end) above a full-width purple "THANK YOU /
ANY QUESTIONS???" banner — the only member of the three that also carries an
explicit sign-off phrase. All three share generous whitespace relative to
their own deck's dense body pages, despite carrying substantially more
content than any other conclusion family in this batch.

## When to use / when not

Use when: the deck's closing slide must restate the recommendation's
quantified impact, recap strategic pillars/approaches, or summarize an
end-to-end solution flow as a structured diagram — functioning closer to a
closing executive summary than a plain valediction.

When not to use: the deck's closing beat is meant to be a sparse "Thank
You"/sign-off — see the five sparse-closer families in this batch
(`photo-hero-closer`, `gradient-brand-closer`, `split-band-closer`,
`minimal-text-closer`, `hero-panel-asymmetric-closer`), all of which are
structurally and tonally distinct from this family.

## Section composition

`key-message-banner` (headline/recap framing) and `framework-diagram-zone`
(the recap diagram itself, in whatever form) are required across all 3
members. `executive-takeaway` (an explicit sign-off banner) is present in
only 1 of 3 (accenture) and is optional/additive.

Order: headline/nav-strip -> recap diagram -> optional sign-off banner.

## Synthesis decisions

- **OPEN CONFLICT — diagram form is not shared across members.** test1 uses
  a stat-band-plus-card-row; sparsh uses a convergence wheel; accenture uses
  a linear stage-flow with a feedback loop. All three share the recap
  PURPOSE and density but not a common diagram grammar. This is preserved
  as an open question rather than averaged into one canonical shape — the
  section entry above records all three forms under `expected_content_type`
  rather than picking one as representative.
- **OPEN CONFLICT — deck-navigation-tab retention at the close.** test1
  drops the nav strip (matching the corpus-wide "nav strip dropped at the
  close" pattern documented in `blk.chevron-nav-strip.001`); accenture's own
  record explicitly flags that it KEEPS the nav strip through to this final
  slide, calling it "a deck-specific deviation from blk.chevron-nav-strip.
  001's corpus default." This directly contradicts the otherwise
  well-corroborated "drop the nav strip at the close" rule seen across many
  members of the other conclusion families in this batch (`strategy-lodha`,
  `others-renew`, `prod-analytics-winzoboss5-national`, among others) — a
  genuine cross-family tension the orchestrator should weigh when reviewing
  `blk.chevron-nav-strip.001`'s own replication rule.
- **This family no longer needs the single-source 0.69 cap** — with 3
  independent sources it qualifies for the "2+ consistent examples" solid
  band per the confidence rubric, though the diagram-form OPEN conflict
  above keeps it from scoring higher.
- Confidence: mean of member confidences (~0.88-0.90), adjusted down for the
  two OPEN conflicts above (diagram-form non-convergence and nav-strip
  contradiction) rather than up for the 3-source corroboration, since the
  corroboration is at the "recap, not sign-off" purpose level only, not at
  the structural-diagram level. Final: 0.71, `status: review-required`.

## Source gallery

- `src.test1`, p.6 — conclusion (original member).
- `src.strategy-sparsh-iimb-submission`, p.9 — conclusion (new member,
  convergence-wheel recap).
- `src.strategy-accenture-b-school-challenge-2023`, p.7 — conclusion (new
  member, process-flow recap + sign-off banner hybrid).
