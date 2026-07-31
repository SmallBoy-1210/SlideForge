---
description: Synthesize/update the design library from observation records (families, sections, tokens, indexes)
---

Invoke the `build-design-library` skill and follow it end to end: refresh aggregates, merge
new evidence into family specs (or draft new families via family-synthesizer), update the
section library and blocks, validate everything, rebuild indexes, and report deltas —
especially any specs whose confidence crossed 0.70 and remaining weak archetypes.
