---
name: retrieve-design-options
description: Retrieve candidate slide designs from the design library for a slide intent/content brief, scored at both slide-archetype and section-archetype level with warnings and gaps. Never selects a final design - the requesting project's orchestrator decides. Use when a downstream project asks for design options for a slide.
---

> **Path resolution — `<LIB>` is the SlideForge library root.** Every `<LIB>/design-library/…`,
> `<LIB>/workflows/…` and `<LIB>/docs/…` path below lives under `<LIB>`, which is `${CLAUDE_PLUGIN_ROOT}` when
> SlideForge is installed as a plugin and the repository root when working inside the repo itself.
> Substitute it before running anything. A **bare relative path is always wrong** outside the repo:
> the cwd is the *consuming* project, so it resolves somewhere that simply does not exist and fails
> as "file not found" rather than as a path bug. The bundled Python scripts anchor themselves
> (`Path(__file__).resolve().parents[2]`), so once invoked with a correct `<LIB>` prefix they
> resolve the library from any working directory.

# Retrieve Design Options

Implements `<LIB>/workflows/retrieval/fit-scoring.md` (read it first — it is the contract).
Authority rule (FR-9, PRD §21): return ranked candidates with fit detail; NEVER pick for the
requester or present one option as "the" design.

## Procedure

1. **Parse the request.** The proper input is a **slide plan** entry
   (`<LIB>/workflows/retrieval/slide-plan.contract.md`). If the requester supplied one, validate it
   against `<LIB>/design-library/schemas/slide-plan.schema.json` and project it: `slide_intent`
   (from `intent` + `slide_archetype_hint`, mapped via `<LIB>/docs/slide-archetype-taxonomy.md` —
   note the mapping, and say so when you override the hint), `sections_wanted[]` (from
   `proof_mode` + `must_include`, via `<LIB>/docs/section-archetype-taxonomy.md`), `content_profile`
   (`density_target` + counted `must_include`), `register`, `style_hints`.

   If no plan was supplied, **offer to draft one** from the brief before scoring — it takes one
   pass and it is the difference between matching an archetype label and matching the
   communication job. Proceeding without one is allowed, but then no candidate is eligible
   (see step 4) and the response must say why.
2. **Generate candidates** from `<LIB>/design-library/indexes/`:
   - `by-archetype.json` → primary-match family specs;
   - secondary matches (specs whose sources carried the intent as secondary) — mark
     `match_basis: secondary`;
   - if < 2 usable full-slide candidates: compose from `by-section.json` + blocks
     (`match_basis: composed`).
3. **Score** each candidate exactly per fit-scoring.md: slide-fit (weights 3/2/1/1),
   section-fit (coverage, required-integrity, content-fit penalties), overall = 0.6/0.4
   blend. Read the actual spec files for `content_fit_rules`/`anti_patterns` before scoring
   content-fit.
4. **Split into two tiers and respond.** Apply the eligibility test in fit-scoring.md's
   "Two-tier output" section to every candidate, then return the top ≤ 5 **under two explicit
   headings**:
   - **Eligible (safe to use without escalation)** — passed every eligibility condition.
   - **Review (requires orchestrator rationale)** — each one names its `trigger`, what
     accepting it costs, and what would clear it.

   Both headings always appear, even when eligible is empty — that is a finding worth stating
   plainly ("the library has no safe answer for this plan entry"), never a reason to relax the
   test. A review candidate may absolutely be the right choice; it just may not be chosen
   silently, and the rationale belongs in the consuming project's `design-plan.md`.

   Each candidate carries: spec_id + file link, overall/slide/section
   scores, per-section `matched[] / missing[] / extra_required[]`, confidence + status, and
   ALL mandatory warnings (review-required, single-source, brand `token_overrides` to
   replace, register mismatch, triggered anti-patterns, **`block_choice_required`**).
   `block_choice_required` means one zone in that spec maps to several valid blocks and the
   library deliberately did not pick — surface it as an open decision naming the options, not as
   a defect. It matters most on `framework-diagram-zone`, where funnel / flywheel / pyramid /
   issue-tree / 2x2 are entirely different slides; on `evidence-block` the candidates are all
   plausible evidence containers and the choice is low-stakes. Include the fit *notes*, not just
   numbers — say why each candidate fits or falls short. When a candidate includes an
   `engineered` (non-corpus) block from `<LIB>/design-library/blocks/` — e.g. a 2x2 matrix, pyramid,
   or issue-tree diagram — say so explicitly and surface its `engineering_rationale`; it has
   no confidence score and should never be presented as equivalent to corpus-grounded evidence.
5. **Gap statement** when nothing reaches 0.4 overall: nearest archetypes, weak-archetype
   list from `library-index.json`, and the suggestion to add sample decks (FR-10).
6. **Multi-slide requests — no default template.** If asked for candidates across several
   slides/pages in one request, retrieve and score **each one independently** against its own
   archetype/section mix. Never let one early result become the template for the rest —
   applying a single uniform layout across a genuinely varied slide set is the most common
   and most damaging failure mode observed in downstream use (a rejected deck applying "one
   uniform navy-header + table/bullet template" to every slide is real, documented case
   history — see `<LIB>/workflows/planning/checkpoint-3-library-review.md` era gap findings).
   Flag it explicitly if the requester's brief seems to invite that shortcut.
7. **Single dense-page requests** (e.g. a strict 1-2 slide submission template): do not force
   a single slide-level archetype match. Prefer the section-composition path (step 2's third
   bullet) to assemble the page from independent section-archetype candidates, and name
   `spec.solution-overview.dense-infographic-summary.001` as a structural reference — it is
   the corpus's one example of a full argument compressed onto a single page.

## Output shape

Markdown to the requester (or JSON if asked): a ranked candidate table + per-candidate
detail blocks + warnings + an explicit closing line that the choice belongs to the
requesting orchestrator. **Always** state, in the response, which archetype/section each
slide or zone was matched to — this is what lets the requester (or a later reviewer) verify
retrieval genuinely happened rather than being silently skipped.
