"""Link family specs that have no block, using only unambiguous section->block mappings.

The usable specs were linked by hand during block authoring. The ~85 review-required specs were
not, and a spec with no block is described but not buildable.

**Why this only links 1:1 mappings.** The obvious rule — propose any block that declares any
section archetype the spec uses — was tried and proposed **15 blocks for a single spec**. That is
structural, not a tuning problem: `framework-diagram-zone` is a catch-all covering funnel, flywheel,
pyramid, issue-tree and 2x2 alike, and `evidence-block` covers nearly as many. A section archetype
cannot tell you *which* diagram a spec wants; that lives in the spec's prose.

Fifteen links is not a link, it is a shrug — and worse, it would drive
`usable_specs_without_blocks` to zero while meaning nothing, destroying the one metric that
surfaced this whole gap.

So `UNAMBIGUOUS` maps only sections with exactly one plausible block. Sections that are genuinely a
judgement call are reported as needing a human. **A spec left unlinked here is an honest gap; a
spec linked to five diagram blocks is a false one.**

Usage: python workflows/learning/link_blocks.py [--apply] [--include-usable]
"""
import argparse
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
FAM = REPO / "design-library" / "families"

# section archetype -> the single block that builds it.
UNAMBIGUOUS = {
    "persona-card": "blk.persona-card.001",
    "chart-zone": "blk.chart-zone.001",
    "product-mockup": "blk.product-mockup-flow.001",
    "deck-navigation-tab": "blk.chevron-nav-strip.001",
    "insight-card": "blk.insight-card.001",
    "workstream-lane": "blk.staged-sequence-row.001",
    "phase-row": "blk.staged-sequence-row.001",
    "implementation-step": "blk.staged-sequence-row.001",
    "timeline-band": "blk.staged-sequence-row.001",
    "milestone-row": "blk.staged-sequence-row.001",
    "hero-visual": "blk.split-band-bookend.001",
    "team-attribution": "blk.split-band-bookend.001",
    "stat-cluster": "blk.stat-ring-badge.001",
    "risk-mitigation-box": "blk.insight-card.001",
    "logo-strip": "blk.dual-logo-header.001",
    "slide-title": "blk.section-header-chip.001",
}

# Several plausible blocks — a human picks; this script does not guess.
NEEDS_JUDGEMENT = {
    "framework-diagram-zone": "funnel | flywheel | pyramid | issue-tree | two-by-two",
    "evidence-block": "insight-card | ruled-comparison-table | numeric-data-table | icon-label-list",
    "comparison-criterion-row": "ruled-comparison-table | scored-heatmap-matrix",
    "option-column": "ruled-comparison-table | scored-heatmap-matrix",
}

# Chrome blocks carry a spec only when nothing more specific matched.
CHROME = {"blk.section-header-chip.001", "blk.dual-logo-header.001"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--include-usable", action="store_true")
    args = ap.parse_args()

    linked, needs_human, wrote = [], [], 0

    for f in sorted(FAM.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        end = text.find("\n---", 3)
        if end < 0:
            continue
        try:
            fm = yaml.safe_load(text[4:end])
        except yaml.YAMLError:
            continue
        if not isinstance(fm, dict) or fm.get("block_schemas"):
            continue
        if fm.get("status") == "usable" and not args.include_usable:
            continue

        secs = {s.get("section_archetype") for s in (fm.get("section_archetypes") or [])
                if isinstance(s, dict)}
        picks = sorted({UNAMBIGUOUS[x] for x in secs if x in UNAMBIGUOUS})
        specific = [b for b in picks if b not in CHROME]
        picks = specific or picks
        judgement = sorted({f"{x} -> {NEEDS_JUDGEMENT[x]}" for x in secs if x in NEEDS_JUDGEMENT})

        if not picks:
            needs_human.append((f.stem, judgement))
            continue

        linked.append(f.stem)
        short = ", ".join(b.replace("blk.", "").replace(".001", "") for b in picks)
        extra = f"  (+ judgement call: {len(judgement)})" if judgement else ""
        print(f"  {f.stem:52s} -> {short}{extra}")
        if args.apply:
            fm["block_schemas"] = picks
            fm["block_link_basis"] = (
                "auto-linked on 1:1 section->block mappings (link_blocks.py). Weaker than a "
                "hand-authored link; sections needing a judgement call were left unlinked.")
            if judgement:
                fm["block_links_pending"] = judgement
            f.write_text("---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True)
                         + text[end + 1:], encoding="utf-8")
            wrote += 1

    print(f"\n{'linked' if args.apply else 'would link'} {len(linked)} specs"
          f"{f' (wrote {wrote})' if args.apply else ''}")
    if needs_human:
        print(f"\nno 1:1 mapping — {len(needs_human)} specs need a human to choose:")
        for name, j in needs_human:
            print(f"  {name:52s} {'; '.join(j) if j else '(no mappable section)'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
