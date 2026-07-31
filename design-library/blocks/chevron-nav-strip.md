---
block_id: blk.chevron-nav-strip.001
provenance: corpus
block_name: Chevron/tab navigation strip
block_purpose: Deck-level wayfinding — a segmented progress bar at the top of every
  content slide with the current section highlighted.
typical_section_archetypes:
- deck-navigation-tab
- phase-row
- timeline-band
anatomy:
- full-width row of 5-10 chevron or tab segments; 3-6 was the v1 reading and is too
  narrow (10-tab itc-interrobang, 9-stage salesforce-round2, 8-tab colgate/winzoboss5)
- one segment per deck section, labeled with short section names
- active segment highlighted (darker fill, bolder text, or lighter tint)
- placed at the very top in most decks, but a bottom strip is equally valid (salesforce-round2/round3,
  binance) — position is not part of the block's identity
content_slots:
- slot_id: segment-labels
  content_type: short-label
  constraints: 3-6 segments; 1-4 words each
  required: true
- slot_id: active-index
  content_type: number
  constraints: which segment is current
  required: true
visual_rules:
- Fill color comes from the deck's structural chrome hue; active state must be visually
  unambiguous.
- 'DROP RULE (revised): the strip is dropped on a *dedicated* closing slide — a bookend
  carrying only a valediction. Where a deck fuses its closer onto the last working
  content slide, the strip legitimately persists to the final page, because there
  is no nav-free slide to drop it from. Confirmed: accenture-b-school-challenge-2023
  p007 keeps the nav under a ''THANK YOU'' banner glued beneath a live recap diagram,
  while ashok-leyland p015 and avalon-suntzu p017 both drop cleanly on true bookend
  closers. The v1 rule stated the drop unconditionally and read as violated; the precondition
  was simply absent.'
- 'The strip must appear on every content slide or none — intermittent use destroys
  its wayfinding value. A related defect is worse: sparsh-iimb-submission p008 keeps
  the strip but silently reorders two labels between pages, which misleads rather
  than merely fails to help.'
- Label the segments with the deck's own section names, not generic stage words; the
  segment set is a table of contents, and it must match the deck it sits on.
variants:
- 5-tab chevron breadcrumb, top (test1, mmt-young-turks, avalon-suntzu)
- 10-tab dense strip for a long deck (itc-interrobang) — the widest observed
- bottom-strip placement instead of top (salesforce-round2/round3, binance)
- 3-phase gold chevron process bar, repeated top and bottom (test3)
- 6-tab rounded rectangle strip with lavender active tint (test5)
- 'content reuse: the identical anatomy deployed mid-slide as a phase-row/timeline-band
  rather than deck wayfinding (4 of 152 links) — same shape, different job'
source_references:
- source_id: src.strategy-lodha
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.strategy-avalon-suntzu
  pages:
  - 4
  - 5
  - 6
  - 7
  - 8
  - 9
- source_id: src.strategy-flipkart-wired-7-0-hr-track
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.strategy-ashok-leyland
  pages:
  - 3
  - 4
  - 5
  - 6
  - 7
  - 8
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.marketing-itc-interrobang-2024
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.others-renew
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.prod-analytics-winzo-boss-2024-2
  pages:
  - 2
  - 3
  - 5
  - 6
  - 7
  - 8
- source_id: src.strategy-sparsh-iimb-submission
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.marketing-drl-ac-dc
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.strategy-accenture-b-school-challenge-2023
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.strategy-binance
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
- source_id: src.strategy-tatasteel
  pages:
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
confidence: 0.88
confidence_basis: 16 independent voices (mean 0.81, +0.07)
corpus_evidence:
  occurrences: 152
  decks: 18
  voices: 16
  attaches_to_sections:
    deck-navigation-tab: 148
    phase-row: 3
    timeline-band: 1
  parent_archetypes:
    recommendation: 23
    diagnosis: 22
    solution-overview: 16
    go-to-market: 15
    implementation: 14
anti_patterns:
- Do not treat top placement as canonical — bottom-strip decks are corroborated.
- Do not reorder or relabel segments between slides; a wayfinding device that changes
  its own map is worse than none.
- Do not add a nav strip to a deck of fewer than ~5 content sections — there is nothing
  to navigate, and the strip becomes decoration.
ruling_applied: '2026-07-28: drop-at-close rule made conditional on a dedicated closer,
  segment range widened 5-10, position declared flexible, and archetype scope extended
  to phase-row/timeline-band. Resolves checkpoint-7 ruling 6.'
composed_of:
- blk.section-header-chip.001 — each segment is a chip in the deck's chrome hue; the
  active segment is the same chip with a stronger fill. Render the segments with the
  chip block's conventions, but the strip's own rules (segment range, drop-at-close,
  uniform placement) govern the assembly.
---

# Block: chevron-nav-strip

**The most-linked block in the corpus** — 152 links across 18 decks / 16 independent voices. The v1
spec described it from three decks and got the grammar right (segments + active highlight) but two
details wrong, both corrected above: the segment range (5-10, not 3-6) and the drop-at-close rule.

**On the drop rule.** This was carried as an open contradiction for two checkpoints —
`accenture-b-school-challenge-2023` appeared to break a rule stated as universal. It does not. That
deck never allocates a dedicated closing slide: its "THANK YOU / ANY QUESTIONS???" banner is glued
onto the bottom of the last working content slide, which still carries a live recap diagram. There
is no nav-free slide to drop the strip from. Two decks in the same batch that *do* build true
bookend closers (`ashok-leyland` p015, `avalon-suntzu` p017) drop it cleanly.

The lesson generalises past this block: a replication rule stated unconditionally will eventually
meet a deck where its precondition is absent, and that reads as a violation rather than as a
missing case. Prefer "when X, do Y" to "always do Y".

**Scope.** 148 of 152 links are deck wayfinding, but 4 reuse the identical anatomy mid-slide as a
`phase-row` or `timeline-band`. Same shape, different job — worth knowing when matching content to
this block, since a request for a process row can legitimately resolve here.
