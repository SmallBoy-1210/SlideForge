# Checkpoint 7 — Synthesis Review (2026-07-26)

**Status:** awaiting owner rulings. Supersedes nothing; checkpoint 6's open items are folded in below.
**Scope:** section-library regeneration and family re-synthesis on the 80-deck corpus, complete.

---

## 1. Result

| | v1 published | New drafts |
|---|---|---|
| Family specs | 57 | **82** |
| Multi-deck | 8 (14%) | **66 (80%)** |
| `usable` (>= 0.70) | 2 (4%) | **42 (51%)** |
| Best-evidenced spec | single-source | **45 decks, 0.84** |

Plus **18 variant records** and **1 gap statement** holding evidence that is real but not yet a family.

Section library: **33 entries, all usable**, rebuilt from extracted `sections` on 956 pages /
5,258 section entries. Four PRD-baseline archetypes have evidence for the first time
(`option-column`, `owner-responsibility-box`, `milestone-row`, `dependency-note`).

**The v1 library was not wrong — it was starved.** 49 of its 58 specs rested on a single deck,
which is why almost none were usable. That was an artefact of a 9-deck sample, not of the design
space.

---

## 2. Three rulings already applied (all reduce spec count)

Nothing published changed except one deprecation; everything below happened in `_drafts/`.

**2a. Single exemplars are not families.** Of 114 initial drafts, 40 rested on one deck and 1-2
pages. A family implies a reproducible pattern; a single page is an exemplar. Publishing them
would have recreated the v1 flaw at four times the scale. Withdrawn into per-archetype
`OBSERVED-VARIANTS.md` records that preserve deck, page, confidence and observed treatment in
full, with explicit retrieval guidance not to return them as candidates. Any that later gains a
second independent deck gets promoted.

*Distinction that matters:* **1 deck / 3+ pages is a repeating template**, not an exemplar — those
were kept as thin families. A synthesis agent proposed demoting two of them; that would have been
inconsistent, and they stand.

**2b. `team-intro` gets a gap statement, not families.** Synthesis produced 6 families for 8
pages across 8 decks — one per deck. Only `split-band-photo-roster` (2 decks) survives. The gap
statement also records an adjacent finding from `title` synthesis: many decks carry team credits
*inside* the title slide, so `team-intro` may be genuinely thin rather than undersampled — a
different problem, and not one more decks would fix.

**2c. Deck count overstates independent evidence.** Eight groups (18 decks) are rounds or
draft/final versions of a **single submission**: Salesforce rounds 1/2/3, two Winzo pairs, RB,
IDFC, ReNew, Exchequer, and three Asian Paints Chain Reaction submissions. **The corpus is ~79
effective design voices, not 89.** 22 drafts now carry `effective_source_decks` and a
`lineage_note`.

*Caught by a synthesis agent, not by me* — it discounted `kpi-dashboard--metric-grid` from a raw
0.86 mean to 0.68 because 3 of its 4 decks were one team's rounds. A second agent found the
**identical named personas across two decks**, which is stronger evidence of shared origin than
filenames. When the discount was applied systematically, **0 drafts needed a confidence cap** —
every affected agent had already been appropriately conservative.

*Mostly not affected:* the ten `asian-paints-canvas` decks span 2018-2024 — different teams in an
annual competition, which is independent evidence. An earlier count of mine wrongly included all of
them and `test1-9`; corrected.

### 2c-bis. Lineage, re-tested against renders (2026-07-28)

Token extraction re-tested the lineage claims deck by deck. **Two new groups, one refinement, one
new *kind* of link — and the method matters more than the count.**

**New group: `canvas-2020-2` + `canvas-2020-3`.** One team at two competition stages, not two
teams. Filenames ("Campus Winner" / "National Finalist") are suggestive; the proof is content —
verbatim-identical interview quotes ("Student at NID Ahmedabad"), identical personas
(Sapna/42/Ludhiana, Srikanth/28/Bangalore), identical financial figures line-for-line, identical
campaign hashtags, blank team-name on `-2020-3` consistent with anonymised judging. They share the
chevron-nav + red-sidebar-tab device, which would otherwise have read as two decks corroborating a
pattern.

**New group: `canvas-round-2` + `canvas-2022-submission`.** An expanded re-export of one
submission — same 7-URL reference list, same team photo, same four Statista charts with the same
hand-added blue-star annotations, same campaign names. Volunteered by the agent, unprompted.

**Refinement, Salesforce.** Confirmed one team across all three rounds (identical members,
personas Andrew/Emma, the same fictional wireframe script down to the drug name). But **"one voice"
is too strong**: round1 → round2 is a *rebuild* — new breadcrumb device, renamed and re-illustrated
flagship solution, double the pages, three new content types — while round2 → round3 is incremental,
six pages carried over near-pixel-identical. Best modelled as **two design generations**: pool
r2+r3, keep r1 separate.

**Confirmed, WinZO.** `winzo-boss-2024` + `-2024-2` are a genuine pair (verbatim personas and
quotes). `winzoboss5-national` is genuinely independent — different team, season and case, zero
content overlap.

**A new kind of link: shared authorship without shared submission.** `marketing-rebel-foods` and
`marketing-itc-interrobang-2024` are different competitions and different sponsors but share team
members ("Team Zodiac, IIM Lucknow"). Not a lineage group — but similarity *between these two
specifically* is weaker evidence than similarity between strangers. Flagged in both records.

**Also worth noting:** `canvas-teamphoenix-xlri-copy-2` is a singleton despite its filename — no
non-"copy" sibling exists anywhere in the corpus. The agent checked before assuming.

**Revised: 10 groups / 22 decks, ~77 effective voices from 89 decks.**

### The methodological finding underneath this

**`mark_duplicate_pages.py` cannot establish lineage, and its silence is not evidence of
independence.** Take the `canvas-round-2` pair: page-level Jaccard across its five comparable pages
gives `0.000 / 0.375 / 0.445 / 1.000 / 1.000`, and the last is a 4-token page correctly skipped as
unfingerprintable. **Exactly one page gets flagged.** The script is right on every page — a revised
submission genuinely rewrites most of its own text — but the deck-level relationship is invisible
to it. Read the flag count alone and you would call these two independent decks.

Every lineage group in this corpus was found by content identity a reader recognises and a token
set cannot: verbatim quotes, named personas, figures line-for-line, the same reference list and
team photo. Several were found *after* the script had run and found nothing. The docstring now says
so, so the next pass does not mistake page hygiene for a voice count.

---

## 3. The finding with the largest downstream consequence

**One-page compression is the corpus's dominant summary treatment, not an outlier.**

Two independent syntheses reached this from different archetypes:

- `solution-overview--dense-panel-grid-pitch` — **45 decks (43 effective), 0.84 usable.** It
  absorbs `spec.solution-overview.dense-infographic-summary.001`, which v1 recorded as an
  *atypical one-off* and which downstream projects cite as *the* reference for compressing an
  argument onto one page. Its skeleton recurs in ~38 of 56 decks.
- `executive-summary--dense-panel-compression-grid` — **9 independently branded decks, 0.85
  usable.** Dense grid of chip-labelled panels condensing problem + evidence + recommendation with
  one dominant payoff zone.

**Action needed:** downstream references (e.g. the Airtel project's `CLAUDE.md`) point at the old
spec id. I have not edited another project's manual. Re-pointing them is your call.

---

## 4. Defect class 7: classification and extraction disagree

**13 records are classified as an archetype whose defining section is absent**, at 0.75-0.85
confidence — not low-confidence escalations:

- **6 `comparison` pages** with no `comparison-criterion-row` or `option-column`. Three are
  consecutive (`test8` p014-016, sections just `[insight-card, slide-title]`) — a template run,
  not three independent errors.
- **3 `customer-persona`** with no `persona-card` (two independently flagged by a synthesis agent).
- 1 each in `kpi-dashboard`, `risk-mitigation`; plus 2 further `comparison`.

This is detectable **only after extraction**, by cross-checking the two layers. I have not
auto-corrected: a mismatch could mean the classification is wrong, the extraction missed a
section, or the taxonomy's defining signal is too strict — all three need looking at, and 6 of the
13 feed `comparison--ruled-criterion-matrix` (17 obs / 8 decks), the largest comparison family.

---

## 4z. Defect class 7 RESOLVED — and the taxonomy was wrong more often than the records

*Added 2026-07-29. Supersedes §4's "13 records" framing.*

All 18 coherence mismatches (13 originally reported, plus 5 in archetypes §4 did not cover) were
render-verified. **The outcome inverts the assumption behind the defect class.**

| Verdict | Count | Meaning |
|---|---|---|
| **(c) signature too strict** | **9** | The record was right; the *rule* was wrong |
| (a) classification wrong | 5 | Genuine misclassification, reclassified |
| (b) extraction missed a section | 1 | Section added |
| genuinely ambiguous | 3 | Already escalated at 0.55-0.60; left alone |

**Half the "defects" were the checker's fault, not the corpus's.** `comparison` has three
structural variants — ruled matrix, card grid, and spatial 2×2 — and the library's own family fork
already documents all three (`ruled-criterion-matrix`, `insight-card-grid`,
`quadrant-scenario-chassis`). Requiring a criterion row flagged the other two as broken. Likewise a
Balanced Scorecard is a legitimate `kpi-dashboard` whose targets live in a table rather than in big
numerals, and a feature roadmap is a legitimate `roadmap` with no temporal zone at all.

### The design decision that matters most here

**The signature was NOT widened to accommodate them.** Two `customer-persona` records both contain
`framework-diagram-zone`: one is a genuine aggregate-segment persona, the other a decomposition tree
that was genuinely misclassified. **Widening the signature to accept the first would have silently
suppressed the second.** Sections alone cannot separate them; only the render can.

So verified variants are marked per record with `coherence-reviewed-accepted` and skipped, and the
rule stays sharp. 18 → **3 open**, all three already-escalated hybrids. A new genuine mismatch still
surfaces; a reviewed one never resurfaces.

### Two by-products

- **A new candidate archetype**, `candidate:success-metrics-framework` — pages that *define* which
  KPIs will measure an initiative, with zero live values. Two independent decks, both previously
  `kpi-dashboard` at 0.85-0.87. Held at candidate, not promoted; a third occurrence promotes it.
  Registered in the taxonomy.
- **Three block links recovered** that extraction had missed, including two genuine 2×2 grids —
  `two-by-two-matrix` rose 16 → 17 decks. This confirms the standing caveat that block link counts
  are a floor: extraction ran before the 2×2 was re-parameterised, so grids were declined against
  the old four-quadrant spec.

*One consequence to carry forward:* `strategy-ashok-leyland` p004 moved from `customer-persona` to
`diagnosis`, so `blk.issue-tree.001`'s parent-archetype tally needs re-deriving at the next
synthesis pass.

## 4x. Shared tokens re-synthesised (2026-07-30) — the last Phase 9 stage

All five token files now rest on 89 decks, replacing the 9-deck v1 synthesis. **Every signal carries
its own provenance**: counts where re-verified, `v1-evidenced` where it still rests on the original
nine. Mixing those silently was the thing to avoid — a 9/9 claim and a 70/86 claim look identical
once written as a confidence number.

Every file carries the **83% IIM Lucknow caveat in its frontmatter**, so anything consuming a token
sees whose conventions it inherited.

### Four v1 claims the corpus corrected

| Claim | v1 | 89 decks |
|---|---|---|
| Title convention | label-style dominant (7/9); so-what titles "consistently only in test1" | **a genuine fork** — 35 decks argued titles, 22 label-style |
| White working canvas | 0.95, rule = "never colour-flood a content slide" | 70/86 — **10 decks run a dark canvas deck-wide**; the rule forbade something they do deliberately |
| Nav dropped at close | "universally dropped on the closing slide" | **conditional** on a dedicated closer existing |
| Tool-default palettes mark pasted evidence | 0.75, offered as a family discriminator | **1 record in 89 decks** — downgraded to 0.35, unusable for discrimination |

The title one is the most instructive. A raw keyword scan returned 64 of 87 decks "mentioning"
so-what titles, which reads as overwhelming dominance. Polarity-scoring turned that into 35 for /
22 against / 30 silent. **A deck saying "titles are topic labels, not so-what claims" mentions
so-what claims.** That failure mode has now appeared at block level, at candidate-token level and
here.

### What is genuinely new

- **The corpus is bimodal**, not normally distributed: 43 decks score ≥0.85 consistency and 15 score
  <0.60, with a thin middle. "The average deck" is not a real object; synthesis must not blend the
  two populations.
- **The four exclusion categories** are now stated at the top of `colors.md`, with the operative
  question — *not "what colours are here" but "whose brand is this?"*
- **Render-measured rules** are folded in where they bind: the legibility floor into `typography.md`
  and `spacing.md`, the mark budget into `charts.md`. These came from building slides, not reading
  them, and they are the only rules in the token set the corpus could not have supplied.
- **One place the corpus is explicitly not a good model** — dual-axis charts, used by 11 decks.
  Recorded as an observed variant with generation directed away from it, under the distinction that
  *the corpus is authoritative about the medium, not about inference.*

## 4y. Escalation ladder closed (2026-07-30)

The three records left escalated after coherence review are resolved. **Coherence mismatches: 0.**
The ladder ends at the orchestrator, so leaving records escalated indefinitely would give it no
terminus — a hybrid staying a hybrid is a decision, but it has to be *made*.

| Record | Was | Now | Reason |
|---|---|---|---|
| `hul` p010 | financial-waterfall 0.60 | **retained**, accepted variant | The bridge argument is fully present (chained multiples → DCF → EV → Equity Value), drawn as tables not a plotted waterfall. Same precedent as the Balanced Scorecard satisfying `kpi-dashboard` through a targets table. |
| `publicis-sapient` p005 | customer-persona 0.58 | **process** | The record's own rationale says persona signals are *absent*; half the canvas is an 8-step journey flow. A primary whose signals are documented absent cannot stand. |
| `salesforce-round3` p010 | risk-mitigation 0.55 | **solution-overview** | `risk-mitigation` needs a risk paired with a mitigation; this page has mitigations with no co-located risk — a solution being described, not a risk managed. |

Confidences were deliberately **not** raised. Two remain genuine hybrids; resolving the primary
archetype does not make the page unambiguous, and inflating the score would hide that.

**Three candidate archetypes are now registered** rather than living in record flags:
`candidate:success-metrics-framework` (2 decks — a third promotes it),
`candidate:deal-structuring` (1), `candidate:trust-compliance-architecture` (1). The two
single-occurrence candidates are held under the same rule that withdrew 40 single-source family
drafts: one page is an exemplar, not a pattern.

## 4a. The corpus is not 89 independent voices, and the reason is structural

Two findings from token extraction, both of which change how the library should describe itself.
Neither invalidates the learned patterns — the decks are real and the patterns are in them — but
both change what the patterns are *evidence of*.

### 62 of the 75 decks that name an institution are IIM Lucknow

**83% of the corpus comes from one business school.** The remainder is a long tail: XLRI 3,
IIM Calcutta 2, JBIMS 2, and one each from IIM Bangalore, ISB, IIM Kozhikode, IIM Mumbai, SIBM and
NITIE. (14 decks name no institution.)

So what this library has learned is, to a first approximation, **how IIM Lucknow teams build case
decks** — not how case-competition decks are built in general. Every corpus-wide claim inherits
that. The `dashed-border callout box` candidate, currently the strongest shared-token signal in the
corpus, is drawn overwhelmingly from decks by one institution's students, who take the same courses
and see each other's work.

This does not make it wrong. A convention held that consistently across 5+ years, dozens of
sponsors and many teams is a real convention. But it should be published as **an IIM Lucknow-weighted
consulting-deck vocabulary**, with the concentration stated, rather than as "how case decks look".
The honest framing costs nothing and prevents a downstream project over-trusting it.

**This was invisible until now** because institution is not in the manifests — it lives on title
pages and in footer chrome, which only render-reading surfaces.

### Eleven teams authored more than one deck; one authored six

Lineage analysis had been asking "are these two files the same submission?" That misses the case
the corpus is actually full of: **one team entering many unrelated competitions.**

**14 teams authored more than one deck.** The largest:

| Team | Decks | Spread |
|---|---|---|
| Lucknow Nawabs | **11** | ICICI, IDFC ×2, Canvas ×2, Samsung, RB ×2, Chain Reaction, TVS, Wipro |
| Luminaries | **5** | Canvas 2024, AB InBev, Ashok Leyland, Avalon Sun Tzu, EY Quest |
| Phoenix | 4 | Asian Paints Canvas (multiple years) |
| Zodiac | 3 | ITC Interrobang, Rebel Foods, ReNew |
| ProdWizz / ProdWizards | 3 each | Salesforce rounds / WinZO (already known lineage) |

**One team wrote 12% of the corpus.** Lucknow Nawabs' 11 decks span finance, marketing and
strategy across at least seven different sponsors.

**Name-based attribution undercounts, and cannot be fixed by better matching.** The same three
people appear as "Team Mavericks" on `strategy-sparsh-iimb-submission` and as "Team Lucknow Nawabs"
on `strategy-tvs`. Teams rename themselves between competitions, so roster overlap — not team name
— is the true signal, and only render-reading surfaces it. The script's counts are therefore a
floor, not a census.

Nothing about these files is duplicate — different sponsors, years, problem statements. Their
*content* is genuinely independent evidence. But their **design habits are one hand's handwriting**,
and design habits are exactly what shared-token synthesis counts. An agent comparing three
Luminaries decks found the same dashed-border boxes, the same photographic-hero bookend reused
between title and close, and the same diagonal-arrow-plus-%CAGR annotation. That reads as three
independent confirmations and is one.

**Three relationships, needing different treatment** — conflating them would be the error:

- `same-submission` — rounds or re-exports. Count once. (Existing lineage handling.)
- `same-team` — one team, many competitions. Discount **visual-token** corroboration; archetype and
  section evidence stays independent.
- `shared-members` — overlapping personnel (Rebel Foods / ITC Interrobang; ProdEnthusiasts /
  Prodalytics share all three members). Flag, do not auto-discount.

**Crucially, team correlation is not automatic and must be tested per team.** Lucknow Nawabs across
two competitions showed **no durable house style** — the apparent overlap was fully explained by
both decks adopting Asian Paints' own colours, and their execution discipline diverged sharply
(0.85 vs 0.55). Luminaries *does* carry habits across competitions. Same institution, opposite
answers. `workflows/learning/team_attribution.py` produces the candidate groups; each still needs a
verdict, and the script's own docstring records why its output is a lead rather than a finding.

**This also resolves an open item.** The flagged "IDFC template lineage" question turns out to be
two separate facts: `finance-idfc` and `finance-idfc-submission` are both Lucknow Nawabs (same
team), while `finance-idfc-fame-2024` is Team Reinvention Crew. So the shared maroon header bars and
dashed-box grid span *different* teams at the same institution — which is evidence for the
institutional-house-style reading above, not for a competition template.

### Two source names that mislead (manifest-level, low urgency)

Both found by agents checking the deck against its own filename rather than trusting the suffix:

- **`strategy-wipro-round-2` is not a round 2.** The deck names its competition "B-PRO 2.0"
  throughout; the corpus filename mis-parsed the version number as a round. No content anywhere
  references an earlier submission or a qualifying stage. The suffix invents a lineage relationship
  that does not exist — exactly the kind of false signal the content-identity test is meant to
  catch. Treat as a standalone submission. (It is also a **seventh Lucknow Nawabs deck**.)
- **`prod-analytics-product-decipher-iim-sambalpur-2024` is an IIM Lucknow deck.** Its title slide
  reads "Team ProdEnthusiasts / IIM Lucknow"; IIM Sambalpur is the competition *host*. Harmless
  once known, but the suffix encodes host-institution while every other suffix encodes sponsor —
  worth a manifest note so the institution tally is not misread later.

## 4c. Token extraction complete: 89/89 decks, and what it found

Every deck now has a `_deck-tokens.yaml`. Four candidate shared tokens were tested by asking agents
to **corroborate or contradict**, and to treat clean negative cases as equally valuable. Counts
below collapse decks by confirmed authoring team, so one team's habit counts once.

| Candidate | Confirm (decks/voices) | Contradict | Mixed | Read |
|---|---|---|---|---|
| **dashed-border container** | 21 / **19** | 11 | 33 | Strongest. Promote as a *shape* token |
| numbered circular step-badge | 18 / **18** | 6 | 2 | Solid, and every deck an independent voice |
| diagonal-arrow + `%CAGR` | 10 / **8** | 25 | 13 | **Weaker than it looked** — contradicted 2.5:1 |
| ring/donut as labelled counter | 1 / **1** | 28 | 2 | **Refuted. Drop it** |

**The dashed-border container should be modelled decoupled from colour.** Its border hue is never
stable — orange, green, violet, navy, red, black, cyan, gold and magenta all appear, sometimes
*two or three within a single deck and page*, keyed to meaning rather than brand. Its role varies
too (quote box, methodology panel, structural grouping, chart-bar highlight). What recurs is the
shape and the "this is one grouped or cited thing" semantics. Genuine clean negatives exist
(TVS, Vodafone, BigBasket use solid borders exclusively), which is what makes the positive
evidence worth trusting.

**Two candidates I would not have caught without the polarity split.** A raw mention count gives
`donut-as-counter` support from 85 of 89 decks — because nearly every deck mentions donuts, to say
its own are genuine proportion charts. Counting mentions would have promoted a token the corpus
overwhelmingly rejects. The same error inflated `cagr-arrow`. This is the block-evidence counting
mistake from earlier in the project, in a new place:
**a rejection is not a citation.** `workflows/learning/candidate_tokens.py` scores polarity per
key/value unit and reports both columns; its docstring records the two bugs that produced the
inflated first pass.

**Corpus consistency is bimodal**, not normally distributed: 43 decks score ≥0.85 (systematic
template discipline) and 15 score <0.60 (visually fragmented), with a thin middle. Mean 0.77,
median 0.82. Worth carrying into synthesis — "the average deck" is not a real object here.

## 4b. Defect class 8: de-watermarking silently failed on 6 decks

**`watermark-stripped` in a manifest does not mean the deck is clean.** `dewatermark.py` deletes
the PDF *text operator* that draws the Crack Tank mark. Where the mark is raster — a placed image,
or composited into a photo's pixels — there is no operator to delete, so the script finds nothing,
reports success, and the page reaches extraction still carrying a grey/blue diagonal that is the
redistributor's stamp, not design.

Confirmed on six decks so far: `marketing-colgate-transcend-2025`, `marketing-p-g-peakathon`,
`marketing-samsung-submission`, `others-jsw-2023`, `prod-analytics-winzo-boss-2024` and
`-2024-2` — several found *unprompted* by extraction agents who then excluded the colour
themselves. `workflows/learning/watermark_register.py` maintains the standing list.

**Two things follow.**

1. **No ruling needed on palette contamination** — the agents caught it. Every confirmed deck has
   the mark recorded in `watermark_note` and excluded from its palette. This is the escalation
   ladder working as designed.
2. **A mechanical detector is not the answer, and I stopped building one.** A geometric scan can
   only find the mark in its *placed-image* form; where it is composited into a photo there is no
   object to measure. The agents read rendered pixels, which is the only view that sees both forms.
   The register therefore ledgers agent findings rather than re-deriving them, and its docstring
   records where its prose-parsing is known to misfire.

**One genuine record-level defect, fixed.** `test5/p015` recorded a third-party tool's tiled
"Educational use only" licence stamp as a `source-footnote-strip` **section**, and admitted its
`#BDBDBD` to `dominant_colors`. Left in place it would have taught generation that a source strip
may be diagonal grey text tiled across the whole canvas. Section and colour removed, audit trail in
`quality_flags`; schema validation still passes corpus-wide at 0 failures. Nine other
"watermark"-named sections were checked and are correct — decks' own footer logos, loosely worded.

## 5. Rulings requested

### Carried from checkpoint 6 (still open, now better evidenced)

1. **Promote `legend-key`?** Section aggregate: **35 occurrences / 21 decks**. Recommend yes.
2. **Promote `closing-valediction`?** 15 decks. Currently scattered across `slide-title`,
   `executive-takeaway`, `hero-visual`, `reference-list`, `next-step-callout`. **Half of
   `executive-takeaway`'s occurrences here are the word "Thanks"** — generation could place a
   valediction where the argument's conclusion belongs. Recommend yes.
3. **Re-parameterise `blk.two-by-two-matrix.001` to N x N + plotted variant?** Now evidenced by
   **four independent agents**: three 3x3 grids correctly declined because the block specifies four
   quadrants; plotted-scatter variants in `renew-relead` p012 (21 plotted points),
   `itc-interrobang` p010 (13), `publicis-sapient` p003, `winzo-boss-2024-2` p006,
   `asian-paints-canvas-2024` p005. One agent supplied a false positive to guard against: a "2x2
   grid" that is four unrelated charts in a 2x2 *arrangement*. Recommend yes.
4. **Appendix register — position or content?** Still blocking `appendix--degraded-post-divider-backup`
   (6 obs, single-source, 0.58, drafted deliberately unresolved). Recommend **content** (keep the
   archetype, add an `appendix-register` flag) because retrieval is the library's purpose.
5. **Logo-only divider** — widen `section-divider` or add `brand-bumper`? One instance, no text at
   all, contradicting the archetype's "one large section name" signal.
6. **Rewrite `blk.chevron-nav-strip.001`?** Two documented properties contradicted: its
   drop-at-close rule (broken by `accenture-2023`) and its archetype scope (three decks reuse the
   exact anatomy as a content `phase-row`). Most-linked block in the corpus.

### New from this stage

7. **Merge the 82 drafts into final specs?** This replaces the 57 published specs in place, per
   your earlier approval. `source_references` preserve all prior evidence.
8. **How to handle the 13 coherence mismatches** — re-classify, re-extract, or relax the
   taxonomy's defining signals? Affects the largest `comparison` family.
9. **`financial-waterfall` gap** — one observation, itself 0.60 and escalated, and the classifier
   noted the defining visual signal is absent (the "bridge" is tables, no waterfall chart). No
   family drafted. Accept as a known gap, or resolve the `candidate:deal-structuring` proposal?

---

## 6. Note on agent judgement

Worth recording because it shaped the result. Agents repeatedly declined to produce output that
would have looked like progress:

- Refused to draft `financial-waterfall` from a sub-threshold, signature-absent record.
- Refused to pair `agenda`'s two observations — *"one example each of two incompatible
  treatments"* — despite two sources meeting the rubric's numeric bar.
- Left 16 of 36 `problem-framing`/`competitive-landscape` observations unclustered rather than
  minting families per deck.
- Rejected `blk.funnel-diagram.001` on a slide **labelled "funnel"** because no taper was drawn.
- One noticed my consolidation sweep running concurrently, left the orchestrator-owned file alone,
  and flagged its own drafts as demotion candidates rather than pre-empting the call.

The library's credibility rests on those refusals as much as on the clusters.
