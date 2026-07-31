"""Tally cross-deck evidence for candidate shared tokens — confirmations and contradictions apart.

Extraction agents were asked to corroborate *or contradict* four candidate devices, and they did
both, often in the same report. So a mention is not evidence. Counting mentions gives
`donut-as-counter` support from 85 of 89 decks, when nearly every one of those decks is saying the
opposite — that its donuts are genuine proportion charts. This is the same mistake as counting a
block's *rejections* as evidence for it, which has bitten this corpus before.

Two corrections are therefore built in:

**1. Polarity.** Each clause mentioning a device is scored for negation, so "no dashed-border
callouts" subtracts rather than adds. Clean negative cases are recorded, not discarded: agents were
explicitly told they are as valuable as confirmations, and a device present in 30 decks and absent
in 30 others is a much weaker token than one present in 30 and absent in 2.

**2. Team collapse.** Design habits travel with authors. Eleven teams here authored more than one
deck (Lucknow Nawabs seven, Luminaries five), so deck counts overstate independent support for
exactly the thing a shared token is. Decks by a confirmed same-team group collapse to one voice.
Within-deck repetition is likewise not corroboration — one agent noted its CAGR-arrow sighting
recurred twice in a single deck and should still count once.

The output is evidence for a decision, not the decision. Promotion to a shared token stays an
orchestrator call, and the per-deck prose is where the nuance lives — several "confirmations" are
the same device in a materially different role.

Usage: python workflows/learning/candidate_tokens.py [--verbose]
"""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
OBS = REPO / "workflows" / "learning" / "observations"
ATTR = REPO / "workflows" / "learning" / "team-attribution.json"
OUT = REPO / "workflows" / "learning" / "candidate-token-evidence.json"

CANDIDATES = {
    "dashed-border-box": r"dashed[- ](?:border|box|rectangle|outline|container|callout)|dashed callout",
    "cagr-arrow": r"(?:diagonal|arrow)[^.;:\n]{0,40}CAGR|CAGR[^.;:\n]{0,40}arrow",
    "donut-as-counter": r"(?:donut|ring)[^.;:\n]{0,40}(?:counter|as a labell?ed|centred number)|"
                        r"counter[^.;:\n]{0,30}(?:donut|ring)",
    "numbered-step-badge": r"numbered[- ](?:circle|circular|badge|step)|step[- ]badge|"
                           r"circular step",
}

# Sentence boundaries only. Splitting on ":" as well looks reasonable for prose and is wrong for
# YAML: it severs `ring_donut_counter:` from its value "NOT OBSERVED", so the field *name* scored
# as a confirmation and its denial as a separate contradiction. That single character inflated both
# columns and produced most of the "mixed" rows. Reports are walked as parsed YAML instead, with
# each key evaluated together with its value.
CLAUSE = re.compile(r"[.;\n]")
NEGATION = re.compile(
    r"\b(no|not|none|never|without|absent|zero|lacks?|contradicts?|"
    r"non-?confirmation|non-?corroborat\w*|un-?confirmed)\b", re.I)


def units(path: Path) -> list[str]:
    """Each `key: value` pair as one string, so a field name is never judged apart from its value.

    Agents structure reports differently — some answer the candidate questions in dedicated fields
    (`ring_donut_counter: NOT OBSERVED`), others in free prose. Walking the parsed YAML keeps the
    first kind intact; falling back to raw text keeps the second kind readable when a report does
    not parse.
    """
    raw = path.read_text(encoding="utf-8", errors="replace")
    try:
        doc = yaml.safe_load(raw)
    except yaml.YAMLError:
        return [raw]
    out: list[str] = []

    def walk(node, key=""):
        if isinstance(node, dict):
            for k, v in node.items():
                walk(v, str(k))
        elif isinstance(node, list):
            for v in node:
                walk(v, key)
        elif node is not None:
            out.append(f"{key} {node}")

    walk(doc)
    return out or [raw]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    teams = {}
    if ATTR.exists():
        teams = json.loads(ATTR.read_text(encoding="utf-8")).get("teams_per_deck", {})

    def voice(deck: str) -> str:
        """Collapse decks by confirmed authoring team; unattributed decks stand alone."""
        t = teams.get(deck) or []
        return f"team:{t[0]}" if t else deck

    results = {}
    for name, pat in CANDIDATES.items():
        rx = re.compile(pat, re.I)
        confirm, contradict, both = set(), set(), set()
        for f in sorted(OBS.glob("*/_deck-tokens.yaml")):
            deck = f.parent.name
            pos = neg = False
            for unit in units(f):
                for clause in CLAUSE.split(unit):
                    if not rx.search(clause):
                        continue
                    if NEGATION.search(clause):
                        neg = True
                    else:
                        pos = True
            if pos and neg:
                both.add(deck)
            elif pos:
                confirm.add(deck)
            elif neg:
                contradict.add(deck)
        results[name] = {
            "confirm_decks": sorted(confirm),
            "contradict_decks": sorted(contradict),
            "mixed_decks": sorted(both),
            "confirm_voices": sorted({voice(d) for d in confirm}),
            "contradict_voices": sorted({voice(d) for d in contradict}),
        }

    OUT.write_text(json.dumps(results, indent=2), encoding="utf-8")

    print(f"{'candidate':24s} {'confirm':>18s} {'contradict':>18s}   mixed")
    print(f"{'':24s} {'decks / voices':>18s} {'decks / voices':>18s}")
    for name, r in results.items():
        c, cv = len(r["confirm_decks"]), len(r["confirm_voices"])
        x, xv = len(r["contradict_decks"]), len(r["contradict_voices"])
        print(f"  {name:22s} {c:8d} /{cv:4d}     {x:8d} /{xv:4d}     {len(r['mixed_decks'])}")
    print("\nmixed = the report both confirms and contradicts (usually a variant, read the prose)")
    if args.verbose:
        for name, r in results.items():
            print(f"\n== {name}\n  CONFIRM: {', '.join(r['confirm_decks']) or '-'}")
            print(f"  CONTRADICT: {', '.join(r['contradict_decks']) or '-'}")
    print(f"\nevidence: {OUT.relative_to(REPO)}")
    print("Counts are evidence for an orchestrator decision, not a promotion rule.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
