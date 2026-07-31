# Full Sonnet extraction — dispatch tracker

**Owner ruling (checkpoint-5 §7.5): full extraction**, every non-duplicate page.

- 84 decks, **892 pages** (917 ready compendium pages minus 23 duplicate-flagged and minus the
  2-page organizer-instructions file now reclassified `brand-exemplar`).
- **113 batches**, ~12 pages each. Concurrency cap 20.
- Batch definitions: `workflows/learning/extraction-batches.json`.
- v1 corpus (test1-9) is **not** re-extracted — it already has full observation records.

**Ground truth is disk, not agent reports:**
`python workflows/learning/check_extraction.py`

## Standing instructions in every batch prompt

1. Read PNG renders only — the Read tool cannot render PDFs here.
2. **Update pass-1 records in place**; never rewrite `observation_id` / `source_id` / `page`.
3. Revise classification only on genuine disagreement, marking `classified_by: sonnet-pass2`.
4. `section-divider` and `ui-wireframe` are **canonical as of 2026-07-26** — use them.
5. Single-quote every free-text YAML value (recurring parse-failure mode).

## Wave log

**Batch numbers in `extraction-batches.json` are now obsolete for dispatch purposes.** Use
`extraction-resume.json` instead — see below.

### 2026-07-26: platform outage mid-stage

A Sonnet outage killed 15 of 20 in-flight agents (`stream stalled / no progress for 600s`;
the Agent tool itself reported `claude-sonnet-5[1m] is temporarily unavailable`). Several had
already written part of their batch before dying.

**No data was lost or corrupted** — each record is written whole, so a stalled agent leaves
completed pages intact and simply stops. Post-outage: 0 unparseable, 0 schema failures.

Recovery is by **missing page**, not by batch, because batches completed partially. Regenerate
the work list any time with the snippet that produced `extraction-resume.json`: for every ready,
non-`test`, non-`brand-exemplar` deck, a page needs work if its record is absent, unparseable,
or has no non-empty `sections` array — skipping pages flagged `duplicate-of:`.

**Resume batches are capped at 8 pages** (was 12). The stalls disproportionately hit the
longest-running agents, and a smaller batch loses less when one dies.

| | Status |
|---|---|
| Completed | 132/892 pages, 6 decks (validated clean) |
| `extraction-resume.json` | 129 batches / 760 pages remaining |
| Dispatched from resume list | smoke test (3) passed, then 12 more — 14 in flight |

**Do not hand-maintain a "done" list.** Regenerate `extraction-resume.json` from disk before each
wave; anything still missing reappears automatically, including pages skipped mid-wave when the
concurrency cap was hit. This is what made the outage recoverable without rework.

Dispatch is otherwise gated only by the 20-concurrent cap — send the next batch each time a
completion notification arrives.

## Defect class (f): title-banner blindness — and it manufactures fake hybrids

On `strategy-avalon-suntzu` p021-p023, pass-1 classified three consecutive pages purely on
diagram content-type (`process`, `process`/`market-sizing`, `roadmap`) while ignoring a large,
visually prominent **"APPENDIX D / E / F"** title banner on each. The deck actually runs a clean
six-page appendix block (A-F) sharing one banner register; pass-1 read three of the six and
missed the label on the other three.

**The consequence is worse than a mislabel.** p022 had been *escalated* as a genuine 50/50
`process`/`market-sizing` hybrid at 0.65. It was nothing of the kind — the tie was an artefact of
the missed banner. Once the label is read, the page is plainly `appendix` with `process`
secondary, and the escalation dissolves.

**Testable implication for the checkpoint:** some other escalated hybrids may be the same
artefact rather than real ambiguity. Before ruling on any hybrid escalation, check whether the
page carries an explicit label pass-1 failed to read. A hybrid that resolves once you read the
title is not a taxonomy problem.

This also means low pass-1 confidence is not a reliable signal of genuine difficulty — it can
equally mean "did not look at the header".

## WORST defect found: pass-1 fabricated a page record

`others-renew` is not merely shifted — it is shifted **and invented**:

- Real **p003** ("Implementation Strategy", 7-phase tables) had **no pass-1 record at all**.
  Pass-1 skipped the page and filed every subsequent page one slot early, through the whole deck.
- Pass-1's **p011** described "unclassified, blank page, ReNew logo only" at 0.25 confidence.
  **That page does not exist.** The real p011 is a "THANK YOU! We are open to Questions now :)"
  conclusion slide — which pass-1 had already consumed as its p010.

So the trailing record was not a misread of a real page. With the deck exhausted one page early,
pass-1 emitted a plausible-sounding blank-page record to fill the slot. The low 0.25 confidence
made it look like appropriate caution about a hard page, rather than an invented one.

**This is qualitatively worse than a shift.** A shift misfiles real observations; this
manufactures an observation of nothing. It is also self-concealing: a "blank page, low
confidence" record is exactly what a genuine blank page looks like, so no amount of
consistency-checking within pass-1 output would surface it. Only comparing against the render
does — which is what caught it.

Two decks now show whole-run shifts (`others-renew` 9 pages, `prod-analytics-salesforce-round2`
5 pages), and both lost real content in the process. **Treat every `unclassified` or blank-page
pass-1 record as suspect until its render is checked**, and never accept a page count from
pass-1 without confirming it against the render directory.

## Pass-1 reliability: extraction is doing real corrective work

Extraction re-reads every render, so it is also an audit of pass-1. Running count of records
carrying `quality_flags: [pass1-content-mismatch-corrected]` — pages whose stored pass-1
rationale described a *different slide* than the render shows:

**9 pages across 6 decks in the first ~180 extracted (~5%).**

Two failure shapes:
- **Page-index shift** — `finance-exchequer-iima-netmeds` p058-p060 and `finance-icici-submission`
  p006/p007 each had descriptions offset by one page.
- **Misread content** — e.g. a sub-section inside a panel described as a peer panel.

Consequences already handled:
- The `section-divider` promotion note in `docs/slide-archetype-taxonomy.md` cited netmeds p058 as
  evidence. p058 is a competitor matrix; the real divider is p059. Corrected in the doc, with the
  full evidence list re-verified against renders.
- The promotion decision itself strengthened rather than weakened: pass-2 removed one wrong page
  and added four right ones (netmeds p021, p038, p059; icici p006) — **11 pages across 4 decks**.

**This is why full extraction was the right call.** Under targeted extraction, roughly one page in
twenty would have carried a wrong archetype into synthesis permanently, with nothing downstream
able to detect it. Any page still marked "pass-1 only" should be treated as unverified.

## Race condition: never run the dedup marker while extraction agents are live

`mark_duplicate_pages.py` and the extraction agents write the same record files. Running the
marker mid-wave caused a real conflict on
`prod-analytics-salesforce-round3/p005.yaml`: the agent had the file open, saw it change
underneath, read the harness's file-modified notice as an injected instruction, judged the
`duplicate-of:` flag to be fabricated, and stripped it.

**The flag was correct** — that page is a 0.980 Jaccard match for `salesforce-round2` p005.
The agent's *instinct* was right (refuse to silently accept an unexplained modification of your
own work); only its conclusion was wrong, and it could not have known better.

**Rule: run `mark_duplicate_pages.py` only when no extraction agent is in flight, and run it
once more as a final pass after extraction completes.** Any flags lost to this race are restored
by that final run, since detection is recomputed from source text rather than accumulated.

## CORRECTION: exact-hash de-duplication was far too weak

The first dedup pass hashed normalised page text and found **23** duplicate pages. Near-duplicate
matching on word-token sets (Jaccard >= 0.95) finds **60** — **2.6x more**. The miss was not
marginal: whole decks slipped through because a re-export shifts a character or two per page.

**Five decks are effectively duplicates of decks already in the corpus:**

| Deck | Duplicate of | Pages |
|---|---|---|
| `marketing-myntra` | `test9` (v1) | 8/8 |
| `strategy-accenture-b-school-challenge` | `test1` (v1) | 6/6 |
| `marketing-marico-2` | `test8` (v1) | 5/5 |
| `finance-exchequer-iima-submission` | `finance-exchequer-iima-round-1` | 6/6 |
| `marketing-canvas-teamphoenix-xlri-copy-2` | `marketing-asian-paints-canvas` | 5/6 |

Three of the five duplicate **v1 corpus decks** — the compendium re-supplied material already
learned. Several more decks are 40-70% duplicated.

**Consequences:**
- The corpus is **~81 distinct decks, not 86**. Earlier counts overstated it.
- Without this, synthesis would have double-counted whole decks' worth of design evidence,
  inflating occurrence counts and confidence for exactly the patterns that appear twice.
- Some extraction effort was spent on pages now flagged duplicate. Not wasted — the records are
  still correct, they simply will not be counted twice.

**Lesson:** exact hashing tests byte identity, not sameness. For "is this the same slide", the
comparison has to tolerate the noise that re-export introduces.

## CORRECTION: a second watermark survived de-watermarking

Checkpoint-4 §6.1 reported "0 residual watermark text" and treated the watermark problem as
solved. **That verification was insufficient.** It checked *extracted text*, and the removed
watermark was a text operator — so it could only ever confirm what it had already removed.

An extraction agent reading a render spotted a **light-blue diagonal "Crack Tank"** still present
on `marketing-colgate-transcend-2025`. Confirmed by rendering the de-watermarked PDF: the mark is
visible in pixels while `crack` appears nowhere in the page text. It is therefore **not text** —
it is baked into a raster layer (that page carries a full-slide 960×540 image), so the
content-stream surgery could never have touched it.

**Do not attempt to strip it.** Removing a full-page raster would take the deck's real background
with it. The mitigation is the rule already in `CLAUDE.md` and in every extraction prompt — *a
watermark is never design signal* — and it is demonstrably working: the agent excluded it from
token readings and recorded `token_readings.watermark_note` instead of learning the blue.

Standing requirement: **verify image-based claims against images.** Text checks cannot confirm
the absence of a visual artefact.

**Scope is unknown, and I am not going to guess it.** An attempt to size it by finding images
present on every page of a deck came back at 12 of the first 25 files — but that test is
worthless, because a logo appears on every page too. It cannot distinguish a watermark from
brand furniture. What is actually established: **one confirmed deck**
(`marketing-colgate-transcend-2025`), and no evidence either way about the rest. Determining
real scope needs per-render pixel inspection, which is only worth doing if the mitigation starts
failing. It is not failing — agents are catching and excluding these unprompted.

## Systematic pass-1 section mislabel: key-message-banner vs. slide-title

Distinct from the page-shift bug and probably wider-reaching. On `ap-canvas-2024` an agent found
that **every content slide p002-p008** had its top banner coarse-labeled `key-message-banner`
when the text is a plain topic label ("SECONDARY RESEARCH", "COMPETITIVE LANDSCAPE") — a
`slide-title`. The same correction has now been made independently on `netmeds` p002, the
`exchequer` decks, and `ap-canvas-2021` p009.

`key-message-banner` requires a claim sentence with a "so-what". A topic label is a title.

**Consequence for synthesis:** `section-aggregate.json` and any required/optional share computed
from pass-1 `coarse_sections` will over-count `key-message-banner` and under-count `slide-title`.
Section-level aggregates must be rebuilt from extracted `sections`, never from `coarse_sections`.

**Answering the question an agent raised — is this deck-specific or corpus-wide? Corpus-wide.**
Measured at the halfway point: **107 pages across 26 decks** carry
`pass1-content-mismatch-corrected` — roughly a quarter of everything re-read, spanning 26 of the
42 decks completed so far. It is not a property of a few badly-labelled decks.

In render-verified records the true ratio is **`slide-title` 393 : `key-message-banner` 129, i.e.
3:1**. Pass-1 had it close to inverted. Any spec built on pass-1 section counts would have
treated a claim banner as the norm and a plain title as the exception — precisely backwards, and
it would have propagated into every generated slide's header.

## OPEN QUESTION for the checkpoint: does "appendix" mean position or content?

`strategy-renew-relead-8-0` forces a ruling the earlier divider/appendix boundary did not settle.
Pages p016-p019, p022, p023 sit *after* the appendix divider and are visually degraded — no deck
chrome, no green header chip, no logo, and in several cases pasted third-party screenshots
carrying **another organisation's branding**. The agent reclassified all six to `appendix`
primary, demoting their content archetype (team-intro, solution-overview, diagnosis,
market-sizing, comparison, kpi-dashboard) to secondary, and asked for a policy ruling.

The nuance that makes this genuinely hard: **p020 sits in the same appendix run but uses the
deck's own native green header chips.** So "after the divider" and "visually degraded" are not
the same set. A position rule and a design-care rule would classify p020 differently.

Two defensible rules:
- **Position** — anything after the appendix divider is `appendix`, content type as secondary.
  Simple, matches how a reader experiences the deck, but flattens real archetype variety.
- **Content** — keep the content archetype, add an `appendix-register` quality flag. Preserves
  retrieval value (a kpi-dashboard is still findable) at the cost of a fuzzier boundary.

Recommend **content**, because retrieval is the library's purpose and burying six real archetypes
under `appendix` costs more than the boundary ambiguity. But this is an owner decision — it
affects how much of the corpus's back half is reachable at all.

*Related and worth generalising:* the same agent flagged a pasted infographic carrying a third
party's logo (SRIRAM's IAS) as a non-design-signal brand artefact, reasoning by analogy to the
watermark rule. That analogy is right and should be written into the taxonomy: **borrowed
third-party collateral is not this deck's design evidence**, whether the intruding mark is a
distributor watermark or another firm's logo.

## Orchestrator ruling: appendix vs. section-divider (2026-07-26)

A bare "APPENDIX"/"ANNEXURE" card is a **`section-divider`**, not an `appendix`. `appendix` means
the dense backup *material*. Full rationale in `docs/slide-archetype-taxonomy.md`.

Applied mechanically to 8 pages whose own rationale called them dividers and which carried <3
extracted sections — **including 2 in the v1 corpus** (`test4` p007, `test6` p005). Each keeps
`classification.pre_boundary_rule_archetype: appendix` and `quality_flags:
[appendix-divider-boundary]`, so the change is auditable and reversible. Guard: 3+ extracted
sections means the page has real content and is left as `appendix` regardless of wording — that
correctly spared `finance-icici-submission` p007.

**v1 records were changed.** Those two pages feed already-approved family specs, so the affected
archetypes must be re-synthesised — which is happening anyway as the compendium merges in.

## An approved block's replication rule is contradicted by new evidence

`blk.chevron-nav-strip.001` states as a **fixed** replication rule:

> *"Dropped on the closing/conclusion slide in every deck that uses the block — removal signals
> the end of the argument."*

That held on the 9-deck v1 corpus. The expanded corpus both confirms and breaks it:

- **Corroborated** — `strategy-binance` (dropped on p008-p014 close), `others-renew` (dropped on
  p011), `strategy-ey-quest`, `strategy-lodha` (absent on p019 closer). Agents cited it
  unprompted as evidence the rule was real.
- **Contradicted** — `strategy-accenture-b-school-challenge-2023` keeps the strip on its
  conclusion slide, and inverts the active-state contrast (lighter = active) as well.

**Do not edit the block spec mid-extraction** — synthesis rebuilds these. But at synthesis this
rule must move from `replication_rules` (fixed) to `flexible_rules`, phrased as *usually* dropped
at close, with the Accenture deck cited as the documented exception.

**Second contradiction on the same block.** `others-rb-global-challenge` p011-p013 reuse the
chevron strip's *exact anatomy* as a consumer-journey indicator — a `phase-row`, not deck
wayfinding — and one instance drops the active/inactive contrast entirely. So the block's
`typical_section_archetypes` is too narrow as well as its drop-at-close rule being too strict.
`blk.chevron-nav-strip.001` is the most-linked block in the corpus and **two of its documented
properties have now been contradicted**; treat the whole spec as needing a rewrite at synthesis,
not a patch.

This is the first case of expanded evidence overturning something the v1 library asserted as
invariant. Expect more: any rule derived from 9 decks and stated as absolute is a candidate for
demotion once ~80 decks are in. **Rules asserted as fixed on thin evidence are more dangerous
than low confidence scores**, because generation treats them as constraints rather than defaults.

## New BLOCK candidates — the 5-block diagram set is incomplete

Distinct from archetype candidates. Independent agents, working different decks, each hit a
diagram shape that matches none of the five parametric blocks and **correctly declined to force
a match** rather than mislabelling it:

- **3x3 grid — 3 decks, every one found by REJECTING `two-by-two-matrix`.**
  `strategy-tatasteel` p006, `strategy-asianpaintschainreaction` p007,
  `strategy-flipkart-wired-7-0-hr-track` p006 (a Kano/Eisenhower-style prioritisation grid).
  Three agents reached the same conclusion independently: same *concept* as a 2x2 positioning
  grid, different cardinality, and `blk.two-by-two-matrix.001`'s anatomy specifies four quadrants.
  The third agent proposed the fix directly — generalise the block to an **N x N parameter**.
  **This forces a scoping decision at the checkpoint**, and it matters because 2x2 is now the
  best-evidenced engineered block (12 decks): either widen it to N x N positioning grids, or add
  a separate risk-heat-grid block. Leaving it ambiguous means agents keep declining real
  evidence — which is what happened here, twice.

- **Rectangular process-flow chain — now 3 decks.** `strategy-asian-paints-chain-reaction-submission-1`
  (p002, p003), `strategy-asianpaintschainreaction` (p003, p006). Rectangular nodes joined by
  one-way arrows. Note the variant split: the submission-1 deck closes with a loop-back, this deck
  is strictly linear. Consistently declined against `blk.flywheel-diagram.001` — correctly, since
  flywheel is arc-segmented and cyclical, not rectangular and linear.

- **Radial hub-and-spoke** — `strategy-bcg-redeisign` p004. Central node with fan-out spokes.
  Checked against `blk.flywheel-diagram.001` and rejected: spokes fan outward, they do not close
  into a rotational cycle. Different geometry, different construction recipe.
- **Rectangular process-flow chain** — `strategy-asian-paints-chain-reaction-submission-1` p002
  and p003 (twice in one deck). Rectangular nodes joined by directional arrows, one version
  closing with an explicit loop-back. Distinct from the flywheel, which is arc-segmented rather
  than rectangular-chain.
- **Site-plan / land-use schematic** — `strategy-lodha` p016. Colour-coded land-parcel diagram.
  Checked against `blk.pin-marker-map.001` and rejected: that block is region-outline-plus-pins,
  a geographic *network*, not a parcel schematic.

Also raised, at smaller scale: a `testimonial-card` (avatar + italic quote + attribution), a
lightweight `dashboard-widget-card` (no header chip, single sentence), a currency-pill stat
badge, and a `persona-card` block — the library currently has a `persona-card` *section
archetype* but no block schema for it.

**Why this matters:** the diagram set was engineered top-down from consulting convention
(funnel, flywheel, 2x2, pyramid, issue tree). The corpus is now showing which shapes real decks
actually use, and at least three fall outside that set. Evaluate at the checkpoint alongside the
archetype candidates — and note that each of these arrived *with* a documented rejection of the
nearest existing block, which is exactly the reasoning needed to justify a new one.

## STRONGEST section-archetype gap: the closing valediction ("Thank You")

Measured, not recalled — **15 decks** carry a closing "THANK YOU" zone, and because no archetype
fits, agents were forced to scatter it across **five different archetypes**:

| Archetype used | Count |
|---|---|
| `slide-title` | 7 |
| `executive-takeaway` | 7 |
| `hero-visual` | 2 |
| `reference-list` | 1 |
| `next-step-callout` | 1 |

Includes two v1 decks (`test4` p006, `test8` p021), so it is not a compendium artefact.

Every one of those assignments is wrong in the same way: a bare valediction states no takeaway,
carries no next step, is not the slide's title, and cites nothing. Three separate agents flagged
the forced fit unprompted before this was counted.

**Why it matters more than the count suggests:** this pollutes two archetypes that generation
depends on. `executive-takeaway` is supposed to mean "the condensed conclusion" — half its
occurrences here are the word "Thanks". Any spec or retrieval ranking built on those counts
inherits the error, and a generated deck could reasonably put a valediction where the argument's
conclusion belongs.

Recommend promoting a `closing-valediction` section archetype at the checkpoint. Evidence is
stronger and better distributed than anything else in this file.

## Candidate tally at ~71% extraction — the distribution is decisive

Counted mechanically across all render-verified records, duplicates excluded:

| Candidate | Decks |
|---|---|
| `candidate:legend-key` | **13** |
| *every other candidate* | **1 each** (52 of them) |

There is no middle. One candidate is corroborated across 13 unrelated decks; the other 52 appear
exactly once. That is an unusually clean promote/hold boundary — no judgement call needed on the
tail.

Together with the separately-measured `closing-valediction` gap (**15 decks**, counted by content
rather than slug because agents had no slug to use), that gives **two clear promotions** and 52
holds.

**The 52 single-deck candidates are not failures.** They are the taxonomy behaving as designed:
classifiers propose freely, evidence decides, and one sighting is not evidence. Several will
likely recur once the remaining ~29% is extracted — the tally should be re-run then, not treated
as final.

**Also note a candidate correctly *dismissed*:** pass-1 proposed
`candidate:digital-transformation-strategy` on `strategy-tvs` p003. Extraction assessed it as an
artefact — it restated the slide's topic domain rather than naming a distinct communicative
purpose, and nothing on the slide argued phasing, ownership or timing. Negative findings like
this matter as much as positive ones; without them the candidate list inflates with
subject-matter labels that are not archetypes.

## Section-archetype candidates raised during extraction

Extraction can propose *section*-level candidates the same way pass-1 proposed slide-level ones.
Collect them here; same rule applies — independent multi-deck recurrence before promotion, and
watch for the same pattern arriving under several slugs.

- `candidate:campaign-tagline-strip` — `marketing-airtelicreate`, now corroborated on 7 pages
  (p006-p013). A persistent bottom band carrying a campaign hashtag ("#BeLimitless"), distinct
  from `source-footnote-strip` (citations) and `logo-strip` (a mark, not a text tagline).
  **Still 1 deck** — multi-deck recurrence is the bar. Hold.

- **`candidate:legend-key` — now MULTI-DECK, likely promotable.** After standardising the slug,
  occurrences span `ap-canvas-2020-2` p004 (×2), `ap-canvas-2020-3` p006/p007,
  `ap-canvas-2024` p006, and **`marketing-drl-ac-dc` p009** — the last being a genuinely
  unrelated deck, which is what breaks the "one team's house style" objection. Evaluate for
  promotion at the checkpoint. Open sub-question: are the *colour-band* legend and the *icon*
  legend one archetype or two?

- **Slide archetypes misused as section archetypes — 13 pages.** `team-intro` (10), plus one each
  of `customer-persona`, `process`, `competitive-landscape`. Only `reference-list` legitimately
  exists in both taxonomies. Agents have also coined `team-attribution`, which is in neither.
  Low volume and not blocking, but it needs a checkpoint ruling: either add a team/attribution
  entry to the section taxonomy or map these onto `persona-card`. Until then they will not
  aggregate correctly.

- **LEGEND / KEY cluster — fragmenting, normalise before counting.** Three slugs for what looks
  like one concept, already across 2 decks:
  `candidate:legend-key` (ap-canvas-2020-2 p004, ×2 instances),
  `candidate:icon-legend-strip` (ap-canvas-2020-3 p006, p007),
  `candidate:column-group-legend` (ap-canvas-2020-3 p006, p007).
  This is the same failure that nearly lost `ui-wireframe` — six agents coining six names for one
  pattern, each looking too thin to promote. Merge to a single slug before evaluating, and check
  whether the "colour-band legend" and "icon legend" variants are genuinely one archetype or two.

- `candidate:zone-label-rail` — `marketing-amazon-2021` p002. Rotated vertical rail label marking
  which stacked band a zone belongs to. Note: rotated vertical label tabs are independently
  reported as a dominant structural device in the Asian Paints decks, so this may already have
  multi-deck support under a different description. Check at the checkpoint.

- `candidate:channel-plan-matrix` — `ap-canvas-2020-3` p011. Full-slide channel × targeting × cost
  matrix. 1 deck — hold.

- `candidate:survey-instrument-panel` — `marketing-amazon-2021` p012-p014 (6 instances). Flat
  screenshots of a third-party survey tool. May be better handled by widening `product-mockup`
  than by a new archetype — the underlying pattern is "embedded foreign UI".

## Next stage, already planned: deck token extraction

`workflows/learning/token-batches.json` — **84 deck-level token reports** (colour system,
typography, spacing rhythm, iconography, chart treatment), grouped **3 decks per agent = 28
batches**, using the `token-extractor` agent. The v1 corpus already has its 9 reports at
`observations/<deck>/_deck-tokens.yaml`; those are not re-run.

This stage can start as soon as section extraction finishes — it reads the same renders and does
not depend on the `sections` arrays, but running it after keeps one stage's failures from
confusing the other's coverage numbers.

## Post-wave hygiene (run every wave, before synthesis)

```
python workflows/learning/fix_records.py       # re-quote + canonicalise ids; must report 0
python workflows/learning/validate_specs.py    # must report 0 failures
python workflows/learning/check_extraction.py  # sections present on every expected page
```
