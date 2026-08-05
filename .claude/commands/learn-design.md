---
description: Learn slide design from new sample decks in a folder (ingest, classify, extract)
argument-hint: [folder (default: Case Competition PPT)]
---

> **Path resolution — `<LIB>` is the SlideForge library root.** Every `<LIB>/design-library/…`,
> `<LIB>/workflows/…` and `<LIB>/docs/…` path below lives under `<LIB>`, which is `${CLAUDE_PLUGIN_ROOT}` when
> SlideForge is installed as a plugin and the repository root when working inside the repo itself.
> Substitute it before running anything. A **bare relative path is always wrong** outside the repo:
> the cwd is the *consuming* project, so it resolves somewhere that simply does not exist and fails
> as "file not found" rather than as a path bug. The bundled Python scripts anchor themselves
> (`Path(__file__).resolve().parents[2]`), so once invoked with a correct `<LIB>` prefix they
> resolve the library from any working directory.

Run the learn-slide-design skill on new source files.

Folder: $ARGUMENTS (default `Case Competition PPT/` if empty).

Invoke the `learn-slide-design` skill and follow it end to end for any sources that do not
yet have observation records. Finish by telling me whether `/build-library` should run.
