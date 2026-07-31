"""Strip the "Crack Tank" compendium watermark from source PDFs into a clean working copy.

The compendium decks carry a 45-degree grey "Crack Tank" watermark across the centre of every
page. It is the distributing club's provenance mark, not part of any deck's design, and it
would otherwise be learned as design signal: a repeated centre-page element that the section
extractor can read as an annotation/branding zone, and a #808080 that can leak into palette
tokens.

The watermark is a single literal text-show operator appended to the end of each page's
content stream, so removal is surgical: the operator is deleted, nothing else is touched. No
rasterising, no redaction, no re-encoding of the underlying page content.

Originals are never modified (repo rule). Output goes to
`source-materials/converted/dewatermarked/<domain>/<name>.pdf`, which the render and manifest
steps then treat as the source of record for these decks.

Usage:
    python workflows/ingestion/dewatermark.py [--src DIR] [--dry-run]

Idempotent: re-running overwrites outputs with the same result.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import fitz  # PyMuPDF

REPO = Path(__file__).resolve().parents[2]
DEFAULT_SRC = REPO / "Case Competition PPT" / "Compendium - Case Comp PPTs"
OUT = REPO / "source-materials" / "converted" / "dewatermarked"

# A literal-string text-show operator whose content mentions "Crack".
# Handles PDF escapes, e.g. (Crack\040Tank) Tj
WATERMARK_OP = re.compile(rb"\((?:[^()\\]|\\.)*[Cc]rack(?:[^()\\]|\\.)*\)\s*T[jJ]")

# Sanity guard: a legitimate slide could in principle contain the word "Crack".
# The watermark is 110pt grey rotated 45 degrees and appears on effectively every page, so a
# file where only a minority of pages match is suspicious and gets reported, not silently cut.
SUSPICIOUS_COVERAGE = 0.9


def strip_pdf(src: Path, dst: Path, dry_run: bool = False) -> dict:
    doc = fitz.open(src)
    pages_hit = 0
    ops_removed = 0
    edited_xrefs: set[int] = set()

    for page in doc:
        page_hit = False
        for xref in page.get_contents():
            if xref in edited_xrefs:  # content stream shared across pages
                page_hit = True
                continue
            try:
                raw = doc.xref_stream(xref)
            except Exception:
                continue
            cleaned, n = WATERMARK_OP.subn(b"", raw)
            if n:
                ops_removed += n
                page_hit = True
                edited_xrefs.add(xref)
                if not dry_run:
                    doc.update_stream(xref, cleaned)
        if page_hit:
            pages_hit += 1

    total = doc.page_count
    coverage = pages_hit / total if total else 0.0
    written = False
    if ops_removed and not dry_run:
        dst.parent.mkdir(parents=True, exist_ok=True)
        # garbage=0 deliberately: at least one deck in this corpus has a malformed page tree
        # that MuPDF reads with a warning but that object-garbage-collection turns into a hard
        # "cycle in page tree". Never let a cleanup pass damage a source we can otherwise read.
        doc.save(dst, garbage=0, deflate=True)
        written = True
    doc.close()

    # Read-back validation: an output that cannot be fully traversed is worse than no output.
    valid = True
    if written:
        try:
            chk = fitz.open(dst)
            for pg in chk:
                pg.get_text()
            chk.close()
        except Exception:
            valid = False
            dst.unlink(missing_ok=True)

    return {
        "file": src.name,
        "pages": total,
        "pages_hit": pages_hit,
        "ops_removed": ops_removed,
        "coverage": coverage,
        "suspicious": bool(ops_removed) and coverage < SUSPICIOUS_COVERAGE,
        "invalid_output": written and not valid,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", type=Path, default=DEFAULT_SRC)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    pdfs = sorted(args.src.rglob("*.pdf"))
    if not pdfs:
        print(f"no PDFs under {args.src}", file=sys.stderr)
        return 1

    stripped = untouched = failed = 0
    suspicious: list[dict] = []
    invalid: list[dict] = []

    for src in pdfs:
        rel = src.relative_to(args.src)
        dst = OUT / rel
        try:
            r = strip_pdf(src, dst, args.dry_run)
        except Exception as exc:  # keep going; report at the end
            failed += 1
            print(f"  FAILED  {rel}: {exc}")
            continue
        r = r | {"rel": str(rel)}
        if r["invalid_output"]:
            invalid.append(r)
        elif r["ops_removed"]:
            stripped += 1
            if r["suspicious"]:
                suspicious.append(r)
        else:
            untouched += 1

    print(f"scanned      : {len(pdfs)}")
    print(f"watermarked  : {stripped}  -> {OUT}")
    print(f"clean already: {untouched}  (not copied; use the original)")
    if failed:
        print(f"failed       : {failed}")
    if invalid:
        print(f"\nDISCARDED - output failed read-back validation, original left as the source")
        print("of record for these. They are structurally damaged PDFs; watermark stays.")
        for r in invalid:
            print(f"  {r['rel']}")
    if suspicious:
        print("\nREVIEW - matched on under 90% of pages, so the match may be real content,")
        print("not the watermark. Check these visually before trusting the output:")
        for r in suspicious:
            print(f"  {r['pages_hit']}/{r['pages']}  {r['rel']}")
    if args.dry_run:
        print("\n(dry run - nothing written)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
