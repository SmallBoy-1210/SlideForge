# Pass-1 classification dispatch tracker

62 batches / 917 pages / 85 compendium decks. Concurrency cap is **20 subagents** — dispatch in
waves as slots free.

Batch definitions: `workflows/learning/classification-batches.json`.
**Ground truth is the records on disk, not this file:**
`python workflows/learning/check_coverage.py [--escalations]`

## Dispatch state

| Batches | Status |
|---|---|
| 1-49 | dispatched (17 re-dispatched after a false "renders missing" report) |
| 50-57 | dispatched |
| **58-62** | **NOT YET DISPATCHED** |

## Known issues and rulings needed

**1. Unparseable YAML (fixed, but recurring).** Classifiers write `rationale` unquoted; slide
titles contain colons and double quotes, so the record fails to parse and is silently dropped
from every aggregate. 61 records repaired by `fix_records.py`. Root cause fixed in
`.claude/agents/slide-classifier.md` (explicit single-quote requirement) and the instruction is
now repeated in each batch prompt. **Re-run `fix_records.py` after every wave** and confirm it
reports 0 before any synthesis.

**2. Agents falsely reporting missing files.** Two agents claimed renders/pages were absent when
they were present on disk. Never accept an agent's "missing" claim — verify with the filesystem.

**3. `candidate:` archetype proposals — orchestrator ruling required.** Multiple independent
decks converged on the same two gaps, which is the signal that they are real rather than
one-off:

- **section-divider** — proposed as `candidate:section-divider` (finance-exchequer-iima-netmeds
  p3/p16/p47/p53/p58) and `candidate:qa-section-divider`
  (marketing-asian-paints-canvas-2024 p22). Sparse title-only slides marking section
  boundaries. Currently mis-scored 0.25-0.65 because no archetype fits.
- **UI wireframe / prototype walkthrough** — proposed under *five different slugs* by five
  agents: `candidate:ui-wireframe-prototype`, `candidate:ui-wireframe-display`,
  `candidate:ui-prototype-walkthrough`, `candidate:ui-prototype-flow`, `candidate:ui-wireframe`,
  plus `candidate:product-mockup-specification` as a secondary. Batch prompts from 38 onward
  standardise on `candidate:ui-wireframe`; earlier variants need normalising before aggregation
  or the evidence will be split across six slugs and each will look too thin to promote.
- **candidate:competition-brief** — `finance-exchequer-iima-round-2-instructions`. Not a slide
  archetype at all; see item 4.

**4. Source-class corrections needed.**
- `finance-exchequer-iima-round-2-instructions` is **organizer instructions, not a team
  submission** (confirmed visually by the classifier). Set `source_class: brand-exemplar` in
  `_source-metadata.yaml` keyed by sha256, and exclude from synthesis.
- The compendium was owner-curated to solution decks only, so this one slipped through; worth a
  second look for other instruction/template files.

**5. Duplicate / near-duplicate content within the corpus.** Not errors, but they will
double-count evidence in synthesis if not handled:
- `finance-exchequer-iima-round-1` ≡ `finance-exchequer-iima-submission` (identical content)
- `finance-idfc` ≈ `finance-idfc-submission` (first 3 pages identical)
- `strategy-rb` vs `strategy-rb-submission` (suspected; classifier asked to confirm)
- `strategy-asianpaintschainreaction-roundppt` — byte-identical duplicate, already excluded at
  manifest stage as `duplicate-suspect`
- `finance-sud-life` p004 ≡ p005 (duplicate page inside one deck)
- `marketing-p-g` blueprint listing in Case360 duplicated Colgate's — unrelated to this, noted
  in the case-method library

**6. Blank/damaged pages.** `strategy-flipkart-wired-7-0-hr-track` carries 9 structurally blank
pages (manifest flag `blank-pages:9`); classify as `unclassified` + `quality_flags:
[blank-page]`. `others-renew` p011 also reported blank.
