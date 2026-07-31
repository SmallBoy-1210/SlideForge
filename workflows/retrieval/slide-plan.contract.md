# Slide-Plan Contract — v1

The bridge between source compression and design choice. A slide plan is what the consuming
project produces *after* reading its source material and *before* calling
`retrieve-design-options`, and it is the retrieval request (fit-scoring.md's "request shape" is
the thin projection of one plan entry).

**Why it needs a richer payload than an archetype label.** Retrieval scored against
`slide_intent` alone answers "what kind of slide is this?" — never "what communication job must
this slide do, and what may not be sacrificed doing it?" Those are different questions, and the
second one is where real decks fail. Two slides can both map to `executive-summary` and want
opposite families: one carries four numbers and a recommendation, the other compresses a
mandated ten-zone brief onto a single page. An archetype label cannot tell them apart; a density
target and a proof mode can.

Validated by `design-library/schemas/slide-plan.schema.json`, plus one rule the schema cannot
express: **`slide_id` uniqueness within a deck**. JSON Schema's `uniqueItems` compares whole
entries, so two slides sharing an id but differing elsewhere pass it — and a duplicate makes every
lookup by id ambiguous, since the id is the join key between plan, retrieval result and generated
artifact. `validate_specs.py` enforces it over any `*.slide-plan.json` in the repo.

A worked instance lives at [examples/chennai-water.slide-plan.json](../../examples/chennai-water.slide-plan.json).

## Shape

A plan is `{"deck_intent": ..., "slides": [ <entry>, ... ]}`. Each entry:

| Field | Required | Meaning |
|---|---|---|
| `slide_id` | yes | Stable kebab-case id, unique in the deck (`body-diagnosis`, not `slide-2`) — survives reordering |
| `intent` | yes | One sentence: what this slide *argues*, in the deck's own voice. Not a topic label |
| `slide_archetype_hint` | no | Taxonomy archetype if the author already knows it; retrieval may override and must say so |
| `register` | yes | `bookend` \| `content` \| `appendix` |
| `must_include[]` | yes | Evidence that cannot be dropped in compression. Each: `claim`, `source_ref`, and optional `evidence_grade` |
| `density_target` | yes | `sparse` \| `moderate` \| `dense` \| `maximum` — see the table below |
| `proof_mode` | yes | `preferred` plus `acceptable[]`, from: `table`, `chart`, `diagram`, `stat-cluster`, `cards`, `timeline`, `prose` |
| `appendix_eligible` | yes | What may be demoted to an appendix if the page overflows — `[]` means nothing may |
| `forbidden_simplifications[]` | yes | Compressions that would break the argument. `[]` is a legitimate value but must be deliberate |
| `decision_ask` | no | For closing/recommendation slides: what the audience is being asked to approve |
| `style_hints` | no | Family or brand preferences |

## Density targets

Defined in zones and words at the 12pt legibility floor on a 16:9 canvas, because that is what
actually constrains a slide. A "zone" is one addressable content region (a card, a stat cell, a
table, a chart, a flow node — not an individual bullet).

| Target | Zones | Body words | Typical use |
|---|---|---|---|
| `sparse` | 1–3 | ≤ 60 | Covers, section dividers, single-claim slides |
| `moderate` | 4–7 | 60–160 | Ordinary body slides |
| `dense` | 8–12 | 160–300 | Executive summaries, mandated single-page compressions |
| `maximum` | 13+ | 300–450 | Appendix workings; above ~450 words the page fails legibility regardless of family |

Density is a *target*, not a cap: `prefit.py` checks the plan against the chosen family's zone
geometry and reports feasibility. A plan whose word budget exceeds `maximum` is a planning
error — split the slide or move content to an appendix before retrieving.

## `forbidden_simplifications` — the field that earns its place

This is the plan's memory of what a compression pass must not quietly do. It is checked at
pre-fit, and any waiver logged against it during generation must be explicit. Real entries from
delivered decks:

- `"do not drop the evidence-grade tags — relocate them to an appendix instead"`
- `"do not merge the two body slides; the two-slide split is mandated by the brief"`
- `"never reduce type below the 12pt floor to win space — cut words instead"`
- `"the coverage figure must stay honest (≈17%, band 12–22%); do not round to a stronger number"`

Write them as prohibitions with a reason, not as style preferences. If a line would not change
what a generator does, it does not belong here.

## Worked example

```json
{
  "deck_intent": "Executive summary: Chennai water — problem, model, ask",
  "slides": [
    {
      "slide_id": "body-proposal",
      "intent": "The proposal pays for itself and protects the people it touches — approve the pilot.",
      "slide_archetype_hint": "executive-summary",
      "register": "content",
      "must_include": [
        {"claim": "₹233.6 cr new receipts over ten years", "source_ref": "report §7", "evidence_grade": "E"},
        {"claim": "Year-6 DSCR 1.69x against a 1.30x covenant", "source_ref": "report §8", "evidence_grade": "PV"},
        {"claim": "Coverage ≈17%, band 12–22%", "source_ref": "report §7", "evidence_grade": "E"}
      ],
      "density_target": "dense",
      "proof_mode": {"preferred": "stat-cluster", "acceptable": ["diagram", "cards"]},
      "appendix_eligible": ["price derivation", "kill criteria detail"],
      "forbidden_simplifications": [
        "do not drop the coverage band — an unqualified 17% overstates the claim",
        "do not move the decision ask off this slide; it is the close"
      ],
      "decision_ask": "Approve two government orders and an 18-month four-area pilot."
    }
  ]
}
```

## How retrieval consumes it

`slide_intent` ← `intent` + `slide_archetype_hint`; `sections_wanted[]` ← inferred from
`proof_mode` and `must_include`; `content_profile` ← `density_target` + counted `must_include`
items; `register` and `style_hints` pass through. `forbidden_simplifications` and
`appendix_eligible` do not affect scoring — they travel with the plan into generation, where
pre-fit and the stop rules enforce them.
