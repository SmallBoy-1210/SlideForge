---
spec_id: spec.appendix.degraded-post-divider-backup.001
spec_name: "Appendix — Degraded Post-Divider Backup (THIN, OPEN POLICY QUESTION)"
slide_archetype: appendix
design_family: degraded-post-divider-backup
source_references:
  - source_id: src.strategy-renew-relead-8-0
    pages: [16, 17, 18, 19, 22, 23]
    note: >-
      obs.strategy-renew-relead-8-0.p016 (Industry Connect mentor directory,
      classified appendix 0.65 over pass-1's team-intro 0.92) — p017 (Hysata
      electrolyser diagram + wind-farm stock photo, appendix 0.70 over pass-1's
      solution-overview 0.85) — p018 (Gulf-of-Khambhat site-selection screenshots,
      appendix 0.72 over pass-1's diagnosis 0.82) — p019 (hydrogen-demand pasted
      report charts, appendix 0.72 over pass-1's market-sizing 0.92) — p022
      (Ankura JV-framework jigsaw, appendix 0.78 over pass-1's comparison 0.65) —
      p023 (ReNew investor-relations fact-sheet maps/KPIs, appendix 0.75 over
      pass-1's kpi-dashboard). All 6 pages follow the deck's own "Appendix"
      section-divider (p015) and share zero deck chrome (no green/teal system, no
      chip headers, no logo) -- the single deck (single source) supplying every
      member of this family.
confidence: 0.58
status: review-required
visual_summary: >
  Six consecutive pages immediately following this deck's own "Appendix" section
  divider carry ZERO of the deck's established green/teal visual system -- no
  chip headers, no logo, no brand color -- while their CONTENT independently and
  cleanly matches a specific, different slide archetype each time (team-intro,
  solution-overview, diagnosis, market-sizing, an unclassified due-diligence
  reference page, and kpi-dashboard). Every one of the 6 records was classified
  appendix as primary specifically BECAUSE of its reduced register and its
  position right after the divider, with the content-shape archetype recorded as
  secondary -- the reverse of the more common pattern where content shape decides
  primary and appendix (if anything) is secondary. This is the batch the task
  brief explicitly flags: whether "appendix" should mean POSITION (anything after
  the divider, regardless of content) or CONTENT (only pages whose content itself
  is generic backup detail) is an open owner ruling, not something this draft
  resolves.
use_cases:
  - "PROVISIONAL, PENDING RULING: marking an entire post-divider block of a deck as backup material by position, even when individual pages' content would otherwise read as team-intro, solution-overview, diagnosis, market-sizing, or kpi-dashboard slides."
canvas:
  aspect_ratio: "16:9 widescreen"
  margins: "Loose, ad-hoc, and inconsistent page to page -- no shared grid across the 6 members."
layout_zones:
  - zone_id: zone-plain-heading
    position: "top-left, or top-right"
    approx_size: "small"
    section_id: sec-bare-heading
  - zone_id: zone-mixed-content
    position: "full-canvas body, composition varies entirely by page"
    approx_size: "~90-100% width x 80-90% height"
    section_id: sec-content-shape-zone
reading_flow: >
  No single reading flow applies -- each page's flow follows its own
  content-specific archetype (persona directory, technology-diagram + rationale,
  map + stat evidence, chart pair, framework + checklist, or map + KPI stack).
color_palette:
  background: "Plain white, zero deck-brand color anywhere on any of the 6 pages."
  foreign_accents: "Third-party source colors bleed through where content is pasted (Hysata vendor green, Ankura teal, ReNew navy) -- none are this deck's own tokens."
typography:
  heading: "Plain black, often italic, much smaller/lower-weight than the deck's own green slide-title/key-message-banner treatment used everywhere else in the deck."
iconography: "None deck-authored on any of the 6 pages."
chart_patterns:
  - "third-party technical diagrams (Hysata electrolyser cutaway)"
  - "pasted satellite/heatmap screenshots (Gulf of Khambhat siting evidence)"
  - "native and pasted market-sizing charts (global + India hydrogen demand)"
  - "a copyrighted third-party jigsaw framework (Ankura JV-terms)"
  - "investor-relations-style maps + KPI stat column (ReNew fact sheet)"
section_archetypes:
  - section_id: sec-bare-heading
    section_name: "Zero-chrome page heading"
    section_archetype: slide-title
    parent_slide_archetype: appendix
    relative_position: "top-left, or top-right"
    section_purpose: "Names the specific backup topic with none of the deck's own visual system attached."
    expected_content_type: "small plain black (often italic) headline, no fill/border/color"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
    section_specific_rules:
      - "Total absence of the deck's green/teal chrome, chip headers, or logo lockup is, across all 6 members, the single strongest and most consistently cited reason for classifying these pages appendix over their content-specific alternative -- a register/position judgment, not a content judgment."
  - section_id: sec-content-shape-zone
    section_name: "Content-specific evidence zone (archetype varies per page)"
    section_archetype: evidence-block
    parent_slide_archetype: appendix
    relative_position: "full-canvas body"
    section_purpose: "Carries whatever the page's own independently-legible content is -- a persona directory, a technology diagram, siting-evidence maps, market-sizing charts, a reference framework, or a KPI/map dashboard."
    expected_content_type: "varies completely per page -- see the 6 distinct secondary archetypes in source_references"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Every one of the 6 members' own extraction records a clean, independently-classifiable content-specific secondary archetype (team-intro, solution-overview, diagnosis, market-sizing, none/reference, kpi-dashboard) -- this is not hybrid or ambiguous content, only an ambiguous PRIMARY-ARCHETYPE CALL given that content sits in reduced-chrome, post-divider position."
block_schemas:
  - "blk.pin-marker-map.001"
content_fit_rules:
  - "PROVISIONAL -- do not use this family as a generation target until the position-vs-content ruling below is resolved; its 'fit' is presently defined by DECK POSITION (after an appendix divider) rather than any stable visual or content signal."
replication_rules:
  - "PROVISIONAL: drop all deck-brand chrome (color, chip headers, logo) on any page placed after an explicit appendix/section divider, regardless of that page's own content type."
flexible_rules:
  - "Content-specific archetype is fully open per page -- this family carries no content constraint at all, only a position + zero-chrome constraint."
anti_patterns:
  - "Do not generate against this family until the orchestrator rules on the position-vs-content question below -- doing so risks silently reclassifying content-clear pages (team intros, solution overviews, market-sizing) as generic 'appendix' whenever they happen to sit after a divider."
downstream_generation_notes: >
  Do not use for generation. This draft exists to surface the open ruling
  requested in the task brief, not to serve as a usable design target.
token_overrides:
  note: >
    None of the pasted third-party colors (Hysata green, Ankura teal, ReNew navy)
    should be read as this deck's own tokens; they are foreign source material,
    consistent with the deck's own appendix pages carrying zero native chrome.
---

## Visual description

Immediately after this deck's own "Appendix" section-divider slide (p015), six
consecutive pages drop every trace of the deck's established green/teal visual
system -- no chip headers, no logo, no brand accent color -- while each page's
own content independently and cleanly reads as a specific, different slide
archetype: p016 is an unstyled directory of 4 external industry mentors (photo +
role + LinkedIn URL), a textbook team-intro/persona-card shape; p017 explains a
named third-party electrolyser technology via a vendor diagram plus a stock photo,
a textbook solution-overview shape; p018 argues a site-selection case via pasted
satellite/heatmap screenshots and industry-cluster maps, a textbook diagnosis
shape; p019 quantifies global and India-specific hydrogen demand via pasted and
native market-research charts, a textbook market-sizing shape; p022 reproduces a
copyrighted third-party jigsaw framework of JV-negotiation terms plus a
due-diligence question bank with no canonical section-archetype fit at all; and
p023 presents ReNew's own investor-relations-style portfolio maps and a KPI stat
column, a textbook kpi-dashboard shape apparently lifted from the client's real
collateral. In every case, the page's own extraction record classified it
appendix as PRIMARY specifically because of its reduced register and its position
right after the divider -- not because its content itself reads as generic backup
material.

## When to use / when not

**Do not use for generation until the orchestrator rules on the question below.**
This draft exists to make the disagreement visible, not to recommend a design.

## Section composition

Required across all 6 members: a zero-chrome heading (`slide-title`) and a
content-specific evidence zone whose archetype-fit is otherwise unambiguous
per-page but whose primary-vs-secondary ranking is the entire open question.

No stable typical order applies; each page's internal order follows its own
content-specific archetype.

## Synthesis decisions

- **THE decisive OPEN CONFLICT for this archetype, exactly as flagged in the
  task brief: does "appendix" mean POSITION or CONTENT?** All 6 members were
  classified appendix-primary by an agent applying a position/register rule
  ("everything visually degraded and placed after an appendix divider is
  appendix"), overriding each page's own independently-legible content-specific
  archetype (recorded as secondary in every case). An equally defensible
  alternative reading -- not applied by the classifying agent but visible in
  every one of pass-1's original calls, which this batch's sonnet-pass2 records
  explicitly overrode -- is that these pages should keep their CONTENT-SPECIFIC
  primary archetype (team-intro, solution-overview, diagnosis, market-sizing,
  kpi-dashboard) with `appendix` recorded only as a secondary archetype or a
  quality flag, since none of the taxonomy's discriminating signals for those
  archetypes are actually absent -- only the deck's decorative chrome is. Both
  readings are recorded here; NEITHER is resolved by this draft, per the explicit
  instruction that this ruling is pending and must not be pre-empted.
- **Single-source thinness compounds the conflict.** All 6 observations come
  from one deck (strategy-renew-relead-8-0); there is no second deck in the
  84-record set exhibiting the same "reduced register overrides independently-
  legible content" pattern this cleanly, though strategy-tatasteel's own p011/p012
  extraction raises a related (milder) version of the same question -- see the
  OPEN note in `appendix--stripped-chrome-workings.md`. If the orchestrator rules
  "position wins," this family should be merged into `stripped-chrome-workings`
  as its most extreme sub-case (zero chrome AND content-archetype override) rather
  than kept separate. If the orchestrator rules "content wins," all 6
  observations should be reclassified out of the appendix archetype entirely and
  this draft file should be deleted rather than promoted.
- Confidence set to 0.58 (review-required, single-source-capped per the rubric
  regardless of the mean of the 6 contributing confidences, which is
  approximately 0.72): the cap reflects both the single-deck evidence base and
  the unresolved policy question, which makes any confidence score for "how well
  this family will generalize" inherently provisional.

## Source gallery

- src.strategy-renew-relead-8-0, page 16 — Industry Connect mentor directory (4 unstyled persona cards).
- src.strategy-renew-relead-8-0, page 17 — Hysata electrolyser diagram + offshore wind-farm stock photo.
- src.strategy-renew-relead-8-0, page 18 — Gulf-of-Khambhat site-selection screenshots + industry-cluster maps.
- src.strategy-renew-relead-8-0, page 19 — global + India hydrogen-demand market-sizing charts (pasted report style).
- src.strategy-renew-relead-8-0, page 22 — Ankura copyrighted JV-terms jigsaw + due-diligence question bank.
- src.strategy-renew-relead-8-0, page 23 — ReNew investor-relations-style portfolio maps + KPI stat column.
