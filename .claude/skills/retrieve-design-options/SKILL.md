---
name: retrieve-design-options
description: Retrieve candidate slide designs from the design library for a slide intent/content brief, scored at both slide-archetype and section-archetype level with warnings and gaps. Never selects a final design - the requesting project's orchestrator decides. Use when a downstream project asks for design options for a slide.
---

# Retrieve Design Options

Implements `workflows/retrieval/fit-scoring.md` (read it first — it is the contract).
Authority rule (FR-9, PRD §21): return ranked candidates with fit detail; NEVER pick for the
requester or present one option as "the" design.

## Procedure

1. **Parse the request** into: `slide_intent` (map free text to a slide archetype via
   `docs/slide-archetype-taxonomy.md`; note the mapping), `sections_wanted[]` (map content
   elements to section archetypes via `docs/section-archetype-taxonomy.md`),
   `content_profile` (counts/volumes), `register` (bookend|content|appendix; default
   content), `style_hints`.
2. **Generate candidates** from `design-library/indexes/`:
   - `by-archetype.json` → primary-match family specs;
   - secondary matches (specs whose sources carried the intent as secondary) — mark
     `match_basis: secondary`;
   - if < 2 usable full-slide candidates: compose from `by-section.json` + blocks
     (`match_basis: composed`).
3. **Score** each candidate exactly per fit-scoring.md: slide-fit (weights 3/2/1/1),
   section-fit (coverage, required-integrity, content-fit penalties), overall = 0.6/0.4
   blend. Read the actual spec files for `content_fit_rules`/`anti_patterns` before scoring
   content-fit.
4. **Respond** with the top ≤ 5, each carrying: spec_id + file link, overall/slide/section
   scores, per-section `matched[] / missing[] / extra_required[]`, confidence + status, and
   ALL mandatory warnings (review-required, single-source, brand `token_overrides` to
   replace, register mismatch, triggered anti-patterns, **`block_choice_required`**).
   `block_choice_required` means one zone in that spec maps to several valid blocks and the
   library deliberately did not pick — surface it as an open decision naming the options, not as
   a defect. It matters most on `framework-diagram-zone`, where funnel / flywheel / pyramid /
   issue-tree / 2x2 are entirely different slides; on `evidence-block` the candidates are all
   plausible evidence containers and the choice is low-stakes. Include the fit *notes*, not just
   numbers — say why each candidate fits or falls short. When a candidate includes an
   `engineered` (non-corpus) block from `design-library/blocks/` — e.g. a 2x2 matrix, pyramid,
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
   history — see `workflows/planning/checkpoint-3-library-review.md` era gap findings).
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
