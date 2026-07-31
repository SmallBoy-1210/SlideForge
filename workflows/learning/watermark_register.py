"""Register of decks whose renders still carry a distributor watermark after de-watermarking.

`dewatermark.py` removes the "Crack Tank" mark where it is drawn as **text**. On some decks the
mark is **raster** — either a separate image placed over the page, or composited into an existing
photo's pixels. Neither form has a text operator to delete, so the surgery reports success and the
page reaches extraction still carrying it. A manifest flag of `watermark-stripped` therefore means
"the text form was removed", not "this deck is clean".

**Why this reads agent reports rather than the PDFs.** A geometric scan
(`detect_raster_watermark.py`) can find the mark only in the first raster form — a distinct image
object with its own bounding box. Where the mark is composited into a photo there is no object to
measure, and object-level analysis cannot see it at all. The extraction agents read the rendered
pixels, which is the only view that catches both forms, and they have found marks unprompted on
decks nobody flagged. So the agents are the detector; this script is the ledger.

Classification is deliberately conservative and errs toward CONFIRMED, because the cost of a false
CONFIRMED is someone looking at a render, while the cost of a false CLEAN is a distributor's grey
entering the shared palette.

**Known limitation — read the printed note, not just the bucket.** This parses free-text agent
prose, and prose does not respect clause boundaries. Reports often characterise a deck by contrast
with its siblings ("a clean read, unlike the two decks that do carry it"); when the contrast marker
and the sighting land in different clauses, the sighting scores against the wrong deck.
`prod-analytics-winzoboss5-national` is the standing example: it is CONFIRMED here and its own note,
printed alongside, says plainly that nothing was observed on any of 12 pages. That is why every
CONFIRMED row prints its note and whether per-page records independently agree — a row marked
`prose only` with a note that reads like a denial is exactly that. The two-signal display is the
safeguard; the bucket alone is not authoritative and was never going to be.

Usage: python workflows/learning/watermark_register.py [--json]
"""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
OBS = REPO / "workflows" / "learning" / "observations"
MANIFESTS = REPO / "source-materials" / "manifests"
OUT = REPO / "workflows" / "learning" / "watermark-register.json"

# Classification is per *clause*, not per report. Scanning a whole report for an affirmative
# phrase reads "watermark-stripped and no residual artifact is visible" as a confirmation, because
# "watermark" and "is visible" both occur within a few words of each other across a negation.
# Reports also legitimately mix verdicts ("clean on p1-p4, confirmed on p5"), so the unit of
# judgement has to be small enough that one clause cannot contaminate another.
CLAUSE = re.compile(r"[.;:\n]")
# Bare "watermark" is too broad and the distributor's name alone is too narrow, and both failures
# were observed: matching "watermark" flagged a deck whose only mark was a dot-network design
# motif and another whose clause was describing a *sibling* deck by way of contrast; requiring
# "Crack Tank" then missed a real sighting phrased as "a faint diagonal watermark in a pale
# steel-blue tone". The workable middle is the distributor's name OR a watermark qualified the way
# this particular mark always is — diagonal, surviving, or baked in.
SUBJECT = re.compile(
    r"crack\s*tank|distributor(?:'s)?\s+(?:water)?mark|"
    r"(?:diagonal|surviving|residual|baked[- ]in)[^.;:]{0,40}(?:water)?mark|"
    r"(?:water)?mark[^.;:]{0,40}(?:baked into|survives|survived)", re.I)
# Uses of the word that are definitively not this deck's mark, whatever else the clause says.
# The second group is the important one: reports routinely characterise a deck *by contrast with
# its siblings* ("a clean read, in clear contrast to the two decks that do carry it"). The clause
# describing the siblings then reads as a sighting on this deck. Comparison language is the only
# reliable clue that a clause has changed subject.
NOT_SUBJECT = re.compile(
    r"educational use|brand watermark|logo|footer|motif|third-party tool|"
    r"in (?:clear |sharp )?contrast|unlike|compared (?:to|with)|whereas|sibling|the other deck",
    re.I)
NEGATION = re.compile(r"\b(no|not|none|never|without|absent|free of|nothing|zero)\b", re.I)
AFFIRM = re.compile(
    r"\b(visible|survives|survived|surviving|baked|carries|crosses|overlays|overlaid|"
    r"present|confirmed|despite)\b", re.I)


def classify(note: str) -> str:
    """CONFIRMED if any clause affirms a surviving mark; CLEAN if any clause denies one.

    Negation is tested before affirmation *within* a clause, so "no watermark is visible" is a
    denial rather than a sighting. Affirmation wins across clauses, so a report that clears most
    pages but flags one still lands in CONFIRMED — the safe direction, since the consequence is a
    human looking at a render rather than a contaminated palette entering the library.
    """
    verdicts = set()
    for clause in CLAUSE.split(note):
        if not SUBJECT.search(clause) or NOT_SUBJECT.search(clause):
            continue
        if NEGATION.search(clause):
            verdicts.add("CLEAN")
        elif AFFIRM.search(clause):
            verdicts.add("CONFIRMED")
    if "CONFIRMED" in verdicts:
        return "CONFIRMED"
    if "CLEAN" in verdicts:
        return "CLEAN"
    return "UNCLEAR"


def note_for(rec: dict, raw: str) -> str:
    """The deck's watermark statement: the dedicated field if present, else the whole report."""
    if isinstance(rec, dict):
        for k, v in rec.items():
            if "watermark" in str(k).lower() and isinstance(v, str):
                return v
    return raw


def in_scope() -> set[str]:
    """Decks that actually went through `dewatermark.py`.

    Only compendium sources carry the distributor mark, so the v1 decks (`test1-9`) can never be
    CONFIRMED or CLEAN — they were never at risk. Listing them as UNCLEAR just pads the report
    with nine rows that will never resolve.
    """
    out = set()
    for mf in MANIFESTS.glob("*.yaml"):
        if mf.name.startswith("_"):
            continue
        try:
            m = yaml.safe_load(mf.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            continue
        flags = " ".join(str(q) for q in (m.get("quality_flags") or []))
        if "watermark" in flags.lower():
            out.add(str(m.get("source_id", "")).removeprefix("src."))
    return out


def pages_from_records(deck: str) -> list[str]:
    """Per-page records that independently flag a mark — a second, unprompted witness."""
    out = []
    for f in sorted((OBS / deck).glob("p*.yaml")):
        txt = f.read_text(encoding="utf-8", errors="replace")
        # "baked into" alone is not enough — records use it for design elements too
        # ("icons baked into every stage box"), which produced a false disagreement.
        if re.search(r"crack\s*tank|watermark-present|watermark[^.;:]{0,30}baked into", txt, re.I):
            out.append(f.stem)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    scope = in_scope()
    buckets: dict[str, list[dict]] = {"CONFIRMED": [], "UNCLEAR": [], "CLEAN": []}
    out_of_scope = 0
    for f in sorted(OBS.glob("*/_deck-tokens.yaml")):
        if f.parent.name not in scope:
            out_of_scope += 1
            continue
        raw = f.read_text(encoding="utf-8", errors="replace")
        try:
            rec = yaml.safe_load(raw) or {}
        except yaml.YAMLError:
            rec = {}
        note = note_for(rec, raw)
        verdict = classify(note)
        buckets[verdict].append({
            "deck": f.parent.name,
            "note": " ".join(note.split())[:200],
            "pages_flagged_in_records": pages_from_records(f.parent.name),
        })

    OUT.write_text(json.dumps({k: v for k, v in buckets.items()}, indent=2), encoding="utf-8")

    if args.json:
        print(json.dumps(buckets, indent=2))
        return 0

    n = sum(len(v) for v in buckets.values())
    print(f"{n} de-watermarked decks with token reports "
          f"({out_of_scope} reports skipped — never de-watermarked, so never at risk)\n")
    print(f"CONFIRMED — watermark survives, palette evidence suspect ({len(buckets['CONFIRMED'])}):")
    for r in buckets["CONFIRMED"]:
        pages = f"  [records also flag: {', '.join(r['pages_flagged_in_records'])}]" \
            if r["pages_flagged_in_records"] else "  [prose only — no record-level flag]"
        print(f"  {r['deck']}{pages}\n      {r['note'][:150]}")
    print(f"\nUNCLEAR — needs a look ({len(buckets['UNCLEAR'])}):")
    for r in buckets["UNCLEAR"]:
        print(f"  {r['deck']}: {r['note'][:100]}")
    print(f"\nCLEAN: {len(buckets['CLEAN'])} decks")
    # A record-level flag on a deck whose report says clean is a genuine disagreement.
    conflict = [r for r in buckets["CLEAN"] if r["pages_flagged_in_records"]]
    if conflict:
        print(f"\nDISAGREEMENT — report says clean, per-page records flag a mark ({len(conflict)}):")
        for r in conflict:
            print(f"  {r['deck']}: {', '.join(r['pages_flagged_in_records'])}")
    print(f"\nregister: {OUT.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
