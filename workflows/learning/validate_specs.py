"""Validate design-library specs *and* the raw learning records against the JSON schemas.

Covers:
  - family specs        design-library/families/*.md        design-spec.schema.json
  - block docs          design-library/blocks/*.md          block-schema.schema.json
  - observation records observations/*/pNNN.yaml            observation-record.schema.json
  - deck token reports  observations/*/_deck-tokens.yaml    parse + required-key check

**Why the last two were added.** For most of this project the validator globbed only
`design-library/`, so "0 failures" was a true statement about the *synthesised* library and said
nothing at all about the 1,100+ raw records underneath it — the layer where hand-editing actually
happens. Pointing it at `observations/` immediately surfaced two unparseable `_deck-tokens.yaml`
files and five records with free text in an enum field. Neither had ever been reported, because
nothing looked.

There is no schema for `_deck-tokens.yaml`; the check there is a YAML parse plus the core keys
that 87 of 89 files already carry. That is deliberately weaker than a schema and is marked as
such — inventing constraints for 89 heterogeneous prose-heavy reports would encode guesses as
rules, which is the failure this library keeps guarding against.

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


OBS = REPO / "workflows" / "learning" / "observations"
# Present in 87 of 89 deck-token reports. Used as a floor, not a schema — see module docstring.
DECK_TOKEN_KEYS = ("source_id", "color_system", "typography", "iconography",
                   "chart_treatment", "consistency_score")


def load_yaml(path: Path):
    """Whole-file YAML. Observation records and token reports are plain YAML, not frontmatter."""
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        return Unparseable(exc)


def check_observations() -> int:
    schema = json.loads(
        (SCHEMA_DIR / "observation-record.schema.json").read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema, registry=REGISTRY)
    fails = 0
    for f in sorted(OBS.glob("*/p*.yaml")):
        rel = f"{f.parent.name}/{f.name}"
        rec = load_yaml(f)
        if isinstance(rec, Unparseable):
            print(f"  FAIL observations/{rel}: not valid YAML — {rec.reason}")
            fails += 1
            continue
        if not isinstance(rec, dict):
            print(f"  FAIL observations/{rel}: top level is {type(rec).__name__}, expected mapping")
            fails += 1
            continue
        for err in validator.iter_errors(rec):
            print(f"  FAIL observations/{rel}: {'/'.join(map(str, err.path))}: {err.message[:110]}")
            fails += 1
    return fails


def check_deck_tokens() -> int:
    fails = 0
    for f in sorted(OBS.glob("*/_deck-tokens.yaml")):
        rel = f"{f.parent.name}/{f.name}"
        rec = load_yaml(f)
        if isinstance(rec, Unparseable):
            print(f"  FAIL observations/{rel}: not valid YAML — {rec.reason}")
            fails += 1
            continue
        if not isinstance(rec, dict):
            print(f"  FAIL observations/{rel}: top level is {type(rec).__name__}, expected mapping")
            fails += 1
            continue
        missing = [k for k in DECK_TOKEN_KEYS if k not in rec]
        if missing:
            print(f"  FAIL observations/{rel}: missing key(s) {', '.join(missing)}")
            fails += 1
    return fails


def check_slide_plans() -> int:
    """Validate any `*.slide-plan.json` against slide-plan.schema.json, plus one rule the schema
    cannot express.

    JSON Schema can require a kebab-case `slide_id` but not that ids are *unique within a deck* —
    `uniqueItems` compares whole entries, so two slides sharing an id but differing elsewhere pass.
    The contract calls `slide_id` "unique in the deck" and it is the join key between plan,
    retrieval result and generated artifact, so a duplicate silently makes every lookup by id
    ambiguous. Enforced here instead.
    """
    schema_path = SCHEMA_DIR / "slide-plan.schema.json"
    if not schema_path.exists():
        return 0
    validator = Draft202012Validator(
        json.loads(schema_path.read_text(encoding="utf-8")), registry=REGISTRY)
    fails = 0
    for f in sorted(REPO.glob("**/*.slide-plan.json")):
        rel = f.relative_to(REPO).as_posix()
        try:
            plan = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            print(f"  FAIL {rel}: not valid JSON — {str(exc)[:120]}")
            fails += 1
            continue
        for err in validator.iter_errors(plan):
            print(f"  FAIL {rel}: {'/'.join(map(str, err.path))}: {err.message[:110]}")
            fails += 1
        ids = [s.get("slide_id") for s in plan.get("slides", []) if isinstance(s, dict)]
        dupes = sorted({i for i in ids if i and ids.count(i) > 1})
        if dupes:
            print(f"  FAIL {rel}: duplicate slide_id(s) {', '.join(dupes)} — ids must be unique "
                  f"within a deck; they are the join key into retrieval and generation")
            fails += 1
    return fails


def main() -> int:
    total = check("families", "design-spec.schema.json")
    total += check("blocks", "block-schema.schema.json")
    total += check_observations()
    total += check_deck_tokens()
    total += check_slide_plans()
    print(f"total failures: {total}")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
