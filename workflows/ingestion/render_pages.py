"""Render every ready source's PDF pages to PNG for visual analysis.

The Read tool in this environment cannot render PDFs (no poppler), so agents read
per-page PNGs instead. Output: source-materials/converted/renders/<suffix>/pNNN.png.

Usage: python workflows/ingestion/render_pages.py [dpi]
"""
import sys
from pathlib import Path

import fitz  # PyMuPDF
import yaml

REPO = Path(__file__).resolve().parents[2]
MANIFEST_DIR = REPO / "source-materials" / "manifests"
RENDER_DIR = REPO / "source-materials" / "converted" / "renders"


def main() -> int:
    dpi = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    zoom = dpi / 72
    total = failed_pages = 0
    problems: list[str] = []
    manifests = [mf for mf in sorted(MANIFEST_DIR.glob("*.yaml"))
                 if not mf.name.startswith("_")]
    for n, mf in enumerate(manifests, start=1):
        m = yaml.safe_load(mf.read_text(encoding="utf-8"))
        if m.get("status") != "ready":
            continue
        # learning_path is the file the pipeline should read (de-watermarked / converted copy
        # where one exists); the older two keys are the fallback for manifests predating it.
        pdf_rel = m.get("learning_path") or m.get("converted_path") or m["original_path"]
        suffix = m["source_id"].removeprefix("src.")
        out_dir = RENDER_DIR / suffix
        out_dir.mkdir(parents=True, exist_ok=True)
        try:
            doc = fitz.open(REPO / pdf_rel)
        except Exception as exc:  # noqa: BLE001
            problems.append(f"{m['source_id']}: cannot open ({exc.__class__.__name__})")
            continue
        made = 0
        for i in range(doc.page_count):
            out = out_dir / f"p{i + 1:03d}.png"
            if out.exists():
                continue
            try:
                doc[i].get_pixmap(matrix=fitz.Matrix(zoom, zoom)).save(out)
                made += 1
            except Exception as exc:  # noqa: BLE001 - damaged page; keep going
                failed_pages += 1
                problems.append(f"{m['source_id']} p{i + 1}: {exc.__class__.__name__}")
        total += made
        print(f"[{n:3d}/{len(manifests)}] {m['source_id']}: {doc.page_count} pages "
              f"(+{made} new) -> {out_dir.relative_to(REPO)}", flush=True)
        doc.close()
    print(f"\nrendered {total} new pages at {dpi} dpi; {failed_pages} page failures")
    if problems:
        print("problems:")
        for p in problems[:40]:
            print(f"  {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
