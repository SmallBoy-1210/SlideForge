# Retrieval Fit-Scoring Rules — v1

Contract for `retrieve-design-options` (implemented as a skill in Phase 6). Defines how
candidates are found and scored at both levels (FR-9A). The downstream orchestrator always
makes the final choice; retrieval only ranks and explains (FR-9, PRD §21).

## Request shape

A retrieval request is one entry of a **slide plan**
([slide-plan.contract.md](../retrieval/slide-plan.contract.md), validated by
`design-library/schemas/slide-plan.schema.json`). Retrieval reads this projection of it:
- `slide_intent` — from the entry's `intent` + `slide_archetype_hint`, mapped to a taxonomy
  archetype (record the mapping; say so when the hint is overridden)
- `sections_wanted[]` — inferred from `proof_mode` and the `must_include` evidence shape
- `content_profile` — `density_target` plus counted `must_include` items: stats, options,
  phases; chart data present?
- `register` — bookend | content | appendix (default: content)
- `style_hints` — optional family/brand preferences

`density_target` is a **scoring input, not decoration**: a `dense` plan against a family whose
`content_fit_rules` tolerate 1–2 panels is a content-fit violation, and a `sparse` plan against
a dense-compression family triggers that family's own sparseness anti-pattern. Score both
directions.

`forbidden_simplifications` and `appendix_eligible` do not affect scoring — they travel with the
plan into generation, where pre-fit and the stop rules enforce them.

A free-text request with no plan is still accepted (say so in the response), but it cannot be
scored on density or proof mode, and every candidate lands in the review tier below —
retrieval that cannot see the communication job cannot certify a candidate as safe.

## Candidate generation

1. Exact slide-archetype match via `indexes/by-archetype.json` → all its family specs.
2. Secondary-archetype matches (specs whose source slides carried the intent as
   `secondary_archetype`) → included, marked `match_basis: secondary`.
3. **Section composition fallback** (FR-5A): when < 2 usable full-slide candidates exist,
   assemble composition candidates from `indexes/by-section.json`: for each wanted section,
   the best-evidenced section treatments + linked blocks. Marked `match_basis: composed`.

## Scoring (per candidate)

**Slide-level fit (0-1)** = weighted mean of:
- archetype match: primary 1.0 / secondary 0.7 / composed 0.4 (weight 3)
- spec confidence (weight 2)
- register match (weight 1)
- style/brand-hint match against family `token_overrides` (weight 1)

**Section-level fit (0-1)**: against `sections_wanted` (or the archetype's required sections
when unspecified):
- coverage = |wanted ∩ spec sections| / |wanted|
- required-integrity = share of the spec's own required sections satisfiable by the brief
- content-fit = penalty for violating `content_fit_rules` (e.g. 6 options into a 3-option
  layout) — each violation −0.15, floor 0.
- Report per-section detail: `matched[]`, `missing[]`, `extra_required[]`.

**Overall** = 0.6 × slide-fit + 0.4 × section-fit. Never auto-select: return the top ≤ 5 with
scores, never fewer than 2 when the library has ≥ 2 candidates of any basis.

## Two-tier output: eligible vs. review

Ranked candidates are returned in **two named tiers**. Ranking alone made every warning
advisory — an orchestrator under time pressure reads the top row and proceeds, and the
governance principle that warnings are not decorative quietly stops binding. Tiering makes the
escalation structural: a review-tier candidate cannot be used without the orchestrator writing
down *why*, and that rationale belongs in the consuming project's audit note.

**Eligible** — usable without escalation. A candidate is eligible only when **all** hold:

- `status: usable` and `confidence ≥ 0.70`
- `match_basis: primary` or `secondary` (never `composed` — composition is a design act)
- ≥ 2 independent source decks, **collapsed by authoring team** (see the corpus-independence
  rule in CLAUDE.md: one team wrote eleven decks; eleven pages from that team is one source)
- no `block_choice_required` on any zone
- no anti-pattern triggered by the brief
- register matches the plan's `register`
- content-fit penalty 0 — no `content_fit_rules` violation, in either direction, against
  `density_target`

**Review** — everything else. Each review candidate states its **trigger** (the specific
condition above that failed), what accepting it costs, and what would clear it. Triggers, in
descending severity:

| Trigger | Why it blocks | Clears when |
|---|---|---|
| `confidence < 0.70` / `review-required` | Below the rubric's usable threshold | More source evidence (FR-10) |
| `anti_pattern_triggered` | The brief asks for what the family documents as a failure | The brief changes, or a different family |
| `block_choice_required` | A zone maps to several valid blocks; the library deliberately did not choose | Orchestrator names the block |
| `content_fit_violation` | Planned density outside the family's tolerance | Content re-planned, or family changed |
| `single_source` | One deck's habit is not a pattern | A second independent team's deck |
| `composed_basis` | Assembled from sections; no full-slide precedent | Never — inherent to composition |
| `register_mismatch` | Appendix treatment on a bookend, etc. | Register corrected |

Brand-scoped `token_overrides` are **not** a review trigger — substitution is mechanical — but
they remain a mandatory warning on every affected candidate.

**Both tiers are always returned**, even when eligible is empty. An empty eligible tier is a
finding, not an error: it says the library has no safe answer for this plan entry, and the
orchestrator is choosing under stated risk. Never promote a review candidate to eligible to
avoid an empty tier.

## Mandatory warnings on every response

- `review-required` status or confidence < 0.70 on any returned spec
- single-source specs (thin evidence)
- brand-scoped `token_overrides` (competition/client palettes that likely must be replaced)
- register mismatch (e.g. asking for appendix treatment on a body slide)
- known anti-patterns triggered by the brief (e.g. per-slide re-coloring of one framework)

## Gap statement

When no candidate reaches overall 0.4, return an explicit gap: nearest archetypes, the
weak-archetype list from `library-index.json`, and the FR-10 suggestion to add sample decks
covering the intent.
