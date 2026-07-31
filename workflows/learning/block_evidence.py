"""Gather 89-deck corpus evidence for every block schema.

The 17 original blocks were authored in Phase 5 from the 9-deck sample and every one still cites
`test1`-`test9`. Phase 9 re-derived families and the section library on the full corpus but skipped
the block layer entirely, so blocks describe roughly 10% of the evidence that now exists.

**Counting rule: only `sections[].linked_block_schema_ids`.** Searching records for a block *name*
counts the slides where an extractor considered and **rejected** it — the corpus is full of
well-written negatives ("no dashed borders here"), and an earlier pass in this project inflated
several blocks that way. A link is an assertion; a mention is not.

**These counts are a floor, not a census.** A link exists only where an extractor recognised the
block and chose to record it, and extraction ran before several blocks were re-parameterised. While
verifying *other* blocks' anatomy, an agent found unlinked instances of `two-by-two-matrix`
(`strategy-lodha` p002 carries two on one page, `others-renew` p004), `funnel-diagram`
(`winzoboss5-national` p002, `itc-interrobang` p003) and a probable `flywheel-diagram`
(`others-renew` p007) — none of them in the link data below. So real prevalence is higher than
reported, and the confidences derived from these counts err conservative. That is the safe
direction, but do not read a low count as evidence of rarity without checking renders.

Excluded on the same terms as `aggregate_sections.py`: duplicate pages, brand-exemplar sources, and
records with no extracted `sections`.

Reports raw deck counts **and** team-collapsed voices. Blocks are structural rather than
chromatic, so team correlation matters less here than for colour tokens, but one team wrote 11
decks and a component recurring only across that team's work is one habit, not eleven
corroborations.

Usage: python workflows/learning/block_evidence.py [--json]
"""
import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
OBS = REPO / "workflows" / "learning" / "observations"
BLOCKS = REPO / "design-library" / "blocks"
MANIFESTS = REPO / "source-materials" / "manifests"
ATTR = REPO / "workflows" / "learning" / "team-attribution.json"
OUT = REPO / "workflows" / "learning" / "block-evidence.json"


def excluded_sources() -> set[str]:
    out = set()
    for mf in MANIFESTS.glob("*.yaml"):
        if mf.name.startswith("_"):
            continue
        try:
            m = yaml.safe_load(mf.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            continue
        if m.get("source_class") == "brand-exemplar" or m.get("status") != "ready":
            out.add(str(m.get("source_id", "")).removeprefix("src."))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    teams = {}
    if ATTR.exists():
        teams = json.loads(ATTR.read_text(encoding="utf-8")).get("teams_per_deck", {})

    def voice(deck: str) -> str:
        t = teams.get(deck) or []
        return f"team:{t[0]}" if t else deck

    skip = excluded_sources()
    known = {f"blk.{f.stem}.001" for f in BLOCKS.glob("*.md")}
    ev = defaultdict(lambda: {"count": 0, "decks": defaultdict(list),
                              "sections": Counter(), "parents": Counter(), "confidences": []})

    for f in sorted(OBS.rglob("p*.yaml")):
        deck = f.parent.name
        if deck in skip:
            continue
        try:
            rec = yaml.safe_load(f.read_text(encoding="utf-8", errors="replace")) or {}
        except yaml.YAMLError:
            continue
        if any(str(q).startswith("duplicate-of:") for q in (rec.get("quality_flags") or [])):
            continue
        sections = rec.get("sections") or []
        if not sections:
            continue
        parent = rec.get("slide_archetype", "?")
        # A block has no confidence of its own; per the rubric it inherits from the records that
        # link it, exactly as section-library entries do.
        conf = (rec.get("classification") or {}).get("confidence")
        for s in sections:
            if not isinstance(s, dict):
                continue
            for bid in (s.get("linked_block_schema_ids") or []):
                bid = str(bid).strip()
                e = ev[bid]
                e["count"] += 1
                page = f.stem.lstrip("p").lstrip("0") or "0"
                if int(page) not in e["decks"][deck]:
                    e["decks"][deck].append(int(page))
                e["sections"][s.get("section_archetype", "?")] += 1
                e["parents"][parent] += 1
                if isinstance(conf, (int, float)):
                    e["confidences"].append(round(float(conf), 2))

    rows = []
    for bid, e in ev.items():
        decks = sorted(e["decks"])
        rows.append({
            "block_id": bid,
            "known_block": bid in known,
            "occurrences": e["count"],
            "decks": len(decks),
            "voices": len({voice(d) for d in decks}),
            "mean_record_confidence": (round(sum(e["confidences"]) / len(e["confidences"]), 3)
                                       if e["confidences"] else None),
            "top_sections": dict(e["sections"].most_common(5)),
            "top_parents": dict(e["parents"].most_common(5)),
            "sources": {d: sorted(p)[:6] for d, p in sorted(
                e["decks"].items(), key=lambda kv: -len(kv[1]))[:14]},
        })
    rows.sort(key=lambda r: -r["decks"])

    unlinked = sorted(b for b in known if b not in ev)
    OUT.write_text(json.dumps({"blocks": rows, "never_linked": unlinked}, indent=2),
                   encoding="utf-8")

    if args.json:
        print(json.dumps(rows, indent=2))
        return 0

    print(f"{'block':34s} {'occ':>5s} {'decks':>6s} {'voices':>7s}   top section")
    for r in rows:
        flag = "" if r["known_block"] else "  <-- NOT A LIBRARY BLOCK"
        top = next(iter(r["top_sections"]), "-")
        print(f"  {r['block_id']:32s} {r['occurrences']:5d} {r['decks']:6d} "
              f"{r['voices']:7d}   {top}{flag}")
    if unlinked:
        print(f"\nlibrary blocks NEVER linked by any record ({len(unlinked)}):")
        for b in unlinked:
            print(f"  {b}")
    print(f"\nevidence: {OUT.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
