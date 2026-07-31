---
spec_id: spec.title.banner-title-agenda.001
spec_name: Brand-Banner Title with Embedded Agenda
slide_archetype: title
design_family: banner-title-agenda
source_references:
- source_id: src.test5
  pages:
  - 1
  note: Single-source spec — thin evidence. No sibling bookend pages from this source
    were supplied as corroboration for this specific composition (the source's own
    conclusion slide, p12, shares only the event-brand gradient/logo pairing, not
    the agenda box or persona row — see Synthesis decisions).
confidence: 0.6
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: A white canvas carries a decorative event-brand wordmark/logo banner
  at top-center (over a faint network/particle graphic), flanked by two institutional
  logos in the top corners. Below it, a two-tier kicker + chevron-banner title states
  the case domain and team name. To its right, a dashed-border "Contents" box previews
  the deck's agenda (section names + slide numbers) — a section archetype (`deck-navigation-tab`)
  normally associated with the `agenda` slide archetype, not `title`. A bottom band
  carries an evenly spaced row of 5 team-member persona cards. This is the most structurally
  distinct and most internally hybrid member of the `title` cluster in this batch.
use_cases:
- Deck openers that intentionally fold an agenda/contents preview into the title slide
  itself, saving a dedicated agenda slide, when the team wants both event-branding
  and a full team-photo row on the same page.
canvas:
  aspect_ratio: '16:9'
  margins: Generous whitespace; persona cards evenly gapped in one row; no grid lines
    elsewhere.
layout_zones:
- zone_id: zone-logo-left
  position: top-left
  approx_size: small
  section_id: sec-logo-strip
- zone_id: zone-logo-right
  position: top-right
  approx_size: small
  section_id: sec-logo-strip
- zone_id: zone-brand-banner
  position: top-center
  approx_size: ~40% canvas width
  section_id: sec-hero-brand
- zone_id: zone-title
  position: center-left
  approx_size: ~35% canvas width
  section_id: sec-slide-title
- zone_id: zone-agenda-box
  position: 'r2c2 (qualifier: right-of-center, upper-mid)'
  approx_size: ~30% canvas width
  section_id: sec-agenda-box
- zone_id: zone-persona-row
  position: bottom-band
  approx_size: full-width, 5-across
  section_id: sec-team-personas
reading_flow: Top brand block (logos + event wordmark) registers first, then the left-side
  kicker + team-name banner, then the contents/agenda box to its right, finally the
  bottom persona row scanned left to right.
color_palette:
  background: '#FFFFFF white'
  kicker: '#C0176B magenta'
  team_banner_fill: '#A4C639 green'
  team_name_text: '#6C2C91 purple'
  agenda_text: '#1B2A6B navy'
  agenda_fill: '#F5F0DC cream'
typography:
  display: Rounded, bold geometric sans-serif for the team-name banner, matching the
    event-brand wordmark lettering.
  body: Plain sans-serif for kicker, contents list, and persona name labels.
iconography: No functional icons; two vector institutional logos plus a decorative
  particle/network illustration behind the event-brand wordmark.
section_archetypes:
- section_id: sec-logo-strip
  section_name: Institutional & sponsor logos
  section_archetype: logo-strip
  parent_slide_archetype: title
  relative_position: top-corners
  section_purpose: Establishes institutional credibility (host institute and sponsor)
    framing the competition entry.
  expected_content_type: 2 institutional logos, opposite top corners
  visual_priority: 4
  required_or_optional: optional
  repeat_behavior: repeated-fixed
- section_id: sec-hero-brand
  section_name: Competition brand mark
  section_archetype: hero-visual
  parent_slide_archetype: title
  relative_position: top-center
  section_purpose: Sets tone by branding the slide as part of the case competition,
    via a stylized wordmark over a faint decorative graphic.
  expected_content_type: large stylized wordmark logo over a faint abstract network/particle
    graphic
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: unique
- section_id: sec-slide-title
  section_name: Domain and team name
  section_archetype: slide-title
  parent_slide_archetype: title
  relative_position: center-left
  section_purpose: States the case domain and identifies the presenting team.
  expected_content_type: 'two-tier title: small kicker line + large arrow/chevron-banner
    team name'
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-agenda-box
  section_name: Contents preview box
  section_archetype: deck-navigation-tab
  parent_slide_archetype: title
  relative_position: right-of-center, upper-mid
  section_purpose: Previews the deck's flow and maps each section to a slide number,
    embedded directly on the title slide rather than on a separate agenda slide.
  expected_content_type: dashed-border box with a pill header and a multi-row list
    of section names paired with slide numbers/ranges
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: unique
  section_specific_rules:
  - This section archetype (deck-navigation-tab) is normally associated with the agenda
    slide archetype in the taxonomy's typical-sections priors, not with title — its
    presence here is the strongest structural signal that this observation may be
    a title/agenda hybrid rather than a pure title slide. See Synthesis decisions.
- section_id: sec-team-personas
  section_name: Team member photo row
  section_archetype: persona-card
  parent_slide_archetype: title
  relative_position: bottom-band
  section_purpose: Introduces the team members by face and name.
  expected_content_type: headshot photo in a colored-border frame with a name label
    bar underneath, evenly spaced row
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Exactly 5 cards in this instance, evenly spaced; no role/title text, only name.
    Treat count as team-size-variable at family level even though this single instance
    is fixed at 5.
block_schemas:
- blk.chevron-nav-strip.001
- blk.persona-card.001
- blk.split-band-bookend.001
content_fit_rules:
- Fits teams of at least 5 members comfortably in a single bottom row; smaller teams
  and the agenda box's row count (6 sections in this instance) have not been cross-checked
  against other sizes.
replication_rules:
- Presence of the dashed-border contents/agenda box on the title slide itself is the
  family's single defining and most unusual structural device.
- Top-center event-brand banner flanked by two corner institutional logos is fixed.
- 'CAVEAT: drawn from a single primary source (n=1) — capped at 0.69 confidence; further
  discounted below 0.69 for the unresolved title/agenda hybrid question (see Synthesis
  decisions).'
flexible_rules:
- Persona-card count flexes with team size (fixed at 5 in this instance, not confirmed
  as a hard rule).
- Agenda-box row count flexes with the deck's own section count (6 rows in this instance).
anti_patterns:
- Do not treat the embedded agenda box as decorative filler — it carries real, deck-specific
  navigation content (section names + slide numbers) and must be populated per-deck,
  not templated with placeholder text.
- Do not drop the agenda box and call the result the same family — without it, this
  composition collapses toward the `photo-hero-bookend` or `hero-panel-asymmetric`
  families' simpler title+logo+persona structure.
downstream_generation_notes: Retrieval consumers should treat this family's agenda-box
  content as requiring deck-structure input (actual section names/page numbers), not
  a static template value.
token_overrides:
  note: Event-brand palette (magenta kicker, green team-banner fill, purple team-name
    text) and the particle/network decorative graphic are Interrobang-competition-specific
    brand assets — do not promote as shared cross-deck tokens.
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

A white canvas carries, at top-center, a stylized "interrobang" event wordmark
over a faint particle/network graphic, flanked by an institute logo (top-left)
and a sponsor logo (top-right). Below and to the left, a two-tier title reads
a small magenta kicker line ("Supply Chain Domain") above a bold green
chevron/arrow-banner carrying the team name. To the right of that, a
dashed-border cream box headed "Contents" lists the deck's six sections
against their slide-number ranges — a full agenda/navigation element sitting
on the title slide itself. A bottom band holds five evenly spaced,
purple-framed circular headshots with name labels, introducing the team.

## When to use / when not

Use when: the team wants the title slide to do double duty as an agenda
preview, avoiding a separate dedicated agenda slide, and has a team of
roughly five members to feature.

When not to use: the deck already has (or wants) a standalone agenda slide —
folding `deck-navigation-tab` content onto the title slide is this family's
single most unusual and most consequential design choice, and duplicating it
elsewhere in the deck would be redundant.

## Section composition

Required: `slide-title` (kicker + team-name banner), `persona-card` (5-across
photo row, count team-size-dependent). Optional: `logo-strip` (2 corner
logos), `hero-visual` (event-brand wordmark banner), `deck-navigation-tab`
(contents/agenda box) — all attested, but each on a single source only.

Order: top brand block (logos + event wordmark) -> kicker/team-name banner
(left) -> contents/agenda box (right) -> persona row (bottom).

## Synthesis decisions

- **OPEN — is this a pure `title` slide or a `title`/`agenda` hybrid?** The
  original classification recorded a single primary archetype (`title`,
  confidence 0.95) with **no** `secondary_archetype` field, despite the
  slide containing a full `deck-navigation-tab` section — the taxonomy's own
  discriminating signal for the `agenda` archetype ("numbered or sectioned
  list of deck parts"). Per the confidence rubric, a confident hybrid should
  carry `primary >= 0.70` *with* `secondary_archetype` recorded; this record
  does not do so. This spec does not resolve that question — it is surfaced
  here as a flag for the orchestrator to re-examine the original
  classification, not silently absorbed into a "title slides sometimes have
  agendas" generalization.
- No cross-record conflicts to report *within* this cluster (n=1), but the
  cluster itself is the least representative of the `title` archetype's
  core signals (sparse content, no body argument) among all five families
  drafted in this batch, because of the embedded agenda content.
- This source's own conclusion slide (`test5` p12) shares the event-brand
  pink/maroon gradient and logo pairing with this title slide, but drops the
  agenda box, the kicker/chevron title, and the persona row entirely in
  favor of a plain "Thank You" statement — so it does not corroborate this
  family's distinctive composition and is not cited as such (contrast with
  the stronger bookend corroboration available to the other four families
  in this batch).
- Per the confidence rubric, single-source specs are capped at 0.69; this
  spec is set below that cap, at 0.60, to additionally reflect the
  unresolved title/agenda hybrid question above. `status: review-required`.

## Source gallery

- `src.test5`, p.1 — title (primary and only member; classified confidence
  0.95, no secondary_archetype recorded despite the embedded agenda-box
  content — see Synthesis decisions).
