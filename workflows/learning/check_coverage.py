"""Classification coverage + escalation report, read straight off disk.

Ground truth for what is classified is the observation records, not any agent's self-report.
Agents in this pipeline have misreported both "renders missing" and "page missing" while the
files were present, so every progress question is answered here instead.

Usage:
  python workflows/learning/check_coverage.py            # summary + gaps
  python workflows/learning/check_coverage.py --escalations   # + the escalation ladder lists
"""
import argparse
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
MANIFESTS = REPO / "source-materials" / "manifests"
OBS = REPO / "workflows" / "learning" / "observations"
RENDERS = REPO / "source-materials" / "converted" / "renders"

USABLE = 0.70


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--escalations", action="store_true")
    args = ap.parse_args()

    expected: dict[str, int] = {}
    for mf in sorted(MANIFESTS.glob("*.yaml")):
        if mf.name.startswith("_"):
            continue
        m = yaml.safe_load(mf.read_text(encoding="utf-8"))
        if m.get("status") == "ready":
            expected[m["source_id"].removeprefix("src.")] = m["page_count"]

    missing_pages: list[str] = []
    unparseable: list[str] = []
    low_conf: list[tuple[str, float, str]] = []
    hybrids: list[str] = []
    candidates: defaultdict[str, list[str]] = defaultdict(list)
    archetypes: Counter[str] = Counter()
    done_pages = 0
    done_decks = 0

    for suffix, pages in sorted(expected.items()):
        got = 0
        for p in range(1, pages + 1):
            f = OBS / suffix / f"p{p:03d}.yaml"
            if not f.exists():
                render = RENDERS / suffix / f"p{p:03d}.png"
                missing_pages.append(f"{suffix} p{p:03d}"
                                     + ("" if render.exists() else "  [RENDER ALSO MISSING]"))
                continue
            got += 1
            try:
                rec = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
            except Exception as exc:  # noqa: BLE001
                unparseable.append(f"{suffix} p{p:03d}: {exc.__class__.__name__}")
                continue
            arch = rec.get("slide_archetype", "<none>")
            archetypes[arch] += 1
            cls = rec.get("classification") or {}
            conf = cls.get("confidence")
            if isinstance(conf, (int, float)) and conf < USABLE:
                low_conf.append((f"{suffix} p{p:03d}", float(conf), arch))
            if cls.get("secondary_archetype") or rec.get("secondary_archetype"):
                hybrids.append(f"{suffix} p{p:03d}")
            if str(arch).startswith("candidate:"):
                candidates[arch].append(f"{suffix} p{p:03d}")
        done_pages += got
        if got == pages:
            done_decks += 1

    total_pages = sum(expected.values())
    print(f"decks   : {done_decks}/{len(expected)} fully classified")
    print(f"pages   : {done_pages}/{total_pages} "
          f"({done_pages / total_pages:.1%})" if total_pages else "pages: 0")
    print(f"missing : {len(missing_pages)}")
    print(f"low-conf (<{USABLE}) : {len(low_conf)}")
    print(f"hybrids : {len(hybrids)}")
    print(f"candidate archetypes proposed : {len(candidates)} distinct, "
          f"{sum(len(v) for v in candidates.values())} pages")
    if unparseable:
        print(f"UNPARSEABLE RECORDS: {len(unparseable)}")
        for u in unparseable[:20]:
            print(f"  {u}")

    if missing_pages:
        print("\nmissing observation records:")
        for m in missing_pages[:60]:
            print(f"  {m}")
        if len(missing_pages) > 60:
            print(f"  ... and {len(missing_pages) - 60} more")

    if args.escalations:
        print("\n--- escalation ladder ---")
        print(f"\npass-2 (Sonnet) needed, confidence < {USABLE}:")
        for name, conf, arch in sorted(low_conf, key=lambda x: x[1]):
            print(f"  {conf:.2f}  {name:52s} {arch}")
        print("\ncandidate: archetypes for orchestrator ruling:")
        for arch, pages in sorted(candidates.items(), key=lambda x: -len(x[1])):
            decks = len({p.split()[0] for p in pages})
            print(f"  {arch}  — {len(pages)} pages across {decks} deck(s)")
            for p in pages[:8]:
                print(f"      {p}")
            if len(pages) > 8:
                print(f"      ... and {len(pages) - 8} more")

    print("\ntop archetypes:")
    for a, n in archetypes.most_common(20):
        print(f"  {n:4d}  {a}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
