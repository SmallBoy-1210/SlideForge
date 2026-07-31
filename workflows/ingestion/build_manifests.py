"""Build per-source YAML manifests + master inventory for SlideForge ingestion.

Scans the source folders, hashes files, counts pages (PDFs directly; PPTX via their converted
PDF), resolves the path the learning pipeline should actually read, and writes manifests
conforming to design-library/schemas/manifest.schema.json. Originals are never touched.

Two source roots:
  1. `Case Competition PPT/*`                      - the original v1 decks (top level only)
  2. `Case Competition PPT/Compendium - Case Comp PPTs/**` - the compendium corpus, recursive,
     organised into domain subfolders (Finance / Marketing / Others / Prod Analytics / Strategy)

RANK IS NOT A SIGNAL (owner decision, 2026-07-26). Compendium filenames embed competition
outcome - "National Winner", "Campus Finalist", "National Semi-Finalist". Every such token is
stripped from the derived source_id, company and title, and every compendium deck gets the same
`learning_priority`. Rank must never weight confidence, synthesis or retrieval; design patterns
earn confidence from occurrence count and cross-deck agreement, which is what the confidence
rubric already measures. See workflows/planning/checkpoint-4-case-method-upgrade.md #6.3.

Usage: python workflows/ingestion/build_manifests.py [--report-stripped]
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path

import yaml
from pypdf import PdfReader

REPO = Path(__file__).resolve().parents[2]
SRC_DIR = REPO / "Case Competition PPT"
COMPENDIUM_DIR = SRC_DIR / "Compendium - Case Comp PPTs"
CONVERTED_DIR = REPO / "source-materials" / "converted"
DEWATERMARKED_DIR = CONVERTED_DIR / "dewatermarked"
COMPENDIUM_PDF_DIR = CONVERTED_DIR / "compendium"
MANIFEST_DIR = REPO / "source-materials" / "manifests"

SOLUTION_HINTS = ("solution", "finalist", "finale", "winner", "submission",
                  "presentation", "round", "semi")
BRAND_HINTS = ("problem statement", "problem", "case problem")

# Competition-outcome tokens, stripped from every derived identifier. Ordered longest-first so
# compound forms are consumed before their parts.
RANK_RE = re.compile(
    r"""(?ix)
    (?:^|(?<=[\s_\-]))
    (?:
        (?:1st|2nd|3rd|first|second|third)[\s_\-]*runner[\s_\-]*ups?
      | national[\s_\-]*semi[\s_\-]*finalists?
      | national[\s_\-]*runner[\s_\-]*ups?
      | national[\s_\-]*finalists?
      | national[\s_\-]*winners?
      | campus[\s_\-]*semi[\s_\-]*finalists?
      | campus[\s_\-]*runner[\s_\-]*ups?
      | campus[\s_\-]*finalists?
      | campus[\s_\-]*winners?
      | semi[\s_\-]*finalists?
      | runner[\s_\-]*ups?
      | finalists?
      | winners?
      | national
      | campus
    )
    """
)


def strip_rank(text: str) -> tuple[str, list[str]]:
    """Remove competition-outcome tokens. Returns (cleaned, [what was removed])."""
    removed = [m.group(0).strip() for m in RANK_RE.finditer(text)]
    cleaned = RANK_RE.sub(" ", text)
    cleaned = re.sub(r"[\s_\-]{2,}", " ", cleaned).strip(" _-")
    return cleaned, removed


def slugify(stem: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", stem.lower()).strip("-")
    return re.sub(r"-{2,}", "-", slug)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def page_count(pdf_path: Path):
    try:
        return len(PdfReader(str(pdf_path)).pages), None
    except Exception as exc:  # noqa: BLE001 - any parse failure means "unreadable"
        return None, f"unreadable: {exc.__class__.__name__}"


def blank_pages(pdf_path: Path) -> int:
    """Pages carrying neither text nor images - a real defect in a few compendium sources."""
    try:
        import fitz
    except ImportError:
        return 0
    try:
        doc = fitz.open(pdf_path)
    except Exception:  # noqa: BLE001
        return 0
    n = 0
    try:
        for pg in doc:
            try:
                if not (pg.get_text() or "").strip() and not pg.get_images():
                    n += 1
            except Exception:  # noqa: BLE001 - damaged page counts as blank
                n += 1
    except Exception:  # noqa: BLE001 - damaged page tree; report what we counted
        pass
    finally:
        doc.close()
    return n


def classify(name: str) -> tuple[str, str]:
    low = name.lower()
    if any(h in low for h in BRAND_HINTS):
        return "brand-exemplar", "low"
    if any(h in low for h in SOLUTION_HINTS):
        return "solution-deck", "high"
    return "unknown", "normal"


def collect_files() -> list[tuple[Path, str | None]]:
    """(path, domain) pairs. domain is None for the original top-level corpus."""
    out: list[tuple[Path, str | None]] = []
    for p in sorted(SRC_DIR.iterdir()):
        if p.is_file() and not p.name.startswith("~$"):
            out.append((p, None))
    if COMPENDIUM_DIR.is_dir():
        for p in sorted(COMPENDIUM_DIR.rglob("*")):
            if not p.is_file() or p.name.startswith("~$"):
                continue
            if p.suffix.lower() not in (".pdf", ".pptx"):
                continue
            rel = p.relative_to(COMPENDIUM_DIR)
            domain = rel.parts[0] if len(rel.parts) > 1 else "Uncategorised"
            out.append((p, domain))
    return out


def resolve_learning_path(f: Path, domain: str | None) -> tuple[Path | None, list[str]]:
    """The file the pipeline should read, plus quality flags describing why."""
    if domain is None:
        if f.suffix.lower() == ".pptx":
            conv = CONVERTED_DIR / (f.stem + ".pdf")
            return (conv, []) if conv.exists() else (None, [])
        return f, []

    rel = f.relative_to(COMPENDIUM_DIR)
    if f.suffix.lower() == ".pptx":
        conv = COMPENDIUM_PDF_DIR / rel.with_suffix(".pdf")
        return (conv, ["converted-from-pptx"]) if conv.exists() else (None, [])
    dewm = DEWATERMARKED_DIR / rel
    if dewm.exists():
        return dewm, ["watermark-stripped"]
    return f, []


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report-stripped", action="store_true",
                    help="print every rank token removed, for audit")
    args = ap.parse_args()

    MANIFEST_DIR.mkdir(parents=True, exist_ok=True)
    meta_path = MANIFEST_DIR / "_source-metadata.yaml"
    overrides = (yaml.safe_load(meta_path.read_text(encoding="utf-8")) or {}
                 if meta_path.exists() else {})

    entries, seen_hashes, used_ids = [], {}, {}
    stripped_log: list[tuple[str, list[str]]] = []

    for f, domain in collect_files():
        ext = f.suffix.lower().lstrip(".")
        file_type = {"pptx": "pptx", "pdf": "pdf"}.get(ext, "image")

        if domain is None:
            base_stem, removed = f.stem, []
            source_class, priority = classify(f.name)
        else:
            base_stem, removed = strip_rank(f.stem)
            if removed:
                stripped_log.append((f.name, removed))
            # Owner curated the compendium down to solution decks only; every deck is equal.
            source_class, priority = "solution-deck", "normal"

        slug_base = slugify(f"{domain} {base_stem}" if domain else base_stem) or "source"
        slug = slug_base
        if slug in used_ids:  # distinct decks can clean to the same stem (e.g. Renew x2)
            used_ids[slug_base] += 1
            slug = f"{slug_base}-{used_ids[slug_base]}"
        else:
            used_ids[slug_base] = 1
        source_id = f"src.{slug}"

        flags, status = [], "ready"
        pages, converted_path, digest, learn_rel = None, None, None, None

        if f.stat().st_size == 0:
            status, flags = "excluded", ["zero-byte"]
        else:
            digest = sha256(f)
            if digest in seen_hashes:
                status = "duplicate-suspect"
                flags.append(f"duplicate-of:{seen_hashes[digest]}")
            else:
                seen_hashes[digest] = source_id

            learn_path, path_flags = resolve_learning_path(f, domain)
            flags += path_flags
            err = None
            if learn_path is None:
                status = "needs-conversion"
            else:
                learn_rel = learn_path.relative_to(REPO).as_posix()
                if file_type == "pptx" or learn_path != f:
                    converted_path = learn_rel
                pages, err = page_count(learn_path)
                if pages:
                    blank = blank_pages(learn_path)
                    if blank:
                        flags.append(f"blank-pages:{blank}")
            if status == "ready" and err:
                status, flags = "excluded", flags + [err.split(":")[0]]

        company = (base_stem.split("_")[0].split("-")[0].strip() or base_stem).split()[0] \
            if base_stem else ""

        manifest = {
            "source_id": source_id,
            "original_path": f.relative_to(REPO).as_posix(),
            "file_type": file_type,
            "source_class": source_class,
            "company": company,
            "page_count": pages if pages is not None else 0,
            "size_bytes": f.stat().st_size,
            "status": status,
            "quality_flags": flags,
            "learning_priority": priority,
            "notes": f"Auto-generated from filename '{f.name}'. Review company/competition fields.",
        }
        if domain:
            manifest["domain"] = domain
            manifest["notes"] += (" Rank tokens stripped from identifiers; rank is not "
                                  "recorded and must not weight confidence.")
        if converted_path:
            manifest["converted_path"] = converted_path
        if learn_rel:
            manifest["learning_path"] = learn_rel
        if digest:
            manifest["sha256"] = digest
            override = overrides.get(digest)
            if override:
                manifest.update({k: v for k, v in override.items() if v is not None})

        (MANIFEST_DIR / f"{slug}.yaml").write_text(
            yaml.safe_dump(manifest, sort_keys=False, allow_unicode=True), encoding="utf-8")
        entries.append({"source_id": source_id, "path": manifest["original_path"],
                        "file_type": file_type, "pages": manifest["page_count"],
                        "status": status, "source_class": manifest["source_class"],
                        "company": manifest["company"], "domain": domain})

    ready = [e for e in entries if e["status"] == "ready"]
    inventory = {
        "generated_by": "build_manifests.py",
        "source_folders": [SRC_DIR.relative_to(REPO).as_posix(),
                           COMPENDIUM_DIR.relative_to(REPO).as_posix()],
        "rank_policy": ("Competition rank is stripped from all identifiers and is not recorded. "
                        "It must not weight confidence, synthesis or retrieval. "
                        "See workflows/planning/checkpoint-4-case-method-upgrade.md #6.3."),
        "totals": {
            "files": len(entries),
            "ready": len(ready),
            "excluded": sum(e["status"] == "excluded" for e in entries),
            "needs_conversion": sum(e["status"] == "needs-conversion" for e in entries),
            "duplicate_suspect": sum(e["status"] == "duplicate-suspect" for e in entries),
            "pages_ready": sum(e["pages"] for e in ready),
        },
        "by_domain": {d: {"files": sum(1 for e in ready if (e["domain"] or "v1-corpus") == d),
                          "pages": sum(e["pages"] for e in ready
                                       if (e["domain"] or "v1-corpus") == d)}
                      for d in sorted({e["domain"] or "v1-corpus" for e in ready})},
        "sources": entries,
    }
    (MANIFEST_DIR / "_inventory.yaml").write_text(
        yaml.safe_dump(inventory, sort_keys=False, allow_unicode=True), encoding="utf-8")

    t = inventory["totals"]
    print(f"files {t['files']}  ready {t['ready']}  pages {t['pages_ready']}  "
          f"excluded {t['excluded']}  needs-conversion {t['needs_conversion']}  "
          f"dup-suspect {t['duplicate_suspect']}")
    print("\nby domain (ready):")
    for d, v in inventory["by_domain"].items():
        print(f"  {d:16s} {v['files']:3d} files  {v['pages']:4d} pages")
    flagged = [e for e in entries if e["status"] != "ready"]
    if flagged:
        print("\nnot ready:")
        for e in flagged:
            print(f"  {e['status']:18s} {e['source_id']}")
    print(f"\nrank tokens stripped from {len(stripped_log)} filenames")
    if args.report_stripped:
        for name, removed in stripped_log:
            print(f"  {name}  ->  removed {removed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
