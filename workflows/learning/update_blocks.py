"""Re-derive block schemas against the 89-deck corpus.

The 17 original blocks were authored in Phase 5 from the 9-deck sample; every one still cited
`test1`-`test9`. Phase 9 rebuilt families and the section library on the full corpus and skipped
the block layer, so blocks described ~10% of the available evidence and three carried no evidence
at all.

**What this script rewrites, and what it deliberately does not.**

*Rewritten (mechanical):* `source_references`, `confidence`, `provenance`, and a `corpus_evidence`
summary block — occurrences, decks, team-collapsed voices, and the sections/archetypes the block
actually attaches to. These are counts; a script should own them.

*Preserved (judgement):* `anatomy`, `content_slots`, `visual_rules`, `variants`, `anti_patterns`
and the markdown body. These are design descriptions, and evidence that a block is *more common*
than thought is not evidence that its anatomy was described *wrongly*. Rewriting them from counts
would fabricate design content. Blocks whose evidence grew by more than 5x are instead flagged
`review_note: anatomy predates the corpus expansion` so the widening is visible without being
silently acted on.

**Confidence** follows `docs/confidence-rubric.md` the same way the section library does: the mean
confidence of the records that link the block, adjusted for source breadth. Breadth is counted in
**team-collapsed voices**, not raw decks — one team wrote 11 decks, and a component recurring only
across that team's work is one habit rather than eleven corroborations.

**Blocks with zero corpus links are not deleted.** `blk.cost-benefit-badge-pair.001` is linked by
no record in 89 decks. That is a real signal, but absence of a *link* can also mean extractors had
no vocabulary for it. It is marked `review-required` with its v1 evidence intact, for an
orchestrator call.

Usage: python workflows/learning/update_blocks.py [--check]
"""
import argparse
import json
import re
import sys
from pathlib import Path
from statistics import mean

import yaml

REPO = Path(__file__).resolve().parents[2]
BLOCKS = REPO / "design-library" / "blocks"
EVIDENCE = REPO / "workflows" / "learning" / "block-evidence.json"

# Blocks authored from the 89-deck corpus already — nothing to re-derive.
ALREADY_CURRENT = {"blk.ruled-comparison-table.001", "blk.numeric-data-table.001"}


def confidence(confs: list[float], voices: int) -> tuple[float, str]:
    """Rubric-compliant: mean of linking records, adjusted for breadth in independent voices."""
    if not confs:
        return 0.55, "no corpus links; v1 evidence only, review required"
    base = mean(confs)
    if voices == 1:
        return min(round(base - 0.15, 2), 0.69), f"single voice (mean {base:.2f}, -0.15, capped)"
    if voices == 2:
        return round(base - 0.05, 2), f"2 voices (mean {base:.2f}, -0.05)"
    for floor, adj in ((20, 0.10), (13, 0.07), (7, 0.04), (3, 0.0)):
        if voices >= floor:
            return (min(round(base + adj, 2), 0.95),
                    f"{voices} independent voices (mean {base:.2f}, {adj:+.2f})")
    return round(base, 2), f"{voices} voices (mean {base:.2f})"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    if not EVIDENCE.exists():
        print("run block_evidence.py first")
        return 1
    data = json.loads(EVIDENCE.read_text(encoding="utf-8"))
    ev = {r["block_id"]: r for r in data["blocks"]}

    updated = flipped = flagged = noevidence = 0
    for f in sorted(BLOCKS.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        end = text.find("\n---", 3)
        if not text.startswith("---") or end < 0:
            continue
        fm = yaml.safe_load(text[4:end])
        if not isinstance(fm, dict):
            continue
        bid = fm.get("block_id")
        if bid in ALREADY_CURRENT:
            continue
        e = ev.get(bid)

        if not e:
            fm["status"] = "review-required"
            fm["corpus_evidence"] = {
                "occurrences": 0, "decks": 0, "voices": 0,
                "note": "Linked by no observation record across 89 decks. Retained rather than "
                        "deleted: a missing link can mean the pattern died out of the corpus, or "
                        "that extractors had no vocabulary for it. Needs an orchestrator call, "
                        "not an automatic deletion.",
            }
            fm["confidence"], fm["confidence_basis"] = confidence([], 0)
            noevidence += 1
        else:
            prior_srcs = len(fm.get("source_references") or [])
            fm["source_references"] = [
                {"source_id": f"src.{d}", "pages": p} for d, p in e["sources"].items()]
            fm["confidence"], fm["confidence_basis"] = confidence(
                [e["mean_record_confidence"]] if e.get("mean_record_confidence") else [],
                e["voices"])
            fm["corpus_evidence"] = {
                "occurrences": e["occurrences"], "decks": e["decks"], "voices": e["voices"],
                "attaches_to_sections": e["top_sections"],
                "parent_archetypes": e["top_parents"],
            }
            if fm.get("provenance") == "engineered":
                fm["provenance"] = "corpus"
                fm["provenance_note"] = (
                    "Authored as an engineered block with no corpus evidence; the expanded corpus "
                    f"supplies {e['decks']} decks / {e['voices']} independent voices, so it is now "
                    "corpus-backed. The anatomy was written before that evidence existed and "
                    "should be checked against it.")
                flipped += 1
            # Do not re-flag a block whose anatomy has since been render-verified — the flag asks
            # for work that has already been done, and re-adding it would send an agent to redo it.
            if fm.get("anatomy_verified"):
                fm.pop("review_note", None)
            elif prior_srcs and e["decks"] >= prior_srcs * 5:
                fm["review_note"] = (
                    f"Evidence widened from {prior_srcs} v1 decks to {e['decks']} corpus decks. "
                    "Anatomy, variants and anti-patterns predate that expansion and describe the "
                    "9-deck sample — re-read against the corpus before trusting the detail.")
                flagged += 1
            updated += 1

        if not args.check:
            f.write_text("---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True)
                         + text[end + 1:], encoding="utf-8")

    verb = "would update" if args.check else "updated"
    print(f"{verb} {updated} blocks from corpus evidence")
    print(f"  provenance engineered -> corpus: {flipped}")
    print(f"  flagged for anatomy review (evidence grew >=5x): {flagged}")
    print(f"  no corpus links, held for ruling: {noevidence}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
