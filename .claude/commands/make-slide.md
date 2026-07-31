---
description: Generate an editable slide (spec JSON / PPTX JSON / VBA / HTML preview) from a chosen spec + content
argument-hint: <spec_id> <format(s)> — then provide content
---
> Paths below resolve against the **SlideForge library root** — two levels above this command file (`<root>/.claude/commands/`), not the current working directory.


Invoke the `generate-slide-from-spec` skill.

Request: $ARGUMENTS

If the spec_id, output format(s), or slot content is missing, ask for what's needed (list
available specs from design-library/indexes/by-family.json if helpful). Emit slide-spec JSON
first, then the requested derived format(s), into output/.
