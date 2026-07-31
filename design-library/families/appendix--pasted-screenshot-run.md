---
spec_id: spec.appendix.pasted-screenshot-run.001
spec_name: Appendix — Pasted Screenshot Run
slide_archetype: appendix
design_family: pasted-screenshot-run
source_references:
- source_id: src.marketing-amazon-2021
  pages:
  - 9
  - 12
  - 13
  - 14
  note: obs.marketing-amazon-2021.p009 — ~10-tile edge-to-edge collage of real competitor
    ad/social-post screenshots under an "Appendix" kicker + teal takeaway banner.
    obs.marketing-amazon-2021.p012/p013/p014 — a fixed 3-page twin-panel run of survey-tool
    screenshots (overview screen + live questionnaire, Q1-Q14), each page carrying
    an identical dashed navy "Appendix" badge and retaining the survey tool's own
    native pagination footer ("Page N of 6").
- source_id: src.marketing-asian-paints-canvas-round-2
  pages:
  - 11
  - 12
  note: obs.marketing-asian-paints-canvas-round-2.p011 — 2x2 grid of pasted third-party
    (Statista) chart screenshots in orange-bordered frames, each retaining its own
    native typography/footnote, with a repeated blue-star cross-panel annotation.
    obs.marketing-asian-paints-canvas-round-2.p012 — 3-screen sequential Pinterest
    AR-feature mockup, native app UI/icons retained verbatim, on a branded pink background
    panel.
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 14
  note: obs.prod-analytics-winzoboss5-national-2.p014 — 3x2 grid of pasted raw spreadsheet/pivot-table
    screenshots with native heatmap conditional formatting, presented under the deck's
    own FULLY retained indigo/gold chrome (institute+sponsor logos, gold heading)
    -- see the OPEN note below.
confidence: 0.6
status: review-required
visual_summary: 'The page''s dominant content is one or more screenshots authored
  by a tool other than the deck itself -- a competitor ad collage, a research-survey
  instrument, a third-party analytics chart, or a competitor app''s own UI -- inserted
  largely unedited, with the foreign tool''s own font, chrome, pagination, or icon
  system visible. This extends the existing `pasted-asset-dump` family (drafted from
  test-deck placeholders) with 3 new real decks; unlike that spec''s grab-bag of 5
  unrelated sub-treatments, 2 of these 3 new decks anchor their pasted runs with a
  small, consistent "Appendix" badge repeated identically across every page in the
  run, and one member''s chrome retention directly conflicts with the "reduced design
  care" framing this treatment is usually given.

  '
use_cases:
- Reproducing a research instrument (survey tool screens, raw spreadsheet exports)
  verbatim as backup evidence of methodology.
- Documenting competitor advertising or product UI via real screenshots rather than
  a redrawn summary.
- Presenting third-party analytics/report charts (Statista-style) as sourced evidence
  without restyling them to the deck's own chart system.
canvas:
  aspect_ratio: '16:9'
  margins: Variable -- edge-to-edge tiled collages (amazon-2021.p009) versus generously
    bordered, evenly gridded screenshot panels (round-2.p011, winzoboss5.p014).
layout_zones:
- zone_id: zone-badge-or-banner
  position: top-left (small badge), or top-band (banner + kicker)
  approx_size: small to 100% x 10%
  section_id: sec-run-label
- zone_id: zone-pasted-grid
  position: full-canvas body, or 2x2/3x2 grid
  approx_size: ~80-100% width x 70-90% height
  section_id: sec-pasted-content
- zone_id: zone-annotation
  position: adjacent to individual panels
  approx_size: small
  section_id: sec-cross-panel-annotation
reading_flow: 'Badge/kicker or banner first, then left-to-right and top-to-bottom
  across the pasted panels/tiles; where a repeated cross-panel annotation exists (a
  highlight star), it is read as a unifying thread tying otherwise-independent screenshots
  to one subject.

  '
color_palette:
  background: Plain white or the deck's own canvas color; pasted content carries its
    own unrelated source palette in every member.
  badge: Dashed navy rounded-rect (amazon-2021) or gold-on-indigo (winzoboss5) --
    deck-specific, not shared.
typography:
  native_seam: Deck-authored badge/title text is bold and deck-native; embedded screenshot
    text is always the source tool's own plainer font -- a visible typographic seam
    in every member.
iconography: None deck-authored; native UI icons/glyphs appear only inside the pasted
  screenshots themselves (survey radio buttons/sliders, app nav icons, Excel worksheet
  icon).
chart_patterns:
- third-party (Statista-style) bar-chart screenshots retaining native axis/footnote
  typography
- raw spreadsheet/pivot-table screenshots with native conditional-formatting heatmaps
- sequential device-frame app-UI screenshots (competitor product walkthrough)
section_archetypes:
- section_id: sec-run-label
  section_name: Run-anchoring badge or banner
  section_archetype: slide-title
  parent_slide_archetype: appendix
  relative_position: top-left, or top-band
  section_purpose: Marks the page as backup material and, where a multi-page run exists,
    repeats identically across every page in that run so the sequence reads as one
    continuous exhibit.
  expected_content_type: small dashed badge, kicker + banner, or full deck-chrome
    heading
  visual_priority: 2
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - amazon-2021's dashed navy badge repeats pixel-identically across 4 pages (p010,
    p012, p013, p014) spanning both this family and stripped-chrome-workings -- confirming
    the badge is a deck-wide backup-section marker independent of which family a given
    page's dominant content belongs to.
- section_id: sec-pasted-content
  section_name: Pasted external screenshot(s)
  section_archetype: evidence-block
  parent_slide_archetype: appendix
  relative_position: full-canvas body, or grid
  section_purpose: Presents externally-authored visual/data content as backup evidence
    without redesigning it into the deck's own system.
  expected_content_type: screenshot collage (ad tiles), twin research-instrument panels,
    2x2 chart-image grid, or sequential app-UI mockup screens
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - 'Structural variance is high, echoing the existing pasted-asset-dump family''s
    own note: ad-tile collage (amazon-2021.p009), twin-panel document facsimile (amazon-2021.p012-014),
    2x2 imported-chart grid (round-2.p011), sequential app-UI walkthrough (round-2.p012),
    and a 3x2 spreadsheet-screenshot grid (winzoboss5.p014) are 5 distinct sub-shapes
    across only 3 decks.'
- section_id: sec-cross-panel-annotation
  section_name: Repeated cross-panel highlight
  section_archetype: annotation-layer
  parent_slide_archetype: appendix
  relative_position: adjacent to each panel
  section_purpose: Ties otherwise-unrelated pasted screenshots to one comparison subject.
  expected_content_type: small repeated icon (blue star) marking the same entity across
    multiple independent chart images
  visual_priority: 3
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present only in marketing-asian-paints-canvas-round-2.p011 (4x); absent in the
    other members.
block_schemas:
- blk.insight-card.001
- blk.section-header-chip.001
content_fit_rules:
- Fits content whose authoritative form already exists outside the deck (a survey
  tool export, a third-party analytics chart, a competitor's own app UI) where re-authoring
  natively would lose fidelity.
- Supports a fixed multi-page run (badge repeated identically across 3-4 pages) as
  well as a single standalone collage page.
- Tolerates full deck-chrome retention around the pasted grid (winzoboss5.p014) as
  well as a minimal badge-only header (amazon-2021) -- chrome level is not yet a settled
  discriminator within this family; see Synthesis decisions.
replication_rules:
- Preserve the pasted screenshot's native font, chrome, and pagination verbatim --
  do not restyle it into the deck's own system.
- If running a multi-page sequence, repeat the same badge/banner and grid structure
  identically across every page in the run, varying only the embedded content.
- Keep any cross-panel annotation to a single lightweight repeated marker (a star,
  a highlight color) rather than a full interpretive overlay.
flexible_rules:
- Grid structure (single collage, twin-panel, 2x2, 3x2) flexes with the number and
  shape of source screenshots.
- Surrounding deck-chrome level (minimal badge vs. full logo/heading retention) is
  attested at both extremes within this small 3-deck sample and is not yet resolved
  as a family sub-axis -- flagged rather than picked.
anti_patterns:
- Do not redesign or re-skin the pasted content to match the deck's brand system --
  verbatim retention is this family's defining, deliberate signal.
- Do not assume this family always carries reduced deck chrome -- winzoboss5-national-2.p014
  keeps full institute/sponsor branding around its pasted grid, contradicting a chrome-reduction
  assumption.
- Do not treat the 5 structurally distinct sub-shapes documented here as one settled
  layout -- check which shape a target case actually needs before generating.
downstream_generation_notes: 'Generation should treat retrieval of this family as
  a signal to embed the target content as a flattened image/screenshot rather than
  re-author it as editable native shapes -- the opposite generation strategy from
  `branded-evidence-dossier` and `stripped-chrome-workings`. Where a multi-page run
  is needed, repeat the badge/banner structure fixed across all pages.

  '
token_overrides:
  note: No token values should be drawn from this family for shared-token synthesis
    -- the pasted content's palette is foreign to the deck in every member, and even
    the deck-authored badge/banner colors are single-deck-specific accents, not shared
    values.
block_link_basis: section->block resolved from the spec's own prose (resolve_block_links.py);
  the naming evidence is recorded per link in the run log
---

## Visual description

Three decks show the appendix's dominant content arriving as an unedited external
screenshot rather than a native table or chart. marketing-amazon-2021 runs this
twice over: a single collage page (p009) tiling roughly 10 real competitor ad and
social-post screenshots edge-to-edge beneath an "Appendix" kicker and a teal
takeaway banner, and a fixed 3-page twin-panel sequence (p012-p014) reproducing a
survey-authoring tool's own screens -- overview page then live questionnaire,
Q1 through Q14 -- each page carrying an identical dashed-navy "Appendix" badge and
retaining the survey tool's own native footer pagination ("Page 3 of 6"). Its
sibling deck marketing-asian-paints-canvas-round-2 contributes a 2x2 grid of
pasted third-party (Statista) chart images, each keeping its own native
typography/footnote and tied together by a repeated blue-star annotation marking
the same benchmarked competitor across all four panels, plus a second page walking
through a competitor's real app UI screen-by-screen. prod-analytics-winzoboss5-
national-2 contributes a 3x2 grid of raw spreadsheet/pivot-table screenshots with
their own native conditional-formatting heatmaps -- but unlike every other member,
this page keeps the deck's full institute/sponsor chrome (logos, gold heading,
navy background) fully intact around the pasted grid.

## When to use / when not

Use when the backup material's authoritative form already exists outside the deck
(a survey instrument, a competitor's UI, a third-party analytics report) and
preserving that source's own presentation is more valuable than re-authoring it.
Do not use when the content was built natively in the deck's own tool, however
plainly -- see `stripped-chrome-workings` or `branded-evidence-dossier`; do not
use for raw uncaptioned field photography -- see `field-photo-evidence`.

## Section composition

Required: a run-anchoring label (`slide-title`, a small badge or banner, repeated
identically across a multi-page run where one exists) and one or more pasted
external screenshots (`evidence-block`). Optional and rare: a repeated cross-panel
annotation tying screenshots to one comparison subject (present only in 1 of 3
decks).

No single typical order applies across the 5 distinct sub-shapes found; within
each, the order is: badge/banner -> pasted grid/sequence -> optional annotation.

## Synthesis decisions

- **OPEN — chrome-retention level is unresolved within this family.**
  prod-analytics-winzoboss5-national-2.p014 keeps the deck's FULL institute/
  sponsor chrome around its pasted spreadsheet grid, directly contradicting the
  "reduced design care" framing this treatment usually carries (and that the
  existing `pasted-asset-dump` spec assumes throughout). This page is listed here
  AND in `branded-evidence-dossier`'s synthesis notes as a genuine boundary case.
  The orchestrator must decide whether family membership for pasted content is
  keyed to chrome level (in which case this page splits off into a
  "branded-pasted-evidence" sub-variant) or to content-type alone (in which case
  chrome level is simply a flexible dimension here, as currently drafted).
- **OPEN — relationship to the existing `spec.appendix.pasted-asset-dump.001`.**
  That spec (5 decks, 10 observations, all `test*` placeholder sources, confidence
  0.55) already documents "at least 5 structurally distinct sub-treatments" as a
  deliberately broad bucket. This new 3-deck, 7-observation batch adds at least 2
  more distinct sub-shapes (badge-anchored twin-panel survey run;
  cross-panel-annotated chart grid) that were not present in the original set. The
  orchestrator should consider merging both specs' source_references into one
  `pasted-screenshot-run`/`pasted-asset-dump` family rather than maintaining two
  parallel, heavily-overlapping drafts -- this draft does not merge them itself
  per the boundary that cross-source conflicts are orchestrator-only.
- Confidence set to 0.60 (review-required): 3 independent decks avoid the
  single-source cap, but the structural heterogeneity (5 sub-shapes across 7
  observations) and the unresolved chrome-retention question keep this well below
  the "solid" band, consistent with how the analogous existing family was scored.

## Source gallery

- src.marketing-amazon-2021, page 9 — ~10-tile competitor ad-screenshot collage, teal takeaway banner.
- src.marketing-amazon-2021, pages 12-14 — 3-page twin-panel survey-instrument screenshot run, identical badge, native pagination retained.
- src.marketing-asian-paints-canvas-round-2, page 11 — 2x2 pasted Statista chart-screenshot grid, cross-panel star annotation.
- src.marketing-asian-paints-canvas-round-2, page 12 — sequential 3-screen competitor app-UI walkthrough (Pinterest AR feature).
- src.prod-analytics-winzoboss5-national-2, page 14 — 3x2 pasted spreadsheet/pivot-table screenshot grid, full deck chrome retained (see OPEN note).
