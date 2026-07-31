"""Mechanically repair observation records that fail to parse as YAML.

**Recurring failure mode, not a one-off.** Classifier agents write free-text `rationale`,
`escalation_reason` and `coarse_sections` values unquoted. Slide titles routinely contain
colons and double quotes, so a value like

    rationale: Title "Life Insurance: A Promising Opportunity" frames the slide...

is a hard YAML parse error. An unparseable record is silently dropped by every downstream
aggregate, so this must be run (and must report clean) before any synthesis step.

The agent spec now instructs single-quoting to prevent this at source; this script is the
backstop for records already written, and for any future model that ignores the instruction.

Usage:
  python workflows/learning/fix_records.py            # repair everything under observations/
  python workflows/learning/fix_records.py --check    # report only, change nothing
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
OBS = REPO / "workflows" / "learning" / "observations"

MAX_PASSES = 40


def requote_line(lines: list[str], lineno: int) -> bool:
    """Re-quote the scalar value at lineno (0-based) as single-quoted YAML."""
    if lineno >= len(lines):
        return False
    m = re.match(r"^(\s*(?:- )?[a-z_]+: )(?!['\|>])(.+)$", lines[lineno]) or \
        re.match(r"^(\s*- )(?!['\|>])(.+)$", lines[lineno])
    if not m:
        return False
    val = m.group(2).strip().rstrip(",").replace("'", "''")
    lines[lineno] = f"{m.group(1)}'{val}'"
    return True


def repair(text: str) -> tuple[str | None, int]:
    """Return (repaired_text, lines_requoted). repaired_text is None if unfixable."""
    lines = text.splitlines()
    repaired = 0
    for _ in range(MAX_PASSES):
        try:
            yaml.safe_load("\n".join(lines) + "\n")
            return "\n".join(lines) + "\n", repaired
        except yaml.YAMLError as exc:
            marks = [m for m in (getattr(exc, "problem_mark", None),
                                 getattr(exc, "context_mark", None)) if m]
            if not marks:
                return None, repaired
            # Try the problem mark first, then its context; stop if neither is re-quotable.
            if not any(requote_line(lines, mk.line) for mk in marks):
                return None, repaired
            repaired += 1
    return None, repaired


ID_PAT = re.compile(r"^obs\.[a-z0-9-]+\.p[0-9]{3}$")


def canonical_id(path: Path) -> str:
    """observation_id is fully determined by location: obs.<source-suffix>.p<NNN>."""
    return f"obs.{path.parent.name}.{path.stem}"


def fix_ids(check: bool) -> tuple[int, list[str]]:
    """Rewrite observation_id values that don't match the schema pattern.

    Agents variously emit `src.<suffix>.pNNN` or `<suffix>-pNNN` instead of `obs.<suffix>.pNNN`.
    The correct value is derivable from the file's own path, so this is a deterministic repair
    rather than a judgement call.
    """
    changed, samples = 0, []
    for f in sorted(OBS.rglob("p*.yaml")):
        try:
            rec = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            continue  # handled by the re-quote pass
        want = canonical_id(f)
        have = str(rec.get("observation_id", ""))
        if have == want or not ID_PAT.match(want):
            continue
        if len(samples) < 5:
            samples.append(f"{have or '<missing>'} -> {want}")
        changed += 1
        if not check:
            rec["observation_id"] = want
            f.write_text(yaml.safe_dump(rec, sort_keys=False, allow_unicode=True),
                         encoding="utf-8")
    return changed, samples


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="report only; write nothing")
    args = ap.parse_args()

    broken = fixed = unfixable = 0
    failures: list[str] = []

    for f in sorted(OBS.rglob("p*.yaml")):
        text = f.read_text(encoding="utf-8")
        try:
            yaml.safe_load(text)
            continue
        except yaml.YAMLError:
            broken += 1
        new, n = repair(text)
        rel = f"{f.parent.name}/{f.name}"
        if new is None:
            unfixable += 1
            failures.append(f"{rel}: UNFIXABLE after {n} re-quote(s) — needs manual repair")
            continue
        if not args.check:
            f.write_text(new, encoding="utf-8")
        fixed += 1

    verb = "would fix" if args.check else "fixed"
    print(f"unparseable: {broken}   {verb}: {fixed}   unfixable: {unfixable}")
    for x in failures:
        print(f"  {x}")

    id_changed, samples = fix_ids(args.check)
    print(f"observation_id {'would be ' if args.check else ''}canonicalised: {id_changed}")
    for s in samples:
        print(f"  {s}")
    return 1 if unfixable else 0


if __name__ == "__main__":
    sys.exit(main())
