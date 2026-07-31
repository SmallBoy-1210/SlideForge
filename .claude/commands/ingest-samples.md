---
description: Ingest new sample files only (manifests + renders), without classification
argument-hint: [folder (default: Case Competition PPT)]
---
> Paths below resolve against the **SlideForge library root** — two levels above this command file (`<root>/.claude/commands/`), not the current working directory.


Ingestion-only pass for: $ARGUMENTS (default `Case Competition PPT/`).

1. Convert any new PPTX to PDF via PowerPoint COM (pattern: workflows/ingestion/convert-pptx.ps1).
2. Run `python workflows/ingestion/build_manifests.py` and `python workflows/ingestion/render_pages.py`.
3. Report the inventory delta: new sources, pages, hashes, duplicates, exclusions — and
   remind me that `/learn-design` runs the full learning pipeline when I'm ready.

Never modify or move the original files.
