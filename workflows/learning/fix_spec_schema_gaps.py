"""Close the seven schema gaps in the newly published Phase 9 family specs.

Two distinct problems, both from synthesis agents writing what they *observed* rather than what the
schema accepts. Neither is a data error — the observations are right — so nothing is discarded.

**1. Prose alternations in `section_archetype` (5 entries).** Agents recorded genuinely variable
zones as `"insight-card or recommendation-panel"` or `"chart-zone, quote-block, evidence-block, or
stat-cluster (varies per tile)"`. The field takes one kebab-case slug, so a primary is chosen from
the zone's own recorded *purpose* — not simply the first listed — and the alternation is preserved
verbatim in `section_specific_rules`, where variability belongs. Retrieval then has one archetype
to match on and still sees that the zone flexes.

The purpose text decides each one. `sec-companion-column` "translates each segment directly into an
action or a prescriptive recommendation" → `recommendation-panel`, not the `insight-card` listed
first. `sec-quantification` "quantifies the segment set as a whole" → `stat-cluster`. The two
diagram zones resolve to `framework-diagram-zone` (a segmentation tree or flywheel is structural,
with a chart as the fallback). `sec-chip-tiles` is a repeated tile whose type varies per instance,
so `evidence-block` is the honest umbrella rather than any one of the four.

**2. Missing `reading_flow` (2 specs).** Both have a populated `layout_zones` list, so the flow is
read off the spec's own zone order and visual summary rather than invented. `reading_flow` is a
**root-level** required string, not a member of `layout` — a first attempt nested it under `layout`
(where the observation-record schema keeps it) and validation still failed on both files.

Usage: python workflows/learning/fix_spec_schema_gaps.py [--check]
"""
import argparse
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
FAM = REPO / "design-library" / "families"

# (file stem, section_id) -> (chosen primary archetype, rule recording the observed alternation)
ARCHETYPE_FIX = {
    ("customer-persona--avatarless-colored-segment-block", "sec-companion-column"): (
        "recommendation-panel",
        "Observed as either an insight-card or a recommendation-panel; recorded as "
        "recommendation-panel because the zone's function is prescriptive (it translates each "
        "segment into an action). Treat insight-card as an accepted variant."),
    ("customer-persona--avatarless-colored-segment-block", "sec-quantification"): (
        "stat-cluster",
        "Observed as either a stat-cluster or an evidence-block; recorded as stat-cluster because "
        "the zone quantifies the segment set. Treat evidence-block as an accepted variant."),
    ("customer-persona--icon-avatar-persona-grid", "sec-secondary-context"): (
        "framework-diagram-zone",
        "Highly variable zone: observed as a framework-diagram-zone, a "
        "phase-row/workstream-lane/implementation-step, a quote-block, or "
        "candidate:journey-stage-matrix. Recorded as framework-diagram-zone (the most frequent and "
        "most general); all four are accepted variants and retrieval should not treat a mismatch "
        "here as a defect."),
    ("customer-persona--photo-quote-research-dashboard", "sec-supporting-diagram"): (
        "framework-diagram-zone",
        "Observed as either a framework-diagram-zone or a chart-zone; recorded as "
        "framework-diagram-zone because the dominant treatment is structural (segmentation tree, "
        "reinforcing-cycle flywheel). Treat chart-zone as an accepted variant."),
    ("research-methodology--chip-header-chart-cocktail-dashboard", "sec-chip-tiles"): (
        "evidence-block",
        "Each chip-labeled tile carries one evidence type and the type varies per tile: chart-zone, "
        "quote-block, evidence-block or stat-cluster. Recorded as evidence-block as the umbrella "
        "for a mixed-evidence tile; the varying tile type is the defining feature of this family, "
        "not an inconsistency."),
}

READING_FLOW = {
    "appendix--stripped-chrome-workings":
        "Reduced title read first and quickly, then straight into the native backup content, which "
        "carries the page; any retained logo and the reference list are terminal and low-priority.",
    "conclusion--split-band-closer":
        "Eye goes immediately to the closing message in the center field; the flanking colour bands "
        "are framing chrome that bound the field rather than content to be read in sequence.",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    fixed_arch = fixed_flow = 0
    for f in sorted(FAM.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        end = text.find("\n---", 3)
        if end < 0:
            continue
        fm = yaml.safe_load(text[4:end])
        if not isinstance(fm, dict):
            continue
        stem, touched = f.stem, False

        for sec in fm.get("section_archetypes") or []:
            key = (stem, sec.get("section_id"))
            if key in ARCHETYPE_FIX:
                primary, rule = ARCHETYPE_FIX[key]
                sec["section_archetype"] = primary
                rules = sec.setdefault("section_specific_rules", [])
                if rule not in rules:
                    rules.append(rule)
                fixed_arch += 1
                touched = True

        if stem in READING_FLOW and not fm.get("reading_flow"):
            # Root-level field. Insert after layout_zones so published specs keep a consistent
            # key order rather than gaining a stray trailing key.
            rebuilt, placed = {}, False
            for k, v in fm.items():
                if k == "layout":
                    continue  # the empty stub these two carry; reading_flow supersedes it
                rebuilt[k] = v
                if k == "layout_zones":
                    rebuilt["reading_flow"] = READING_FLOW[stem]
                    placed = True
            if not placed:
                rebuilt["reading_flow"] = READING_FLOW[stem]
            fm = rebuilt
            fixed_flow += 1
            touched = True

        if touched and not args.check:
            f.write_text("---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True)
                         + text[end + 1:], encoding="utf-8")

    verb = "would fix" if args.check else "fixed"
    print(f"{verb}: {fixed_arch} prose-alternation section archetypes, "
          f"{fixed_flow} missing reading_flow")
    return 0


if __name__ == "__main__":
    sys.exit(main())
