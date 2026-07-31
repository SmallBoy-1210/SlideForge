"""Find and flag duplicate and NEAR-duplicate slide pages across the corpus, at page level.

**Exact hashing was not enough.** The first version fingerprinted normalised page text with
sha256 and found 23 duplicate pages. That missed whole decks: `marketing-myntra` turned out to
be a re-export of the v1 deck `test9` — 8 of 8 pages aligned 1:1 at 0.99-1.00 Jaccard — but only
2 pages hashed identically, because the rest differ by a stray character or a soft hyphen. A
brittle exact match let 6 duplicate pages through on that deck alone.

This version compares word-token sets and treats >= NEAR_THRESHOLD as the same page, which
catches re-exports, minor edits, and font-substitution differences that shift a character or two.


Why page level rather than deck level: the pass-1 classifiers reported several deck pairs as
"identical content" (round-1 vs submission, rb vs rb-submission, idfc vs idfc-submission).
Mechanical comparison shows that is overstated — those pairs share only 0-4 pages out of 6-7.
Collapsing whole decks on that basis would discard genuinely distinct evidence. Collapsing
identical *pages* achieves what deck-collapse was meant to achieve (one design decision counted
once) without throwing away the pages that actually differ.

Detection is on normalised extracted text, not rendered pixels: the same slide re-exported
produces different pixels but the same text. Pages with too little text to be distinctive are
skipped rather than guessed at.

The first occurrence in corpus order is the canonical one and is left untouched. Later copies
get `quality_flags: [duplicate-of:<observation_id>]` so synthesis and occurrence counting can
skip them. Nothing is deleted.

**What this script cannot do: establish lineage.** Duplicate pages and a shared *submission* are
different questions, and only the first is mechanical. Worked example — `canvas-round-2` is an
expanded re-export of `canvas-2022-submission` (same team, same entry, attribution stripped from
the title page for blind judging). Page-level Jaccard against its 5 comparable pages gives:

    p001 J=0.000   p002 J=0.375   p003 J=0.445   p004 J=1.000   p005 J=1.000 (4 tokens, skipped)

So exactly one page is flagged. The script is right on every page — the pair really has only one
usable identical page — but the *deck-level* relationship is invisible to it, because a revised
submission rewrites most of its own text. Anyone reading the flag count would conclude these are
two independent decks. They are one design voice.

Lineage has to be established by content identity a reader can recognise and a token set cannot:
verbatim interview quotes, identical named personas, identical figures line-for-line, the same
reference list and team photo. Every lineage group in this corpus was found that way, several
after this script had already run and found nothing. Treat its output as a page-hygiene pass,
never as the answer to "how many independent design voices is this?"

Usage: python workflows/learning/mark_duplicate_pages.py [--check]
"""
import argparse
import hashlib
import re
import sys
from collections import defaultdict
from pathlib import Path

import fitz
import yaml

REPO = Path(__file__).resolve().parents[2]
MANIFESTS = REPO / "source-materials" / "manifests"
OBS = REPO / "workflows" / "learning" / "observations"

# A page needs at least this many characters of text to be fingerprinted. Below it, title
# slides and section dividers ("BUSINESS MODEL") would collide across unrelated decks.
MIN_CHARS = 120

# Jaccard similarity above which two pages are treated as the same slide. 0.95 is deliberately
# strict: re-exports of one deck land at 0.99-1.00, while genuinely different slides that share a
# template and boilerplate footer sit far below it.
NEAR_THRESHOLD = 0.95

FLAG_RE = re.compile(r"^duplicate-of:")


def normalise(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip().lower()


def tokens(text: str) -> frozenset[str]:
    return frozenset(re.findall(r"[a-z0-9]{3,}", normalise(text)))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    entries: list[tuple[str, int, frozenset[str]]] = []
    skipped_short = 0

    for mf in sorted(MANIFESTS.glob("*.yaml")):
        if mf.name.startswith("_"):
            continue
        m = yaml.safe_load(mf.read_text(encoding="utf-8"))
        if m.get("status") != "ready":
            continue
        suffix = m["source_id"].removeprefix("src.")
        path = REPO / (m.get("learning_path") or m.get("converted_path") or m["original_path"])
        try:
            doc = fitz.open(path)
        except Exception:  # noqa: BLE001
            continue
        for i in range(doc.page_count):
            try:
                txt = normalise(doc[i].get_text())
            except Exception:  # noqa: BLE001
                continue
            if len(txt) < MIN_CHARS:
                skipped_short += 1
                continue
            entries.append((suffix, i + 1, tokens(txt)))
        doc.close()

    # Union-find over pairs above NEAR_THRESHOLD. Length-ratio pre-filter keeps this tractable:
    # two sets whose sizes differ by more than the threshold allows cannot possibly clear it.
    parent = list(range(len(entries)))

    def find(a: int) -> int:
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    order = sorted(range(len(entries)), key=lambda i: len(entries[i][2]))
    for xi, i in enumerate(order):
        si = entries[i][2]
        ni = len(si)
        for j in order[xi + 1:]:
            sj = entries[j][2]
            if ni / len(sj) < NEAR_THRESHOLD:
                break  # sorted by size: everything further is even larger
            inter = len(si & sj)
            if inter / (ni + len(sj) - inter) >= NEAR_THRESHOLD:
                union(i, j)

    clusters: defaultdict[int, list[tuple[str, int]]] = defaultdict(list)
    for idx, (suffix, page, _) in enumerate(entries):
        clusters[find(idx)].append((suffix, page))
    groups = {k: v for k, v in clusters.items() if len(v) > 1}
    marked = 0
    report: list[str] = []

    def canon_rank(member: tuple[str, int]) -> tuple[int, str, int]:
        """v1 decks (test1-9) win canonical status.

        58 family specs and the existing section library already cite `src.testN` pages in their
        `source_references`. If a compendium copy were made canonical instead, those citations
        would point at a page now flagged as a duplicate, silently breaking traceability for
        work that is already reviewed and approved. Corpus order is the tiebreak otherwise.
        """
        suffix, page = member
        return (0 if re.fullmatch(r"test[1-9]", suffix) else 1, suffix, page)

    for h, members in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        members = sorted(members, key=canon_rank)
        canonical = members[0]
        canon_id = f"obs.{canonical[0]}.p{canonical[1]:03d}"
        cross = len({s for s, _ in members}) > 1
        report.append(
            f"  {len(members)}x {'across decks' if cross else 'within deck '}  "
            f"canonical={canon_id}  dupes=" +
            ", ".join(f"{s} p{p:03d}" for s, p in members[1:]))
        for suffix, page in members[1:]:
            f = OBS / suffix / f"p{page:03d}.yaml"
            if not f.exists():
                continue
            try:
                rec = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
            except yaml.YAMLError:
                continue
            flags = [x for x in (rec.get("quality_flags") or []) if not FLAG_RE.match(str(x))]
            flags.append(f"duplicate-of:{canon_id}")
            rec["quality_flags"] = flags
            marked += 1
            if not args.check:
                f.write_text(yaml.safe_dump(rec, sort_keys=False, allow_unicode=True),
                             encoding="utf-8")

    print(f"duplicate groups: {len(groups)}   pages {'to mark' if args.check else 'marked'}: "
          f"{marked}   skipped (too little text to fingerprint): {skipped_short}")
    for line in report:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
