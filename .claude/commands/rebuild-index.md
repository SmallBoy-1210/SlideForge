---
description: Rebuild all design-library indexes and archetype READMEs from specs on disk
---

Run the deterministic index rebuild:

1. `python workflows/learning/validate_specs.py` — must report 0 failures; stop and report
   if not.
2. `python workflows/learning/build_indexes.py` — regenerates archetype READMEs and all five
   indexes under design-library/indexes/.
3. Report counts, newly usable specs, weak archetypes, and any integrity issues.

Indexes are always derived — never hand-edit files under design-library/indexes/.
