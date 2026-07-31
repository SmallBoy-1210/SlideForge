# Section Archetype Taxonomy — v1

Canonical vocabulary of intra-slide section purposes (PRD Level 3). A section archetype is a
**purpose**, not a visual style: the same archetype can look different across design families.
Section archetypes are reusable across many slide archetypes and are retrievable independently
of full-slide designs (FR-5A).

**Rules**
- IDs are kebab-case and stable. Classifiers may propose `candidate:<slug>`; only the
  orchestrator promotes.
- Every major visual zone of a slide gets exactly one section archetype. Decorative-only
  elements attach to the nearest section rather than becoming their own.
- Each entry: purpose · signals · typical content · common block schemas (filled during learning).

---

## Header / message layer

### slide-title
The slide's title or kicker line. Signals: top position, largest text short of a banner.

### key-message-banner
Full-width action-title stating the slide's single takeaway (consulting "so-what" line).
Signals: complete sentence with a claim, spans the top, often on accent background.

### executive-takeaway
Condensed conclusion or "bottom line" distinct from the title — often boxed or placed at the
bottom. Signals: "Key takeaway", summary phrasing, visual emphasis.

### deck-navigation-tab
Progress markers/section tabs showing where the slide sits in the deck. Signals: repeated
strip of section names with one highlighted, page numbers.

## Argument layer

### supporting-rationale
Prose/bullets explaining *why* the message holds. Signals: reason lists tied to a claim.

### evidence-block
Data or facts backing a claim: mini-table, sourced figures, research findings. Signals:
numbers with sources, "as per" citations.

### insight-card
Self-contained boxed insight (icon + heading + 1-2 lines), usually in repeated groups.
Signals: card borders/fills, parallel grid of 2-4.

### stat-cluster
Group of big numbers with labels (KPI trio, market figures). Signals: oversized numerals,
small captions.

### chart-zone
Region dedicated to a chart/graph. Signals: axes, bars/lines/pies. Chart *type* is recorded
in `chart_patterns`, not as a separate archetype.

### annotation-layer
Callouts, arrows, highlight circles layered onto a chart/image. Signals: pointer lines,
emphasis marks tied to another section.

### framework-diagram-zone
Consulting framework visuals: 2x2s, funnels, pyramids, Venn, flywheels, issue trees.
Signals: labeled geometric structure encoding relationships.

## Plan / time layer

### timeline-band
Horizontal (or vertical) time axis with markers. Signals: dates/quarters along an axis.

### phase-row
Discrete labeled stages in sequence (Phase 1/2/3, Horizon 1/2/3). Signals: chevrons or
adjacent blocks with stage names + descriptions.

### workstream-lane
Swimlane rows grouping activities by track/team across time. Signals: lane labels on the left,
bars/items within lanes.

### implementation-step
One numbered/ordered step block in a how-to sequence. Signals: step numbers, sequential
connectors.

### milestone-row
Key checkpoints with dates/criteria, often diamonds on a band. Signals: milestone markers.

### owner-responsibility-box
Who owns what: role/team tags attached to activities. Signals: names/roles next to tasks, RACI cells.

### dependency-note
Prerequisites or cross-links between activities. Signals: "requires", "after", connector notes.

## Decision layer

### recommendation-panel
The boxed statement of the recommended action itself. Signals: emphasized container with an
imperative or chosen option.

### option-column
One option/alternative presented as a column/card in a comparison set. Signals: parallel
columns each describing an alternative.

### comparison-criterion-row
A criterion row cutting across options (price, feasibility...). Signals: row labels on the
left of a matrix, scores/checks per option.

### risk-mitigation-box
Risk/caveat unit, usually paired with a mitigation but valid without one (a challenges/caveats
list is the mitigation-less variant). Signals: two-part risk→mitigation boxes, risk-matrix
cells, or bulleted challenge/caveat lists. *Definition broadened 2026-07-15 by orchestrator to
absorb `candidate:challenges-callout` (test2 p6, single occurrence).*

### next-step-callout
Forward-pointing action prompt ("Next steps", CTA). Signals: bottom placement, arrow motifs,
imperative list.

## Identity / periphery layer

### persona-card
Profile unit for a person/segment/team member: photo or avatar + attributes. Signals:
portrait + name + descriptors.

### quote-block
Verbatim quotation with attribution. Signals: quote marks, italic voice, attribution line.

### logo-strip
Row/zone of logos (company, competition, partners). Signals: aligned logo images.

### assumption-note
Explicit assumptions behind numbers/claims. Signals: "assuming", "basis", small text near math.

### source-footnote-strip
Sources, footnotes, disclaimers at the slide's bottom edge. Signals: tiny text, "Source:".

## Promoted from candidates (2026-07-15, orchestrator)

### reference-list
Body zone listing sources: numbered citations, bibliographies, or link directories. Distinct
from `source-footnote-strip` (tiny bottom-edge text) — this is the slide's main content.
Signals: "Source"/"References"/"Click on the link" headings, lists of URLs or citations.
*From `candidate:reference-list` (test3 p5) and `candidate:reference-link-list` (test9 p9).*

### product-mockup
Device or app-UI mockup zone: phone/laptop frames with screenshots, often annotated with
feature callouts or screen-flow arrows. Signals: device frames, UI chrome, callout lines.
*From `candidate:product-mockup` (test7 p2; same pattern in test9 pp3/5/7 screen flows).*

### hero-visual
Large decorative or thematic hero image/illustration zone that sets tone rather than carrying
data — cover art, icon collages, hero product/scene photography. Signals: image-dominant zone
with no labels/data; usually on title or divider slides.
*From `candidate:hero-illustration` (test7 p1; similar hero imagery on test3 p1).*

### team-attribution
Plain-text team/author/institution attribution: names + college/company line, no portraits
(with portraits it is `persona-card`). Signals: name lists near slide edges on title slides.
*From `candidate:team-attribution` (test7 p1).*

### annex-reference-tag
Small cross-reference link/tag pointing to backup material elsewhere in the deck ("see
Annexure 3"), typically a corner placement in italic or hyperlink styling. Distinct from
`deck-navigation-tab` (no multi-item progress strip) and from `source-footnote-strip` (points
inward to deck slides, not outward to sources).
*From `candidate:annex-cross-reference-tag` (test6 pp2-4, three consistent occurrences).*

---

## Linkage model

- Slide-archetype specs record which section archetypes are **required vs optional** and their
  **common orderings** (FR-4B), learned from observations — the taxonomy carries only priors.
- Each section entry links to **block schemas** (`blk.*`) that concretely implement it in a
  given family; the same archetype maps to different blocks in different families.
- Retrieval can match at section level for composition when full-slide matches are weak.
