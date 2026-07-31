"""Merge synonymous `candidate:` archetype slugs proposed independently by different agents.

Pass-1 classifiers propose new archetypes freely, which is correct — but they coin their own
slugs, so the same observed pattern arrives under several names. Six agents independently
proposed the *same* UI-wireframe pattern under six different slugs. Left unmerged the evidence
splits six ways and every one of them looks too thin to promote, which would lose a genuine
taxonomy gap rather than surface it.

This is a naming merge only. It does NOT promote anything into the canonical taxonomy — that
stays an orchestrator decision (open taxonomy rule, CLAUDE.md). Records keep the `candidate:`
prefix and the original slug is preserved in `classification.original_candidate_slug` so the
merge is reversible and auditable.

Usage:
  python workflows/learning/normalize_candidates.py [--check]
"""
import argparse
import sys
from collections import Counter
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
OBS = REPO / "workflows" / "learning" / "observations"

# synonym -> canonical candidate slug
MERGES = {
    # UI / prototype walkthrough pages: mobile app mockups, annotated screens, interaction flows
    "candidate:ui-wireframe-prototype": "candidate:ui-wireframe",
    "candidate:ui-wireframe-display": "candidate:ui-wireframe",
    "candidate:ui-prototype-walkthrough": "candidate:ui-wireframe",
    "candidate:ui-prototype-flow": "candidate:ui-wireframe",
    "candidate:product-mockup-specification": "candidate:ui-wireframe",
    # sparse title-only slides marking a section boundary
    "candidate:qa-section-divider": "candidate:section-divider",

    # Legend / key cluster. Agents coined variants before `candidate:legend-key` was fixed as the
    # standard slug; these are the same concept — a key mapping symbols, colours or bands to
    # meanings. Merging is what let the pattern reach 21+ decks instead of looking like four
    # one-offs, the same failure that nearly lost `ui-wireframe`.
    "candidate:column-group-legend": "candidate:legend-key",
    "candidate:icon-legend-strip": "candidate:legend-key",

    # Deck-chrome tagline band: a persistent strip carrying a campaign/event/brand line, distinct
    # from `source-footnote-strip` (citations) and `logo-strip` (a mark, not text).
    "candidate:brand-tagline-line": "candidate:tagline-strip",
    "candidate:campaign-tagline-strip": "candidate:tagline-strip",
    "candidate:event-tagline": "candidate:tagline-strip",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    changed = 0
    counts: Counter[str] = Counter()
    for f in sorted(OBS.rglob("p*.yaml")):
        try:
            rec = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            continue  # fix_records.py owns parse failures
        touched = False
        targets = [("slide_archetype", rec),
                   ("secondary_archetype", rec),
                   ("secondary_archetype", rec.get("classification") or {})]
        targets += [("section_archetype", s) for s in (rec.get("sections") or [])
                    if isinstance(s, dict)]
        for field, container in targets:
            val = container.get(field)
            if isinstance(val, str) and val in MERGES:
                container.setdefault("_orig", {})
                cls = rec.setdefault("classification", {})
                cls.setdefault("original_candidate_slug", val)
                container[field] = MERGES[val]
                counts[f"{val} -> {MERGES[val]}"] += 1
                touched = True
        if touched:
            rec.pop("_orig", None)
            (rec.get("classification") or {}).pop("_orig", None)
            changed += 1
            if not args.check:
                f.write_text(yaml.safe_dump(rec, sort_keys=False, allow_unicode=True),
                             encoding="utf-8")

    verb = "would update" if args.check else "updated"
    print(f"{verb} {changed} record(s)")
    for k, n in counts.most_common():
        print(f"  {n:3d}  {k}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
