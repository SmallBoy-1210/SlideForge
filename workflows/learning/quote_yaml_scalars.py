"""Repair frontmatter broken by an unquoted top-level scalar containing ": ".

The recurring failure when agents edit these files: prose is written as a plain YAML scalar, and a
sentence containing a colon-space then parses as a nested mapping key. Third occurrence in this
project — this time `block_link_basis: ... render-verified on test8 p17: none of the five ...`.

**Deliberately surgical.** `repair_block_yaml.py` reparses a whole document and re-dumps it, which
is fine for block files but dangerous for family specs: they nest `layout_zones`,
`section_archetypes`, `canvas` and `color_palette`, and an earlier reparse of that kind collapsed
`source_references` and `content_slots` into strings. This one only ever rewrites the single line
(plus its continuation lines) that fails, and touches nothing structured:

* a top-level `key: value` where the value is a plain scalar containing ": "
* its indented continuation lines, joined into one
* re-emitted as a single-quoted scalar with internal quotes doubled

Anything already quoted, block-scalar (`>`/`|`), list, or mapping is left exactly as found.

Usage: python workflows/learning/quote_yaml_scalars.py <dir> [--check]
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*): (\S.*)$")


def plain_start(value: str) -> bool:
    """True when the value begins a PLAIN (unquoted, non-block) scalar."""
    v = value.strip()
    return bool(v) and v[0] not in "'\"|>[{#&*"


def needs_quoting(joined: str) -> bool:
    """Test the JOINED value, not just its first line.

    The offending colon usually sits on a continuation line — `block_link_basis` opened harmlessly
    and only broke three lines later at "test8 p17: none of the five ...". Checking the first line
    alone found nothing and reported all seven files as needing a human.
    """
    return bool(re.search(r":\s", joined))


def fix_text(text: str) -> tuple[str, int]:
    """Quote every top-level plain scalar whose JOINED value contains a colon-space."""
    end = text.find(chr(10) + "---", 3)
    if not text.startswith("---") or end < 0:
        return text, 0
    lines, out, i, n = text[4:end].splitlines(), [], 0, 0
    while i < len(lines):
        m = KEY.match(lines[i])
        if not m or not plain_start(m.group(2)):
            out.append(lines[i])
            i += 1
            continue
        key, buf, start_i = m.group(1), [m.group(2).strip()], i
        i += 1
        while i < len(lines) and lines[i][:1] in (" ", chr(9)) and lines[i].strip():
            buf.append(lines[i].strip())
            i += 1
        joined = " ".join(buf)
        if needs_quoting(joined):
            out.append(key + ": '" + joined.replace("'", "''") + "'")
            n += 1
        else:
            out.extend(lines[start_i:i])
    return "---" + chr(10) + chr(10).join(out) + text[end:], n

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("target", help="directory of .md files with YAML frontmatter")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--only", nargs="*", default=None,
                    help="restrict to these stems; never touch a file an agent is still writing")
    args = ap.parse_args()

    fixed = skipped = 0
    only = {Path(o).stem for o in (args.only or [])}
    for f in sorted(Path(args.target).glob("*.md")):
        if only and f.stem not in only:
            continue
        text = f.read_text(encoding="utf-8")
        end = text.find("\n---", 3)
        if end < 0:
            continue
        try:
            yaml.safe_load(text[4:end])
            continue                                  # already valid; never touch it
        except yaml.YAMLError:
            pass
        new, n = fix_text(text)
        if not n:
            print(f"  {f.name}: broken but no unquoted-colon scalar found — needs a human")
            skipped += 1
            continue
        try:
            yaml.safe_load(new[4:new.find("\n---", 3)])
        except yaml.YAMLError as exc:
            print(f"  {f.name}: repair still does not parse, NOT written ({str(exc)[:60]})")
            skipped += 1
            continue
        if not args.check:
            f.write_text(new, encoding="utf-8")
        fixed += 1
        print(f"  {f.name}: quoted {n} scalar(s)")

    print(f"{'would fix' if args.check else 'fixed'} {fixed}; {skipped} need a human")
    return 0


if __name__ == "__main__":
    sys.exit(main())
