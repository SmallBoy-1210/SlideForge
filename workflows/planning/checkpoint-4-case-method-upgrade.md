# Checkpoint 4 — Case-Method Upgrade (2026-07-26)

**Status:** awaiting owner review.
**Trigger:** analysis of Case360, IIM Lucknow's official case-competition compendium
(`Case Competition PPT/Compendium - Case Comp PPTs/Case360_Case Comp Booklet_Crack Tank_IIML.pdf`,
73 pages), compared against the case-solving workflows in use.

> **Scope note.** This checkpoint is filed in the SlideForge repo because the compendium arrived
> here and the checkpoint convention lives here — but the work itself is *outside* SlideForge's
> boundary. Nothing in `design-library/`, `workflows/learning/`, or the SlideForge skills was
> touched. SlideForge remains design-only. See "SlideForge implications" at the end for the one
> item that does affect this repo, which is **not** part of this change.

---

## 1. What the compendium contained

| Section | Pages | Content |
|---|---|---|
| Competition mechanics | 6–9 | 6 domain types; 3-round flow (screening → 2–10 slide submission → live presentation + Q&A); named data sources |
| Judging criteria | 10 | 6 buckets × 3 checks = 18 checks |
| Frameworks Fiesta | 11–41 | 27 frameworks in 4 clusters, each tagged with use cases |
| Blueprints Behind the Best | 42–71 | 26 winning/finalist decks reduced to their deliverable sequences, with domain and rank |

## 2. Gaps found in the existing workflows

Assessed against the compendium's judging rubric and the 26 winning-deck deliverable lists:

| # | Gap | Evidence | Severity |
|---|---|---|---|
| 1 | **No framework layer.** No workflow named a structuring device anywhere. | 30 of 73 compendium pages are a framework catalogue; rubric check 1.2 scores "are subtopics well-structured and properly categorised" | High |
| 2 | **No mandatory quantification step.** Impact was "state directionally if you can't quantify" — a get-out clause where the rubric expects a number. | Financial feasibility / projections / impact estimation appears in a majority of the 26 decks; rubric check 4.1 scores costs and resources | High |
| 3 | **Generic deck sequence applied to every domain.** One consulting-report shape regardless of whether the case was marketing, product, or finance. | Winning sequences differ sharply by domain — media plans vs. wireframes vs. financial models | High |
| 4 | **No competitive benchmarking step.** | Named deliverable in most decks across all four domains | Medium |
| 5 | **No rubric self-scoring gate.** | The 18 checks were a free checklist nobody was running | Medium |
| 6 | **No references/appendix requirement.** | Explicit deliverable in several winning decks | Medium |
| 7 | **No speaker notes / time allocation.** | Rubric check 5.3 scores time management; uncheckable without them | Medium |
| 8 | **Loose research-source discipline.** Source *types* prioritised, no named sources. | Compendium p.9 names specific databases | Low |
| 9 | **Risk over-weighted vs. financials.** Generic sequence had a standalone risk slide and no financials slide — the inverse of what places nationally. | Risk appears folded into "key challenges"/"feasibility check" in the winning set | Medium |
| 10 | **Screening round unhandled.** | Compendium p.8 describes round-1 quiz/video/simulation | Low |

## 3. What was built

### 3.1 Shared case-method library — `C:\Users\soura\.claude\case-method\` (new)

Project-agnostic, referenced by path from every project. Not copied into projects.

| File | Contents |
|---|---|
| `README.md` | Index, provenance scheme, precedence rule, scope boundary vs. SlideForge |
| `frameworks.md` | 29 frameworks in 4 clusters, use-case tags, a 5-step selection procedure, and a case-type → shortlist lookup |
| `deck-blueprints.md` | 4 domain blueprints derived from the 26 decks + all 26 raw listings for auditability |
| `judging-rubric.md` | The 18 checks, the precedence rule, and how to run the gate |
| `research-sources.md` | Named source registry with an access-reality column and source discipline rules |

**Provenance discipline applied** — mirroring how `provenance: corpus|engineered` works in the
design library, every item is marked `compendium` (stated in Case360), `derived` (synthesized
across multiple Case360 entries), or `added` (not in Case360 at all). The four blueprints are
`derived`; Porter's Five Forces and the MECE issue tree are `added` — both are named in
Case360's own introduction but never given a page, and the issue tree is the most broadly
applicable spine in the set.

**Two source defects flagged rather than silently fixed:**
- Case360's "4A's of Big Data" page has body text describing the *data value chain*
  (Acquisition/Aggregation/Analysis/Application) but a diagram labelled with the *4A's of rural
  marketing* (Awareness/Acceptability/Accessibility/Affordability). Both are recorded, under
  their correct separate names.
- Two blueprint listings are duplicated in the source (P&G repeats Colgate's sequence verbatim;
  TATA-Prod-Analytics repeats PwC-Public-Health's). Noted in the raw table and counted once.

### 3.2 `case-scaffolder` agent — rewritten (`C:\Users\soura\.claude\agents\case-scaffolder.md`)

Governs every *future* case project. Changes:

- **New canonical 12-step competition workflow** (was 10), adding **Step 3 framework
  selection**, **Step 9 quantification**, and **Step 12 rubric gate + Q&A simulation**.
- **New role: Quant Modeler**, included by default whenever the case needs numbers *constructed*
  rather than extracted. Rationale recorded in-file: extraction and construction are different
  skills, and cases shipping no exhibits need no Analyst but badly need a Modeler.
- **New Phase 2b: case-domain classification** (marketing / strategy / product-analytics /
  finance-ops-social) — drives blueprint selection and shapes the roster (e.g. product cases get
  explicit wireframe ownership; social-policy cases warrant an equity owner).
- **New Phase 2c switches**: detect a screening round, and detect when the brief leaves a major
  choice open (→ Step 0 selection matrix with a checkpoint).
- Phase 1 now requires extracting **published criteria/pillars/key questions verbatim**.
- Presentation-Maker spec now requires blueprint mapping, speaker notes with time allocation,
  and a references/appendix section.
- Challenger spec now requires the rubric gate with a below-3 blocking rule.
- Academic variant gained a framework-selection step and a conditional quantification step.
- **Precedence rule enforced throughout:** a brief's own rubric, pillars, or template always
  supersedes the library's defaults.

### 3.3 Existing projects updated

Both use **decimal insertions** rather than renumbering, so existing step references across
their agent files and registries stay valid. Mapping to canonical: 2.5→3, 7.5→9, 9.5→12.

**StratEdge 3.0 × BCG** — already the stronger of the two (it has a Modeler, an equity agent, a
Step 0 selection matrix, and grades against the brief's own published 5 criteria). Edits were
deliberately narrow:
- `CLAUDE.md`: added **Step 2.5 framework selection** (MECE issue tree spine built from the
  brief's own Key Question 1; PESTEL / value chain / RACI / stakeholder mapping as supporting
  lenses; portfolio and competitive frameworks explicitly rejected with reasons); added an
  **External reference libraries** section carrying the precedence rule — *BCG's five criteria
  are binding, the default 6×3 rubric is a supplementary sweep only*; Step 3 research questions
  now map to tree branches; Step 8 now names Blueprint D.
- `.claude/agents/orchestrator.md`: same Step 2.5 inline; Step 10 gained the supplementary
  delivery-side sweep; **Step 8 corrected** — it still said the submission format was unknown,
  which `CLAUDE.md` had already superseded with the confirmed 2-slide PDF format from Unstop.
- Steps 7.5 and 9.5 were **not** added: this project already covers canonical Step 9 inside its
  Step 7 (`modeler-sonnet`) and canonical Step 12 inside its Step 10 (`challenger-opus`).

**Airtel Case Comp** — the weaker workflow; all three insertions applied:
- **Step 2.5**: MECE revenue-decomposition spine (households × services per household × revenue
  per service), with STP, a quantified cross-sell funnel, 4P/channel economics, and the 4A data
  value chain as supporting lenses; BCG/Ansoff/VRIO/PESTEL rejected with reasons.
- **Step 3**: competitive benchmarking made mandatory; source registry wired in.
- **Step 7.5**: quantification made mandatory (sizing, unit economics, impact model,
  sensitivity, `value (Source, year)` on every figure). **Ownership gap flagged, not papered
  over** — this roster has no Modeler; number *construction* currently has no clear owner, and
  adding `modeler-sonnet` is recommended if the quant side proves thin.
- **Step 8**: generic 9-slide sequence replaced with **Blueprint A**, which is derived in part
  from an *Airtel National Winner* deck — the most directly relevant precedent in the corpus.
  The reason for replacement is recorded in-file: the old sequence carried a standalone risk
  slide and no financials slide, which is the inverse of what places nationally.
- **Step 9**: speaker notes with time allocation + references/appendix now required.
- **Step 9.5**: rubric gate with the below-3 blocking rule.
- Added an **External Case-Method Library** section with the precedence and scope-boundary rules.

## 4. Files changed

| File | Change |
|---|---|
| `~/.claude/case-method/README.md` | new |
| `~/.claude/case-method/frameworks.md` | new |
| `~/.claude/case-method/deck-blueprints.md` | new |
| `~/.claude/case-method/judging-rubric.md` | new |
| `~/.claude/case-method/research-sources.md` | new |
| `~/.claude/agents/case-scaffolder.md` | rewritten |
| `StratEdge-BCG Case Comp/CLAUDE.md` | Step 2.5, external libraries section, Step 3 + Step 8 edits, handoff order |
| `StratEdge-BCG Case Comp/.claude/agents/orchestrator.md` | Step 2.5, Step 8 correction + blueprint, Step 9 artifacts, Step 10 supplementary sweep, workflow header |
| `Airtel Case Comp/CLAUDE.md` | Steps 2.5 / 7.5 / 9.5, Step 3 / 8 / 9 / 10 edits, case-method section, checkpoint note |
| `SlideForge/workflows/ingestion/dewatermark.py` | new — see §6.1 |
| `SlideForge/workflows/ingestion/convert-pptx.ps1` | now recurses + mirrors subfolders; `-SrcDir`/`-OutDir` params; per-file error handling. Backward compatible with the original 9-deck run |
| `SlideForge/CLAUDE.md` | environment note: watermark handling + "a watermark is never design signal" rule |

No SlideForge design-library spec, schema, skill, index, or observation record was modified.
The two SlideForge changes are both ingestion-side and additive.

## 5. Decisions taken (for review)

1. **A shared library rather than per-project copies.** One source of truth; projects reference
   by absolute path. A stale copy is worse than no copy.
2. **Case-method kept out of SlideForge.** SlideForge's own boundary is explicit — design only,
   never strategy or content. Putting a framework registry inside it would break that. The two
   libraries are siblings: case-method decides what the slide says, SlideForge how it looks.
3. **Clean 12-step numbering for new projects; decimal insertions for existing ones.**
   Renumbering StratEdge would have meant editing step references across a 25 KB orchestrator,
   six other agent files, and a registry — real risk of introducing dangling references for a
   cosmetic gain. Mapping table recorded in both projects and above.
4. **Quant Modeler added to the default roster**, not folded into the Analyst.
5. **A brief's own rubric always outranks the compendium's.** Stated in the library README, the
   scaffolder, and both projects. A generic rubric applied over a specific one is how a
   submission scores well internally and badly externally.
6. **Source defects flagged, not corrected.** The 4A inconsistency and the two duplicated
   blueprint listings are recorded as observed, consistent with this repo's traceability norms.

## 6. SlideForge implications — *not part of this change*

The same folder that carried the compendium contains **125 real competition decks** across five
domains (Strategy 49, Marketing 31, Finance 22, Prod Analytics 14, Others 9), most with rank in
the filename. That is ~14× the current 9-deck corpus and is exactly the corpus expansion flagged
as blocked in [icons-infographics-extension.md](icons-infographics-extension.md) — it would very
likely let the three `engineered` blocks (`two-by-two-matrix`, `pyramid-diagram`, `issue-tree`)
earn real corpus confidence instead of staying unscored.

Two things to resolve before any ingestion, neither trivial:
- **Volume and size** — one PPTX is 285 MB; total corpus is large enough that render + classify
  + extract is a substantial run, not an incremental merge.
- ~~**Mixed source classes**~~ — **resolved 2026-07-26**: the owner manually removed case
  studies, templates and problem statements. The folders now hold solution decks only.

### 6.1 Watermark — investigated and resolved (2026-07-26)

79 of the 81 compendium PDFs carry a 45° grey "Crack Tank" watermark across the centre of
every page. Left in place this would have been a genuine corruption of the learning signal, in
three distinct ways: a repeated centre-page element that the section extractor can read as an
annotation-layer or branding zone; a #808080 leaking into palette tokens; and "Crack Tank"
appearing in every page's extracted text, polluting text-based classification.

**Investigated rather than assumed.** The mark is not flattened into the page image — it is a
single literal text-show operator (`(Crack\040Tank) Tj`, Helvetica-Bold 110pt, `0x808080`,
rotated 45°) appended to the end of each page's content stream. That makes removal surgical
rather than destructive: no redaction, no rasterising, no re-encoding of underlying content.

`workflows/ingestion/dewatermark.py` (new) deletes just that operator into
`source-materials/converted/dewatermarked/`, mirroring the folder structure. Originals are
never modified. Two safeguards, both of which earned their place during testing:

- **A coverage guard.** A file matching on under 90% of pages is reported, not silently cut,
  since a real slide could legitimately contain the word "Crack". One file tripped it —
  `Flipkart Wired 7.0 HR track` (13/23) — and inspection showed the cause is pre-existing
  damage in the source: pages 15–23 are empty, and page 14 has no watermark. Not a false
  positive, but that deck should be ingested at 13 usable pages, not 23.
- **Read-back validation.** The first run saved with `garbage=3`, which turned that same
  deck's malformed-but-readable page tree into a hard "cycle in page tree" — a cleanup pass
  damaging a source we could otherwise read. Now saved with `garbage=0`, and every output is
  reopened and fully traversed after writing; anything that fails is deleted and reported, so
  the original stays the source of record.

**Verified:** 79 files written, 0 page-count mismatches, 0 residual watermark text, and a
visual before/after diff on a rendered page confirming the mark is gone with all other content
pixel-identical. The 2 unwatermarked PDFs (`Marico` ×2) and the compendium booklet itself are
left alone.

**PPTX sources: checked and clean (2026-07-26).** `convert-pptx.ps1` was generalized to recurse
and mirror subfolder structure (backward compatible — the original 9 top-level decks still land
at the same output paths), then run over the 5 compendium `.pptx` files via PowerPoint COM: 5/5
converted, 73 slides, 0 failures, into `source-materials/converted/compendium/`. Re-running
`dewatermark.py --src` against that output found **no watermark on any of them**, confirmed
three ways: no matching text operator, no "crack" anywhere in extracted text, and visual
inspection of rendered pages. The club watermarked the PDFs it distributed but shared the
`.pptx` files in original form. Nothing to strip; those 5 need no cleaning step.

**Compendium booklet removed from the folder by the owner (2026-07-26)** — it was the club's
reference document, not a competition submission.

A defensive rule was also added to `CLAUDE.md`: if a watermark ever survives into a render, it
is never design signal — not a section, not a token.

### 6.2 Corpus state — ready to ingest

| | Count | Pages |
|---|---|---|
| Source PDFs | 81 | 864 |
| Source PPTX → converted PDFs | 5 | 73 |
| **Total decks** | **86** | **937** |
| — de-watermarked working copies | 79 | |
| — clean originals used as-is | 2 (Marico ×2) + 5 PPTX-derived | |

Against the current corpus of 9 decks / 99 pages, this is **~9.5× the decks and ~9.5× the
pages**. Known data-quality flag carried into ingestion: `Flipkart Wired 7.0 HR track` has 9
structurally empty pages (15–23) in the source; ingest at 13 usable pages, not 23.

### 6.3 Owner decision, 2026-07-26 — deferred, and rank is not a signal

**Ingestion is deferred.** The prep above is complete and the corpus is ready, but the
classification/extraction run does not start without an explicit go-ahead. The live library
stays at 9 decks / 99 pages.

**When it does run: every deck is treated equally, with no rank labels.** Filenames carry rank
("National Winner", "Campus Finalist", "National Semi-Finalist"). That rank must **not** be
recorded in manifests, must **not** become a `source_class` or any metadata field, and must
**not** weight confidence, synthesis, or retrieval ranking. No rank-filtered subset is to be
taken either — all 86 or none.

*Rationale:* design patterns earn confidence from occurrence count and cross-deck agreement,
which is what the confidence rubric already measures. Rank is a tempting proxy but an unearned
one — it reflects the strategy, the numbers, and the live pitch, and says close to nothing about
whether a *layout* is good. Letting it in would smuggle an unvalidated weight into a system
whose whole traceability discipline exists to prevent exactly that.

**Implementation note for `build_manifests.py` when the go-ahead comes:** rank strings must be
stripped from any derived `source_id`, `title`, or `company` field rather than carried through
from the filename. Source paths to use: `source-materials/converted/dewatermarked/` (79),
`source-materials/converted/compendium/` (5 PPTX-derived), originals (2 Marico).

Recorded in project memory as `corpus-growth-plan`.

---

## Review questions

1. Approve the shared case-method library location and structure?
2. Approve the canonical 12-step workflow for future scaffolds?
3. Airtel: add a `modeler-sonnet` agent to close the flagged quantification-ownership gap?
4. Corpus expansion: all 125 decks, a rank-filtered subset, or defer?
