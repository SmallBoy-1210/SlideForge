"""Generate section-library entries from section-aggregate.json.

Mechanical first pass: evidence stats, positions, composition data per section archetype.
The orchestrator reviews and enriches the output under design-library/sections/.

Three things this script gets right that a naive regeneration would not:

**1. Confidence follows the rubric, not occurrence thresholds.**
`docs/confidence-rubric.md` is explicit: a synthesized spec starts from the *mean of contributing
observation confidences*, then adjusts +0.05-0.10 for >= 3 consistent sources and -0.10-0.20 for
single-source, capping single-source at 0.69. The previous version ignored this and scored purely
on counts, with thresholds calibrated for a 9-deck corpus — on 87 decks almost everything would
have hit the top band and the score would have carried no information.

**2. Deck coverage is measured against the real corpus size**, not a hardcoded /9.

**3. Hand-authored body content is preserved.** Several entries carry curated sections added by
the orchestrator (e.g. `framework-diagram-zone`'s parametric-diagram-block table). Regeneration
rewrites the generated headings and re-appends anything else verbatim, so review work is never
silently destroyed.

Usage: python workflows/learning/generate_section_library.py [--check]
"""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from statistics import mean

import yaml

REPO = Path(__file__).resolve().parents[2]
AGG = json.loads((REPO / "workflows" / "learning" / "section-aggregate.json")
                 .read_text(encoding="utf-8"))
OUT_DIR = REPO / "design-library" / "sections"
MANIFESTS = REPO / "source-materials" / "manifests"

# Headings this script owns. Anything else in an existing file is orchestrator-authored and
# is preserved verbatim on regeneration.
GENERATED_HEADINGS = {
    "## Observed purposes",
    "## Treatment notes from observations",
    "## Composition",
    "## Evidence",
}


def corpus_deck_count() -> int:
    """Decks that actually contributed at least one section entry.

    Not simply "ready" manifests: several decks are wholly duplicate re-exports, so every one of
    their pages is skipped and they contribute nothing. Using the manifest count would make the
    denominator unreachable — no section could ever show full coverage.
    """
    contributing = set()
    for e in AGG["sections"].values():
        contributing.update(e["sources"])
    return len(contributing)


def confidence(confs: list[float], decks: int) -> tuple[float, str]:
    """Rubric-compliant: mean of contributing observations, adjusted for source breadth.

    Note on why the resulting spread is narrow (~0.82-0.95): contributing *observation*
    confidences are themselves nearly flat (0.80-0.90 mean across every archetype), because they
    score how well a slide matched its archetype — not how well-evidenced a section pattern is.
    The breadth adjustment therefore carries almost all the discriminating signal, so it is tiered
    across the corpus's real range (3 to 87 decks) rather than the rubric's single >= 3 step.

    The narrowness is also a genuine finding: on the expanded corpus **no canonical section
    archetype is single-source any more** — the thinnest has 3 decks. Under the rubric, 2+
    consistent sources is "solid" (0.70-0.89), so a floor around 0.82 is the correct answer, not
    a calibration failure.
    """
    if not confs:
        return 0.40, "no contributing confidences recorded"
    base = mean(confs)
    if decks == 1:
        # Rubric: cap single-source specs at 0.69, always review-required.
        return min(round(base - 0.15, 2), 0.69), f"single-source (mean {base:.2f}, -0.15, capped)"
    if decks == 2:
        return round(base - 0.05, 2), f"2 sources (mean {base:.2f}, -0.05)"
    for floor, adj in ((41, 0.10), (16, 0.07), (6, 0.04), (3, 0.0)):
        if decks >= floor:
            return (min(round(base + adj, 2), 0.95),
                    f"{decks} sources (mean {base:.2f}, {adj:+.2f})")
    return round(base, 2), f"{decks} sources (mean {base:.2f})"


def preserved_body(path: Path) -> list[str]:
    """Return orchestrator-authored sections from an existing entry, verbatim."""
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8")
    end = text.find("\n---", 3)
    body = text[end + 4:] if text.startswith("---") and end > 0 else text
    keep, cur, keeping = [], [], False
    for line in body.splitlines():
        if line.startswith("## "):
            if keeping and cur:
                keep.extend(cur + [""])
            keeping = line.strip() not in GENERATED_HEADINGS
            cur = [line] if keeping else []
        elif keeping:
            cur.append(line)
    if keeping and cur:
        keep.extend(cur + [""])
    return [l for l in keep if l is not None]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    total_decks = corpus_deck_count()
    written = kept = 0
    rows = []

    for slug, e in AGG["sections"].items():
        if slug.startswith("candidate:"):
            continue
        decks = len(e["sources"])
        conf, why = confidence(e.get("confidences") or [], decks)
        top_pos = sorted(e["positions"].items(), key=lambda kv: -kv[1])[:5]
        top_parents = sorted(e["parents"].items(), key=lambda kv: -kv[1])[:8]
        top_blocks = sorted((e.get("blocks") or {}).items(), key=lambda kv: -kv[1])[:6]
        req = e["required"].get("required", 0)
        total = e["count"]
        vp = sorted(e["visual_priority"].items(), key=lambda kv: -kv[1])

        fm = {
            "section_archetype": slug,
            "occurrences": total,
            "deck_coverage": f"{decks}/{total_decks}",
            "confidence": conf,
            "confidence_basis": why,
            "status": "usable" if conf >= 0.70 else "review-required",
            "required_share": round(req / total, 2) if total else 0,
            "dominant_visual_priority": vp[0][0] if vp else None,
            "repeat_behavior_distribution": e["repeat"],
            "common_positions": dict(top_pos),
            "parent_slide_archetypes": dict(top_parents),
            "linked_blocks": dict(top_blocks),
            "sources": sorted(e["sources"].keys()),
            "synthesized_by": "orchestrator (script-assisted)",
            "date": str(date.today()),
        }

        body = [f"# Section: {slug}", "", "## Observed purposes"]
        body += [f"- {p}" for p in e["purposes"][:4] if p]
        body += ["", "## Treatment notes from observations"]
        body += [f"- {r}" for r in e["rules"][:6]] or ["- (no section-specific rules recorded)"]
        body += ["", "## Composition",
                 f"Appears in {len(e['parents'])} slide archetype(s); marked required in "
                 f"{req}/{total} observations. See indexes/by-section.json for retrieval.", ""]
        if top_blocks:
            body += ["Most-linked blocks: "
                     + ", ".join(f"`{b}` ({n}x)" for b, n in top_blocks), ""]
        body += ["## Evidence",
                 f"Observation records ({total} total): " + ", ".join(e["pages"][:10])
                 + (" …" if total > 10 else ""), ""]

        path = OUT_DIR / f"{slug}.md"
        extra = preserved_body(path)
        if extra:
            kept += 1
            body += extra

        text = ("---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True)
                + "---\n\n" + "\n".join(body))
        if not args.check:
            path.write_text(text, encoding="utf-8")
        written += 1
        rows.append((slug, conf, total, decks, fm["status"]))

    rows.sort(key=lambda r: -r[2])
    verb = "would write" if args.check else "wrote"
    print(f"{verb} {written} section entries "
          f"({kept} had orchestrator-authored content preserved); corpus = {total_decks} decks")
    usable = sum(1 for r in rows if r[4] == "usable")
    print(f"usable: {usable}   review-required: {written - usable}")
    for slug, conf, total, decks, status in rows[:20]:
        print(f"  {conf:.2f}  {total:4d}x  {decks:2d} decks  {slug:28s} {status}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
