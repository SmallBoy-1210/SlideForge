"""Validate design-library spec frontmatter against the JSON schemas.

Covers family specs (design-spec.schema.json) and block docs (block-schema.schema.json).
Usage: python workflows/learning/validate_specs.py
"""
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

REPO = Path(__file__).resolve().parents[2]
SCHEMA_DIR = REPO / "design-library" / "schemas"
REGISTRY = Registry().with_resources([
    (json.loads(p.read_text(encoding="utf-8"))["$id"],
     Resource.from_contents(json.loads(p.read_text(encoding="utf-8"))))
    for p in SCHEMA_DIR.glob("*.schema.json")
])


class Unparseable:
    """A file whose frontmatter is not valid YAML. Carries the parser's complaint."""

    def __init__(self, reason: str):
        self.reason = " ".join(str(reason).split())[:160]


def frontmatter(path: Path):
    """Return parsed frontmatter, None if absent, or Unparseable if YAML is malformed.

    A malformed file used to raise out of the whole run, so one bad file hid the status of every
    other spec and the validator reported nothing at all. That is the opposite of what a validator
    should do: unparseable *is* a validation failure, and the most common one when agents edit
    these files by hand (unquoted prose containing ": " parses as a mapping key).
    """
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end <= 0:
        return None
    try:
        return yaml.safe_load(text[3:end])
    except yaml.YAMLError as exc:
        return Unparseable(exc)


def check(folder: str, schema_file: str) -> int:
    schema = json.loads((SCHEMA_DIR / schema_file).read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema, registry=REGISTRY)
    fails = 0
    for f in sorted((REPO / "design-library" / folder).glob("*.md")):
        fm = frontmatter(f)
        if fm is None:
            print(f"  FAIL {folder}/{f.name}: no frontmatter")
            fails += 1
            continue
        if isinstance(fm, Unparseable):
            print(f"  FAIL {folder}/{f.name}: frontmatter is not valid YAML — {fm.reason}")
            print("       (try: python workflows/learning/repair_block_yaml.py --check)")
            fails += 1
            continue
        for err in validator.iter_errors(fm):
            print(f"  FAIL {folder}/{f.name}: {'/'.join(map(str, err.path))}: {err.message[:110]}")
            fails += 1
    return fails


def main() -> int:
    total = check("families", "design-spec.schema.json")
    total += check("blocks", "block-schema.schema.json")
    print(f"total failures: {total}")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
