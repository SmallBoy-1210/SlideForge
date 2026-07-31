# Slide Archetype Taxonomy — v1

Canonical vocabulary of slide-level purposes. Used by classifiers (as the rubric), by the
design library (folder names under `design-library/archetypes/`), and by retrieval.

**Rules**
- IDs are kebab-case and stable once published; renames require an orchestrator decision.
- Classifiers must pick exactly one primary archetype per slide (plus an optional
  `secondary_archetype` for hybrids) and may propose `candidate:<slug>` for unlisted purposes.
- Only the orchestrator promotes candidates into this file.
- `typical sections` lists section archetypes (see
  [section-archetype-taxonomy.md](section-archetype-taxonomy.md)); **(R)** = usually required,
  **(O)** = optional. These are priors, not constraints — actual composition comes from learning.

## Classification guidance

Classify by **communicative purpose**, not by visual form: a timeline visual used to justify a
recommendation is still a `recommendation` slide. When two purposes coexist, primary = the
purpose the slide's title/key message serves; runner-up goes to `secondary_archetype`.
Confidence below 0.70 → escalate per CLAUDE.md ladder.

---

## Core archetypes (PRD baseline)

### title
Deck opener: competition name, team name, case title. Signals: sparse content, large display
text, logos, no body argument. Typical sections: slide-title (R), logo-strip (O), team-intro
elements (O).

### executive-summary
Condenses the whole deck's argument on one slide. Signals: "executive summary" header,
multi-part layout summarizing problem→solution→impact, dense but structured. Typical:
key-message-banner (R), executive-takeaway (R), stat-cluster (O), next-step-callout (O).

### agenda
Deck contents / flow. Signals: numbered or sectioned list of deck parts, minimal data.
Typical: slide-title (R), deck-navigation-tab (O).

### diagnosis
Analysis of the current situation / root causes. Signals: "why", issue trees, driver analyses,
as-is descriptions. Typical: key-message-banner (R), evidence-block (R), framework-diagram-zone (O),
chart-zone (O), source-footnote-strip (O).

### recommendation
States what should be done. Signals: imperative headline, option chosen, rationale + expected
impact. Typical: key-message-banner (R), recommendation-panel (R), supporting-rationale (R),
evidence-block (O), next-step-callout (O).

### implementation
How the recommendation gets executed. Signals: phases, owners, workstreams, Gantt-like bands.
Typical: phase-row (R), timeline-band (O), owner-responsibility-box (O), workstream-lane (O),
dependency-note (O).

### process
Explains a mechanism or flow (not a plan). Signals: arrows/chevrons, step sequences,
input→output logic. Typical: implementation-step (R, repeated), framework-diagram-zone (O).

### comparison
Evaluates options/entities against criteria. Signals: matrices, side-by-side columns,
check/cross marks, scoring. Typical: option-column (R, repeated), comparison-criterion-row (R),
key-message-banner (O).

### roadmap
Strategic sequencing over horizons. Signals: Horizon 1/2/3, quarter/year bands, maturity stages.
Typical: timeline-band (R), phase-row (R), key-message-banner (O).

### timeline
Chronological events (history or schedule) without strategic phasing. Signals: dated points on
an axis. Typical: timeline-band (R), annotation-layer (O).

### market-sizing
TAM/SAM/SOM or demand quantification. Signals: funnel/concentric circles, top-down or bottom-up
math, big currency numbers. Typical: stat-cluster (R), framework-diagram-zone (O),
assumption-note (O), source-footnote-strip (R).

### org-structure
Teams, roles, governance. Signals: hierarchy trees, RACI. Typical: framework-diagram-zone (R),
owner-responsibility-box (O).

### kpi-dashboard
Metrics panel. Signals: grid of numbers/gauges, targets vs actuals. Typical: stat-cluster (R,
repeated), chart-zone (O).

### financial-waterfall
Bridge from one value to another. Signals: waterfall chart, incremental bars.
Typical: chart-zone (R), annotation-layer (O), assumption-note (O).

### quote-callout
A quotation or verbatim voice-of-customer as the slide's core. Signals: large quote marks,
attribution. Typical: quote block (R), persona-card (O).

### conclusion
Deck closer: recap + call to action / thank you. Signals: final position, summary phrasing,
contact info. Typical: executive-takeaway (R), next-step-callout (O).

---

## Case-competition extensions (v1 additions)

### problem-framing
Restates/reframes the case problem and context. Signals: "context", "background",
problem-statement echo, situational data without diagnosis. Typical: key-message-banner (R),
evidence-block (O), stat-cluster (O).

### research-methodology
How insights were gathered. Signals: survey n-sizes, interview counts, framework of approach.
Typical: stat-cluster (O), framework-diagram-zone (O), source-footnote-strip (R).

### customer-persona
Target-user or segment profiles. Signals: named personas, demographic call-outs, needs/pain
lists, segment cards. Typical: persona-card (R, repeated), stat-cluster (O).

### competitive-landscape
Competitor mapping/positioning. Signals: 2x2 positioning maps, competitor logo grids, feature
tables. Typical: framework-diagram-zone (R), comparison-criterion-row (O), logo-strip (O).

### solution-overview
The "big idea" pitch: names and visualizes the proposed solution before detail. Signals: product
name/brand, hero mockup, pillar structure. Typical: key-message-banner (R), insight-card (O,
repeated), framework-diagram-zone (O).

### go-to-market
Launch/channel/marketing strategy. Signals: channel mixes, campaign phases, 4P/STP structures.
Typical: phase-row (O), framework-diagram-zone (O), stat-cluster (O).

### financial-projection
Revenue/cost forecasts, ROI, unit economics. Signals: multi-year projections, payback, margin
math. Typical: chart-zone (R), stat-cluster (R), assumption-note (R), source-footnote-strip (O).

### risk-mitigation
Risks with mitigations. Signals: risk matrices, likelihood/impact grids, paired risk→mitigation
rows. Typical: risk-mitigation-box (R, repeated), framework-diagram-zone (O).

### appendix
Dense backup detail. Signals: "appendix"/"annexure" label, very high density, reduced design
care. Typical: varies; classify sections normally but mark density.

### team-intro
Team credentials. Signals: member photos, names, colleges, achievements. Typical:
persona-card (R, repeated), logo-strip (O).

---

## Promoted from candidates

### reference-list
Closing slide whose entire body is a bibliography, source list, or link directory. Signals:
"Source(s)"/"References" title, numbered citations or hyperlinks on a mostly empty canvas; no
recap or CTA (rules out `conclusion`), no dense backup tables (rules out `appendix`). Typical
sections: slide-title (R), reference-list (R), logo-strip (O).
*Promoted 2026-07-15 by orchestrator from `candidate:reference-list` (evidence: test3 p5;
related section-level pattern in test9 p9).*

### section-divider
Sparse slide whose entire purpose is to mark a boundary between major deck sections. Signals:
one large section name on a mostly empty canvas ("INDUSTRY OVERVIEW", "BUSINESS MODEL",
"Q&A with the Jury"), often on an accent-coloured or full-bleed background; carries no argument,
evidence, or recommendation of its own. Distinguish from `agenda` (which lists the *whole*
structure, usually numbered, on one slide). Typical sections: slide-title (R), logo-strip (O),
page-number/deck-navigation-tab (O).

**Boundary rule vs. `appendix` (ruled 2026-07-26).** A bare slide reading only "APPENDIX",
"APPENDICES" or "ANNEXURE" **is a `section-divider`**, not an `appendix`. `appendix` means the
dense backup *material* — tables, survey screenshots, workings. The divider that announces it
carries no backup content and is structurally a divider like any other; its section name simply
happens to be "Appendix".

*Why this matters, not merely pedantic:* the two have opposite layout signatures. Retrieval for
"appendix" should return dense, low-design-care detail pages; returning a near-empty title card
instead is a retrieval failure. Generation asking for a divider needs the divider layout. Before
this ruling, 10 pages across 8 decks — including 2 in the v1 corpus (`test4` p007, `test6` p005)
— were filed as `appendix` while their own rationales described them as dividers.
*Promoted 2026-07-26 by orchestrator from `candidate:section-divider`, proposed independently by
four pass-1 classifier runs. These pages were previously scoring 0.25–0.65 because no archetype
fit — the low confidence reflected the taxonomy gap, not genuine ambiguity.*

*Evidence, re-verified against renders during Sonnet extraction (2026-07-26) — **11 pages across
4 decks**, more than the 8 the promotion was made on:*
- *`finance-exchequer-iima-netmeds` p003, p016, p021, p038, p047, p053, **p059***
- *`finance-icici-submission` p006*
- *`marketing-asian-paints-canvas-2024` p022 · `strategy-asian-paints-chain-reaction-round-2-2021-submission-1` p012 · `strategy-renew-relead-8-0` p004 (pass-1 only, not yet render-verified)*

> **Correction:** the original promotion note cited `finance-exchequer-iima-netmeds` **p058** as
> divider evidence. It is not — p058 is a competitor-analysis matrix. Pass-1 records for p058-p060
> in that deck were shifted by one page, so the real divider is **p059**. Extraction caught it
> because it re-reads every render; the three pages above still marked "pass-1 only" carry the
> same risk until extraction reaches them. The promotion itself is unaffected — pass-2 removed one
> wrong page and added four right ones.

### ui-wireframe
Slide whose primary content is a product interface: annotated app or web mockups, screen-by-screen
interaction flows, or a prototype walkthrough. Signals: multiple device/screen frames in sequence,
callout labels pointing at UI elements, feature names attached to screens rather than to
arguments. Distinguish from `solution-overview` (which pitches the idea at concept level and may
merely *include* a mockup) and from `implementation` (execution plan, owners, timing). Typical
sections: slide-title (R), product-mockup-flow (R), annotation-layer (O), insight-card (O).

**A blank "Wire-Frames" placeholder is NOT evidence for this archetype.** Two pages of
`prod-analytics-publicis-sapient-prod-spotlight` (p007, p008) carry a teal "Wire-Frames" header
over empty white space — the zone was reserved and never filled. Pass-1 read the *label* and
proposed a wireframe archetype; extraction found no screens, frames, or callouts and removed it.
Require actual device frames or annotated screens, not a heading that promises them.

*Domain note, corrected 2026-07-26:* the promotion note below described this as endemic to
product-and-analytics decks. Extraction disproved that — `finance-sud-life` p004/p006 (an
insurtech deck) use the identical annotated-phone-mockup-with-leader-line-callout treatment, and
p004 was originally mis-classified `process` because pass-1 read only the journey band above the
mockup row. **Do not treat this archetype as domain-restricted when retrieving.**
*Promoted 2026-07-26 by orchestrator from `candidate:ui-wireframe` — 9 pages across 6 decks, all
Prod-Analytics. Six classifier runs coined six different slugs for this same pattern
(`ui-wireframe-prototype`, `ui-wireframe-display`, `ui-prototype-walkthrough`,
`ui-prototype-flow`, `product-mockup-specification`, `ui-wireframe`); merged by
`workflows/learning/normalize_candidates.py`, which preserves each original slug in
`classification.original_candidate_slug`. Independently corroborated by Case360's Blueprint C,
where wireframes are a near-universal Prod-Analytics deliverable.*

---

## Candidates under review (not promoted)

### `candidate:success-metrics-framework`
A page whose sole purpose is **defining which KPIs will measure** an already-decided initiative —
metric names, calculation definitions, and the segments they apply to, with **zero live values**.
No filled-in figures, no gauges, no charts, nothing showing state.

**Why it is not `kpi-dashboard`.** A dashboard shows metrics; this defines them. The distinction is
not cosmetic: retrieval for "show me our KPIs" and for "define how we'll measure this" want
different slides, and a generator handed the wrong one produces a page of empty metric shells or a
page of numbers nobody defined.

*Evidence: 2 independent decks — `prod-analytics-winzo-boss-2024-2` p011 (KPI tables of names and
calculation definitions, AARRR letter badges), `strategy-flipkart-wired-7-0-hr-track` p013 (three
definition tables plus a hub-and-spoke of employee segments). Both were classified `kpi-dashboard`
at 0.85-0.87 and reclassified on render review, 2026-07-29.*

**Held at candidate, not promoted.** Two decks is thin: the same discipline applied to family specs
treats a single source as an exemplar and two as provisional. Notably the second deck's original
record had *already flagged the tension itself* — "matching kpi-dashboard even though it defines
KPIs rather than displaying live values" — and kept the archetype anyway. A third independent
occurrence promotes it.

### `candidate:deal-structuring`
The mechanics of a transaction — cash/payment schedule, commission or earn-out structure, staged
consideration — as distinct from the *valuation* that sets the price.

*Evidence: 1 deck — `finance-hul-finace-finals-2024-watermarked` p010, where it shares the page with
a valuation bridge. Recorded 2026-07-30 when that record's escalation was closed.*

**Single occurrence — an exemplar, not a pattern.** Held at candidate under the same rule that
withdrew 40 single-source family drafts. Its host page is classified `financial-waterfall`, so
nothing is lost by waiting.

### `candidate:trust-compliance-architecture`
How a product satisfies regulatory and data-protection obligations — protective platform features,
named regulations with their specific duties, and an auditability mechanism — presented as
architecture rather than as risk management.

*Evidence: 1 deck — `prod-analytics-salesforce-round3` p010. Recorded 2026-07-30; the page was
previously `risk-mitigation`, which requires a risk paired with its mitigation, and this page
carries mitigations with no co-located risk.*

**Single occurrence — held at candidate.** Reclassified to `solution-overview`, which fits the
content adequately; promote only if a second deck shows the same shape.

---

## Fallback

### unclassified
Only after the full escalation ladder fails. Must carry an `escalation_reason` and is counted
against coverage metrics.
