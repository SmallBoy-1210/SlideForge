---
block_id: blk.issue-tree.001
provenance: corpus
engineering_rationale: The closest corpus evidence is a single unlabeled candidate_block_schema
  observation — "vertical-step-flow-with-branches" (src.test1 p004, a challenge/solution
  matrix with branching, not a true root-cause issue tree) — too thin and structurally
  different to ground a block on directly. Issue trees are a core diagnosis/problem-framing
  device in consulting work generally and docs/slide-archetype-taxonomy.md's `diagnosis`
  archetype implies root-cause decomposition, but no source deck used the canonical
  root→branches→ sub-branches form. Added as a reference construction for diagnosis-type
  content; re-evaluate once corroborated (FR-10).
block_name: Issue tree / branching diagram
block_purpose: Decompose a central question or problem into contributing branches
  (and optionally sub-branches) to argue root-cause structure.
typical_section_archetypes:
- framework-diagram-zone
- evidence-block
parameters:
  branch_count: 2-5 first-level branches
  sub_branch_count: 0-3 per branch (0 = single-level tree)
  orientation: vertical (root top, branches below — default) or horizontal (root left)
construction_notes: 'See workflows/generation/diagram-construction.md "Issue tree
  / branching diagram" recipe: one root node + branch_count child nodes via elbow
  connectors, each child optionally recursing one level into sub_branch_count grandchildren.'
anatomy:
- one root rect stating the central question/issue
- branch_count child rects connected to the root by elbow/orthogonal connector lines
- optional one level of sub-branch children beneath each branch
content_slots:
- slot_id: root
  content_type: sentence
  constraints: the central question, ≤ 12 words
  required: true
- slot_id: branches
  content_type: short-label
  constraints: 2-5 items, ≤ 6 words each
  required: true
- slot_id: sub-branches
  content_type: short-label
  constraints: 0-3 per branch, ≤ 6 words each
  required: false
visual_rules:
- Branches at the same level must be genuinely parallel/MECE in argument weight —
  uneven branch importance is a content-fit violation, not a styling choice.
- Cap at one sub-branch level; deeper trees should be split into multiple slides.
variants: []
source_references:
- source_id: src.strategy-avalon-suntzu
  pages:
  - 3
  - 8
  - 12
  - 13
  - 21
- source_id: src.strategy-ashok-leyland
  pages:
  - 4
  - 9
- source_id: src.prod-analytics-winzo-boss-2024
  pages:
  - 3
- source_id: src.prod-analytics-winzoboss5-national
  pages:
  - 7
- source_id: src.prod-analytics-winzoboss5-national-2
  pages:
  - 3
- source_id: src.strategy-flipkart-wired-7-0-hr-track
  pages:
  - 13
- source_id: src.strategy-lodha
  pages:
  - 4
- source_id: src.strategy-unstop-talent-park
  pages:
  - 2
confidence: 0.83
confidence_basis: 6 independent voices (mean 0.83, +0.00)
corpus_evidence:
  occurrences: 13
  decks: 8
  voices: 6
  attaches_to_sections:
    framework-diagram-zone: 13
  parent_archetypes:
    customer-persona: 3
    solution-overview: 2
    diagnosis: 2
    go-to-market: 1
    executive-summary: 1
provenance_note: Authored as an engineered block with no corpus evidence; the expanded
  corpus supplies 8 decks / 6 independent voices, so it is now corpus-backed. The
  anatomy was written before that evidence existed and should be checked against it.
---

# Block: issue-tree

Engineered — see `engineering_rationale`. The one adjacent corpus observation
(test1 p4's branching challenge/solution matrix) informed the connector style but was too
thin and structurally distinct to count as grounding evidence; confidence intentionally
left unset.
