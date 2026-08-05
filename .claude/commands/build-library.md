---
description: Synthesize/update the design library from observation records (families, sections, tokens, indexes)
---

> **Path resolution — `<LIB>` is the SlideForge library root.** Every `<LIB>/design-library/…`,
> `<LIB>/workflows/…` and `<LIB>/docs/…` path below lives under `<LIB>`, which is `${CLAUDE_PLUGIN_ROOT}` when
> SlideForge is installed as a plugin and the repository root when working inside the repo itself.
> Substitute it before running anything. A **bare relative path is always wrong** outside the repo:
> the cwd is the *consuming* project, so it resolves somewhere that simply does not exist and fails
> as "file not found" rather than as a path bug. The bundled Python scripts anchor themselves
> (`Path(__file__).resolve().parents[2]`), so once invoked with a correct `<LIB>` prefix they
> resolve the library from any working directory.

Invoke the `build-design-library` skill and follow it end to end: refresh aggregates, merge
new evidence into family specs (or draft new families via family-synthesizer), update the
section library and blocks, validate everything, rebuild indexes, and report deltas —
especially any specs whose confidence crossed 0.70 and remaining weak archetypes.
