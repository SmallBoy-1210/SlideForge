---
spec_id: spec.appendix.stripped-chrome-workings.001
spec_name: Appendix — Stripped-Chrome Native Workings
slide_archetype: appendix
design_family: stripped-chrome-workings
source_references:
- source_id: src.marketing-airtelicreate
  pages:
  - 11
  note: obs.marketing-airtelicreate.p011 — "APPENDIX-I (Survey Results, Conversion
    Framework)"; deck-navigation strip and both Airtel/IIM corner logos dropped (only
    the competition logo remains); single black-ruled frame holding native scoring/segmentation
    tables.
- source_id: src.marketing-amazon-2021
  pages:
  - 10
  note: obs.marketing-amazon-2021.p010 — dashed navy rounded "Appendix" badge (not
    a full banner) over a plain black-gridline phase-banded budget table; explicit
    family_hint calling this a design-polish drop versus the deck's other pages.
- source_id: src.marketing-asian-paints-canvas-2020
  pages:
  - 8
  note: obs.marketing-asian-paints-canvas-2020.p008 — "APPENDIX Financials" title
    (carrying a known title-overlap rendering glitch) over dense small-font tables,
    a market-size derivation box, and survey charts; explicit reduced-design-care
    family_hint.
- source_id: src.marketing-colgate-transcend-2025
  pages:
  - 10
  note: obs.marketing-colgate-transcend-2025.p010 — red "APPENDIX" banner retained,
    but body content is uncaptioned market-research photos, a dashed reference-list
    box, and plain bullet findings -- text/photo register, not data-table-dense.
- source_id: src.marketing-drl-ac-dc
  pages:
  - 12
  note: obs.marketing-drl-ac-dc.p012 — small "APPENDIX I" kicker + headline, twin
    purple-bordered assumption/rationale panels reusing the deck's card style, a purple-header
    sensitivity table with a red-outlined emphasis row.
- source_id: src.others-mv-cityspace
  pages:
  - 13
  note: obs.others-mv-cityspace.p013 — plain unstyled bulleted reference list (no
    card borders/icons, unlike the rest of the deck) beside an India choropleth map
    and a state-level bar chart; explicit reduced-design-care family_hint.
- source_id: src.strategy-asian-paints-chain-reaction-submission-1
  pages:
  - 4
  note: obs.strategy-asian-paints-chain-reaction-submission-1.p004 — plain "Appendix"
    title, single orange-bordered container (simpler than the main body's multi-box
    grid) holding a bibliography/primary-research list plus one field photo.
- source_id: src.strategy-asianpaintschainreaction
  pages:
  - 10
  - 11
  note: 'obs.strategy-asianpaintschainreaction.p010/p011 — progressive chrome strip
    documented within one deck: p010 drops the gradient banner but keeps functional
    purple table headers; p011 drops every trace of deck chrome (no tick strip, no
    logo, no gear strip) while p010 still keeps it.'
- source_id: src.strategy-binance
  pages:
  - 11
  - 12
  - 13
  note: obs.strategy-binance.p011/p012/p013 — bare single-word "Appendix" title, no
    deck-navigation strip, no gold/mint content palette; native pie/bar/radar charts
    and qualitative-research text inside a uniform dashed-border box convention.
- source_id: src.strategy-ey-quest
  pages:
  - 14
  - 15
  note: obs.strategy-ey-quest.p014/p015 — no page-specific title text at all, only
    the persistent wordmark+logo header band; blue-header/blue-total-row cost and
    revenue tables reused verbatim from the deck's own financial-projection slide,
    plus native waterfall/trend charts.
- source_id: src.strategy-lucknownawabs-iimlucknow-cr22-2
  pages:
  - 4
  note: obs.strategy-lucknownawabs-iimlucknow-cr22-2.p004 — plain "Appendix" title,
    single competition-logo lockup retained, tan-bordered reference/primary- research
    list plus one field photo.
- source_id: src.strategy-sunpharma
  pages:
  - 12
  - 13
  - 14
  note: obs.strategy-sunpharma.p012/p013/p014 — plain "Appendix N" label, first pages
    in the deck with zero icons; dense financial-build tables, a 3-product showcase,
    and native bar/donut research charts, all icon-free.
- source_id: src.strategy-tatasteel
  pages:
  - 8
  - 9
  - 10
  - 11
  - 12
  note: obs.strategy-tatasteel.p008-p012 — "ANNEXURES" purple title bar retained,
    but the main body's dashed-border/chevron-nav infographic chrome is dropped entirely;
    plain native tables (interview evidence, LinkedIn profile grid, segment-comparison
    matrix, roadmap table, risk register).
confidence: 0.83
status: usable
visual_summary: 'A plain, reduced, or partially-functional title -- ranging from a
  small kicker badge to a retained-but-unadorned banner bar -- sits over natively-authored
  backup content (tables, lists, charts, photos) from which the deck''s own decorative
  chrome (dashed borders, icon sets, chevron/nav strips, gradient banners, illustration)
  has been dropped, either partially or completely. Unlike `branded-evidence-dossier`,
  chrome retention here is deliberately reduced -- the archetype''s textbook "reduced
  design care" signal -- and at least one deck (strategy-asianpaintschainreaction)
  documents this stripping happening progressively, page by page, within its own appendix
  run.

  '
use_cases:
- Presenting granular financial workings, research charts, or reference lists as backup
  material while visibly signaling 'this is unpolished reference detail, not a designed
  argument slide'.
- Decks that want every appendix page legible and attributable (a topic label, a retained
  functional table-header color) without paying for the main body's full decorative
  system.
- Multi-page backup runs where chrome strips further with each successive page, tracking
  increasing distance from the deck's core narrative.
canvas:
  aspect_ratio: '16:9'
  margins: Loose and inconsistent -- ranges from generous unused whitespace (single-table
    pages) to edge-to-edge dense tables with minimal padding.
layout_zones:
- zone_id: zone-plain-title
  position: top-band, or top-left/top-center
  approx_size: small to 100% x 8-10%
  section_id: sec-plain-title
- zone_id: zone-retained-logo
  position: top-left, or top-right corner
  approx_size: small, corner-anchored
  section_id: sec-retained-logo
- zone_id: zone-native-content
  position: center, full-bleed, left-column/right-column split
  approx_size: ~70-100% width x 70-90% height
  section_id: sec-plain-evidence
- zone_id: zone-reference-list
  position: left-half, or left two-thirds
  approx_size: ~45-65% width
  section_id: sec-reference-list
reading_flow: Reduced title read first and quickly, then straight into the native
  backup content, which carries the page; any retained logo and the reference list
  are terminal and low-priority.
color_palette:
  title_text: Plain black, dark navy, or a single retained brand color (purple, teal)
    with no fill/banner behind it in most members.
  functional_accents: Header-row/total-row colors (purple, green, navy, gold, peach)
    are usually the ONE color retained from the deck's main system, reserved for structural
    table legibility rather than decoration.
typography:
  title: Plain bold sans-serif, often visibly smaller or lower-weight than the deck's
    own body-slide titles.
  body: Regular-weight table/list text; icons and illustration are dropped in the
    large majority of members.
iconography: Absent in most members (explicit 'first page with zero icons' family_hints
  in 2 decks); where present, purely functional (a single Excel-file icon, a chemical-structure
  glyph) rather than the deck's own icon set.
chart_patterns:
- plain gridline data tables with a single retained functional header color
- native pie / bar / radar / donut charts in the deck's data-viz palette, without
  the deck's decorative icon system
- choropleth/state-level maps paired with a plain bulleted reference list
section_archetypes:
- section_id: sec-plain-title
  section_name: Reduced-chrome appendix label
  section_archetype: slide-title
  parent_slide_archetype: appendix
  relative_position: top-band, or top-left/top-center
  section_purpose: Marks the page as backup material with visibly less design investment
    than the deck's body-slide titles.
  expected_content_type: small badge/kicker, a plain bold word, or a retained-but-unadorned
    title bar
  visual_priority: 3
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - 'Ranges from total chrome absence (strategy-asianpaintschainreaction.p011: no
    title styling at all) through a retained functional bar (strategy-tatasteel''s
    purple ANNEXURES band, marketing-colgate-transcend-2025''s red banner) to a small
    fixed corner badge (marketing-amazon-2021.p010) -- all count as ''reduced'' relative
    to that same deck''s own body-slide title chrome, which is the comparison basis
    for this family, not an absolute chrome-free threshold.'
  - strategy-ey-quest.p014/p015 have NO page-specific title text at all, only the
    persistent logo/wordmark header -- the most reduced form in this sample; kept
    required because a labeling element (even if just deck-wide chrome) is present
    on all 13 sampled decks.
- section_id: sec-retained-logo
  section_name: Surviving brand/competition logo
  section_archetype: logo-strip
  parent_slide_archetype: appendix
  relative_position: top-left, or top-right corner
  section_purpose: The one piece of brand chrome that survives the register drop --
    keeps the page attributable without the fuller banner treatment.
  expected_content_type: single small logo mark, fixed corner
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - Present in about half of members (airtelicreate, lucknownawabs, chain-reaction-submission-1,
    tatasteel); fully absent in others (asianpaintschainreaction.p011, sunpharma,
    binance, ey-quest).
- section_id: sec-plain-evidence
  section_name: Reduced-chrome native evidence zone
  section_archetype: evidence-block
  parent_slide_archetype: appendix
  relative_position: center, full-bleed, or column split
  section_purpose: Carries the actual backup data/analysis (tables, charts, photos,
    framework panels) with the deck's decorative system removed.
  expected_content_type: plain gridline data table, native chart without decorative
    icons, twin bordered text panels, or documentary photo(s)
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Content type flexes as widely as in branded-evidence-dossier (tables, charts,
    photos, reference lists) -- the defining trait here is the ABSENCE of the deck's
    decorative system around that content, not the content type itself.
- section_id: sec-reference-list
  section_name: Bibliography / primary-research source list
  section_archetype: reference-list
  parent_slide_archetype: appendix
  relative_position: left-half, or left two-thirds
  section_purpose: Documents external sources and/or primary-research methodology
    underpinning claims made in the main deck.
  expected_content_type: bulleted hyperlinked citations, sometimes with an appended
    primary-research methodology note
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  section_specific_rules:
  - 'Present in 4 of 13 decks (mv-cityspace, chain-reaction-submission-1, lucknownawabs,
    tatasteel.p008) always paired with at least one photo or chart, never standing
    entirely alone -- see Synthesis decisions re: the existing plain-text-reference
    family.'
block_schemas:
- blk.section-header-chip.001
- blk.dual-logo-header.001
content_fit_rules:
- Fits backup material (tables, charts, reference lists, photos) for decks that deliberately
  signal a design-care drop on appendix pages, whether partial (a functional header
  color survives) or total (zero chrome).
- Tolerates 1-2 reduced-chrome evidence zones per page plus an optional reference-list
  panel; content composition flexes with the underlying backup material.
- Works whether the register drop is constant across the whole appendix run or progresses
  page-by-page toward zero chrome (as documented within strategy-asianpaintschainreaction).
replication_rules:
- Drop the deck's decorative chrome (dashed borders, icon system, chevron/nav strips,
  illustration) on the title and surrounding frame, even if a single functional color
  (a table header fill) survives for legibility.
- Keep the title element, however minimal, rather than removing it entirely -- all
  13 sampled decks retain at least a badge, kicker, or persistent header band.
- Preserve whatever native evidence content the backup material calls for as editable
  shapes/tables/charts -- do not paste flattened screenshots as the dominant content
  (that belongs to pasted-screenshot-run).
flexible_rules:
- Degree of chrome reduction (partial vs. total) is a genuine spectrum across this
  family, not a fixed target -- both a retained functional banner color and a total
  chrome wipe are attested, sometimes within the same deck's own appendix run.
- A surviving corner logo may or may not be present; both are common.
- Content zone composition (table vs. chart vs. reference list vs. photo) flexes entirely
  with the backup material.
anti_patterns:
- Do not add back the deck's decorative dashed-border/icon/chevron-nav system to 'improve'
  these pages -- the register drop is the family's deliberate, defining signal, confirmed
  across 13 independent decks.
- Do not treat this family as identical to branded-evidence-dossier just because both
  carry native evidence content -- chrome retention level is the discriminating axis
  between the two, per the task's explicit framing of chrome-stripping as a family
  axis, not noise.
- Do not assume reference-list content stands alone on these pages -- in every sampled
  instance it is paired with at least one chart or photo, contradicting a 'pure bibliography'
  reading.
downstream_generation_notes: 'Generation targeting this family should start from the
  target deck''s body-slide title treatment and deliberately simplify it (drop borders/icons/nav
  elements, optionally keep one functional header color) rather than inventing a new
  ''appendix skin'' from scratch. If a target deck''s appendix run needs to feel progressively
  more backup-like across several pages, this family supports a page-over-page chrome
  reduction, per the asianpaintschainreaction precedent.

  '
token_overrides:
  note: The one surviving functional color per member (purple/green/navy/gold/peach
    header fills) is deck-specific and should be scored as a family-level override
    tied to that deck's main table/chart palette, never promoted to a shared token.
---

## Visual description

Thirteen decks show the same underlying move: the deck's own decorative system --
dashed card borders, chevron navigation strips, icon sets, gradient title banners,
illustration -- is dropped from the appendix pages, leaving either a bare title
(sometimes just a small corner badge, sometimes no page-specific title text at
all) or a title that keeps one functional color (a table-header fill) but none of
the surrounding decoration. Beneath that reduced header, the content itself is
still natively authored: dense multi-column tables (sunpharma, tatasteel, tvs-style
percentage builds), native charts (binance's pie/bar/radar research page, colgate's
absent-of-charts photo+bullet register), twin bordered rationale/assumption panels
(drl-ac-dc), or a bibliography/reference list paired with a documentary field photo
(chain-reaction-submission-1, lucknownawabs, mv-cityspace, tatasteel.p008).
strategy-asianpaintschainreaction is the clearest single-deck proof that this is a
genuine spectrum rather than one fixed look: its own p010 still keeps functional
purple table headers under a dropped gradient banner, while p011 -- two pages
later in the same appendix run -- drops every trace of deck chrome including the
tick strip, logo, and gear strip that p010 still carries.

## When to use / when not

Use when a deck wants its appendix pages to visibly read as reduced-formality
backup material -- whether by dropping decoration entirely or by keeping just
enough functional color to stay legible -- and the content itself (table, chart,
reference list, photo) is still built natively rather than pasted from an outside
tool. Do not use when the title banner and logo chrome are held fully constant
with the deck's body slides -- see `branded-evidence-dossier`; do not use when the
dominant content is a pasted external screenshot -- see `pasted-screenshot-run`;
do not use for raw uncaptioned field photography with no data content -- see
`field-photo-evidence`.

## Section composition

Required across all 13 members: a reduced-chrome title element (`slide-title`,
ranging from a bare word to a small badge to a functional-but-undecorated bar) and
at least one native evidence zone (`evidence-block`). Optional: a surviving corner
logo (present in ~half the decks) and a reference-list panel (present in 4 of 13
decks, always paired with a photo or chart, never standing alone).

Typical order: reduced title -> primary evidence zone (table/chart/reference list)
-> optional photo or companion panel.

## Synthesis decisions

- **OPEN — degree-of-stripping is a spectrum, confirmed within a single deck.**
  strategy-asianpaintschainreaction's own p010 (functional purple headers retained,
  banner dropped) versus p011 (zero chrome at all) two pages later shows this is
  not incidental variance but a real, possibly deliberate, progressive register
  shift. Both readings are kept as equally typical of this family rather than
  picking one as the "true" stripped-chrome look; the orchestrator may want a
  finer-grained partial-strip vs. total-strip split once more corroborating
  within-deck sequences are found.
- **OPEN — strategy-tatasteel's own extraction requests a synthesis-time policy
  rule.** Its p011/p012 rationale explicitly flags: "p008-p012's appendix-vs-
  content-archetype primary/secondary assignment needs a synthesis-time rule" --
  i.e. whether a backup page with a strong content-specific pattern (roadmap,
  risk-mitigation, comparison) under reduced appendix chrome should keep `appendix`
  primary (as done here, consistent with the rest of its own run) or flip to the
  content-specific archetype with an appendix secondary/quality-flag. This is the
  same underlying question raised more sharply by the `degraded-post-divider-
  backup` family (strategy-renew-relead-8-0) and should be resolved once, by the
  orchestrator, for both cases rather than independently per deck.
- **OPEN — does new evidence undercut the existing `plain-text-reference`
  family?** That existing spec (test4/test5/test9, 3 single-topic reference-only
  pages, confidence 0.62) treats a bare reference/index list as its own family. In
  this new 13-deck batch, every reference-list instance is paired with a photo or
  chart on the same page (chain-reaction-submission-1, lucknownawabs, mv-cityspace,
  tatasteel.p008) -- no new "reference list and nothing else" page was found. This
  is not proof `plain-text-reference` is wrong, but it is a data point the
  orchestrator should weigh: reference lists may typically co-occur with other
  evidence rather than standing alone as their own treatment.
- Confidence (0.83, usable): mean of 23 contributing observation confidences is
  approximately 0.86; held at 0.83 rather than higher given the genuine
  degree-of-stripping spread and the two open policy questions above, but
  supported by the largest deck count (13) of any family drafted for this
  archetype.

## Source gallery

- src.marketing-airtelicreate, page 11 — "APPENDIX-I" scoring/segmentation tables, deck-nav strip and 2 of 3 corner logos dropped.
- src.marketing-amazon-2021, page 10 — dashed badge, plain gridline phase-banded budget table.
- src.marketing-asian-paints-canvas-2020, page 8 — "APPENDIX Financials", dense small-font tables + survey charts.
- src.marketing-colgate-transcend-2025, page 10 — red banner retained, photo+reference+bullet register.
- src.marketing-drl-ac-dc, page 12 — small kicker, twin purple-bordered panels + sensitivity table.
- src.others-mv-cityspace, page 13 — plain reference list + choropleth map + bar chart.
- src.strategy-asian-paints-chain-reaction-submission-1, page 4 — plain title, single-container bibliography + field photo.
- src.strategy-asianpaintschainreaction, pages 10-11 — progressive chrome strip within one deck's appendix run.
- src.strategy-binance, pages 11-13 — bare "Appendix" title, dashed-border chart/text boxes, no nav strip/palette.
- src.strategy-ey-quest, pages 14-15 — no page-title text, blue-header financial tables + native waterfall/trend charts.
- src.strategy-lucknownawabs-iimlucknow-cr22-2, page 4 — plain title, tan-bordered reference list + field photo.
- src.strategy-sunpharma, pages 12-14 — plain "Appendix N" label, icon-free financial-build tables + research charts.
- src.strategy-tatasteel, pages 8-12 — "ANNEXURES" bar retained, main-body infographic chrome dropped across 5 consecutive pages.
