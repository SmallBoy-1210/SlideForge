---
spec_id: spec.comparison.scored-heatmap-matrix.001
spec_name: Color/Symbol-Scored Heatmap Comparison Matrix
slide_archetype: comparison
design_family: scored-heatmap-matrix
status: usable
confidence: 0.76
source_references:
- source_id: src.finance-hul-finace-finals-2024-watermarked
  pages:
  - 3
  - 5
  note: 'p3: 4-category x 3-criteria text matrix with a supplementary quarter/half/full
    pie-fill "untapped potential" rating column (lighter-touch scoring). p5: 6-target
    evaluation matrix with red-yellow-green heat-mapped financial rows (revenue/CAGR/profit)
    plus a pie-icon acquisition-rating row -- the deck''s fullest heatmap instance.

    '
- source_id: src.strategy-ab-inbev
  pages:
  - 3
  note: Criteria-rows x brand-columns heatmap scoring each brand 1-10 across 11 criteria,
    pale-yellow-green-to-navy color gradient.
- source_id: src.strategy-avalon-suntzu
  pages:
  - 14
  note: 16-subsegment x 6-criteria weighted heatmap decision table (green-to-red 1-9
    score cells) with a rolled-up Final Score, a YES/No/Maybe verdict cell, and color-coded
    recommendation-arrow callouts.
- source_id: src.strategy-natwest-2022
  pages:
  - 4
  note: 8-pain-point x 7-segment checkmark/cross matrix (boxed green-check/red-cross
    icons) recoding the same dataset shown as a numeric heat-map on the deck's prior
    page (p003, not itself classified comparison).
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 4
  note: 4 separate conditional-format (green-yellow-red) heatmap tables on one page
    (platform adoption, usage funnel, and 2 NPS tables), plus a rated icon-label list
    and a word cloud -- the densest multi-heatmap composite in this cluster.
confidence_note: '6 observations across 5 decks, all sharing the defining trait of
  encoding a score or verdict per matrix cell via color gradient or a binary check/cross
  icon, rather than plain descriptive text. Held at 0.76 (solid band, not higher)
  because the specific encoding varies meaningfully --continuous color gradient (ab-inbev,
  avalon-suntzu, hul p5, winzoboss5-national-2) vs. discrete pie-fill rating (hul
  p3) vs. binary checkmark/cross (natwest) -- and because hul p3''s scoring touch
  is comparatively light (one supplementary column on an otherwise plain matrix) rather
  than a full heatmap.

  '
visual_summary: 'A criterion-row x option-column matrix (the same underlying grammar
  as `ruled-criterion-matrix`) where the comparison judgment itself is encoded visually
  in each cell: a continuous color gradient (typically red-to-green, low-to-high),
  a discrete pie-fill icon, or a binary green-check/red-cross glyph -- rather than
  plain descriptive prose. This is the archetype taxonomy''s most literal instantiation
  of its own discriminating signal ("matrices... check/cross marks, scoring"). Several
  instances pair the scored matrix with an explicit rollup verdict (Final Score, YES/No/Maybe)
  or a color-coded recommendation callout.

  '
use_cases:
- Scoring multiple options/segments/targets against weighted criteria to produce a
  rolled-up verdict or ranking
- Re-presenting the same qualitative comparison dataset with an explicit visual scoring
  layer (heatmap or check/cross) for at-a-glance verdict reading
canvas:
  aspect_ratio: '16:9'
  grid: top nav/title band; one or more full-width scored matrices in the body; optional
    rollup/verdict column or recommendation callouts on the right edge
  margins: tight, dense grid cells -- this family trends denser than the plain-text
    ruled-criterion-matrix sibling
layout_zones:
- zone_id: title-band
  position: top-band
  approx_size: 100% x ~10%
  section_id: sec-slide-title
- zone_id: scored-matrix
  position: center, full-width
  approx_size: 100% x ~60-80%
  section_id: sec-scored-matrix
- zone_id: rollup-verdict
  position: right edge or bottom row
  approx_size: varies
  section_id: sec-rollup-verdict
- zone_id: legend
  position: footer/corner
  approx_size: small
  section_id: sec-scoring-legend
reading_flow: 'Title, then top-to-bottom down criterion/segment rows, left-to-right
  across scored option columns, ending at the rollup verdict/legend where present.

  '
color_palette:
  gradient_scoring: OPEN -- pale-yellow-green-to-navy (ab-inbev), green-to-red 1-9
    (avalon-suntzu), red-yellow-green (hul p5, winzoboss5-national-2). No shared cross-deck
    gradient direction/hue.
  binary_scoring: '#6FAF46 green check / #C0392B red cross (natwest)'
  discrete_rating: dark navy pie-fill icons (hul p3)
typography:
  family: sans-serif in every instance
  weight_contrast: bold numerals/verdicts inside scored cells; bold header rows; regular
    body text elsewhere
iconography: Pie-fill rating icons (hul), boxed check/cross glyphs (natwest), no icons
  in the pure color-gradient instances (ab-inbev, avalon-suntzu, winzoboss5-national-2's
  heatmap tables)
chart_patterns:
- Heat-map/conditional-format color coding substitutes for a literal chart in every
  instance -- no axis-based bar/line/pie charts present
section_archetypes:
- section_id: sec-slide-title
  section_name: Comparison/evaluation title
  section_archetype: key-message-banner
  parent_slide_archetype: comparison
  relative_position: top-band
  section_purpose: Frames the evaluation and its scoring basis.
  expected_content_type: two-tone claim headline (hul) or plain topic title (others)
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: unique
- section_id: sec-scored-matrix
  section_name: Color/symbol-scored matrix
  section_archetype: comparison-criterion-row
  parent_slide_archetype: comparison
  relative_position: center, full-width
  section_purpose: Scores each option/segment/target against every criterion via a
    color-gradient, pie-fill, or check/cross visual encoding.
  expected_content_type: N-row x M-column matrix, each cell color-graded, pie-filled,
    or check/cross-marked rather than plain text
  visual_priority: 1
  required_or_optional: required
  repeat_behavior: repeated-fixed
  section_specific_rules:
  - 'OPEN: encoding varies between continuous color gradient, discrete pie-fill rating,
    and binary check/cross across members -- not normalized to one encoding.'
  - winzoboss5-national-2 p4 repeats this section 4x on one page (adoption, usage,
    2x NPS) -- modeled here as one repeatable section rather than 4 distinct ones.
- section_id: sec-rollup-verdict
  section_name: Rollup score/verdict
  section_archetype: evidence-block
  parent_slide_archetype: comparison
  relative_position: right edge or bottom row
  section_purpose: Condenses the scored matrix into an explicit rolled-up verdict
    (Final Score, YES/No/Maybe, or a color-coded recommendation callout).
  expected_content_type: a merged rollup cell (avalon-suntzu), a pie-icon summary
    row (hul p5), or a color-coded arrow callout (avalon-suntzu)
  visual_priority: 2
  required_or_optional: optional
  repeat_behavior: repeated-variable
  section_specific_rules:
  - Present in avalon-suntzu (Final Segment Score + recommendation arrows) and hul
    p5 (acquisition-potential pie row); absent in ab-inbev, natwest, hul p3, and winzoboss5-national-2.
- section_id: sec-scoring-legend
  section_name: Scoring scale legend
  section_archetype: source-footnote-strip
  parent_slide_archetype: comparison
  relative_position: footer
  section_purpose: Explains the color-gradient or icon scale used in the matrix above.
  expected_content_type: small Low-to-High gradient or icon-key strip
  visual_priority: 5
  required_or_optional: optional
  repeat_behavior: unique
block_schemas:
- blk.scored-heatmap-matrix.001
content_fit_rules:
- Fits any comparison that needs an explicit, at-a-glance scoring/verdict layer rather
  than pure descriptive text
- Works whether scoring 2-8 columns or 6-16+ rows/subsegments
replication_rules:
- Keep the score/verdict encoding (color gradient, pie-fill, or check/cross) consistent
  within one instance -- do not mix encodings in a single matrix
- Pair any color-gradient encoding with a legend explaining the scale
flexible_rules:
- Scoring encoding (continuous gradient, discrete pie-fill, binary check/cross) flexes
  freely by source
- A rollup verdict/recommendation callout is optional, not required
- Matrix count on one page may flex from 1 to 4 (winzoboss5-national-2)
anti_patterns:
- Do not present this family's cells as plain unscored text -- the scoring encoding
  is the family's entire distinguishing trait versus the sibling ruled-criterion-matrix
- Do not silently pick one gradient direction/hue as canonical -- no shared cross-deck
  convention exists
downstream_generation_notes: natwest p004's checkmark matrix and the deck's own prior
  page (p003, a numeric heat-map of the identical dataset, not itself classified `comparison`)
  are an explicit example of the same underlying data being presented with two different
  scoring encodings across consecutive slides -- worth flagging for the orchestrator
  as evidence that encoding choice is a presentation decision independent of the underlying
  data structure.
---

## Visual description

The same criterion-row x option-column grammar as `ruled-criterion-matrix`, but every cell (or a
dedicated rollup column/row) carries an explicit visual score: a continuous red-to-green or
pale-to-navy color gradient, a discrete pie-fill rating icon, or a binary green-check/red-cross
glyph. Several instances add a rolled-up verdict (a Final Score cell, a YES/No/Maybe flag, or a
color-coded recommendation-arrow callout) beside the matrix.

## When to use / when not

**Use when:** the comparison's payoff is an explicit score or verdict per option/segment that the
reader should be able to read at a glance, not just descriptive text.

**Avoid when:** the comparison is purely descriptive/qualitative with no scoring dimension -- use
`ruled-criterion-matrix` instead.

## Section composition

Required across all 6 observations: a title (`key-message-banner` in most instances) and the
scored matrix itself (`comparison-criterion-row`, cells color/symbol-encoded rather than plain
text). Optional: a rollup verdict/recommendation element (2/6 members) and a scoring-scale legend.
Ordering agrees: title above, matrix dominant in the body, rollup/legend at the edge or footer.

## Synthesis decisions

- **OPEN -- scoring encoding.** Three distinct encodings observed (continuous color gradient,
  discrete pie-fill rating, binary check/cross), with no shared cross-deck convention on gradient
  direction or hue. Recorded as a flexible, source-specific trait, not normalized.
- **OPEN -- hul p3's lighter-touch inclusion.** hul p3 uses only one supplementary pie-rating
  column on an otherwise plain-text matrix, making it a borderline case between this family and
  `ruled-criterion-matrix`. Included here (rather than the sibling family) because its own
  family_hints explicitly tie its rating convention to hul p5's fuller heatmap on the same deck --
  an editorial call, flagged for orchestrator reconsideration if more evidence emerges.
- **Cross-slide re-encoding evidence.** natwest p004's checkmark matrix restates the same
  pain-point dataset scored numerically on the deck's preceding page -- see
  `downstream_generation_notes`.
- No section-ordering conflicts across members.
- Confidence set to 0.76: genuine cross-deck corroboration (5 decks) of the core "cell carries an
  explicit score" trait, held mid-band because of the 3-way encoding split and the hul-p3 border
  case above.

## Source gallery

- `src.finance-hul-finace-finals-2024-watermarked` p3, p5 -- pie-rating column on a plain matrix;
  full red-yellow-green heat-mapped 6-target evaluation.
- `src.strategy-ab-inbev` p3 -- 11-criteria x brand-column heatmap, 1-10 scored.
- `src.strategy-avalon-suntzu` p14 -- 16-subsegment x 6-criteria weighted heatmap, rollup verdict,
  recommendation-arrow callouts.
- `src.strategy-natwest-2022` p4 -- 8x7 checkmark/cross verdict matrix.
- `src.prod-analytics-winzoboss5-national-2` p4 -- 4 conditional-format heatmap tables on one
  page, rated icon list, word cloud.
