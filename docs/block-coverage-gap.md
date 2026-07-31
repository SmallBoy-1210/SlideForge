# Block coverage gap (2026-07-28)

Found by running the generation loop end to end rather than by inspecting the library. Two slides
were rendered from top-confidence specs, screenshotted and reviewed; the second one could not be
built from any existing component.

## The finding

**63 of 127 family specs — half the library — link no block schema at all.** A spec with no block
is fully described and not buildable: retrieval will return it, and generation has nothing concrete
to instantiate.

Worse, coverage is *inversely* correlated with evidence in one archetype:

| Archetype | Specs without a block | With |
|---|---|---|
| **financial-projection** | **9** | **0** |
| process | 7 | 2 |
| appendix | 5 | 4 |
| customer-persona | 5 | 2 |
| comparison | 4 | 1 |
| go-to-market | 4 | 3 |
| research-methodology | 4 | 1 |

`financial-projection` held nine specs and zero blocks, including
`financial-projection--native-table-financial-model` at **0.88 — the highest-confidence spec in the
library**.

## Re-derivation, 2026-07-28

Blocks have now been re-derived against the full corpus (`block_evidence.py` → `update_blocks.py`).
**All 16 previously-linked blocks turned out to be far better evidenced than v1 recorded** — the
layer was not wrong, it was starved, exactly as the family layer had been.

| | v1 (9-deck) | Corpus (89-deck) |
|---|---|---|
| `blk.section-header-chip.001` | 6 decks, 0.85 | **395 links / 30 decks / 23 voices**, 0.91 |
| `blk.icon-label-list.001` | 6 decks, 0.80 | **147 links / 31 decks / 23 voices**, 0.92 |
| `blk.insight-card.001` | 5 decks, 0.80 | 152 links / 28 decks / 20 voices, 0.91 |
| `blk.chevron-nav-strip.001` | 3 decks, 0.75 | 152 links / 18 decks / 16 voices, 0.88 |
| `blk.funnel-diagram.001` | 1 deck, 0.55 | 11 links / 10 decks / 7 voices, 0.83 |

**Three engineered blocks earned corpus backing** and were flipped to `provenance: corpus`:
`two-by-two-matrix` (16 decks / 13 voices), `issue-tree` (8 / 6), `pyramid-diagram` (3 / 3). They
had been invented from consulting convention with no evidence; the expanded corpus supplies real
instances. Their *anatomy* was still written before any of that evidence existed and is under
render verification.

**Counting rule that made this trustworthy:** only `sections[].linked_block_schema_ids` counts.
Searching records for a block's *name* counts the slides where an extractor considered and
**rejected** it, and the corpus is full of well-written negatives. An earlier pass in this project
inflated several blocks exactly that way.

**Breadth is counted in team-collapsed voices, not decks** — one team wrote 11 decks, and a
component recurring only across that team's work is one habit, not eleven corroborations.

**The counts are a floor.** A link exists only where an extractor recognised the block and recorded
it, and extraction ran before several blocks were re-parameterised (the 2×2 was still specified as
four fixed quadrants, so 3×3 grids were correctly declined against it). While verifying *other*
blocks, an agent found unlinked instances of `two-by-two-matrix` (`strategy-lodha` p002 has two on
one page; `others-renew` p004), `funnel-diagram` (`winzoboss5-national` p002,
`itc-interrobang` p003) and a probable `flywheel-diagram` (`others-renew` p007). Real prevalence is
higher than recorded, so these confidences err conservative — the safe direction, but a low count
is not evidence of rarity without a render check.

**What was deliberately not automated:** `anatomy`, `visual_rules`, `variants`, `anti_patterns`.
Evidence that a block is *more common* than thought is not evidence that its anatomy was described
*wrongly*, and rewriting design descriptions from counts would fabricate content. Seven blocks
whose evidence grew ≥5x were flagged `review_note` and sent for render verification instead.

### Anatomy verification: what the v1 descriptions got wrong

All 7 widened blocks were re-read against renders. **Every one had at least one numeric range or
absolute rule that was false on the full corpus** — and each was written from three decks:

| Block | v1 said | Corpus shows |
|---|---|---|
| `insight-card` | "grids of 2-4" | 6-card (3x2) grids in two independent decks |
| `insight-card` | "dashed = emphasis, solid = neutral" | Real but **deck-specific**; three decks use dashed as their default for everything, one uses no border at all |
| `section-header-chip` | "solid fill" | Two-hue gradient fills throughout in 2 of 5 decks |
| `section-header-chip` | "1-6 word label" | False when the chip **is** the slide title — full-sentence headlines in identical grammar |
| `icon-label-list` | "labels <= 6 words" | Full-paragraph variant corroborated; and a genuine **text-only** variant with no icon at all |
| `funnel-diagram` | discrete trapezoid stack | Continuous cone and horizontal decreasing-width bars equally common |
| `funnel-diagram` | "drop-off value between tiers" | **Never observed** — figures are per-tier absolutes; conversion is a separate external badge |
| `flywheel-diagram` | "arc segments" | One of four equally common node shapes (arcs, circles, gears, plain boxes) |
| `product-mockup-flow` | 1-4 frames | 1-6, plus desktop-monitor and bezel-less frames |

Those ranges would have made generation reject valid layouts. The pattern is consistent: **a range
derived from three decks is the least reliable thing in a spec**, and absolutes stated without a
precondition are the second.

The two formerly-engineered diagrams are the interesting case — their invented anatomy was
*directionally right and specifically wrong*. `funnel`'s core claim (N tapering tiers, one label and
figure per tier, <=6 tiers) reproduces almost exactly in `ashok-leyland` p007; what it invented was
a single construction and a drop-off semantic that no deck uses. `flywheel`'s arc/rotation/label
grammar holds, but it had **no defence against decorative reuse** — which is exactly how it got
mislinked.

### A misapplied link, found and removed

`others-renew-2` p007 linked `flywheel-diagram` on a genuine 6-cell risk grid where two cells reuse
a 3-arc/3-gear cyclical **icon** with no label on any arc or gear. The same deck's p003 uses the
identical graphic *with* each gear labelled — a real flywheel two pages earlier. Per-node labelling
is the block's discriminator, so the link was removed (9 occurrences now, not 10; the deck still
counts via p003) and the record carries a `block-link-corrected` flag. The section archetype
(`risk-mitigation-box`) was correct and untouched.

### One boundary ruling: blocks can compose

Anatomy verification surfaced `section-header-chip` claiming the deck-level breadcrumb row — which
is `blk.chevron-nav-strip.001`, 152 links across 18 decks. Both readings describe the same pixels.
Ownership goes to the nav strip, because only it carries the segment-count range and the
drop-at-close rule; the chip block now declares `composes_into` and the nav block `composed_of`.
This is the library's first recorded block composition, and the general rule is: **when two blocks
describe the same pixels, the one carrying the behavioural rules owns the classification.**

### Two rulings closed in passing

- **`blk.chevron-nav-strip.001`** — the drop-at-close rule was stated absolutely and appeared
  violated for two checkpoints. It is not: the offending deck fuses its closer onto the last
  content slide, so there is no nav-free slide to drop from. Rule made conditional; segment range
  widened 3-6 → 5-10; position declared flexible (bottom strips are corroborated); scope extended
  to `phase-row`/`timeline-band` (4 of 152 links).
- **`blk.two-by-two-matrix.001`** — re-parameterised from fixed four quadrants to N×N (2 default,
  3 corroborated), plotted variant promoted to first-class (2-21 points), and the
  four-unrelated-charts-in-a-2x2-arrangement false positive recorded.

### One block with no corpus evidence at all

`blk.cost-benefit-badge-pair.001` is linked by no record in 89 decks. **Retained, not deleted** —
its only source repeats the device on 6 of its own pages, and by the same rule applied to family
specs (1 deck / 3+ pages is a thin repeating template, not a one-off exemplar) that is a real
pattern at deck scale. Held at 0.62 / `review-required` so retrieval cannot offer it as a
corroborated convention.

## Root cause

The 17 original blocks were authored during Phase 5 from the **9-deck v1 corpus**, and every one of
their `source_references` still points at `test1`-`test9`. Phase 9 re-derived families and the
section library on 89 decks but **never re-derived blocks**. So the block layer describes a corpus
that is now 10% of the real one, and the families synthesised from the other 90% had nothing to
link to.

The gap was invisible from the library's own metrics: schema validation passes (`block_schemas` is
not a required property), indexes build cleanly, and confidence scores are unaffected. Only
attempting to build a slide surfaced it.

## Closed so far

| Block | Evidence | Closes |
|---|---|---|
| `blk.ruled-comparison-table.001` | 92 occurrences / **50 decks** | The corpus's canonical comparison grammar, which had no block despite being its second-best-evidenced pattern |
| `blk.numeric-data-table.001` | 12 decks | `financial-projection`'s table specs, incl. the 0.88 top spec |

Kept deliberately separate: one carries descriptive fragments compared across options, the other
carries figures across periods. Digit alignment, consistent precision, declared units and
highlighted roll-up rows apply only to the second, and a generator treating them as one block
produces centred, unit-cluttered financials.

## CLOSED — 0 unbuildable usable specs (2026-07-29)

Every one of the 42 usable family specs now links at least one block. The metric
`usable_specs_without_blocks` in `library-index.json` reads **0**, down from 15.

Six blocks were authored; the library went 17 → 23.

| Block | Evidence | Closed |
|---|---|---|
| `blk.chart-zone.001` | **283 occ / 65 decks** | The corpus's most-used analytical section, which had no block |
| `blk.persona-card.001` | **116 occ / 66 decks** | Widest deck spread of any people-carrying pattern |
| `blk.staged-sequence-row.001` | **231 occ / 58 decks** | `phase-row` + `implementation-step` + `workstream-lane` |
| `blk.ruled-comparison-table.001` | 92 occ / 50 decks | The canonical comparison grammar |
| `blk.numeric-data-table.001` | 12 decks | `financial-projection`'s table specs |
| `blk.scored-heatmap-matrix.001` | 5 decks | The encoding sibling of the ruled table |

**Four specs needed no new block at all** — the title/conclusion bookends resolved to the existing
`blk.split-band-bookend.001`, whose evidence already covered `slide-title`, `hero-visual`,
`team-attribution` and `logo-strip`. Checking before authoring avoided a redundant fifth block.

### Two authoring principles this stage established

**One form may serve several purposes — author the form once.** `staged-sequence-row` covers three
section archetypes (231 combined occurrences) because they are one visual grammar doing three jobs.
Authoring three blocks would have split the evidence and left a generator unable to see that a
rollout timeline and an implementation sequence want the same component. This is the same
form-vs-purpose ruling already applied to `icon-label-list`.

**Check the parent archetypes before scoping a block.** `persona-card`'s most common parent is
`title` (36) — *team member cards on the cover* — not `customer-persona` (32). A block authored
only from the persona slides would have missed the larger half of its own evidence, and retrieval
for a title-slide team row would have returned nothing.

### Where corpus practice was not followed

`chart-zone` records two places the corpus diverges from general chart craft, and resolves them
differently:

- **Labelling every mark** — the corpus does it (59 records) and is **right for its medium**. A
  slide has no hover layer; it is static, read at distance, often printed. The number must be on
  the mark. The habit is scoped to 4-8 mark charts, which is what decks draw.
- **Dual-axis charts** — 11 decks use them and the corpus is **not a good model**. Two y-scales let
  a reader infer a crossing that is an artefact of axis choice. Recorded as an observed variant,
  with generation directed to two charts or a common-base index.

The resolving distinction: *the corpus is authoritative about the medium, not about inference.*

## Superseded backlog (kept for the record)

Priority is by *confidence × specs unblocked* — best-evidenced designs that cannot be built are the
most costly gap.

1. **`blk.chart-zone.001`** (or a small family: bar / line / donut). Unblocks
   `financial-projection--chart-led-financial-dashboard` (0.86) and the chart halves of several
   dashboards. Larger than a table — needs axis, legend, label and data-ink conventions, and the
   corpus is opinionated here (8 of 9 `dense-panel-compression-grid` members carry *zero* charts,
   using oversized numerals instead). Should be authored against `dataviz` guidance, not improvised.
2. **`blk.persona-card.001`** — `customer-persona--icon-avatar-persona-grid` (0.78) plus 4 more
   persona specs. `persona-card` is already a canonical section archetype with corpus evidence.
3. **`blk.swimlane-journey.001`** — `process--staged-swimlane-journey` (0.78); `workstream-lane` and
   `phase-row` are both evidenced sections with no component.
4. **`blk.hero-panel-asymmetric.001`** — one shape serving two specs
   (`title--hero-panel-asymmetric` 0.76, `conclusion--hero-panel-asymmetric-closer` 0.72); title and
   closer bookends reuse the same anatomy across the corpus.
5. **`blk.scored-heatmap-matrix.001`** — `comparison--scored-heatmap-matrix` (0.76). Explicitly the
   sibling that `blk.ruled-comparison-table.001`'s anti-patterns forbid mixing with, so it needs to
   exist for that boundary to mean anything.

## Standing rule

**Re-derive blocks whenever the corpus grows.** Blocks were the one library layer Phase 9 skipped,
and nothing in validation or indexing complains. Consider adding a coverage check to
`build_indexes.py` that reports usable specs with no linked block, so this surfaces as a metric
rather than waiting for someone to try building a slide.
