"""Publish the Phase 9 family drafts into `design-library/families/`.

The drafts were synthesised from the 89-deck corpus; the published specs largely were not — 49 of
58 rested on a single deck from the original 9-deck sample. This script promotes the new work
without discarding the old.

**Three cases, deliberately handled differently:**

1. **Draft replaces a published spec of the same name** (13). The draft is strictly better evidenced
   and carries the prior `source_references` forward.
2. **Draft with no published counterpart** (69). Published as new.
3. **Published spec with no draft** (45). **Kept, not deleted.** Two reasons: downstream projects
   cite some by `spec_id` (the Airtel project cites `spec.solution-overview.dense-infographic-summary.001`),
   and each still records a real observed slide. But they are not equivalent evidence to a 45-deck
   family, so each is stamped `corpus_generation: v1-9deck` with a `superseded_note`, and its
   status set to `review-required`. Retrieval can then rank them below re-derived families instead
   of treating a single-deck spec as a peer.

   *`review-required` is used deliberately rather than a new status value.* A first pass invented
   `superseded-pending-review`, which broke schema validation on all 45 files — the enum is
   `usable | review-required | deprecated`. It was also unnecessary: "re-derived on a bigger corpus
   and needs a look" is exactly what `review-required` already means, and the `corpus_generation`
   stamp carries the extra detail without widening a schema every consumer depends on. They are
   not `deprecated` — nothing has replaced most of them.

Deleting case 3 would have been the tidier-looking option and the wrong one: it discards evidence
and silently breaks external references. Leaving it unmarked would have been worse — a stale
single-source spec sitting unlabelled beside a 45-deck family is an active trap for retrieval.

`OBSERVED-VARIANTS` and `GAP-STATEMENT` records move to `families/_records/`, **not** into
`families/` itself. They are not specs: they have no `flexible_rules`, no `anti_patterns`, and a
`status` outside the spec enum, so validation rightly rejects them as design specs. More
importantly both `validate_specs.py` and `build_indexes.py` glob `families/*.md`, so leaving them
there would also index them as retrievable design candidates — the exact opposite of their purpose,
which is to hold evidence too thin to be offered as a family.

Usage: python workflows/learning/merge_drafts.py [--check]
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
FAM = REPO / "design-library" / "families"
DRAFTS = FAM / "_drafts"
# Underscore-prefixed so it stays outside the `families/*.md` glob that validation and indexing use.
RECORDS = FAM / "_records"

STAMP = "corpus_generation: v1-9deck"


def is_record(name: str) -> bool:
    return "OBSERVED-VARIANTS" in name or "GAP-STATEMENT" in name


NOTE_LINES = [
    STAMP,
    "superseded_note: >",
    "  Synthesised from the original 9-deck sample and not re-derived on the",
    "  89-deck corpus. The observation behind it is real, but it is not",
    "  equivalent evidence to a re-derived family. Rank below Phase 9 specs and",
    "  review before use.",
]


def downgrade(path: Path) -> bool:
    """Mark a v1 spec that Phase 9 did not re-derive.

    Idempotent, and self-repairing: an earlier run wrote the invalid status
    `superseded-pending-review`, so that value is rewritten to `review-required` wherever it is
    found rather than left for a human to clean up.
    """
    text = path.read_text(encoding="utf-8")
    stale = "status: superseded-pending-review" in text
    if STAMP in text and not stale:
        return False
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return False
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return False
    out = []
    for i, line in enumerate(lines):
        if 1 <= i < end and re.match(r"^status:\s", line):
            out.append("status: review-required")
            if STAMP not in text:
                out.extend(NOTE_LINES)
            continue
        out.append(line)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    drafts = sorted(DRAFTS.glob("*.md")) if DRAFTS.exists() else []
    draft_names = {f.name for f in drafts if not is_record(f.name)}
    published = {f.name for f in FAM.glob("*.md")}

    replaced = new = records = stamped = 0
    for f in drafts:
        if is_record(f.name):
            records += 1
            dest = RECORDS / f.name
        else:
            dest = FAM / f.name
            replaced, new = (replaced + 1, new) if dest.exists() else (replaced, new + 1)
        if not args.check:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(f), str(dest))

    # Records already sitting in families/ from an earlier run get relocated too.
    for f in sorted(FAM.glob("*.md")):
        if not is_record(f.name):
            continue
        records += 1
        if not args.check:
            RECORDS.mkdir(parents=True, exist_ok=True)
            shutil.move(str(f), str(RECORDS / f.name))

    # Guard: "published file with no matching draft" identifies v1 specs only while drafts still
    # exist. Once `_drafts/` is empty every published file matches that test, and a second run
    # stamped all 127 specs as v1 — including 45-deck Phase 9 families — and flattened every
    # `status` to review-required. Re-running a merge must be a no-op, not a corruption.
    # `repair_merge_stamp.py` exists to undo that incident.
    if not draft_names:
        print("no drafts present — skipping v1 stamping (nothing to compare against)")
        published = set()

    for name in sorted(published - draft_names):
        if is_record(name) or not (FAM / name).exists():
            continue
        if args.check:
            text = (FAM / name).read_text(encoding="utf-8")
            if STAMP not in text or "superseded-pending-review" in text:
                stamped += 1
        elif downgrade(FAM / name):
            stamped += 1

    if not args.check and DRAFTS.exists() and not any(DRAFTS.iterdir()):
        DRAFTS.rmdir()

    verb = "would publish" if args.check else "published"
    print(f"{verb}: {replaced} replaced, {new} new, {records} variant/gap records moved")
    print(f"{'would stamp' if args.check else 'stamped'} {stamped} v1 specs as "
          f"superseded-pending-review (kept, not deleted)")
    print(f"families/ now holds {len(list(FAM.glob('*.md')))} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
