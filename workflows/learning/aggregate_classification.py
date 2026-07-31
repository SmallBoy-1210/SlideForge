"""Aggregate pass-1 classification results across observation records.

Validates every record against observation-record.schema.json, then reports:
archetype distribution, confidence stats, sub-0.70 queue, hybrids, candidate
proposals (slide + section level), and non-canonical position labels.

Usage: python workflows/learning/aggregate_classification.py [--skip suffix ...]
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

REPO = Path(__file__).resolve().parents[2]
OBS_DIR = REPO / "workflows" / "learning" / "observations"
SCHEMA_DIR = REPO / "design-library" / "schemas"
SCHEMA = json.loads((SCHEMA_DIR / "observation-record.schema.json").read_text(encoding="utf-8"))
REGISTRY = Registry().with_resources([
    (json.loads(p.read_text(encoding="utf-8"))["$id"],
     Resource.from_contents(json.loads(p.read_text(encoding="utf-8"))))
    for p in SCHEMA_DIR.glob("*.schema.json")
])
# Base-zone grammar per docs/naming-conventions.md (qualifier in parens allowed).
# Non-matching positions are reported as informational warnings, not failures.
CANONICAL_POS = re.compile(
    r"^(top-band|bottom-strip|center|full-bleed|background|r\d+(c\d+)?( ?\(.*\))?"
    r"|(left|right|top|bottom|upper|lower)-(third|half|two-thirds|column|band|strip)"
    r"|top-(left|right|center|corners)|bottom-(left|right|center|band)"
    r"|center-(left|right)|left-(top|bottom)|right-(top|bottom|mid)|upper-half|lower-half"
    r"|lower-(left|right))( ?\(.*\))?$")


def main() -> int:
    skip = set()
    if "--skip" in sys.argv:
        skip = set(sys.argv[sys.argv.index("--skip") + 1:])
    validator = Draft202012Validator(SCHEMA, registry=REGISTRY)

    records, schema_fails, bad_positions = [], [], defaultdict(list)
    for src_dir in sorted(OBS_DIR.iterdir()):
        if not src_dir.is_dir() or src_dir.name in skip:
            continue
        for f in sorted(src_dir.glob("p*.yaml")):
            rel = f.relative_to(REPO).as_posix()
            try:
                rec = yaml.safe_load(f.read_text(encoding="utf-8"))
            except yaml.YAMLError as exc:
                mark = getattr(exc, "problem_mark", None)
                where = f"line {mark.line + 1}" if mark else "?"
                schema_fails.append(f"{rel}: YAML PARSE ERROR at {where}")
                continue
            for err in validator.iter_errors(rec):
                schema_fails.append(f"{rel}: {'/'.join(map(str, err.path))}: {err.message[:90]}")
            for cs in rec.get("coarse_sections") or []:
                pos = cs.split(":", 1)[0].strip()
                if not CANONICAL_POS.match(pos):
                    bad_positions[rel].append(pos)
            for sec in rec.get("sections") or []:
                pos = str(sec.get("relative_position", ""))
                if not CANONICAL_POS.match(pos):
                    bad_positions[rel].append(pos)
            records.append(rec)

    print(f"records: {len(records)}   schema failures: {len(schema_fails)}")
    for s in schema_fails:
        print(f"  FAIL {s}")
    if bad_positions:
        print(f"non-canonical positions in {len(bad_positions)} files:")
        for rel, ps in bad_positions.items():
            print(f"  {rel}: {sorted(set(ps))}")

    dist = Counter(r["slide_archetype"] for r in records)
    print("\narchetype distribution:")
    for a, n in dist.most_common():
        print(f"  {a:28s} {n}")

    confs = [r["classification"]["confidence"] for r in records]
    print(f"\nconfidence: mean {sum(confs)/len(confs):.3f}  min {min(confs):.2f}  "
          f"max {max(confs):.2f}  <0.70: {sum(c < 0.70 for c in confs)}")

    print("\nsub-0.70 queue:")
    for r in sorted(records, key=lambda r: r["classification"]["confidence"]):
        c = r["classification"]["confidence"]
        if c < 0.70:
            print(f"  {r['observation_id']:22s} {r['slide_archetype']:32s} {c:.2f}")

    hybrids = [r for r in records if r["classification"].get("secondary_archetype")]
    print(f"\nhybrids: {len(hybrids)}")
    for r in hybrids:
        print(f"  {r['observation_id']:22s} {r['slide_archetype']} + "
              f"{r['classification']['secondary_archetype']} "
              f"({r['classification']['confidence']:.2f})")

    print("\ncandidate proposals:")
    for r in records:
        if str(r["slide_archetype"]).startswith("candidate:"):
            print(f"  SLIDE   {r['observation_id']:20s} {r['slide_archetype']}")
        for cs in r.get("coarse_sections") or []:
            if "candidate:" in cs:
                print(f"  SECTION {r['observation_id']:20s} {cs.strip()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
