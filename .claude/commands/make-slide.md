---
description: Generate an editable slide (spec JSON / PPTX JSON / VBA / HTML preview) from a chosen spec + content
argument-hint: <spec_id> <format(s)> — then provide content
---

> **Path resolution — `<LIB>` is the SlideForge library root.** Every `<LIB>/design-library/…`,
> `<LIB>/workflows/…` and `<LIB>/docs/…` path below lives under `<LIB>`, which is `${CLAUDE_PLUGIN_ROOT}` when
> SlideForge is installed as a plugin and the repository root when working inside the repo itself.
> Substitute it before running anything. A **bare relative path is always wrong** outside the repo:
> the cwd is the *consuming* project, so it resolves somewhere that simply does not exist and fails
> as "file not found" rather than as a path bug. The bundled Python scripts anchor themselves
> (`Path(__file__).resolve().parents[2]`), so once invoked with a correct `<LIB>` prefix they
> resolve the library from any working directory.

Invoke the `generate-slide-from-spec` skill.

Request: $ARGUMENTS

If the spec_id, output format(s), or slot content is missing, ask for what's needed (list
available specs from design-library/indexes/by-family.json if helpful). Emit slide-spec JSON
first, then the requested derived format(s), into output/.
