"""Apply the orchestrator ruling: an icon-and-label item row is a BLOCK pattern, not a section.

Owner ruling, 2026-07-26. Extraction produced 11 zones tagged with the block name
`icon-label-list` (normalised to `candidate:enumerated-item-row`) because no section archetype
matched their visual **form**. The ruling is that form is the block's job — `blk.icon-label-list.001`
already covers it — so each zone must instead be classified by its **purpose**.

The zones' own recorded purposes disambiguate them cleanly, and they do *not* all land in the same
place, which is precisely why a single "enumerated row" section archetype would have been wrong:

* "Justify ..." / "Names the ... principles"  -> `supporting-rationale`
* "Enumerate / List ..." factual items        -> `evidence-block`
* "Identifies which internal teams ..."       -> `owner-responsibility-box`
* "Specify the recurring monitoring rituals"  -> `implementation-step`

Each entry keeps `section_archetype_original` from the earlier repair, so the full chain
(block-name -> candidate -> purpose) stays auditable.

Usage: python workflows/learning/apply_enumerated_row_ruling.py [--check]
"""
import argparse
import sys
from collections import Counter
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
OBS = REPO / "workflows" / "learning" / "observations"

# (deck, page, section_id) -> purpose-based section archetype
RULING = {
    ("prod-analytics-winzoboss5-national", "p006", "sec-community-gaming-rationale"): "supporting-rationale",
    ("prod-analytics-winzoboss5-national", "p011", "sec-mode-channels"): "evidence-block",
    ("prod-analytics-winzoboss5-national", "p011", "sec-channel-fit-logos"): "supporting-rationale",
    ("strategy-ey-quest", "p002", "sec-pain-points-icons"): "evidence-block",
    ("strategy-ey-quest", "p011", "sec-marketing-plan"): "evidence-block",
    ("strategy-kotak", "p002", "sec-deterrents-list"): "evidence-block",
    ("strategy-kotak", "p003", "sec-bottlenecks-row"): "evidence-block",
    ("strategy-kotak", "p005", "sec-channel-list"): "evidence-block",
    ("strategy-kotak", "p007", "sec-team-legend"): "owner-responsibility-box",
    ("strategy-kotak", "p008", "sec-gandalf-list"): "supporting-rationale",
    ("strategy-vodafone-2020", "p004", "sec-monitoring-cards"): "implementation-step",
}

BLOCK_ID = "blk.icon-label-list.001"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    applied = Counter()
    linked = 0
    unmatched = []

    for f in sorted(OBS.rglob("p*.yaml")):
        try:
            rec = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            continue
        touched = False
        for s in rec.get("sections") or []:
            if not isinstance(s, dict):
                continue
            if s.get("section_archetype") != "candidate:enumerated-item-row":
                continue
            key = (f.parent.name, f.stem, s.get("section_id"))
            target = RULING.get(key)
            if target is None:
                # Prefer failing loudly over silently guessing a purpose.
                unmatched.append(f"{key[0]}/{key[1]} {key[2]}")
                continue
            s["section_archetype"] = target
            applied[target] += 1
            # The form is the block's job — make sure the block is actually linked.
            ids = s.setdefault("linked_block_schema_ids", [])
            if BLOCK_ID not in ids:
                ids.append(BLOCK_ID)
                linked += 1
            touched = True
        if touched and not args.check:
            f.write_text(yaml.safe_dump(rec, sort_keys=False, allow_unicode=True),
                         encoding="utf-8")

    verb = "would apply" if args.check else "applied"
    print(f"{verb} ruling to {sum(applied.values())} zones; block linked on {linked}")
    for k, n in applied.most_common():
        print(f"  {n:3d}  -> {k}")
    if unmatched:
        print(f"UNMATCHED (no ruling entry, left as candidate): {len(unmatched)}")
        for u in unmatched:
            print(f"  {u}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
