"""Repair section_archetype values that are not section archetypes at all.

Extraction produced 16 section entries whose `section_archetype` is either a **block id** or a
**slide archetype**. Both are category errors, and both are understandable:

* Agents reached for a *block* name (`icon-label-list`, `section-header-chip`) when no section
  archetype matched the zone's visual **form**. But section archetypes describe **purpose** — what
  the zone is for — while blocks describe form. A zone built from an icon-label-list block might
  serve as evidence, rationale, or a plain list depending on the slide.
* Agents reached for a *slide* archetype (`customer-persona`, `competitive-landscape`) when the
  zone's **subject matter** matched one. Same confusion, one level up.

Left alone these would become phantom entries in the synthesized section library, since the
library is generated from whatever the aggregate contains.

Two are mapped to their purpose-equivalent with confidence. The other two are **not** guessed —
they are prefixed `candidate:` so they stay visible for an orchestrator ruling instead of
silently becoming canonical. The open question they raise is real: does the corpus need a generic
"enumerated item row" section archetype, given the pattern recurs 11 times across 4 decks?

Every change records `section_archetype_original` on the entry, so it is auditable and reversible.

Usage: python workflows/learning/fix_section_archetypes.py [--check]
"""
import argparse
import sys
from collections import Counter
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
OBS = REPO / "workflows" / "learning" / "observations"

MAPPING = {
    # slide archetype -> the section archetype that carries the same purpose
    "customer-persona": "persona-card",
    "competitive-landscape": "framework-diagram-zone",
    # block id -> held as candidate; form is not purpose, and the right target varies per zone
    "icon-label-list": "candidate:enumerated-item-row",
    "section-header-chip": "candidate:zone-label-band",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    changed = Counter()
    files = 0
    for f in sorted(OBS.rglob("p*.yaml")):
        try:
            rec = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            continue
        touched = False
        for s in rec.get("sections") or []:
            if not isinstance(s, dict):
                continue
            a = s.get("section_archetype")
            if a in MAPPING:
                s["section_archetype_original"] = a
                s["section_archetype"] = MAPPING[a]
                changed[f"{a} -> {MAPPING[a]}"] += 1
                touched = True
        if touched:
            files += 1
            if not args.check:
                f.write_text(yaml.safe_dump(rec, sort_keys=False, allow_unicode=True),
                             encoding="utf-8")

    verb = "would fix" if args.check else "fixed"
    print(f"{verb} {sum(changed.values())} section entries in {files} record(s)")
    for k, n in changed.most_common():
        print(f"  {n:3d}  {k}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
