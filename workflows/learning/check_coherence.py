"""Find records classified as an archetype whose defining section is absent.

Defect class 7 from checkpoint 7. A slide labelled `comparison` that contains no
`comparison-criterion-row` and no `option-column` is internally inconsistent: either the
classification is wrong, the extraction missed a section, or the taxonomy's defining signal is too
strict. **This script does not decide which** — it can only find the disagreement. Resolving one
requires looking at the render.

**What counts as "defining" — and the wrong answer that was tried first.** The obvious approach is
to parse the taxonomy's `Typical:` line, which marks sections `(R)` or `(O)`, and treat every `(R)`
as mandatory. That was tried and produced **404 mismatches in 696 records — 58% of the corpus**,
which is a measurement artifact rather than a finding. The word in the taxonomy is *Typical*: those
markers describe the composition of a representative slide, not a definition. Under that reading
every `conclusion` slide that closes with a bare "Thank You" is incoherent for lacking an
`executive-takeaway`, which is simply how decks end.

So this checks a **signature** instead: for a subset of archetypes, the one section whose absence
genuinely undermines the classification. A `comparison` with nothing being compared is a real
contradiction; a `diagnosis` without a `key-message-banner` is just a diagnosis slide without a
banner. Archetypes with no crisp signature are **not checked at all** — a weak test would bury the
real findings, which is exactly what the 404-row version did.

Why this is only detectable now: it needs *both* layers. Pass-1 classification assigns the
archetype; extraction assigns the sections. Neither is inconsistent alone, and each passed its own
validation. The disagreement only exists between them.

Alternatives are treated as satisfied by any one member — `comparison` requires
`comparison-criterion-row` OR `option-column`, since a matrix may be transposed.

Usage: python workflows/learning/check_coherence.py [--json]
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
OBS = REPO / "workflows" / "learning" / "observations"
OUT = REPO / "workflows" / "learning" / "coherence-report.json"

# archetype -> the set of sections, ANY ONE of which satisfies its signature.
# Only archetypes whose identity rests on a specific zone appear here. `diagnosis`,
# `recommendation`, `solution-overview` and similar are deliberately absent: they are defined by
# the argument they make, not by a zone that must be present, so their absence proves nothing.
SIGNATURES = {
    "comparison": {"comparison-criterion-row", "option-column"},
    "customer-persona": {"persona-card"},
    "team-intro": {"persona-card", "team-attribution"},
    "kpi-dashboard": {"stat-cluster", "chart-zone"},
    "risk-mitigation": {"risk-mitigation-box"},
    "ui-wireframe": {"product-mockup"},
    "quote-callout": {"quote-block"},
    "timeline": {"timeline-band", "phase-row"},
    "roadmap": {"timeline-band", "phase-row", "milestone-row"},
    "org-structure": {"framework-diagram-zone"},
    "reference-list": {"source-footnote-strip", "reference-list"},
    "financial-waterfall": {"chart-zone"},
}


def required_sections() -> dict[str, set[str]]:
    """The signature map. Kept as a function so the source of truth stays one place.

    Not parsed from the taxonomy on purpose — see the module docstring. The taxonomy describes
    typical composition; a signature is a narrower, stronger claim and is asserted here explicitly
    so it can be argued with.
    """
    return SIGNATURES


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    req = required_sections()
    if not req:
        print("SIGNATURES map is empty — nothing to check")
        return 1

    findings = []
    counted = accepted = 0
    by_archetype = Counter()
    for f in sorted(OBS.rglob("p*.yaml")):
        try:
            rec = yaml.safe_load(f.read_text(encoding="utf-8", errors="replace")) or {}
        except yaml.YAMLError:
            continue
        flags = [str(q) for q in (rec.get("quality_flags") or [])]
        if any(q.startswith("duplicate-of:") for q in flags):
            continue
        # Render-reviewed and judged a legitimate variant. Skipping these keeps the signature sharp
        # instead of widening it, which matters more than it sounds: `customer-persona` was flagged
        # on two records that BOTH contain `framework-diagram-zone` — one a genuine aggregate-segment
        # persona, one a genuinely misclassified decomposition tree. Widening the signature to accept
        # the first would have silently suppressed the second. Sections alone cannot separate them;
        # only the render can. So the rule stays strict and reviewed exceptions are marked per record.
        if any("coherence-reviewed-accepted" in q for q in flags):
            accepted += 1
            continue
        sections = rec.get("sections") or []
        if not sections:
            continue
        arch = rec.get("slide_archetype")
        needed = req.get(arch)
        if not needed:
            continue
        counted += 1
        present = {s.get("section_archetype") for s in sections if isinstance(s, dict)}
        missing = sorted(needed) if not (present & needed) else []
        if missing:
            by_archetype[arch] += 1
            findings.append({
                "record": f"{f.parent.name}/{f.stem}",
                "archetype": arch,
                "signature_absent": sorted(missing),
                "sections_present": sorted(present),
                "confidence": (rec.get("classification") or {}).get("confidence"),
                "secondary_archetype": rec.get("secondary_archetype"),
            })

    findings.sort(key=lambda r: (-(r["confidence"] or 0), r["record"]))
    OUT.write_text(json.dumps({"checked": counted, "mismatches": findings}, indent=2),
                   encoding="utf-8")
    if args.json:
        print(json.dumps(findings, indent=2))
        return 0

    print(f"checked {counted} records carrying a signature-bearing archetype")
    print(f"mismatches: {len(findings)}   "
          f"(render-reviewed accepted variants skipped: {accepted})\n")
    for a, n in by_archetype.most_common():
        print(f"  {n:3d}  {a}")
    print()
    for r in findings:
        c = f"{r['confidence']:.2f}" if r["confidence"] else " -  "
        print(f"  {c}  {r['record']:44s} signature absent: {'|'.join(r['signature_absent'])}")
        print(f"        has: {', '.join(r['sections_present'])}")
    print(f"\nreport: {OUT.relative_to(REPO)}")
    print("A mismatch is a disagreement, not a verdict — confirm against the render before acting.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
