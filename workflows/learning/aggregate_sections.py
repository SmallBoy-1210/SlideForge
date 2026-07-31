"""Aggregate section entries across all observation records for section-library synthesis.

Outputs workflows/learning/section-aggregate.json: per section archetype —
occurrence count, sources, parent slide archetypes, positions, visual priorities,
required/optional votes, repeat behaviors, sample purposes, and linked block mentions.

**Three exclusions, all of which change the numbers materially on the expanded corpus:**

1. **Duplicate pages.** 58 pages are flagged `duplicate-of:` after near-duplicate detection found
   five decks that re-export decks already in the corpus (three of them v1 decks). Counting both
   copies would inflate occurrence and deck counts for exactly the patterns that happen to appear
   twice — and confidence is derived from those counts.
2. **Brand-exemplar sources.** Organizer-authored material (e.g. competition instructions) is not
   team design evidence.
3. **Records without a populated `sections` array.** A page that was never extracted must not
   count toward a parent archetype's `observations` denominator, or every composition share is
   silently understated.

Reads `sections` only — never pass-1 `coarse_sections`, which are known to over-count
`key-message-banner` and under-count `slide-title` by roughly 3:1 (see
`workflows/learning/extraction-progress.md`).

Usage: python workflows/learning/aggregate_sections.py
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
OBS_DIR = REPO / "workflows" / "learning" / "observations"
MANIFESTS = REPO / "source-materials" / "manifests"
OUT = REPO / "workflows" / "learning" / "section-aggregate.json"


def excluded_sources() -> set[str]:
    """Source suffixes whose pages must not contribute design evidence."""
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
    skip_sources = excluded_sources()
    skipped = Counter()
    agg = defaultdict(lambda: {
        "count": 0, "sources": Counter(), "parents": Counter(), "positions": Counter(),
        "visual_priority": Counter(), "required": Counter(), "repeat": Counter(),
        "purposes": [], "rules": [], "pages": [], "confidences": [], "blocks": Counter()})
    per_parent = defaultdict(lambda: defaultdict(lambda: {"present": 0, "required_votes": 0}))
    parent_totals = Counter()

    for f in sorted(OBS_DIR.rglob("p*.yaml")):
        try:
            rec = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            skipped["unparseable"] += 1
            continue
        if f.parent.name in skip_sources:
            skipped["brand-exemplar/not-ready"] += 1
            continue
        if any(str(q).startswith("duplicate-of:") for q in (rec.get("quality_flags") or [])):
            skipped["duplicate"] += 1
            continue
        sections = rec.get("sections") or []
        if not sections:
            skipped["not-extracted"] += 1
            continue
        parent = rec["slide_archetype"]
        parent_totals[parent] += 1
        seen_here = set()
        for s in sections:
            a = s["section_archetype"]
            e = agg[a]
            e["count"] += 1
            e["sources"][rec["source_id"]] += 1
            e["parents"][parent] += 1
            e["positions"][str(s.get("relative_position", "?")).split("(")[0].strip().rstrip(",")] += 1
            e["visual_priority"][s.get("visual_priority", 0)] += 1
            e["required"][s.get("required_or_optional", "?")] += 1
            e["repeat"][s.get("repeat_behavior", "?")] += 1
            if len(e["purposes"]) < 6:
                e["purposes"].append(s.get("section_purpose", ""))
            for r in s.get("section_specific_rules") or []:
                if len(e["rules"]) < 8:
                    e["rules"].append(r)
            e["pages"].append(rec["observation_id"])
            # Per the confidence rubric, a section's evidence strength inherits from the record
            # it was observed in — section extraction has no separate score of its own.
            conf = (rec.get("classification") or {}).get("confidence")
            if isinstance(conf, (int, float)):
                e["confidences"].append(round(float(conf), 2))
            for bid in (s.get("linked_block_schema_ids") or []):
                e["blocks"][str(bid)] += 1
            if a not in seen_here:
                seen_here.add(a)
                per_parent[parent][a]["present"] += 1
                if s.get("required_or_optional") == "required":
                    per_parent[parent][a]["required_votes"] += 1

    out = {
        "total_section_entries": sum(e["count"] for e in agg.values()),
        "distinct_archetypes": len(agg),
        "sections": {a: {k: (dict(v) if isinstance(v, Counter) else v)
                         for k, v in e.items()}
                     for a, e in sorted(agg.items(), key=lambda kv: -kv[1]["count"])},
        "composition_by_slide_archetype": {
            p: {"observations": parent_totals[p],
                "sections": {a: {"present_in": d["present"],
                                 "share": round(d["present"] / parent_totals[p], 2),
                                 "required_votes": d["required_votes"]}
                             for a, d in sorted(cnt.items(), key=lambda kv: -kv[1]["present"])}}
            for p, cnt in sorted(per_parent.items(), key=lambda kv: -parent_totals[kv[0]])},
    }
    out["excluded_pages"] = dict(skipped)
    out["pages_counted"] = sum(parent_totals.values())
    OUT.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"pages counted: {out['pages_counted']}   excluded: {dict(skipped)}")
    print(f"entries: {out['total_section_entries']}  archetypes: {out['distinct_archetypes']}")
    for a, e in list(out["sections"].items())[:30]:
        print(f"  {a:26s} {e['count']:4d}x  in {len(e['sources'])} decks, "
              f"{len(e['parents'])} slide archetypes")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
