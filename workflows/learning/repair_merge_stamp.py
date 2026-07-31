"""Repair over-stamping caused by a bug in `merge_drafts.py`.

**What went wrong.** `merge_drafts.py` identified v1 specs as "published files with no draft of the
same name". That is correct on the first run. On a second run `_drafts/` is already empty, so
*every* published file matched "no corresponding draft" — and all 127 specs were stamped
`corpus_generation: v1-9deck` with a `superseded_note`, including Phase 9 families built from up to
45 decks. The same pass also rewrote every `status` to `review-required`, destroying the
`usable` marking on ~42 specs.

**Why this is repairable rather than lost.** `design-library/` is untracked, so git cannot restore
it, but neither destroyed value was original information:

* The true v1 set is known exactly — the dry run printed all 45 filenames before any write, and
  they are listed in `V1_SPECS` below.
* `status` is not authored, it is *derived*: `docs/confidence-rubric.md` sets 0.70 as the
  usable/review-required threshold, and `generate_section_library.py` applies exactly that rule.
  Recomputing from the untouched `confidence` field reproduces it rather than guessing.

v1 specs are held at `review-required` regardless of confidence — that is the point of the stamp,
and several carry inflated single-source scores from the 9-deck sample.

Usage: python workflows/learning/repair_merge_stamp.py [--check]
"""
import argparse
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
FAM = REPO / "design-library" / "families"

USABLE_THRESHOLD = 0.70

# The 45 specs that genuinely predate Phase 9, captured from the merge dry run.
V1_SPECS = {
    "appendix--branded-section-divider.md", "appendix--native-styled-data-table.md",
    "appendix--pasted-asset-dump.md", "appendix--plain-text-reference.md",
    "comparison--plain-captioned-grid.md", "competitive-landscape--appendix-evidence-gallery.md",
    "conclusion--two-band-gradient-closer.md",
    "customer-persona--dashed-outline-persona-dashboard.md",
    "customer-persona--infographic-persona-quadrant.md", "diagnosis--pink-border-pill-quadrant.md",
    "executive-summary--pill-banner-diagnosis-recap.md",
    "financial-projection--assumptions-pnl-dashboard.md",
    "financial-projection--dashed-card-scenario-model.md",
    "financial-projection--funnel-roi-narrative.md",
    "financial-projection--plain-worked-example.md", "financial-projection--table-grid-annex.md",
    "financial-projection--unit-economics-policy-hybrid.md",
    "go-to-market--campaign-launch-financial-hybrid.md",
    "go-to-market--dashed-card-marketing-mix.md", "go-to-market--dual-band-channel-timeline.md",
    "go-to-market--phase-rail-tactical-matrix.md", "implementation--chevron-annotated-diagram.md",
    "implementation--dashed-panel-network-map.md", "implementation--mirrored-gantt-pair.md",
    "market-sizing--branded-country-comparison-tam.md",
    "market-sizing--plain-appendix-demand-quantification.md",
    "problem-framing--color-rail-research-stack.md", "process--dense-nav-matrix-flowband.md",
    "process--sparse-vertical-flowchart.md", "process--swimlane-journey-matrix.md",
    "recommendation--scenario-results-chassis.md",
    "reference-list--sparse-numbered-bibliography.md",
    "research-methodology--badge-table-dashboard.md",
    "research-methodology--native-survey-chart-grid.md",
    "research-methodology--nav-tab-pill-chassis.md", "roadmap--phase-lane-matrix.md",
    "solution-overview--chevron-nav-diagram-pitch.md", "solution-overview--creative-storyboard.md",
    "solution-overview--dashed-card-mechanism-flow.md",
    "solution-overview--dense-infographic-summary.md",
    "solution-overview--hero-pivot-benefit-flank.md",
    "solution-overview--mirrored-pillar-feature-pitch.md",
    "solution-overview--plain-appendix-backup.md", "team-intro--gradient-brand-portrait-row.md",
    "title--banner-title-agenda.md",
}

STAMP_KEYS = ("corpus_generation:", "superseded_note:")


def split_fm(text: str):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, None, None
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None, None, None
    return lines[:1], lines[1:end], lines[end:]


def strip_stamp(fm: list[str]) -> list[str]:
    """Drop corpus_generation / superseded_note and the note's continuation lines."""
    out, skipping = [], False
    for line in fm:
        if any(line.startswith(k) for k in STAMP_KEYS):
            skipping = line.startswith("superseded_note:")
            continue
        if skipping:
            # Block-scalar continuation is indented; the next top-level key ends it.
            if line.startswith((" ", "\t")) and line.strip():
                continue
            skipping = False
        out.append(line)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    unstamped = restatused = held = 0
    for f in sorted(FAM.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        head, fm, rest = split_fm(text)
        if fm is None:
            continue
        is_v1 = f.name in V1_SPECS

        new_fm = fm if is_v1 else strip_stamp(fm)
        if new_fm != fm:
            unstamped += 1

        conf = None
        for line in new_fm:
            m = re.match(r"^confidence:\s*([0-9.]+)", line)
            if m:
                conf = float(m.group(1))
                break
        want = ("review-required" if is_v1 else
                ("usable" if conf is not None and conf >= USABLE_THRESHOLD else "review-required"))

        final = []
        changed = False
        for line in new_fm:
            if re.match(r"^status:\s", line):
                if line.strip() != f"status: {want}":
                    changed = True
                final.append(f"status: {want}")
            else:
                final.append(line)
        if changed:
            restatused += 1
        if is_v1:
            held += 1

        if not args.check and (new_fm != fm or changed):
            f.write_text("\n".join(head + final + rest) + "\n", encoding="utf-8")

    verb = "would repair" if args.check else "repaired"
    print(f"{verb}: removed wrong v1 stamp from {unstamped} Phase 9 specs; "
          f"recomputed status on {restatused}")
    print(f"{held} genuine v1 specs kept stamped and held at review-required")
    return 0


if __name__ == "__main__":
    sys.exit(main())
