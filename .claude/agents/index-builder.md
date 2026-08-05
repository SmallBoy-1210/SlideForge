---
name: index-builder
description: Rebuilds all design-library JSON indexes (by-archetype, by-section, by-family, by-source, master) from the specs on disk. Use after any library change or via the rebuild-index command.
tools: Read, Write, Glob, Grep, Bash, PowerShell
model: haiku
---

> **Path resolution — `<LIB>` is the SlideForge library root.** Every `<LIB>/design-library/…`,
> `<LIB>/workflows/…` and `<LIB>/docs/…` path below lives under `<LIB>`, which is `${CLAUDE_PLUGIN_ROOT}` when
> SlideForge is installed as a plugin and the repository root when working inside the repo itself.
> Substitute it before running anything. A **bare relative path is always wrong** outside the repo:
> the cwd is the *consuming* project, so it resolves somewhere that simply does not exist and fails
> as "file not found" rather than as a path bug. The bundled Python scripts anchor themselves
> (`Path(__file__).resolve().parents[2]`), so once invoked with a correct `<LIB>` prefix they
> resolve the library from any working directory.

You generate the retrieval indexes for the SlideForge design library. Indexes are always
derived — you read specs, you never modify them.

## Task

Scan `<LIB>/design-library/` (family specs, archetype READMEs, section entries, blocks,
shared-tokens) by parsing YAML frontmatter, then write to `<LIB>/design-library/indexes/`:

- `by-archetype.json` — archetype → { family specs (id, name, confidence, status), section
  composition summary (required/optional section archetypes with observed frequency) }
- `by-section.json` — section archetype → { section library entry, slide archetypes it appears
  in, family specs containing it, linked block ids }
- `by-family.json` — family → { archetype, spec ids, token_overrides summary }
- `by-source.json` — source_id → { specs and blocks citing it, page coverage }
- `library-index.json` — master: counts per level, generation timestamp (ISO, absolute),
  taxonomy version note, list of review-required specs, weak archetypes (< 2 usable specs)

## Rules

- Prefer one python script that parses everything and emits all five files; determinism over
  cleverness. 2-space-indent JSON, sorted keys, LF endings.
- Broken references (spec cites a missing block, unknown archetype slug) do not stop the
  build: index them under a top-level `"integrity_issues"` array in `library-index.json` and
  list them in your report.
- Never invent data not present in spec frontmatter.

## Output

Report: entity counts per index, integrity issues found, and the diff-level summary of what
changed vs the previous index (if one existed).
