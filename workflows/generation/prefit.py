"""Pre-fit feasibility: can this plan entry survive this family, before geometry exists?

The build-time checks in `build_pptx.py` are the last line of defence, and they fire *after* a
full generation pass — every warning there costs a build-render-inspect cycle. On dense,
evidence-heavy slides those cycles dominate: the Chennai deck needed six of them, and four were
the same defect class (content budgeted past what the zone could hold at the 12pt floor). None
of that was discoverable from the JSON, but all of it was predictable from the *plan* plus the
family's own zone geometry — which is what this pass computes.

**This does not replace rendering.** Visual failure modes stay invisible to arithmetic; the
"go and look" rule is unchanged (CLAUDE.md rule 4). What this cuts is the wasted iteration
where the answer was knowable before the first shape was emitted.

**Mechanical where the data is machine-readable, silent where it is not.** A family's
`layout_zones[].approx_size` *sometimes* carries real percentages, so zone capacity is sometimes
computable. `content_fit_rules` are prose, so they are surfaced for the model to judge rather than
guessed at — this script never claims a verdict it cannot support.

**How much of the library this check actually binds on.** Measured across the 127 family specs:
only **32% of zones** declare a parseable `W% x H%` size. Full coverage on **18%** of families
(the budget check is binding), partial on **30%**, none on **52%**. The zone-count, proof-mode and
prose-surfacing checks run regardless; only the word budget depends on geometry.

The partial case is the dangerous one and is handled explicitly. Summing just the parsed zones and
comparing the *whole* slide's words against that total under-counts capacity — on
`spec.appendix.branded-evidence-dossier.001`, 2 of 5 zones parse and the partial sum is 599 words
against a real ~1497, so the check would BLOCK content that comfortably fits. **A false block is
worse than no check**: it sends the author to re-plan a slide that was fine. Partial coverage is
therefore extrapolated, labelled an estimate, and never allowed to block. Giving every zone a
`W% x H%` `approx_size` is what makes the check binding for a family.

Usage:
    python workflows/generation/prefit.py <slide-plan.json> --family <spec_id> [--slide <id>]
    python workflows/generation/prefit.py <slide-plan.json> --family-file <path.md> --min-pt 12
"""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]

# Capacity model, calibrated against build_pptx.check_text_fits so the two agree:
# a zone of height H% holds roughly H/2.5 lines at 12pt, and a line spans
# width% * 0.95 characters at 12pt. Words average ~6.2 characters with the space.
LINE_PCT = 2.5
CHARS_PER_WIDTH_PCT = 0.95
CHARS_PER_WORD = 6.2
CHROME_LINES = 0.65      # heading/label lines a content zone spends on itself

DENSITY = {
    "sparse":   {"zones": (1, 3),   "words": (0, 60)},
    "moderate": {"zones": (4, 7),   "words": (60, 160)},
    "dense":    {"zones": (8, 12),  "words": (160, 300)},
    "maximum":  {"zones": (13, 99), "words": (300, 450)},
}

_PCT = re.compile(r"(\d+(?:\.\d+)?)\s*%")


def parse_size(text):
    """'~60-100% width x 60-85% height' -> (width_pct, height_pct), conservative end."""
    if not text:
        return None, None
    parts = re.split(r"\bx\b|×", str(text), maxsplit=1)
    dims = []
    for part in parts:
        nums = [float(m.group(1)) for m in _PCT.finditer(part)]
        dims.append(min(nums) if nums else None)      # conservative: smallest attested
    if len(dims) == 1:
        dims.append(None)
    return dims[0], dims[1]


def zone_capacity(w_pct, h_pct, min_pt):
    """Words a zone holds at the legibility floor, after its own heading."""
    if not w_pct or not h_pct:
        return None
    scale = 12.0 / max(min_pt, 1)
    lines = max(h_pct / LINE_PCT * scale - CHROME_LINES, 0)
    chars_per_line = w_pct * CHARS_PER_WIDTH_PCT * scale
    return int(lines * chars_per_line / CHARS_PER_WORD)


def load_family(spec_id=None, path=None):
    if path:
        f = Path(path)
    else:
        hits = [p for p in (REPO / "design-library" / "families").glob("*.md")
                if f"spec_id: {spec_id}" in p.read_text(encoding="utf-8", errors="replace")]
        if not hits:
            sys.exit(f"no family spec found for {spec_id}")
        f = hits[0]
    text = f.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        sys.exit(f"{f.name}: no YAML frontmatter")
    return f, yaml.safe_load(m.group(1))


def count_words(entry):
    """Planned body words: the must-include claims are the irreducible floor."""
    return sum(len(str(m.get("claim", "")).split()) for m in entry.get("must_include", []))


def check(entry, spec, min_pt):
    findings, notes = [], []
    zones = [z for z in (spec.get("layout_zones") or [])]
    target = entry.get("density_target", "moderate")
    band = DENSITY.get(target, DENSITY["moderate"])

    # 1. Zone count against the density target.
    n = len(zones)
    lo, hi = band["zones"]
    if n and n < lo:
        findings.append(
            f"BLOCK  family offers {n} layout zones but '{target}' content needs {lo}-{hi}. "
            f"Either the family is too sparse for this plan, or the plan should be split.")
    elif n and n > hi and target != "maximum":
        notes.append(
            f"family offers {n} zones against a '{target}' target ({lo}-{hi}) — expect empty "
            f"zones; that is this family's own sparseness anti-pattern, not a free win.")

    # 2. Word budget against computed zone capacity.
    caps = [zone_capacity(*parse_size(z.get("approx_size")), min_pt) for z in zones]
    known = [c for c in caps if c]
    words = count_words(entry)
    # must_include claims are compressed prose, not final copy: final text runs longer.
    projected = int(words * 2.4)
    # Coverage matters as much as the number. `approx_size` is prose in most specs — corpus-wide
    # only 32% of zones parse, fully on 18% of families and partially on 30%. Summing just the
    # parsed zones and comparing the *whole* slide's words against that total is the dangerous
    # case: with 2 of 6 zones readable the budget is a third of reality, so the check BLOCKs
    # content that fits. A false block is worse than no check — it sends the author to re-plan a
    # slide that was fine. So a partial budget is extrapolated, reported as an estimate, and
    # never allowed to block.
    if known and len(known) == len(caps):
        total = sum(known)
        if projected > total:
            findings.append(
                f"BLOCK  must-include evidence projects to ~{projected} words but the family's "
                f"zones hold ~{total} at {min_pt}pt. Move something to an appendix "
                f"({len(entry.get('appendix_eligible') or [])} item(s) marked eligible) or "
                f"choose a denser family.")
        elif projected > total * 0.85:
            notes.append(
                f"tight: ~{projected} projected words against ~{total} capacity — expect "
                f"text-fit warnings at build; trim before generating, not after.")
    elif known:
        est = int(sum(known) / len(known) * len(caps))
        verdict = ("over budget" if projected > est
                   else "tight" if projected > est * 0.85 else "within budget")
        notes.append(
            f"partial geometry: only {len(known)} of {len(caps)} zones declare a parseable "
            f"approx_size, so capacity is extrapolated to ~{est} words (~{projected} projected — "
            f"{verdict}). Estimate only; not blocking. Give every zone a `W% x H%` "
            f"approx_size to make this check binding.")
    else:
        notes.append("family declares no machine-readable zone sizes; word budget unchecked.")

    _, wmax = band["words"]
    if words * 2.4 > wmax:
        findings.append(
            f"BLOCK  plan exceeds its own '{target}' budget (~{int(words * 2.4)} projected vs "
            f"{wmax} words). Re-plan the slide; no family fixes this.")

    # 3. Proof mode against what the family's blocks can express.
    pref = (entry.get("proof_mode") or {}).get("preferred")
    blocks = " ".join(str(b) for b in (spec.get("block_schemas") or []))
    MODE_HINT = {"table": "table", "chart": "chart", "diagram": "diagram",
                 "stat-cluster": "stat", "cards": "card", "timeline": "timeline"}
    if pref and pref in MODE_HINT and blocks and MODE_HINT[pref] not in blocks.lower():
        acceptable = (entry.get("proof_mode") or {}).get("acceptable") or []
        findings.append(
            f"CHECK  preferred proof mode '{pref}' has no matching block in this family "
            f"(blocks: {blocks or 'none declared'}). Acceptable alternates: "
            f"{', '.join(acceptable) or 'none listed'}.")

    # 4. Register.
    if entry.get("register") and spec.get("register") and entry["register"] != spec["register"]:
        findings.append(
            f"CHECK  plan register '{entry['register']}' vs family register "
            f"'{spec['register']}'.")

    # 5. Prose rules the script cannot adjudicate — surfaced, never guessed.
    return findings, notes, spec.get("content_fit_rules") or [], spec.get("anti_patterns") or []


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan")
    ap.add_argument("--family", help="spec_id to check against")
    ap.add_argument("--family-file", help="path to a family spec .md")
    ap.add_argument("--slide", help="slide_id to check (default: all)")
    ap.add_argument("--min-pt", type=float, default=12.0)
    a = ap.parse_args()

    plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
    path, spec = load_family(a.family, a.family_file)
    entries = [e for e in plan["slides"] if not a.slide or e["slide_id"] == a.slide]
    if not entries:
        sys.exit(f"no slide '{a.slide}' in plan")

    out, blocked = [], False
    for e in entries:
        findings, notes, rules, antis = check(e, spec, a.min_pt)
        blocked |= any(f.startswith("BLOCK") for f in findings)
        out.append(f"\n{e['slide_id']}  vs  {spec.get('spec_id')}  ({path.name})")
        for f in findings:
            out.append(f"  {f}")
        for n in notes:
            out.append(f"  note   {n}")
        if not findings:
            out.append("  feasible on geometry — proceed to generation")
        if rules:
            out.append("  judge these prose rules yourself (not machine-checkable):")
            out.extend(f"    - {r}" for r in rules)
        if antis:
            out.append("  anti-patterns to hold in mind:")
            out.extend(f"    - {x}" for x in antis[:4])
        if e.get("forbidden_simplifications"):
            out.append("  forbidden simplifications carried into generation:")
            out.extend(f"    - {x}" for x in e["forbidden_simplifications"])

    sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8", "replace"))
    sys.exit(2 if blocked else 0)


if __name__ == "__main__":
    main()
