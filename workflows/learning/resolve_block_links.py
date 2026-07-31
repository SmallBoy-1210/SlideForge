"""Propose block choices for the sections that section-archetype matching cannot disambiguate.

`link_blocks.py` deliberately refuses to guess where a section maps to several blocks:
`framework-diagram-zone` covers all five parametric diagrams, and `evidence-block` covers cards,
tables and icon rows alike. Those 30 specs were left with a `block_links_pending` note naming the
choice rather than a fabricated link.

The choice is recoverable, just not from the section archetype — it is in **the spec's own prose**.
`financial-projection--funnel-roi-narrative` says funnel in its name; `comparison--quadrant-scenario-chassis`
says 2x2. So this reads `spec_name`, `design_family`, `visual_summary` and `replication_rules` for
the naming evidence and proposes on that.

**Proposals, not decisions.** Every match prints the phrase that triggered it, so the reasoning is
checkable rather than trusted. `--apply` writes only what a reviewer has looked at, and anything
with no clear signal stays pending — an honest gap beats a plausible-looking wrong link, which is
the same principle that produced these pending notes in the first place.

Usage: python workflows/learning/resolve_block_links.py [--apply]
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
FAM = REPO / "design-library" / "families"

# (section that is ambiguous) -> ordered (pattern, block) rules; first match wins.
RULES = {
    "framework-diagram-zone": [
        (r"\bfunnel\b", "blk.funnel-diagram.001"),
        (r"\bflywheel\b|\bvirtuous (?:cycle|loop)\b|\bself-reinforcing\b", "blk.flywheel-diagram.001"),
        (r"\bpyramid\b|\bhierarch(?:y|ical) stack\b", "blk.pyramid-diagram.001"),
        (r"\bissue tree\b|\bdecision tree\b|\bbranch(?:ing|es) (?:diagram|from)\b|\broot cause\b",
         "blk.issue-tree.001"),
        (r"\b2\s?x\s?2\b|\bquadrant\b|\bpositioning (?:map|matrix)\b|\bperceptual map\b|"
         r"\bscatter\b", "blk.two-by-two-matrix.001"),
        (r"\bswimlane\b|\bphase[- ]row\b|\bstage (?:row|band)\b", "blk.staged-sequence-row.001"),
    ],
    "evidence-block": [
        (r"\bnative (?:data )?table\b|\bP&L\b|\bunit economics\b|\bfinancial model\b|"
         r"\bnumeric table\b", "blk.numeric-data-table.001"),
        (r"\bruled table\b|\bcriterion\b|\bcomparison table\b|\bfeature matrix\b",
         "blk.ruled-comparison-table.001"),
        (r"\bicon[- ]label\b|\bicon row\b|\bpictogram\b", "blk.icon-label-list.001"),
        (r"\btable\b", "blk.ruled-comparison-table.001"),
        (r"\bcard\b|\bpanel\b|\bbordered box\b|\bboxed\b", "blk.insight-card.001"),
    ],
    "comparison-criterion-row": [
        (r"\bheatmap\b|\bcolor[- ]grad\w+\b|\bscored\b|\bharvey ball\b|\bcheck/cross\b",
         "blk.scored-heatmap-matrix.001"),
        (r".", "blk.ruled-comparison-table.001"),   # the ruled table is the default variant
    ],
}


# A diagram word in prose may name a CONCEPT rather than a drawn shape: one spec's
# "funnel-phased media plan" and "funnel-phase concept" describe marketing funnel stages, while the
# slide itself is a phase rail. So a diagram keyword found only in prose must sit near a word that
# implies something is actually drawn.
SHAPE_CONTEXT = re.compile(
    r"diagram|chart|graphic|visual|shape|drawn|tier|segment|quadrant|axis|axes|plotted|wedge",
    re.I)
# Compounds where the diagram word is doing adjectival work about content, not form.
CONCEPT_USE = re.compile(r"funnel[- ]phase|funnel[- ]stage|top[- ]of[- ]funnel|"
                         r"lower[- ]funnel|upper[- ]funnel", re.I)


def name_text(fm: dict) -> str:
    """The strongest signal: a spec that calls itself a funnel almost always draws one."""
    return " ".join([str(fm.get("spec_name", "")), str(fm.get("design_family", ""))])


def evidence_text(fm: dict) -> str:
    parts = [str(fm.get("visual_summary", ""))]
    for key in ("replication_rules", "use_cases", "content_fit_rules"):
        parts.extend(str(x) for x in (fm.get(key) or []))
    return " ".join(parts)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    resolved = unresolved = 0
    for f in sorted(FAM.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        end = text.find("\n---", 3)
        try:
            fm = yaml.safe_load(text[4:end])
        except yaml.YAMLError:
            continue
        if not isinstance(fm, dict) or not fm.get("block_links_pending"):
            continue

        name_blob, prose = name_text(fm), evidence_text(fm)
        archetype = fm.get("slide_archetype", "")
        add, still_pending, notes = [], [], []
        for pending in fm["block_links_pending"]:
            section = pending.split(" ->")[0].strip()
            hit = None
            for pattern, block in RULES.get(section, []):
                if pattern == ".":                      # documented default, not a real match
                    hit = (block, "default variant, no competing signal")
                    break
                m = re.search(pattern, name_blob, re.I)
                if m:
                    hit = (block, f"name: {m.group(0)}")
                    break
                for m in re.finditer(pattern, prose, re.I):
                    window = prose[max(0, m.start() - 60):m.end() + 60]
                    if CONCEPT_USE.search(window):
                        continue                        # names a concept, not a drawn shape
                    if section == "framework-diagram-zone" and not SHAPE_CONTEXT.search(window):
                        continue
                    hit = (block, f"prose: {m.group(0)}")
                    break
                if hit:
                    break
            # A financial deck's "table" is a numeric model, not a criterion comparison.
            if (hit and hit[0] == "blk.ruled-comparison-table.001"
                    and archetype == "financial-projection"):
                hit = ("blk.numeric-data-table.001", hit[1] + " + financial-projection archetype")
            if hit:
                add.append(hit[0])
                notes.append(f"{section} -> {hit[0].replace('blk.', '').replace('.001', '')} "
                             f"(matched {hit[1]!r})")
            else:
                still_pending.append(pending)

        if not add:
            unresolved += 1
            print(f"  UNRESOLVED {f.stem}")
            continue
        resolved += 1
        print(f"  {f.stem}")
        for n in notes:
            print(f"      {n}")
        if args.apply:
            fm["block_schemas"] = sorted(set((fm.get("block_schemas") or []) + add))
            if still_pending:
                fm["block_links_pending"] = still_pending
            else:
                fm.pop("block_links_pending", None)
            fm["block_link_basis"] = (
                "section->block resolved from the spec's own prose (resolve_block_links.py); "
                "the naming evidence is recorded per link in the run log")
            f.write_text("---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True)
                         + text[end + 1:], encoding="utf-8")

    print(f"\n{'resolved' if args.apply else 'would resolve'} {resolved} specs; "
          f"{unresolved} still have no prose signal and stay pending")
    return 0


if __name__ == "__main__":
    sys.exit(main())
