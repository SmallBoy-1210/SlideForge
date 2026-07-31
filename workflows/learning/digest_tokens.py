"""Condense the per-deck `_deck-tokens.yaml` reports into one table for shared-token synthesis.

**Why a digest and not an aggregator.** The obvious script would merge hex values across decks and
emit the corpus palette. That does not work here, and the reports show why: `hex_approx` is often
a phrase — "muted sage green", "mixed" — because agents were reading rendered pixels, not parsing
a style sheet. Averaging those is meaningless. Worse, it would be averaging the wrong thing: per
`token-synthesis-rules.md`, a colour only counts as a shared token if it is the *team's* design
choice, and roughly half this corpus wears the analysed company's brand instead. A mechanical
merge would fold Colgate red, Flipkart blue and WinZO purple into a "corpus palette" that no team
ever chose.

So synthesis stays an orchestrator judgement, and this script does the part that is mechanical:
pull the structured fields into one view so that judgement can be exercised over 89 decks without
re-reading 89 files.

What is genuinely structured, and therefore reported here:

* `consistency_score` — numeric in every report; its *distribution* is a real corpus finding.
* `competition_vs_team_brand_split` — present in nearly every report, and it is the operative
  question ("whose brand is this?") rather than a colour value.
* watermark status, lineage notes, borrowed-collateral notes — the three exclusion categories.

Usage: python workflows/learning/digest_tokens.py [--full]
"""
import argparse
import json
import re
import sys
from pathlib import Path
from statistics import mean, median

import yaml

REPO = Path(__file__).resolve().parents[2]
OBS = REPO / "workflows" / "learning" / "observations"
OUT = REPO / "workflows" / "learning" / "token-digest.json"

# Does the deck wear the analysed company's brand, or its own? Read off the agents' own wording.
SUBJECT_BRAND = re.compile(
    r"\b(company|client|sponsor|subject|brand)[- ]?(brand|palette|identity)\b|"
    r"\bwears\b|\badopts? the\b|\bfull brand adoption\b|\bfamily[- ]override\b", re.I)
TEAM_BRAND = re.compile(
    r"\bteam[- ](template|palette|brand|invented|authored|own)\b|\bteam's own\b|"
    r"\bgeneric\b|\bdoes not match\b|\bneither\b|\bindependent\b", re.I)


def flat(v) -> str:
    """Collapse a nested value to searchable text — reports nest inconsistently."""
    if v is None:
        return ""
    if isinstance(v, str):
        return v
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, dict):
        return " ".join(flat(x) for x in v.values())
    if isinstance(v, list):
        return " ".join(flat(x) for x in v)
    return str(v)


def brand_verdict(rec: dict) -> str:
    """Whose brand is the deck's identity — the analysed company's, or the team's?"""
    cs = rec.get("color_system") or {}
    text = flat(cs.get("competition_vs_team_brand_split")) or ""
    if not text:
        text = " ".join(flat(rec.get(k)) for k in ("institution_specific_flags",
                                                   "character_sketch"))
    subj, team = bool(SUBJECT_BRAND.search(text)), bool(TEAM_BRAND.search(text))
    if subj and not team:
        return "subject-brand"
    if team and not subj:
        return "team-authored"
    if subj and team:
        return "mixed"
    return "unstated"


def score(rec: dict):
    s = rec.get("consistency_score")
    if isinstance(s, (int, float)):
        return float(s)
    m = re.search(r"\d?\.\d+", str(s or ""))
    return float(m.group(0)) if m else None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true", help="print every deck, not just the rollup")
    args = ap.parse_args()

    rows = []
    for f in sorted(OBS.glob("*/_deck-tokens.yaml")):
        raw = f.read_text(encoding="utf-8", errors="replace")
        try:
            rec = yaml.safe_load(raw) or {}
        except yaml.YAMLError:
            rec = {}
        if not isinstance(rec, dict):
            rec = {}
        cs = rec.get("color_system") or {}
        rows.append({
            "deck": f.parent.name,
            "consistency": score(rec),
            "brand": brand_verdict(rec),
            "primary": flat(cs.get("primary"))[:110],
            "watermark": bool(rec.get("watermark_note")),
            "borrowed": bool(rec.get("borrowed_collateral_note")),
            "lineage": flat(rec.get("lineage_note") or rec.get("lineage_group"))[:120],
        })

    scored = [r["consistency"] for r in rows if r["consistency"] is not None]
    brands: dict[str, int] = {}
    for r in rows:
        brands[r["brand"]] = brands.get(r["brand"], 0) + 1

    OUT.write_text(json.dumps({"decks": rows,
                               "consistency": {"n": len(scored),
                                               "mean": round(mean(scored), 3) if scored else None,
                                               "median": round(median(scored), 3) if scored else None,
                                               "min": min(scored) if scored else None,
                                               "max": max(scored) if scored else None},
                               "brand_ownership": brands}, indent=2), encoding="utf-8")

    print(f"{len(rows)} deck-token reports digested\n")
    if scored:
        print(f"consistency  n={len(scored)}  mean={mean(scored):.2f}  "
              f"median={median(scored):.2f}  range {min(scored):.2f}-{max(scored):.2f}")
        buckets = {"<0.60 fragmented": 0, "0.60-0.74 loose": 0,
                   "0.75-0.84 consistent": 0, ">=0.85 systematic": 0}
        for s in scored:
            k = ("<0.60 fragmented" if s < 0.60 else "0.60-0.74 loose"
                 if s < 0.75 else "0.75-0.84 consistent" if s < 0.85 else ">=0.85 systematic")
            buckets[k] += 1
        for k, v in buckets.items():
            print(f"    {k:24s} {v:3d}  {'#' * v}")
    print("\nwhose brand is the deck's identity:")
    for k, v in sorted(brands.items(), key=lambda kv: -kv[1]):
        print(f"    {k:16s} {v:3d}")
    print(f"\nwatermark noted: {sum(r['watermark'] for r in rows)}   "
          f"borrowed collateral noted: {sum(r['borrowed'] for r in rows)}   "
          f"lineage noted: {sum(bool(r['lineage']) for r in rows)}")

    if args.full:
        print("\ndeck                                              cons  brand          primary")
        for r in sorted(rows, key=lambda r: (r["brand"], -(r["consistency"] or 0))):
            c = f"{r['consistency']:.2f}" if r["consistency"] is not None else "  - "
            print(f"  {r['deck']:48s} {c}  {r['brand']:14s} {r['primary'][:60]}")
    print(f"\ndigest: {OUT.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
