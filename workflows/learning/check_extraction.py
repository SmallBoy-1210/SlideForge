"""Extraction coverage: which expected pages now carry a full `sections` array.

Companion to check_coverage.py (which tracks pass-1 classification). Read from disk, because
agent self-reports in this pipeline have been wrong in both directions.

Expected set = every `ready` source, minus:
  - v1 decks (test1-9), which already had full records before the compendium run
  - `brand-exemplar` sources (organizer material, excluded from design learning)
  - pages flagged `duplicate-of:` (the canonical copy is extracted instead)

Usage: python workflows/learning/check_extraction.py [--missing]
"""
import argparse
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
MANIFESTS = REPO / "source-materials" / "manifests"
OBS = REPO / "workflows" / "learning" / "observations"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--missing", action="store_true", help="list every page still missing")
    args = ap.parse_args()

    expected = done = skipped_dup = 0
    missing: list[str] = []
    per_deck: dict[str, tuple[int, int]] = {}

    for mf in sorted(MANIFESTS.glob("*.yaml")):
        if mf.name.startswith("_"):
            continue
        m = yaml.safe_load(mf.read_text(encoding="utf-8"))
        suffix = m["source_id"].removeprefix("src.")
        if m.get("status") != "ready" or suffix.startswith("test"):
            continue
        if m.get("source_class") == "brand-exemplar":
            continue
        d_exp = d_done = 0
        for p in range(1, m["page_count"] + 1):
            f = OBS / suffix / f"p{p:03d}.yaml"
            if not f.exists():
                missing.append(f"{suffix} p{p:03d} [NO RECORD]")
                expected += 1
                d_exp += 1
                continue
            try:
                rec = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
            except yaml.YAMLError:
                missing.append(f"{suffix} p{p:03d} [UNPARSEABLE]")
                expected += 1
                d_exp += 1
                continue
            if any(str(x).startswith("duplicate-of:") for x in (rec.get("quality_flags") or [])):
                skipped_dup += 1
                continue
            expected += 1
            d_exp += 1
            secs = rec.get("sections")
            if isinstance(secs, list) and secs:
                done += 1
                d_done += 1
            else:
                missing.append(f"{suffix} p{p:03d}")
        if d_exp:
            per_deck[suffix] = (d_done, d_exp)

    pct = done / expected if expected else 0
    complete = sum(1 for d, e in per_deck.values() if d == e)
    print(f"decks   : {complete}/{len(per_deck)} fully extracted")
    print(f"pages   : {done}/{expected} ({pct:.1%})")
    print(f"skipped : {skipped_dup} duplicate pages (canonical copy extracted instead)")
    print(f"missing : {len(missing)}")
    if args.missing:
        for x in missing:
            print(f"  {x}")
    else:
        incomplete = [(s, d, e) for s, (d, e) in sorted(per_deck.items()) if d != e]
        for s, d, e in incomplete[:25]:
            print(f"  {d:3d}/{e:3d}  {s}")
        if len(incomplete) > 25:
            print(f"  ... and {len(incomplete) - 25} more decks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
