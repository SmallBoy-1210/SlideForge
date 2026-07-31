"""Group decks by authoring team, across competitions.

Lineage analysis so far asked "are these two files the same submission?" That question has a
blind spot, and the corpus turns out to be full of it: **one team entering several unrelated
competitions.** Team Luminaries (IIM Lucknow) authored four decks here — Asian Paints Canvas,
AB InBev, Ashok Leyland and Avalon Sun Tzu — four different sponsors, four different years, four
different problem statements. Nothing about those files is duplicate. But an extraction agent
comparing three of them found the same authoring habits recurring: dashed-border grouping boxes,
a photographic-hero bookend reused verbatim between title and close, and a diagonal-arrow-plus-
%CAGR chart annotation.

That matters because those habits are exactly what shared-token synthesis counts as evidence. A
device seen in four Luminaries decks looks like four independent confirmations and is one team's
handwriting. The corpus's own headline candidate has this problem: of the CAGR-arrow sightings,
several are Luminaries decks.

**Three distinct relationships, deliberately kept separate** — they call for different discounts:

* `same-submission` — rounds or re-exports of one entry. Already handled by lineage grouping;
  count once.
* `same-team` — one team, different competitions. Not duplicates, and their *content* is genuinely
  independent evidence; only their **design habits** are correlated. Discount visual-token
  corroboration, not archetype or section evidence.
* `shared-members` — teams overlapping in personnel (e.g. Rebel Foods and ITC Interrobang share
  members). Weakest link; flag, do not discount automatically.

Attribution is read from what the token reports already record, so this stays a report over
existing evidence rather than a new inference. Names are normalised (`The Luminaries` ==
`Team Luminaries`) but never fuzzy-matched: two genuinely different teams with similar names would
be worse than a missed link, because a wrong merge silently deletes a real design voice.

**A known contamination, and why every group needs confirming.** Extraction briefs sometimes told
an agent about a *sibling* deck by name, so a report can mention a team that did not author its
deck. This is not hypothetical: `winzoboss5-national-2` lists "ProdCircles" only because the brief
described the sibling, and the agent's own content test concluded the two decks are by different
teams. Groups here are therefore **leads, not findings** — confirm authorship against title-page or
footer attribution before applying any discount. Confirmed the same way, `lucknow nawabs` and
`luminaries` are real: their names appear as footer chrome on the decks themselves.

Usage: python workflows/learning/team_attribution.py [--json]
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OBS = REPO / "workflows" / "learning" / "observations"
OUT = REPO / "workflows" / "learning" / "team-attribution.json"

# Two accepted forms, kept deliberately narrow:
#   `Team Foo Bar`   — capitalised keyword, the dominant form in this corpus
#   `team "Foo Bar"` — lowercase keyword only when the name is quoted
# Matching lowercase `team` *without* requiring the quote looks like a harmless widening and is
# not: prose such as "team original identity" or "team invented Chrome" then parses as a team
# name, and the distinct-name count jumped from 36 to 152. The quote is what makes the lowercase
# form unambiguous.
TEAM = re.compile(
    r"\bTeam\s+[\"'“]?([A-Z][A-Za-z0-9_'\-]*(?:\s+[A-Z][A-Za-z0-9_'\-]*){0,2})"
    r"|\bteam\s+[\"'“]([A-Z][A-Za-z0-9_'\-]*(?:\s+[A-Z][A-Za-z0-9_'\-]*){0,2})")
# "The Foo, IIM Lucknow" — the other common form.
THE_TEAM = re.compile(r"\bThe\s+([A-Z][A-Za-z0-9'\-]+)\s*,\s*(?:IIM|XLRI|IIT|SIBM|JBIMS|ISB|NMIMS)")

# Words that follow "Team" without naming one.
STOP = {"name", "names", "member", "members", "photo", "intro", "introduction", "credits",
        "attribution", "level", "logo", "the", "and", "is", "was", "in", "at", "of", "a"}


def normalise(name: str) -> str:
    n = re.sub(r"\s+", " ", name).strip().strip("'\"-,")
    n = re.sub(r"^(The|Team)\s+", "", n, flags=re.I)
    return n.lower()


def teams_in(text: str) -> set[str]:
    out = set()
    for m in TEAM.finditer(text):
        raw = m.group(1) or m.group(2) or ""
        first = raw.split()[0].lower() if raw.split() else ""
        if first in STOP or len(first) < 3:
            continue
        # Trailing capitalised words are usually institution or case names, not the team.
        out.add(normalise(raw.split(",")[0]))
    for m in THE_TEAM.finditer(text):
        out.add(normalise(m.group(1)))
    return {t for t in out if t and len(t) >= 3}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    by_team: dict[str, set[str]] = defaultdict(set)
    per_deck: dict[str, list[str]] = {}
    for f in sorted(OBS.glob("*/_deck-tokens.yaml")):
        text = f.read_text(encoding="utf-8", errors="replace")
        found = teams_in(text)
        per_deck[f.parent.name] = sorted(found)
        for t in found:
            by_team[t].add(f.parent.name)

    multi = {t: sorted(d) for t, d in by_team.items() if len(d) > 1}

    OUT.write_text(json.dumps({"multi_deck_teams": multi,
                               "teams_per_deck": per_deck}, indent=2), encoding="utf-8")
    if args.json:
        print(json.dumps(multi, indent=2))
        return 0

    print(f"{len(per_deck)} reports scanned; {len(by_team)} distinct team names; "
          f"{len(multi)} teams appear on more than one deck\n")
    for t, decks in sorted(multi.items(), key=lambda kv: -len(kv[1])):
        print(f"  {t}  ({len(decks)} decks)")
        for d in decks:
            print(f"      {d}")
    print("\nEach group needs a verdict: same-submission / same-team / shared-members / false match.")
    print("A shared name is a lead, not a finding — confirm against the decks before discounting.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
