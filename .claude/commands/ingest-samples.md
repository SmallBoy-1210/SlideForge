---
description: Ingest new sample files only (manifests + renders), without classification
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

Ingestion-only pass for: $ARGUMENTS (default `Case Competition PPT/`).

1. Convert any new PPTX to PDF via PowerPoint COM (pattern: workflows/ingestion/convert-pptx.ps1).
2. Run `python <LIB>/workflows/ingestion/build_manifests.py` and `python <LIB>/workflows/ingestion/render_pages.py`.
3. Report the inventory delta: new sources, pages, hashes, duplicates, exclusions — and
   remind me that `/learn-design` runs the full learning pipeline when I'm ready.

Never modify or move the original files.
