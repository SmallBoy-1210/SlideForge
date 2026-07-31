# Icon Asset Licensing

This directory now holds **two kinds** of assets with different provenance. Keeping them
distinguished matters: the original claim that everything here was self-authored stopped being
true when the third-party sets were added (2026-07-30), and a stale licensing claim is worse
than none.

## 1. Third-party icon sets (owner-added, 2026-07-30) — all MIT

| Set | Where | Format | Licence |
|---|---|---|---|
| **Feather** | loose `*.svg` at this directory's root | 24×24, stroke 2, `currentColor` | MIT (feathericons.com) |
| **Phosphor** | `SVGs/`, `SVGs Flat/`, `PNGs/`, `Fonts/` (thin→fill weights) | 256×256, stroke 16 | MIT — see `LICENSE` (root of this dir) |
| **Tabler 3.46.0** | `tabler-icons-3.46.0/` | 24×24, stroke 2 | MIT — see `tabler-icons-3.46.0/LICENSE` |

MIT permits use, modification and redistribution with licence preservation — the licence files
ship in place. Generated decks embed these icons as **converted native PowerPoint freeforms**
(`workflows/generation/svg_icons.py`), not as copied SVG files.

## 2. Original SlideForge icons (pre-existing)

The hand-authored geometric SVGs referenced by `icon-vocabulary.md`'s `asset` column remain
original works released under this repository's terms. The builder's native-shape engine
(`build_pptx.py::add_icon`) is likewise original.

## Resolution order at generation time

`build_pptx.py` resolves a vocabulary concept → Feather root → Tabler outline → Phosphor
regular → native-shape fallback. First match wins, so richer artwork is preferred and
generation never blocks on a missing icon.

## What is still never allowed

Corpus-extracted icons. The source decks' own icon files have unknown/mixed licensing — that
prohibition (the reason this vocabulary was engineered rather than harvested) is unchanged.
Real third-party brand logos remain content, not iconography.
