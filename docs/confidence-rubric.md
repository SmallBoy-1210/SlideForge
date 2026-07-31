# Confidence Rubric

One 0-1 scale used everywhere a `confidence` field appears (classification, observation,
synthesized spec). Threshold: **≥ 0.70 = usable**, below = review-required (approved default).

## Scoring anchors

| Score | Meaning | Typical situation |
|---|---|---|
| 0.90-1.00 | Unambiguous | Textbook example; explicit labels ("Executive Summary"); multiple corroborating sources for a spec |
| 0.70-0.89 | Solid | Clear primary purpose, minor mixed signals; spec drawn from 2+ consistent examples |
| 0.50-0.69 | Uncertain | Hybrid slide, sparse signals, or spec from a single example — **review-required** |
| 0.30-0.49 | Weak | Competing interpretations equally plausible; degraded/scan-heavy source |
| < 0.30 | Guess | Do not persist as a real classification; escalate or mark `unclassified` |

## Level-specific guidance

- **Classification (per slide):** score reflects fit to the archetype's discriminating signals
  in the taxonomy. A confident hybrid = primary ≥ 0.70 *with* `secondary_archetype` recorded;
  a 50/50 hybrid = score < 0.70 and escalation.
- **Section extraction:** implicit per-record; if 2+ major zones on a slide resist section
  labeling, flag the record (`quality_flags: ["sections-uncertain"]`) regardless of slide score.
- **Synthesized specs:** start from the mean of contributing observation confidences, then
  adjust: +0.05-0.10 for ≥ 3 consistent sources; −0.10-0.20 for single-source specs or
  orchestrator-overridden conflicts. Cap single-source specs at 0.69 (always review-required)
  unless the orchestrator explicitly promotes them with a noted reason.

## Escalation ties (see CLAUDE.md ladder)

- Haiku < 0.70 or pass-disagreement → Sonnet re-run.
- Sonnet < 0.70, hybrids, `candidate:` proposals → orchestrator.
- Orchestrator may assign any score but must state the rationale in the record/spec.
