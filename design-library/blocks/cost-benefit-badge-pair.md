---
block_id: blk.cost-benefit-badge-pair.001
provenance: corpus
block_name: Cost/Benefit badge pair
block_purpose: Close an idea or plan slide with a paired verdict — a "Cost" badge
  and a "Benefit" badge, each with dashed leader lines to supporting stats.
typical_section_archetypes:
- stat-cluster
- executive-takeaway
- next-step-callout
anatomy:
- two filled circle badges (contrasting hues) labeled Cost and Benefit, in a footer
  band
- dashed leader lines from each badge to 1-3 bullet stats
content_slots:
- slot_id: cost-stats
  content_type: short-label
  constraints: 1-3 quantified items
  required: true
- slot_id: benefit-stats
  content_type: short-label
  constraints: 1-3 quantified items
  required: true
visual_rules:
- Recurs verbatim on 6 of 9 pages in its source deck — a footer convention, always
  the same position.
variants: []
source_references:
- source_id: src.test9
  pages:
  - 2
  - 4
  - 5
  - 6
  - 7
  - 8
confidence: 0.62
status: review-required
corpus_evidence:
  occurrences: 0
  decks: 1
  voices: 1
  note: No observation record in the 89-deck corpus links this block. Its only evidence
    is src.test9, which repeats the device on 6 of its own pages — and test9 is the
    deck that src.marketing-myntra re-exports, so this is one deck counted once, not
    two.
confidence_basis: 'single deck, 6 internal repetitions (rubric: single-source capped
  at 0.69; held at 0.62 because 88 other decks provide no corroboration)'
ruling_applied: '2026-07-28: RETAINED, not deprecated. By the same rule applied to
  family specs — 1 deck / 3+ pages is a thin repeating template rather than a one-off
  exemplar — a device used 6 times within one deck is a real pattern at deck scale.
  It is simply not corpus-wide, and its confidence now says so. Retrieval must not
  offer it as a corroborated convention.'
---

# Block: cost-benefit-badge-pair

Single-source (test9) but its most disciplined element. Review-required until corroborated;
worth keeping because "always end an idea slide with cost vs benefit" is a strong, reusable
rhetorical device.
