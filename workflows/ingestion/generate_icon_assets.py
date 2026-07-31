"""Generate SlideForge's original icon asset set (design-library/assets/icons/).

All icons are hand-authored here (simple geometric primitives) to guarantee a
license-clean, self-contained set matching the corpus's documented style
(tok.iconography: thin single-color line icons, flat, non-filled, generic subjects).
No third-party icon files are fetched or bundled.

Usage: python workflows/ingestion/generate_icon_assets.py
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "design-library" / "assets" / "icons"

STYLE = 'stroke="currentColor" stroke-width="1.75" fill="none" stroke-linecap="round" stroke-linejoin="round"'

def svg(body: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" {STYLE}>\n'
            f'{body}\n</svg>\n')

ICONS = {
    "growth": svg('  <polyline points="3,17 9,11 13,15 21,6"/>\n  <polyline points="15,6 21,6 21,12"/>'),
    "decline": svg('  <polyline points="3,7 9,13 13,9 21,18"/>\n  <polyline points="21,12 21,18 15,18"/>'),
    "cost": svg('  <circle cx="12" cy="12" r="9"/>\n  <path d="M12 7v10M9.5 9.5c0-1.4 1.1-2 2.5-2s2.5.7 2.5 2-1.1 1.6-2.5 1.6-2.5.6-2.5 2 1.1 2 2.5 2 2.5-.6 2.5-2"/>'),
    "revenue": svg('  <line x1="4" y1="20" x2="20" y2="20"/>\n  <rect x="6" y="13" width="3" height="7"/>\n  <rect x="11" y="9" width="3" height="11"/>\n  <rect x="16" y="5" width="3" height="15"/>'),
    "risk": svg('  <path d="M12 3 2 20h20L12 3z"/>\n  <line x1="12" y1="10" x2="12" y2="14.5"/>\n  <circle cx="12" cy="17" r="0.6" fill="currentColor" stroke="none"/>'),
    "team": svg('  <circle cx="8.5" cy="8" r="3"/>\n  <path d="M2.5 20c0-3.3 2.7-5.5 6-5.5s6 2.2 6 5.5"/>\n  <circle cx="17" cy="9" r="2.4"/>\n  <path d="M14.8 14.2c2.5.3 4.2 2.3 4.2 5"/>'),
    "target": svg('  <circle cx="12" cy="12" r="9"/>\n  <circle cx="12" cy="12" r="5"/>\n  <circle cx="12" cy="12" r="1.2" fill="currentColor" stroke="none"/>'),
    "checkmark": svg('  <circle cx="12" cy="12" r="9"/>\n  <polyline points="8,12.5 11,15.5 16,9"/>'),
    "rejected": svg('  <circle cx="12" cy="12" r="9"/>\n  <line x1="8.5" y1="8.5" x2="15.5" y2="15.5"/>\n  <line x1="15.5" y1="8.5" x2="8.5" y2="15.5"/>'),
    "idea": svg('  <path d="M9 18h6M10 21h4"/>\n  <path d="M12 2a6 6 0 0 0-3.6 10.8c.6.5 1 1.2 1 2.2h5.2c0-1 .4-1.7 1-2.2A6 6 0 0 0 12 2z"/>'),
    "timeline": svg('  <rect x="3" y="5" width="18" height="16" rx="1.5"/>\n  <line x1="3" y1="10" x2="21" y2="10"/>\n  <line x1="8" y1="2.5" x2="8" y2="6.5"/>\n  <line x1="16" y1="2.5" x2="16" y2="6.5"/>'),
    "clock": svg('  <circle cx="12" cy="12" r="9"/>\n  <polyline points="12,7 12,12 16,14.5"/>'),
    "location": svg('  <path d="M12 21s7-6.5 7-12a7 7 0 1 0-14 0c0 5.5 7 12 7 12z"/>\n  <circle cx="12" cy="9" r="2.4"/>'),
    "mobile": svg('  <rect x="7" y="2.5" width="10" height="19" rx="1.8"/>\n  <line x1="10.5" y1="18.5" x2="13.5" y2="18.5"/>'),
    "analytics": svg('  <line x1="4" y1="4" x2="4" y2="20"/>\n  <line x1="4" y1="20" x2="21" y2="20"/>\n  <polyline points="6.5,16 10.5,11 14,13.5 19,7"/>'),
    "partnership": svg('  <path d="M2.5 12.5 7 8l3 2.5-2 2 2.5 2.5 3-3 3.5 3.5-4.5 4.5-3-2.5-2 2-4.5-4.5z"/>'),
    "process": svg('  <circle cx="12" cy="12" r="3.2"/>\n  <path d="M12 3v3M12 18v3M21 12h-3M6 12H3M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1M18.4 18.4l-2.1-2.1M7.7 7.7 5.6 5.6"/>'),
    "security": svg('  <path d="M12 2.5 4.5 5.5V11c0 5.2 3.2 8.6 7.5 10.5 4.3-1.9 7.5-5.3 7.5-10.5V5.5L12 2.5z"/>\n  <polyline points="8.7,12 11,14.3 15.5,9.5"/>'),
    "cloud": svg('  <path d="M7 18a4.2 4.2 0 0 1-.6-8.35 5.5 5.5 0 0 1 10.7-1.6A4 4 0 0 1 17 18H7z"/>'),
    "communication": svg('  <rect x="3" y="5.5" width="18" height="13" rx="1.5"/>\n  <polyline points="3.5,6.5 12,13 20.5,6.5"/>'),
    "connection": svg('  <circle cx="6" cy="7" r="2.6"/>\n  <circle cx="18" cy="7" r="2.6"/>\n  <circle cx="12" cy="18" r="2.6"/>\n  <line x1="8" y1="8.6" x2="10.3" y2="16"/>\n  <line x1="16" y1="8.6" x2="13.7" y2="16"/>'),
    "research": svg('  <circle cx="10.5" cy="10.5" r="6.5"/>\n  <line x1="15.3" y1="15.3" x2="21" y2="21"/>'),
    "document": svg('  <path d="M6 2.5h9l3.5 3.5V21H6z"/>\n  <path d="M15 2.5V6h3.5"/>\n  <line x1="8.5" y1="11" x2="15.5" y2="11"/>\n  <line x1="8.5" y1="14.5" x2="15.5" y2="14.5"/>\n  <line x1="8.5" y1="18" x2="13" y2="18"/>'),
    "arrow-right": svg('  <line x1="3.5" y1="12" x2="19" y2="12"/>\n  <polyline points="13.5,6 19,12 13.5,18"/>'),
    "company": svg('  <rect x="4" y="4" width="12" height="17" />\n  <line x1="7" y1="7.5" x2="9" y2="7.5"/>\n  <line x1="11" y1="7.5" x2="13" y2="7.5"/>\n  <line x1="7" y1="11" x2="9" y2="11"/>\n  <line x1="11" y1="11" x2="13" y2="11"/>\n  <line x1="7" y1="14.5" x2="9" y2="14.5"/>\n  <line x1="11" y1="14.5" x2="13" y2="14.5"/>\n  <path d="M16 10h4v11h-4"/>'),
    "market": svg('  <circle cx="12" cy="12" r="9"/>\n  <ellipse cx="12" cy="12" rx="4" ry="9"/>\n  <line x1="3" y1="12" x2="21" y2="12"/>'),
    "quality": svg('  <path d="M12 3.5 14.6 9l6 .9-4.3 4.2 1 6-5.3-2.8-5.3 2.8 1-6L3.4 9.9l6-.9z"/>'),
    "milestone": svg('  <line x1="6" y1="3" x2="6" y2="21"/>\n  <path d="M6 4.5h10.5L14 8l2.5 3.5H6"/>'),
}

MANIFEST = {
    slug: {"file": f"{slug}.svg", "viewBox": "0 0 24 24", "style": "thin single-stroke line icon"}
    for slug in ICONS
}

LICENSE_NOTE = """# Icon Asset License

All SVG files in this directory are original works authored for the SlideForge project
(hand-built geometric line icons; no third-party icon packs, fonts, or files were used or
redistributed). They are released under the same terms as the rest of this repository and
may be freely used, modified, and redistributed by downstream projects consuming this
design library.

Style: 24x24 viewBox, single `currentColor` stroke (inherits color from CSS/host context),
no fill, 1.75px stroke width, round caps/joins — matches the corpus-observed convention in
`design-library/shared-tokens/iconography.md` ("thin single-color line icons... flat,
non-filled"). See `design-library/shared-tokens/icon-vocabulary.md` for the semantic
concept -> asset mapping and native-shape fallback for PPTX/VBA output.
"""


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, content in ICONS.items():
        (OUT / f"{slug}.svg").write_text(content, encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(MANIFEST, indent=2, sort_keys=True) + "\n",
                                       encoding="utf-8")
    (OUT / "LICENSE.md").write_text(LICENSE_NOTE, encoding="utf-8")
    print(f"wrote {len(ICONS)} icons + manifest.json + LICENSE.md to {OUT}")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
