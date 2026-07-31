---
token_set: tok.icon-vocabulary
level: 1
synthesized_by: orchestrator (engineered, not corpus-learned)
date: 2026-07-27
---

# Icon Vocabulary & Resolution

`design-library/shared-tokens/iconography.md` documents the corpus's observed icon *style*
(stock line packs, denotative 1:1 icon+label pairing, never decoration-without-text). It does
not resolve a *specific* icon for a *specific* concept — the source decks' actual icon files
aren't ours to redistribute (unknown/mixed licensing per-deck). This document is the
resolution layer: a controlled vocabulary of common case-competition/consulting concepts,
each mapped to an original bundled asset plus a native-shape fallback for formats that can't
embed SVG.

**This is engineered, not learned** — the concept list is drawn from general business/case
-comp usage and the corpus's iconography descriptions, not extracted from specific source
decks. Treat it as infrastructure, not a confidence-scored design signal.

## How generation resolves an icon

1. A block's `content_slots` requests an icon for a semantic concept (e.g. "this stat needs a
   growth icon").
2. Look up the concept below (nearest match by meaning, not exact string) → get `asset`.
3. **HTML output**: inline the SVG markup directly from
   `design-library/assets/icons/<asset>.svg` (self-contained, `currentColor` stroke so it
   inherits the slide's ink/accent color via CSS — never link out to an external icon CDN or
   font).
4. **PPTX output** *(updated 2026-07-30)*: `build_pptx.py` resolves the concept against the
   MIT-licensed sets in `design-library/assets/icons/` (Feather → Tabler outline → Phosphor
   regular; see `LICENSE.md` there) and converts the SVG to **native editable freeforms** via
   `workflows/generation/svg_icons.py` — stroked subpaths become open freeforms, curves and
   arcs are sampled. This is not an SVG import; the result is plain PowerPoint shapes that
   recolour with one hex. Only when no set carries the concept does the `native_shape`
   primitive fallback below apply — so generation still never blocks on a missing icon.
5. No concept match close enough? Omit the icon rather than guessing — an icon slot is always
   optional content per `design-library/blocks/icon-label-list.md`.

## Vocabulary

| Concept | Asset | Native-shape fallback (PPTX/VBA) |
|---|---|---|
| growth / upward trend | `growth` | polyline of 3-4 connected segments trending up-right + small arrowhead |
| decline / downward trend | `decline` | polyline trending down-right + small arrowhead |
| cost / money / spend | `cost` | circle + centered "$" text run |
| revenue / financial output | `revenue` | 3 ascending-height thin rectangles on a baseline |
| risk / warning | `risk` | triangle outline + centered "!" text run |
| team / people / stakeholders | `team` | two overlapping circles (heads) + two trapezoids (bodies) |
| target / goal | `target` | 2-3 concentric circles + center dot |
| checkmark / done / favorable | `checkmark` | circle + checkmark autoshape (or short polyline tick) |
| rejected / unfavorable / no | `rejected` | circle + X (two crossed lines) |
| idea / insight | `idea` | circle (bulb) + short vertical lines beneath (base) |
| timeline / schedule | `timeline` | rounded rect + horizontal rule + 2 short vertical "ring" ticks at top |
| clock / duration | `clock` | circle + two short lines from center (hands) |
| location / market geography | `location` | teardrop/pin shape (or circle atop a triangle) |
| mobile / app / product | `mobile` | rounded rect (phone body) + short line near bottom (home indicator) |
| analytics / data | `analytics` | L-shaped axis lines + ascending polyline |
| partnership / collaboration | `partnership` | two interlocking puzzle-piece-like polygons, or simplified overlapping rings |
| process / mechanism | `process` | circle + 4-8 short radial tick lines (gear silhouette, simplified) |
| security / trust | `security` | shield outline (pentagon-ish polygon) + checkmark |
| cloud / digital / online | `cloud` | rounded cloud silhouette via 3 overlapping ellipses |
| communication / outreach | `communication` | rectangle (envelope) + V-fold diagonal lines |
| connection / network | `connection` | 3 small circles + connecting lines (triangle network) |
| research / analysis | `research` | circle + short diagonal line (magnifying glass) |
| document / report | `document` | rectangle with folded corner + 2-3 horizontal rule lines |
| next step / forward | `arrow-right` | horizontal line + arrowhead |
| company / institution | `company` | rectangle with a grid of small window rectangles |
| market / world / geography (macro) | `market` | circle + one ellipse + one horizontal line (globe) |
| quality / excellence | `quality` | 5-point star outline |
| milestone / flag | `milestone` | vertical line + small flag polygon near the top |

## Rules

- One icon = one concept, always paired with a text label (never icon-only) — matches the
  corpus's universal denotative-pairing rule (`tok.iconography`).
- Do not mix this vocabulary's flat single-stroke style with a family's own corpus-observed
  icon style (e.g. test6's duotone navy/red set) inside the same generated deck — pick one
  icon register per deck and hold it.
- Real competitor/brand logos (observed corpus pattern) are content, not vocabulary — never
  substitute a vocabulary icon for an actual brand mark.


## Icon weights (added 2026-07-30)

Phosphor's six weights are addressable per icon via `"weight"` on the icon spec
(`thin | light | regular | bold | fill | duotone`). Resolution: `SVGs/<weight>/<stem>-<weight>.svg`
using the Phosphor name aliases in `build_pptx.py`; an unmatched weight falls back to the regular
chain rather than failing. Duotone's 20%-opacity fill layer renders as true PowerPoint fill
transparency (DrawingML `<a:alpha>`), so it works over any ground colour.

**Register discipline still applies** (the rule above about not mixing icon styles): pick weights
by *role*, not per icon — e.g. bold for dark bookends, duotone for stat accents, regular for body
zones — and hold that assignment across the deck. This mirrors the corpus's duotone-header-glyph
convention (`tok.iconography`, test6's navy/red duotone set).
