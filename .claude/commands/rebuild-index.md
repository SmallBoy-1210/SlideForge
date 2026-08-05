---
description: Rebuild all design-library indexes and archetype READMEs from specs on disk
---

> **Path resolution — `<LIB>` is the SlideForge library root.** Every `<LIB>/design-library/…`,
> `<LIB>/workflows/…` and `<LIB>/docs/…` path below lives under `<LIB>`, which is `${CLAUDE_PLUGIN_ROOT}` when
> SlideForge is installed as a plugin and the repository root when working inside the repo itself.
> Substitute it before running anything. A **bare relative path is always wrong** outside the repo:
> the cwd is the *consuming* project, so it resolves somewhere that simply does not exist and fails
> as "file not found" rather than as a path bug. The bundled Python scripts anchor themselves
> (`Path(__file__).resolve().parents[2]`), so once invoked with a correct `<LIB>` prefix they
> resolve the library from any working directory.

Run the deterministic index rebuild:

1. `python <LIB>/workflows/learning/validate_specs.py` — must report 0 failures; stop and report
   if not.
2. `python <LIB>/workflows/learning/build_indexes.py` — regenerates archetype READMEs and all five
   indexes under design-library/indexes/.
3. Report counts, newly usable specs, weak archetypes, and any integrity issues.

Indexes are always derived — never hand-edit files under design-library/indexes/.
