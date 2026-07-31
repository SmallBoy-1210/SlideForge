"""Repair block frontmatter broken by unquoted prose containing a colon.

An anatomy-verification agent wrote list items as plain (unquoted) YAML scalars. Prose is fine
that way until a sentence contains ": " — at which point YAML reads everything before the colon as
a mapping key and the document stops parsing:

    - Marker position is fixed per list: left-of-label in a row/vertical list, or
      above-label in a tile/grid; both are corroborated ...

`Marker position is fixed per list` becomes a key, `left-of-label in a row...` its value, and the
following indented continuation has nowhere to attach.

The fix is not to strip the colons — the sentences are correct and the colon is doing real work.
It is to join each item's continuation lines and re-emit it as a **quoted** scalar, which
`yaml.safe_dump` does automatically once the structure is parsed. So this reads the frontmatter with
a small tolerant parser that understands only what these files contain (top-level keys, lists of
prose, and lists of flat mappings), then re-dumps it properly.

Deliberately narrow: it does not attempt to be a general YAML recovery tool. It runs only on files
that currently fail `yaml.safe_load`, and leaves valid files untouched.

Usage: python workflows/learning/repair_block_yaml.py [--check]
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
BLOCKS = REPO / "design-library" / "blocks"

KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$")
ITEM = re.compile(r"^-\s+(.*)$")
MAP_ITEM = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$")


def unquote(s: str) -> str:
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "'\"":
        s = s[1:-1]
        if s.startswith("'") or "''" in s:
            s = s.replace("''", "'")
    return s


def parse(fm_text: str) -> dict:
    """Tolerant reader for the shapes these block files actually use."""
    data: dict = {}
    key = None
    items: list = []
    scalar: list[str] = []

    def flush_scalar():
        nonlocal scalar
        if key is not None and scalar:
            data[key] = unquote(" ".join(x.strip() for x in scalar))
        scalar = []

    def flush_items():
        if key is not None and items:
            data[key] = list(items)

    lines = fm_text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        m = KEY.match(line)
        if m and not line.startswith((" ", "-")):
            flush_scalar()
            flush_items()
            items = []
            key, rest = m.group(1), m.group(2).strip()
            if rest in (">", "|", ">-", "|-"):
                buf = []
                i += 1
                while i < len(lines) and (lines[i].startswith(("  ", "\t")) or not lines[i].strip()):
                    buf.append(lines[i].strip())
                    i += 1
                data[key] = " ".join(x for x in buf if x)
                key = None
                continue
            if rest:
                data[key] = yaml.safe_load(rest) if rest[0] in "[{0123456789" else unquote(rest)
                key = None
            i += 1
            continue

        m = ITEM.match(line)
        if m and key is not None:
            # Collect the item's own lines, preserving indentation, so a structured item
            # (mapping, possibly with a nested list) can be re-parsed as written.
            raw = [line]
            i += 1
            while i < len(lines) and lines[i].startswith((" ", "\t")) and lines[i].strip():
                raw.append(lines[i])
                i += 1

            # Try the structured reading FIRST. Prose-joining a mapping destroys it: an earlier
            # version collapsed `- source_id: src.foo` + `  pages:` + `  - 2` into the string
            # "source_id: src.foo pages:", which validated as "not of type object" and silently
            # wrecked every source_reference in two files.
            try:
                parsed = yaml.safe_load("\n".join(raw))
                if isinstance(parsed, list) and len(parsed) == 1 and isinstance(parsed[0], dict):
                    items.append(parsed[0])
                    continue
            except yaml.YAMLError:
                pass  # genuinely prose containing a colon — fall through

            joined = " ".join(x.strip() for x in
                              [m.group(1)] + [r.strip() for r in raw[1:]]).strip()
            items.append(unquote(joined))
            continue

        if key is not None:
            scalar.append(line)
        i += 1

    flush_scalar()
    flush_items()
    return data


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    # Never rewrite a file an agent may still be writing: a concurrent edit in this project once
    # had an agent read a file-modified notice as an instruction and strip a correct flag.
    ap.add_argument("--only", nargs="*", default=None,
                    help="restrict to these filenames (stems or names)")
    args = ap.parse_args()

    only = {Path(o).stem for o in (args.only or [])}
    fixed = 0
    for f in sorted(BLOCKS.glob("*.md")):
        if only and f.stem not in only:
            continue
        text = f.read_text(encoding="utf-8")
        end = text.find("\n---", 3)
        if not text.startswith("---") or end < 0:
            continue
        fm_text, body = text[4:end], text[end + 1:]
        try:
            yaml.safe_load(fm_text)
            continue  # already valid — leave alone
        except yaml.YAMLError:
            pass
        data = parse(fm_text)
        if not data.get("block_id"):
            print(f"  {f.name}: could not recover block_id — NOT rewritten, needs a human")
            continue
        out = "---\n" + yaml.safe_dump(data, sort_keys=False, allow_unicode=True) + body
        try:
            yaml.safe_load(out[4:out.find("\n---", 3)])
        except yaml.YAMLError as exc:
            print(f"  {f.name}: repair did not parse — NOT rewritten ({exc})")
            continue
        if not args.check:
            f.write_text(out, encoding="utf-8")
        fixed += 1
        print(f"  {f.name}: repaired ({len(data)} keys recovered)")

    print(f"{'would repair' if args.check else 'repaired'} {fixed} block file(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
