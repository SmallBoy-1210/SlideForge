---
spec_id: spec.diagnosis.statistical-hypothesis-dashboard.001
spec_name: "Statistical Hypothesis-Testing Dashboard"
slide_archetype: diagnosis
design_family: statistical-hypothesis-dashboard
source_references:
  - source_id: src.prod-analytics-xlri-chi-square-tata-iq-analytics-2024
    pages: [2, 3, 4, 5, 6, 7, 8, 9, 10]
    note: >-
      Single-source spec: all 9 diagnosis observations from this deck's "Problem
      1" through "Problem 7" statistical-analysis run. Capped at 0.69 confidence
      per the confidence rubric regardless of the classifiers' own 0.80-0.85
      per-slide scores.
confidence: 0.69
status: review-required
visual_summary: >
  Every slide opens with a plain "Problem N - <statistical question>" topic label
  (never a claim-bearing banner) followed immediately by a 4-step pale-green
  chevron "Approach" row narrating the analytical method in prose (filter, plot,
  test, conclude). The body presents native statistical charts (scatter, bar,
  line) and result tables (Pearson correlation, ANOVA F-statistic/p-value)
  alongside literal screenshots of the analysis tooling itself — Alteryx ETL
  pipeline canvases and Jupyter code/output cells — treated as first-class
  evidence, not decoration. A boxed executive-takeaway or references list closes
  most slides, and a small dual-logo footer (Chi Square mark + DARVIX/Tata
  Insights lockup) is fixed bottom-strip chrome. The entire deck uses a single
  hue (deck green #3F8F3F / pale green #E7F2E2) with no other accent color and,
  on the majority of slides, no icons at all.
use_cases:
  - "Data-science / analytics case decks that walk through a numbered sequence of hypothesis tests (correlation, ANOVA, anomaly detection) rather than a narrative business diagnosis."
  - "Slides that need to show the analytical method (approach steps) and the tooling used (ETL pipeline, statistical code) as explicit evidence alongside the result."
canvas:
  aspect_ratio: "16:9"
  margins: "Thin full-height green accent rail on the far-left edge of every slide; otherwise minimal margin."
layout_zones:
  - zone_id: zone-title
    position: top-band
    approx_size: "full-width, thin"
    section_id: sec-slide-title
  - zone_id: zone-approach
    position: top-band
    approx_size: "full-width, ~10% height"
    section_id: sec-approach-steps
  - zone_id: zone-analysis
    position: center
    approx_size: "~60-70% of remaining canvas"
    section_id: sec-analysis-charts
  - zone_id: zone-proof
    position: "center-right or bottom-strip"
    approx_size: "~30-40% of remaining canvas"
    section_id: sec-tooling-evidence
reading_flow: >
  Title states the problem, then the 4-step Approach chevron row is read
  left-to-right, then the analysis charts/tables are read (left-to-right or
  top-to-bottom depending on count), then the tooling-proof screenshots, ending on
  a boxed takeaway, reference list, or footer.
color_palette:
  deck_green: "#3F8F3F (headings, chevrons, chart lines/bars, table headers)"
  pale_green: "#E7F2E2 (chevron box fill, callout strips, alternating table rows)"
  background: "#FFFFFF"
  hyperlink_blue: "#1155CC (reference URLs only)"
typography:
  general: "Bold green sans-serif for section labels and slide titles across all 9 members; regular dark-grey/black sans-serif for body/chart text; monospace for Jupyter code cells."
iconography: "None on the large majority of slides — this deck relies entirely on color, typography, and screenshot evidence rather than pictograms."
chart_patterns:
  - "Scatter plots with labeled axes (correlation testing)"
  - "Bar charts with value labels above bars (categorical/ANOVA comparisons)"
  - "Line charts with dense monthly x-axis tick labels (time-series/seasonality)"
  - "Small-multiple bar-height grid (property type x state)"
  - "Alteryx ETL pipeline screenshots (recurs on 6 of 9 slides — the deck's single most consistent recurring evidence device)"
  - "Jupyter code + output cells, monospace"
section_archetypes:
  - section_id: sec-slide-title
    section_name: "Problem N topic label"
    section_archetype: slide-title
    parent_slide_archetype: diagnosis
    relative_position: top-band
    section_purpose: "Names the statistical problem under investigation as a bare topic label, never a claim sentence."
    expected_content_type: "single- or two-line bold headline naming the hypothesis being tested"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-approach-steps
    section_name: "Approach 4-step chevron row"
    section_archetype: phase-row
    parent_slide_archetype: diagnosis
    relative_position: "top-band, below title"
    section_purpose: "Narrates the ordered analytical method (filter, visualize, test, conclude) before showing results."
    expected_content_type: "4 sequential chevron-arrow shapes, each with 1-2 sentences of method text, pale-green fill, no numbering"
    visual_priority: 3
    required_or_optional: required
    repeat_behavior: repeated-fixed
    section_specific_rules:
      - "Present identically on all 9 members — the deck's single most stable structural element after the title."
  - section_id: sec-analysis-charts
    section_name: "Native statistical chart(s)"
    section_archetype: chart-zone
    parent_slide_archetype: diagnosis
    relative_position: center
    section_purpose: "Visually tests the hypothesis (scatter/bar/line) before the numeric result table confirms it."
    expected_content_type: "1-4 native charts, single-hue green, with labeled axes"
    visual_priority: 1
    required_or_optional: required
    repeat_behavior: repeated-variable
  - section_id: sec-result-table
    section_name: "Statistical result table"
    section_archetype: evidence-block
    parent_slide_archetype: diagnosis
    relative_position: "varies (bottom-left or center-right)"
    section_purpose: "Provides the quantified statistical proof (Pearson coefficient, ANOVA F-stat/p-value) behind the chart-read observation."
    expected_content_type: "solid-green header row table, alternating pale-green body rows"
    visual_priority: 2
    required_or_optional: required
    repeat_behavior: unique
  - section_id: sec-tooling-evidence
    section_name: "Alteryx pipeline / Jupyter code screenshot"
    section_archetype: evidence-block
    parent_slide_archetype: diagnosis
    relative_position: "center-right or bottom-strip"
    section_purpose: "Shows the literal data-processing workflow or statistical-test code as methodological proof, not decoration."
    expected_content_type: "node-and-connector ETL canvas screenshot and/or monospace code+output cell"
    visual_priority: 3
    required_or_optional: optional
    repeat_behavior: repeated-variable
    section_specific_rules:
      - "Recurs on 6 of the 9 member slides (pp2, 3, 6, 8, 9, 10) — the deck's single most consistent recurring evidence device; on p10 it is the *only* evidentiary form (zero native charts on that slide), confirmed as a valid diagnosis variant for this family, not an anomaly."
  - section_id: sec-bottom-takeaway
    section_name: "Boxed conclusion / references"
    section_archetype: executive-takeaway
    parent_slide_archetype: diagnosis
    relative_position: bottom-strip
    section_purpose: "States the slide's bottom-line conclusion, or lists external references, in a boxed pale-green strip."
    expected_content_type: "1-2 sentence bolded-claim paragraph, or a bulleted reference-list with hyperlinked URLs"
    visual_priority: 2
    required_or_optional: optional
    repeat_behavior: unique
  - section_id: sec-footer-logos
    section_name: "Chi Square / DARVIX footer marks"
    section_archetype: logo-strip
    parent_slide_archetype: diagnosis
    relative_position: bottom-strip
    section_purpose: "Persistent brand chrome carried onto every content slide."
    expected_content_type: "small circular Chi Square mark (bottom-left) + DARVIX/Tata Insights lockup (bottom-right)"
    visual_priority: 5
    required_or_optional: optional
    repeat_behavior: unique
    linked_block_schema_ids: ["blk.dual-logo-header.001"]
block_schemas:
  - "blk.dual-logo-header.001"
content_fit_rules:
  - "Fits a numbered sequence of discrete statistical hypothesis tests (correlation, ANOVA, time-series anomaly, risk stratification) rather than a single continuous narrative argument."
  - "Needs the analytical tooling itself (ETL pipeline, statistical code) to be shown as evidence, not just its output."
replication_rules:
  - "The title -> Approach-chevron -> Analysis -> proof-table/pipeline rhythm repeats on every one of the 9 members and should be treated as this family's defining structural device."
  - "Single-hue (green) deck identity — headings, chevrons, chart lines, and table headers all use the same green — must be preserved; introducing a second accent color would break the family's visual identity."
flexible_rules:
  - "Number and type of analysis charts (1 to 4) flexes with how many factors/variables the slide's hypothesis test covers."
  - "Presence of the Alteryx-pipeline/Jupyter-code proof zone flexes; on one member (p10) it is the sole evidentiary content with zero native charts."
  - "Closing element flexes between a boxed takeaway sentence and a bulleted reference list depending on whether the slide's claim needs external citation."
anti_patterns:
  - "Do not drop the 4-step Approach chevron row — it is present on all 9 members and is the family's second-most defining structural element after the title."
  - "Do not introduce icons or a second accent hue — the single-hue, icon-free identity is confirmed consistently across every member and is a deliberate restraint, not an oversight."
downstream_generation_notes: >
  Alteryx pipeline and Jupyter code screenshots should be preserved as literal
  images (they document real tooling output) rather than abstracted into a
  generic diagram block; the surrounding charts and tables, however, should stay
  native/editable per every member's own token_readings.
token_overrides:
  note: >
    Single-hue green (#3F8F3F / #E7F2E2) system is this deck's own consistent
    identity, confirmed across all 9 members — high internal reliability but
    scoped to this single source, not verified as a shared token.
---

## Visual description

Every slide follows the same four-beat rhythm: a plain "Problem N" topic-label
title, a 4-step pale-green chevron "Approach" row narrating the analytical
method, a native statistical chart or table run (scatter/bar/line plus a
Pearson-correlation or ANOVA result table), and a literal screenshot of the
analysis tooling (an Alteryx ETL pipeline canvas and/or Jupyter code cell) shown
as first-class evidence rather than decoration. A boxed pale-green takeaway
sentence or a bulleted reference list closes most slides, and a small
Chi-Square/DARVIX dual-logo mark sits fixed in the footer. The whole deck uses a
single green hue with almost no icons anywhere — a deliberately spare, data-first
visual identity distinct from every other family in this batch.

## When to use / when not

Use when: the diagnosis is a numbered sequence of discrete statistical hypothesis
tests (correlation, ANOVA, anomaly detection, risk stratification) where the
analytical method and tooling need to be shown as evidence alongside the result.

When not to use: the diagnosis is a narrative business argument (market context,
customer pain points, competitive positioning) rather than a quantitative
hypothesis test — this family's tooling-screenshot device and single-hue,
icon-free restraint would read as under-designed for that kind of content.

## Section composition

Required on all 9 members: `slide-title` (Problem N label), `phase-row`
(4-step Approach chevrons), `chart-zone` and/or statistical `evidence-block`
result tables. Present on 6 of 9: Alteryx-pipeline/Jupyter-code `evidence-block`.

Order: title -> Approach chevrons -> analysis charts/tables -> tooling-proof
screenshots -> boxed takeaway or references -> footer logos.

## Synthesis decisions

- No within-cluster conflicts requiring reconciliation — the title -> Approach ->
  Analysis -> proof rhythm is confirmed identically across all 9 observations,
  with only content-driven variation (chart count, presence of the tooling
  screenshot) documented as `flexible_rules` above.
- Single-source spec (`src.prod-analytics-xlri-chi-square-tata-iq-analytics-2024`
  only) — capped at 0.69 per the confidence rubric despite 9 internally consistent
  observations (mean member confidence ~0.83). `status: review-required`.
- Every one of the 9 pass-1 classifications required a `pass1-content-mismatch-corrected`
  fix (framework-diagram-zone mislabeled as the Approach chevron row, or as the
  Alteryx pipeline screenshot) — recorded here as evidence the corrected
  `phase-row`/`evidence-block` labeling is deliberate and consistent, not a
  one-off judgment call.

## Source gallery

- pp.2-10 of `src.prod-analytics-xlri-chi-square-tata-iq-analytics-2024` —
  Problems 1 through 7 (continuous-variable correlation, categorical ANOVA,
  seasonality/COVID time-series, property-type stratification, units ANOVA,
  delinquency anomaly detection, data-validation cross-check, credit-band risk
  segmentation, risk stratification).
