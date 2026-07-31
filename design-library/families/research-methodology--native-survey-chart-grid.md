---
spec_id: spec.research-methodology.native-survey-chart-grid.001
spec_name: Research Methodology — Native Survey Chart Grid
slide_archetype: research-methodology
design_family: native-survey-chart-grid
source_references:
- source_id: src.test6
  pages:
  - 9
  - 10
  note: obs.test6.p009 — plain black centered title ("Google Form Responses (156 Respondents)")
    over a 2x2 grid of 4 unedited native Google-Forms pie charts (age, gender, insurance
    ownership, plan preference). obs.test6.p010 — identical title/style, direct continuation,
    3 more unedited pie charts (loss-avoidance preference, purchase intent, insurer
    help-areas) in an asymmetric 2x2-minus-one grid. A matched, deliberately paired
    2-slide set from the SAME single source (src.test6); no other deck in this corpus
    contributes to this family.
confidence: 0.65
status: review-required
corpus_generation: v1-9deck
superseded_note: 'Synthesised from the original 9-deck sample and not re-derived on
  the 89-deck corpus. The observation behind it is real, but it is not equivalent
  evidence to a re-derived family. Rank below Phase 9 specs and review before use.

  '
visual_summary: 'A minimal-design-care treatment: a plain black centered title stating
  the survey source and total respondent count (n=156), sitting above a grid of completely
  unedited Google-Forms pie-chart screenshots. Each chart retains its native tool
  styling verbatim — default categorical palette (blue/red/orange/green), native question-label
  + "N responses" caption typography, and (on one chart) a paginated legend control
  ("1/2") that proves the underlying export was never simplified before being pasted
  in. No card borders, no brand color, no icons, no restyling to the deck''s own navy/red
  system appear anywhere on either page.

  '
use_cases:
- Presenting raw primary-survey evidence (a Google Forms / similar tool export) as
  literal proof of data collection, prioritizing authenticity of the source export
  over visual polish.
- A 2-slide (or N-slide) matched chart-dump pair that shares one running title and
  simply continues the same grid of unedited charts across pages when the chart count
  exceeds one slide's capacity.
canvas:
  aspect_ratio: '16:9'
  margins: Generous, incidental whitespace around the chart grid rather than a designed
    margin system; no card framing of any kind.
layout_zones:
- zone_id: zone-title
  position: top-band
  approx_size: 100% width x ~10% height
  section_id: sec-title
- zone_id: zone-chart-grid
  position: center (2x2 grid, r1-r2 x c1-c2)
  approx_size: ~90% width x ~80% height
  section_id: sec-chart-grid
reading_flow: 'Title first, then left-to-right / top-to-bottom through the chart grid
  (demographic/profile questions first on p9, preference/intent questions continuing
  onto p10); the wider single chart on p10''s second row is read last.

  '
color_palette:
  background: '#FFFFFF white, both pages'
  title_text: '#000000 plain black, both pages'
  chart_segments: 'Google Forms default categorical palette only — approx blue #4285F4,
    red #EA4335, orange #FBBC04, green #34A853 — confined entirely to chart segments,
    never used for deck chrome'
typography:
  title: Plain black centered text, identical wording pattern and styling on both
    pages ('Google Form Responses (156 Respondents)').
  chart_labels: Google Forms' own default sans-serif for question labels, response
    counts, and legends — not the deck's typeface.
iconography: None on either page.
chart_patterns:
- Unedited native Google-Forms pie charts, one per survey question, arranged in a
  grid; each carries its own question label, response count, and color-coded legend
  exactly as exported.
- One chart (p10, insurer help-areas) has a long-tail category list whose legend paginates
  within the source tool ('1/2' control visible) — direct evidence of a raw, unsimplified
  export.
section_archetypes:
- section_id: sec-title
  section_name: Survey header
  section_archetype: slide-title
  parent_slide_archetype: research-methodology
  relative_position: top-band
  section_purpose: States the survey source and sample size, shared as a running header
    across both pages of the chart set.
  expected_content_type: plain black centered text stating survey name + respondent
    count
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: unique
  section_specific_rules:
  - Identical text/style repeated verbatim on both pages of the matched pair, functioning
    as a continuation header rather than a fresh title each time.
- section_id: sec-chart-grid
  section_name: Native survey pie-chart grid
  section_archetype: chart-zone
  parent_slide_archetype: research-methodology
  relative_position: center (2x2 grid)
  section_purpose: Presents raw survey response distributions as proof of the primary
    research underlying the deck's findings.
  expected_content_type: 2-4 native Google-Forms pie charts per page, each with its
    own question label, response count, and legend, unedited from the source tool's
    export styling
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Chart count per page varies (4 on p009, 3 on p010) with the unused grid cell simply
    left blank on p010 — not a conflict, both records describe this as one deliberate
    matched pair, not disagreement over structure.
  - Charts are never restyled to the deck's own brand colors on either page.
block_schemas:
- blk.chart-zone.001
content_fit_rules:
- Fits raw primary-survey evidence (2-4 questions' worth of pie-chart results per
  page) that the deck author wants to present as literal, unedited proof of data collection
  rather than a redesigned exhibit.
- Scales across N pages by repeating the identical running title and continuing the
  chart grid — observed here as a 2-page, 4+3-chart set, but the pattern generalizes
  to any grid count within the same 2x2 cap per page.
replication_rules:
- Preserve each chart's native source-tool styling (palette, question-label typography,
  legend, pagination controls) verbatim — do not restyle to the deck's brand system,
  matching the strongest signal in both contributing observations.
- Repeat the exact same plain black centered title text/style across every page of
  a multi-page chart set, so the pages read as one continued exhibit rather than separate
  slides.
- Leave any unused grid cell blank (as p010 does) rather than stretching remaining
  charts to fill the space.
flexible_rules:
- Chart count per page flexes from 3 to 4 (observed) with no fixed minimum beyond
  1; grid arrangement is asymmetric when the count is below 4.
- Which specific survey questions appear on which page of the set is content-driven,
  not a fixed rule.
anti_patterns:
- Do not restyle the pasted charts to the deck's brand palette — every contributing
  observation treats native-tool fidelity as the deliberate, defining signal, not
  a flaw to fix.
- Do not add card borders, icons, or a designed grid system — both members are notably
  chrome-free beyond the plain title, and adding chrome would misrepresent the observed
  'reduced design care' treatment.
- 'Do not confuse this family with `badge-table-dashboard` (fully deck-branded, no
  native chart objects at all) or `nav-tab-pill-chassis` (persistent branded chassis,
  no pasted third-party exports) in the same archetype — this family''s entire identity
  is the opposite of both: unedited external-tool output under a bare title.'
downstream_generation_notes: 'This is the lowest-design-care family drafted for this
  archetype: treat retrieval of this family as a signal to embed target chart content
  as literal, tool-native chart images (or a close facsimile of native-export styling)
  rather than re-authoring it in the deck''s own visual system — the opposite generation
  strategy from the other two families in this archetype''s draft set.

  '
token_overrides:
  note: No token values should be drawn from this family for shared-token synthesis.
    Per src.test6's deck-tokens consistency_notes, the appendix zone (which includes
    these two pages) has "no shared palette, font, alignment, or grid convention"
    and the record explicitly states "appendix pages should not be used to infer shared
    visual tokens for this source." The Google Forms default chart palette is tool-native,
    not deck-authored, and must not be read as a design signal.
block_link_basis: auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker
  than a hand-authored link; sections needing a judgement call were left unlinked.
---

## Visual description

Two observations from a single source (src.test6) form a matched,
deliberately paired 2-slide set with essentially zero deck-authored design:
a plain black centered title stating the survey name and total respondent
count (n=156, identical wording on both pages) sits above a grid of
completely unedited Google-Forms pie-chart screenshots. p009 holds a full
2x2 grid of 4 charts (age, gender, insurance ownership, plan preference);
p010 continues with 3 more charts (loss-avoidance preference, purchase
intent, insurer help-areas) in an asymmetric grid that leaves the fourth
cell empty. Every chart retains its native Google-Forms export styling
verbatim — default categorical palette, native question-label and
"N responses" caption typography, no card borders, no icons, and (on one
chart) a visible paginated-legend control ("1/2"), which is direct evidence
the underlying data was never simplified or restyled before being pasted
into the deck.

## When to use / when not

Use when raw survey-tool output should be presented as literal, unedited
proof of primary-research data collection, and preserving the source tool's
own presentation is more valuable (or simply lower-effort/backup-only) than
redesigning it to match the deck's brand system. Do not use for a slide
where the deck author has synthesized survey findings into its own branded
stat-cluster/table treatment (see `badge-table-dashboard`), and do not use
for a technical modeling methodology arc with a persistent branded chassis
(see `nav-tab-pill-chassis`).

## Section composition

Required on both members: a plain running title (`slide-title`) and a grid
of native pie charts (`chart-zone`). No optional sections were observed —
both pages are reduced to exactly these two zones with nothing else. Order
is fixed: title first, then the chart grid, read left-to-right/top-to-bottom.

## Synthesis decisions

- **Not a conflict, but flagged for clarity:** chart count differs between
  the two members (4 on p009 vs. 3 on p010, with the 4th grid cell left
  blank on p010). Both contributing records describe this explicitly as one
  deliberate matched pair continuing a single running header/title across
  pages, not as disagreeing evidence — so this is documented as an attested
  variable-count pattern (`repeated-variable`) rather than an OPEN conflict.
- **THIN EVIDENCE — single source, only 2 observations.** Both contributing
  observations come from one deck (src.test6). Per the confidence rubric,
  single-source specs are capped at 0.69; confidence is set to 0.65
  (review-required). This is set slightly higher than the archetype's other
  two single-source families because the two members are unusually
  consistent with each other (matched pair, identical title/style/treatment
  logic), but it remains capped below the 0.70 usable threshold per the
  single-source rule.
- **Cross-archetype similarity note (not a merge):** this treatment —
  unedited third-party tool screenshots under a bare title, contrasted
  against a fully branded front-matter — is structurally very similar to
  the `pasted-asset-dump` family already drafted for the `appendix`
  archetype (which itself includes another page, obs.test6.p012, from this
  same source deck). Per task boundaries, these are NOT merged across
  archetypes even though the visual "reduced design care" signal is
  effectively identical; the orchestrator may want to note the cross-deck,
  cross-archetype pattern (raw-tool-export as a recurring "reduced care"
  mode across research-methodology and appendix slides in this same source)
  when reviewing both drafts together.

## Source gallery

- src.test6, page 9 (obs.test6.p009) — "Google Form Responses (156
  Respondents)" title + 2x2 grid of 4 native pie charts (age, gender,
  insurance ownership, plan preference).
- src.test6, page 10 (obs.test6.p010) — identical title, continuation grid
  of 3 native pie charts (loss-avoidance preference, purchase intent,
  insurer help-areas), one with a paginated legend.
