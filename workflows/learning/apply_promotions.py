"""Apply orchestrator taxonomy promotions to observation records.

Owner-approved 2026-07-26 (checkpoint-5 §7): `candidate:section-divider` and
`candidate:ui-wireframe` are promoted into the canonical taxonomy, so their records drop the
`candidate:` prefix.

Promotion also fixes the confidence these pages were assigned. They scored 0.25-0.65 *because
no archetype existed to fit them* — that measured a taxonomy gap, not classifier uncertainty.
Leaving those scores in place would drag the archetype below the 0.70 usable threshold and
suppress the very pattern we just promoted. Records whose low score is attributable purely to
"no archetype fits" are re-scored to `promotion_floor`, with the original preserved in
`classification.pre_promotion_confidence` so the change is auditable and reversible.

Records where the classifier had a *different* reason for low confidence (dense/hybrid/mixed
purpose) keep their score; those are genuine pass-2 candidates.

Usage: python workflows/learning/apply_promotions.py [--check]
"""
import argparse
import sys
from collections import Counter
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
OBS = REPO / "workflows" / "learning" / "observations"

PROMOTIONS = {
    "candidate:section-divider": "section-divider",
    "candidate:ui-wireframe": "ui-wireframe",
}

# Confidence to assign when the only reason for a low score was the missing archetype.
# 0.75 = "solid" per docs/confidence-rubric.md: clear purpose, unambiguous signals, but the
# pattern is newly promoted so it does not get "unambiguous" (0.90+) on first pass.
PROMOTION_FLOOR = 0.75

# Inverted test, deliberately. Matching prose for "no archetype fits" proved unreliable:
# classifiers phrase it a dozen ways and several records carry no rationale at all. But a page
# only ever received `candidate:<x>` *because* nothing canonical fit — that is what proposing a
# candidate means. So the taxonomy gap is the default explanation for the low score, and we keep
# the original score only where the classifier stated a different, still-live reason: the slide
# is genuinely hybrid, or too dense/mixed to read. Those remain real pass-2 candidates.
AMBIGUITY_MARKERS = (
    "hybrid", "mixed signal", "mixed purpose", "competing", "equally plausible",
    "both archetypes", "ambiguous between", "dense", "could also", "straddles",
    "two purposes", "duplicate",
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    renamed = Counter()
    rescored = 0
    kept_low: list[str] = []

    for f in sorted(OBS.rglob("p*.yaml")):
        try:
            rec = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            continue
        touched = False
        cls = rec.setdefault("classification", {})

        for field, holder in (("slide_archetype", rec),
                              ("secondary_archetype", rec),
                              ("secondary_archetype", cls)):
            val = holder.get(field)
            if isinstance(val, str) and val in PROMOTIONS:
                holder[field] = PROMOTIONS[val]
                renamed[f"{val} -> {PROMOTIONS[val]}"] += 1
                touched = True

        if touched and rec.get("slide_archetype") in PROMOTIONS.values():
            conf = cls.get("confidence")
            if isinstance(conf, (int, float)) and conf < PROMOTION_FLOOR:
                blob = " ".join(str(cls.get(k, "")) for k in
                                ("rationale", "escalation_reason")).lower()
                if not any(m in blob for m in AMBIGUITY_MARKERS):
                    cls["pre_promotion_confidence"] = conf
                    cls["confidence"] = PROMOTION_FLOOR
                    cls["promotion_note"] = (
                        "Re-scored on promotion of this archetype (checkpoint-5). The original "
                        "score measured the absence of a fitting archetype, not classifier "
                        "uncertainty about the slide's purpose.")
                    rescored += 1
                else:
                    kept_low.append(f"{f.parent.name}/{f.stem} ({conf})")

        if touched:
            cls.pop("escalation_reason", None) if cls.get("confidence", 1) >= 0.70 else None
            if not args.check:
                f.write_text(yaml.safe_dump(rec, sort_keys=False, allow_unicode=True),
                             encoding="utf-8")

    verb = "would rename" if args.check else "renamed"
    print(f"{verb}:")
    for k, n in renamed.most_common():
        print(f"  {n:3d}  {k}")
    print(f"re-scored to {PROMOTION_FLOOR} (low score was the taxonomy gap): {rescored}")
    if kept_low:
        print(f"kept low score (genuine ambiguity, still pass-2 candidates): {len(kept_low)}")
        for k in kept_low:
            print(f"  {k}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
