"""Build a real .pptx from `pptx-json/v0`. The contract's missing implementation.

`pptx-json.contract.md` has existed since Phase 1 and nothing ever consumed it, so the library
could describe a slide exactly and not produce a deck. This closes that: percent geometry in,
editable PowerPoint shapes out.

**python-pptx rather than pptxgenjs**, because `diagram-construction.md` specifies the parametric
diagram blocks as *"trapezoids via 4-point freeform, arcs via MSO_SHAPE.BLOCK_ARC"* — constructions
that need `FreeformBuilder` and the full preset-shape set. A builder that cannot express them would
push five diagram blocks to flattened images, which NFR-6 forbids.

**Everything is native and editable** (NFR-6): real text boxes, real autoshapes, real tables, real
charts with their data intact. Nothing is rasterised. Every shape carries its `section_id` in the
PowerPoint shape name, so a generated deck stays traceable to the spec that produced it — open the
selection pane in PowerPoint and the design rationale is right there.

**Point sizes are honoured literally**, which is the quiet payoff. In the HTML preview the ~14pt
projection floor had to be inferred from CSS pixels and a stage width; here `size_pt` is the actual
rendered size, so `--min-pt` can refuse to emit text below the floor instead of leaving it to be
caught in a screenshot afterwards.

Usage: python workflows/generation/build_pptx.py <slide.pptx.json> [-o out.pptx] [--min-pt 12]
"""
import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

SHAPES = {
    "rect": MSO_SHAPE.RECTANGLE,
    "roundrect": MSO_SHAPE.ROUNDED_RECTANGLE,
    "chevron": MSO_SHAPE.CHEVRON,
    "pentagon": MSO_SHAPE.PENTAGON,
    "oval": MSO_SHAPE.OVAL,
    "trapezoid": MSO_SHAPE.TRAPEZOID,
    "block-arc": MSO_SHAPE.BLOCK_ARC,
    "donut": MSO_SHAPE.DONUT,
    "triangle": MSO_SHAPE.ISOSCELES_TRIANGLE,
    "up-arrow": MSO_SHAPE.UP_ARROW,
    "right-arrow": MSO_SHAPE.RIGHT_ARROW,
    "circular-arrow": MSO_SHAPE.CIRCULAR_ARROW,
    "star": MSO_SHAPE.STAR_5_POINT,
}
CHARTS = {
    "bar": XL_CHART_TYPE.COLUMN_CLUSTERED,
    "bar-stacked": XL_CHART_TYPE.COLUMN_STACKED,
    "line": XL_CHART_TYPE.LINE_MARKERS,
    "pie": XL_CHART_TYPE.PIE,
    "donut": XL_CHART_TYPE.DOUGHNUT,
    "area": XL_CHART_TYPE.AREA,
    "radar": XL_CHART_TYPE.RADAR,
}
ALIGN = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT}
ANCHOR = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE, "bottom": MSO_ANCHOR.BOTTOM}


def rgb(v):
    return RGBColor.from_string(str(v).lstrip("#").upper()) if v else None


# "No Style, No Grid". A table created by python-pptx inherits Medium Style 2 Accent 1, which
# draws its own white cell borders on top of whatever fills the deck declared — see the table
# section of pptx-json.contract.md.
TABLE_NO_STYLE = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
EDGES = ("lnL", "lnR", "lnT", "lnB")   # schema order within a:tcPr; must be respected

# The dashed-border container is the corpus's strongest cross-brand device — 0.85 confidence,
# 21 decks / 19 independent voices, referenced by 75 of 127 family specs — and until now the
# builder could not draw one, so every spec calling for it rendered silently solid. Modelled as a
# *shape* token: `colors.md` records that its hue is never stable (orange, green, violet, navy,
# red, black, cyan, gold and magenta all appear, sometimes several on one page), so `dash` is
# deliberately independent of `color`.
DASHES = {
    "solid": "solid", "dash": "dash", "dashed": "dash",
    "dot": "sysDot", "dotted": "sysDot", "round-dot": "sysDot", "square-dot": "sysDash",
    "long-dash": "lgDash", "dash-dot": "dashDot", "long-dash-dot": "lgDashDot",
}


def apply_dash(ln_el, dash):
    """Set a:prstDash on a line element. Written at the XML level because it serves both shape
    outlines and table cell borders, and python-pptx exposes `dash_style` only on the former."""
    if not dash:
        return
    val = DASHES.get(str(dash).lower())
    if val is None or val == "solid":
        return
    for old in ln_el.findall(qn("a:prstDash")):
        ln_el.remove(old)
    ln_el.append(ln_el.makeelement(qn("a:prstDash"), {"val": val}))


def set_cell_borders(cell, edges):
    """Set explicit per-edge borders on a table cell. `edges` maps 'L'/'R'/'T'/'B' to
    (colour, width_pt), or to None for an explicit no-line."""
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in EDGES:                                   # clear any existing
        for el in tcPr.findall(qn("a:" + tag)):
            tcPr.remove(el)
    for tag in reversed(EDGES):                         # re-insert at front, reversed -> in order
        if tag[-1] not in edges:
            continue
        spec = edges[tag[-1]]
        ln = tcPr.makeelement(qn("a:" + tag), {})
        if spec is None:
            ln.append(ln.makeelement(qn("a:noFill"), {}))
        else:
            colour, pt = spec[0], spec[1]
            ln.set("w", str(int(float(pt) * 12700)))
            fill = ln.makeelement(qn("a:solidFill"), {})
            clr = fill.makeelement(qn("a:srgbClr"), {"val": str(colour).lstrip("#").upper()})
            fill.append(clr)
            ln.append(fill)
            apply_dash(ln, spec[2] if len(spec) > 2 else None)
        tcPr.insert(0, ln)


class Builder:
    def __init__(self, doc: dict, min_pt: float):
        self.doc = doc
        self.min_pt = min_pt
        self.warnings: list[str] = []
        self.slide_no = 1
        size = doc.get("slide_size") or {}
        self.prs = Presentation()
        self.prs.slide_width = Emu(int(size.get("width_emu", 12192000)))
        self.prs.slide_height = Emu(int(size.get("height_emu", 6858000)))
        # Deck theme. Optional and fully backward-compatible: a doc with no `theme` behaves
        # exactly as before. Tokens are resolved in one pass over the whole document rather than
        # at each of the ~24 colour call sites, so `@navy` is already a hex string by the time any
        # shape is built — and the drift check below sees resolved values, not a mix of both.
        self.theme = doc.get("theme") or {}
        self.palette = {k: str(v) for k, v in (self.theme.get("palette") or {}).items()}
        self.body_font = (self.theme.get("fonts") or {}).get("body", "Calibri")
        self.heading_font = (self.theme.get("fonts") or {}).get("heading", self.body_font)
        if self.palette:
            self.unknown_tokens: list[str] = []
            self.resolve_tokens(self.doc)
            if self.unknown_tokens:
                # Fail here, not later. Left in place, `@navy-dark` reaches RGBColor.from_string
                # and dies as `invalid literal for int() with base 16: '@N'` from inside
                # python-pptx — a stack trace that names neither the token nor the shape. A
                # mistyped token is a typo with an obvious fix; it should read like one.
                uniq = sorted(set(self.unknown_tokens))
                raise SystemExit(
                    f"theme error: {len(uniq)} unknown token(s): {', '.join(uniq)}\n"
                    f"  declared in theme.palette: "
                    f"{', '.join('@' + k for k in sorted(self.palette)) or '(none)'}\n"
                    f"  locations: {'; '.join(self.unknown_tokens[:6])}"
                    f"{' …' if len(self.unknown_tokens) > 6 else ''}")

    def resolve_tokens(self, node, _path="doc"):
        """Replace every `@token` string in the document with its palette value, in place."""
        if isinstance(node, dict):
            items = node.items()
        elif isinstance(node, list):
            items = enumerate(node)
        else:
            return
        for key, val in items:
            if isinstance(val, str) and val.startswith("@"):
                tok = val[1:]
                if tok in self.palette:
                    node[key] = self.palette[tok]
                else:
                    self.unknown_tokens.append(f"{val} at {_path}.{key}")
            else:
                self.resolve_tokens(val, f"{_path}.{key}")

    @staticmethod
    def rotated_box(pct, rotation):
        """Axis-aligned footprint of a box rotated about its own centre.

        Without this, a vertical rail label — a wide, short text box turned -90 degrees — is
        measured in its *unrotated* orientation and reported off-canvas while rendering perfectly
        inside the rail. PowerPoint rotates about the centre, so the honest test is the rotated
        extent, not the authored one.
        """
        if not rotation:
            return pct
        x, y, w, h = pct
        th = math.radians(float(rotation))
        c, s = abs(math.cos(th)), abs(math.sin(th))
        w2, h2 = w * c + h * s, w * s + h * c
        return [x + w / 2 - w2 / 2, y + h / 2 - h2 / 2, w2, h2]

    def check_bounds(self, pct, name):
        """Geometry outside the canvas is always a bug, and always invisible in the JSON.

        Found on the first diagram test: a 2x2 axis label placed at x=96.5 with width 12 ran to
        108.5% and was simply cut off at the slide edge. PowerPoint renders it without complaint,
        so nothing surfaces it until someone opens the file. Cheap to check, so check it.
        """
        x, y, w, h = pct
        if x < 0 or y < 0:
            self.warnings.append(f"{name}: starts off-canvas at ({x}%, {y}%)")
        if x + w > 100.01:
            self.warnings.append(
                f"{name}: extends to {x + w:.1f}% horizontally — {x + w - 100:.1f}% is off-slide")
        if y + h > 100.01:
            self.warnings.append(
                f"{name}: extends to {y + h:.1f}% vertically — {y + h - 100:.1f}% is off-slide")

    def check_text_fits(self, spec, name):
        """Estimate whether the text can fit inside its own shape.

        The last silent-defect class: PowerPoint does not clip overflowing text, it spills it over
        whatever is beneath. So a box too small for its content produces a slide where sentences run
        across the shape below — and every geometric check passes, because the *shape* is fine. Found
        on a real deck where capping a card at 25% height silently pushed its text over the exhibit
        beneath it.

        **Calibrated on one deck, and it over-predicts.** On the first real run it produced one
        true positive (a card needing ~45% in a 25% box, visibly spilling over the exhibit below)
        and three false positives that rendered perfectly. The tolerance is therefore set at 1.6x
        rather than 1.3x: it catches the egregious case and stays quiet otherwise. Treat a warning
        here as "go and look", never as proof — and re-calibrate as more decks are built.
        """
        text = spec.get("text")
        if not text or spec.get("chrome"):
            return
        _x, _y, w, h = spec["xywh_pct"]
        if w <= 0 or h <= 0:
            return
        lines = 0.0
        for run in text.get("runs") or []:
            body = str(run.get("text", ""))
            pt = float(run.get("size_pt", 12))
            cpl = max(w * 0.95 * (12.0 / max(pt, 1)), 6)
            for para in body.split("\n"):
                lines += max(1.0, -(-len(para) // cpl)) if para.strip() else 0.6
        needed = lines * 2.5 * (1 if not text.get("wrap", True) else 1) + 1.6
        if needed > h * 1.6:
            self.warnings.append(
                f"s{self.slide_no} {name}: text needs roughly {needed:.0f}% height but the shape is "
                f"{h:.0f}% — it will spill over whatever sits below")

    # Vocabulary concept -> candidate filenames across the bundled sets (Feather at the assets
    # root, Tabler outline, Phosphor regular — all MIT). First existing file wins; the native-
    # shape engine below remains the fallback, so generation still never blocks on a missing icon.
    ICON_FILES = {
        "market": ["globe.svg", "world.svg"], "globe": ["globe.svg", "world.svg"],
        "team": ["users.svg", "users-group.svg"],
        "cost": ["coin-rupee.svg", "dollar-sign.svg", "coin.svg"],
        "risk": ["alert-triangle.svg"], "clock": ["clock.svg", "history.svg"],
        "location": ["map-pin.svg"], "mobile": ["smartphone.svg", "device-mobile.svg"],
        "analytics": ["bar-chart-2.svg", "chart-line.svg", "trending-up.svg"],
        "partnership": ["heart-handshake.svg", "users.svg"],
        "process": ["settings.svg", "settings-2.svg"],
        "security": ["shield.svg", "shield-check.svg"],
        "cloud": ["cloud.svg"], "communication": ["mail.svg"],
        "connection": ["share-2.svg", "network.svg", "affiliate.svg"],
        "research": ["search.svg", "zoom-scan.svg"],
        "document": ["file-text.svg"], "growth": ["trending-up.svg"],
        "decline": ["trending-down.svg"],
        "revenue": ["bar-chart.svg", "chart-bar.svg"],
        "company": ["building.svg", "building-bank.svg"],
        "quality": ["star.svg"], "milestone": ["flag.svg"],
        "timeline": ["calendar.svg", "timeline.svg"], "idea": ["bulb.svg", "zap.svg"],
        "arrow-right": ["arrow-right.svg"], "target": ["target.svg", "crosshair.svg"],
        "checkmark": ["check-circle.svg", "circle-check.svg"],
        "rejected": ["x-circle.svg", "circle-x.svg"],
        "satellite": ["satellite.svg"], "tower": ["antenna.svg", "broadcast.svg"],
        "scale": ["scale.svg"], "lock": ["lock.svg"],
    }
    PHOSPHOR = {
        "market": "globe", "globe": "globe", "team": "users", "cost": "currency-inr",
        "risk": "warning", "clock": "clock", "location": "map-pin", "mobile": "device-mobile",
        "analytics": "chart-bar", "partnership": "handshake", "process": "gear",
        "security": "shield-check", "cloud": "cloud", "communication": "envelope",
        "connection": "share-network", "research": "magnifying-glass", "document": "file-text",
        "growth": "trend-up", "decline": "trend-down", "revenue": "chart-bar",
        "company": "buildings", "quality": "star", "milestone": "flag", "timeline": "calendar",
        "idea": "lightbulb", "arrow-right": "arrow-right", "target": "target",
        "checkmark": "check-circle", "rejected": "x-circle", "lock": "lock",
        "droplet": "drop", "home": "house", "recycle": "recycle",
        "tool": "wrench", "building-factory-2": "factory", "scale": "scales",
    }
    _ICON_DIRS = None
    _ICON_CACHE: dict = {}

    def _resolve_icon_file(self, concept, weight=None):
        if Builder._ICON_DIRS is None:
            base = Path(__file__).resolve().parents[2] / "design-library" / "assets" / "icons"
            Builder._ICON_BASE = base
            Builder._ICON_DIRS = [base, base / "tabler-icons-3.46.0" / "icons" / "outline",
                                  base / "SVGs" / "regular"]
        if weight:
            # Phosphor weight folders name files <stem>-<weight>.svg (regular has no suffix)
            stem = self.PHOSPHOR.get(concept, concept)
            wdir = Builder._ICON_BASE / "SVGs" / weight
            for cand in (f"{stem}-{weight}.svg", f"{stem}.svg"):
                f = wdir / cand
                if f.exists():
                    return f
            # fall through to the regular chain rather than failing the weight request
        names = self.ICON_FILES.get(concept, [f"{concept}.svg"])
        for nm_ in names:
            for d in Builder._ICON_DIRS:
                f = d / nm_
                if f.exists():
                    return f
        return None

    def add_svg_icon(self, slide, spec, name, svg_path):
        """Emit a parsed SVG icon as freeforms — stroked subpaths open, filled subpaths closed."""
        from svg_icons import parse_svg_icon
        x, y, w, h = spec["xywh_pct"]
        color = spec.get("color", "#1E2761")
        if spec.get("badge"):
            bx, by, bw, bh = self.box([x, y, w, h])
            bg = slide.shapes.add_shape(MSO_SHAPE.OVAL, bx, by, bw, bh)
            bg.name = f"{name}/badge"
            bg.fill.solid()
            bg.fill.fore_color.rgb = rgb(spec["badge"])
            bg.line.fill.background()
            bg.shadow.inherit = False
            x, y = x + w * 0.24, y + h * 0.24
            w, h = w * 0.52, h * 0.52
        key = str(svg_path)
        if key not in Builder._ICON_CACHE:
            Builder._ICON_CACHE[key] = parse_svg_icon(svg_path)
        parsed = Builder._ICON_CACHE[key]
        for warn in parsed["warnings"]:
            self.warnings.append(f"s{self.slide_no} {name}: {warn}")
        for k, sub in enumerate(parsed["subpaths"], 1):
            pts = [(x + px * w, y + py * h) for px, py in sub["pts"]]
            if len(pts) < 2:
                continue
            p0 = self.pt_xy(*pts[0])
            fb = slide.shapes.build_freeform(p0[0], p0[1])
            fb.add_line_segments([self.pt_xy(*p) for p in pts[1:]], close=sub["closed"])
            s_ = fb.convert_to_shape()
            s_.name = f"{name}/p{k}"
            if sub["mode"] == "fill":
                s_.fill.solid()
                s_.fill.fore_color.rgb = rgb(color)
                s_.line.fill.background()
                op = float(sub.get("opacity", 1))
                if op < 1:
                    clr = s_._element.spPr.find(qn("a:solidFill") ).find(qn("a:srgbClr"))
                    if clr is not None:
                        clr.append(clr.makeelement(qn("a:alpha"),
                                                   {"val": str(int(op * 100000))}))
            else:
                s_.fill.background()
                s_.line.color.rgb = rgb(color)
                # stroke width in the icon's own proportion: fraction-of-viewBox x rendered width
                s_.line.width = Pt(max(sub["sw"] * w * 9.6, 0.9))
            s_.shadow.inherit = False

    def add_icon(self, slide, spec, name):
        """Draw a vocabulary icon as native, editable shape primitives.

        Implements the `native_shape` column of `design-library/shared-tokens/icon-vocabulary.md` —
        the fallback that document defines precisely so PPTX generation never blocks on SVG. This
        engine did not exist when the first real deck was generated, and the result was a deck with
        zero icons against a corpus whose widest-spread block is the icon+label row (31 decks).
        Concept names match the vocabulary table so generated icons stay traceable to it.

        Spec: {"shape_type": "icon", "icon": "<concept>", "xywh_pct": [...], "color": "#...",
               "badge": "#..." (optional filled circle behind), "glyph": "₹" (cost/risk override)}.
        The box should be aspect-corrected by the caller (h = w * 16/9 for a square icon).
        """
        concept = str(spec.get("icon", "")).strip()
        svg = self._resolve_icon_file(concept, spec.get("weight"))
        if svg is not None:
            self.add_svg_icon(slide, spec, name, svg)
            return
        x, y, w, h = spec["xywh_pct"]
        color = spec.get("color", "#1E2761")
        stroke = float(spec.get("stroke_pt", 1.6))
        self._icon_n = 0

        if spec.get("badge"):
            bx, by, bw, bh = self.box([x, y, w, h])
            bg = slide.shapes.add_shape(MSO_SHAPE.OVAL, bx, by, bw, bh)
            bg.name = f"{name}/badge"
            bg.fill.solid()
            bg.fill.fore_color.rgb = rgb(spec["badge"])
            bg.line.fill.background()
            bg.shadow.inherit = False
            x, y = x + w * 0.26, y + h * 0.26
            w, h = w * 0.48, h * 0.48

        def nm():
            self._icon_n += 1
            return f"{name}/p{self._icon_n}"

        def shp(mso, px, py, pw, ph, fill=None, line_=True, col=None, adj=None):
            sx, sy, sw, sh = self.box([x + w * px / 100, y + h * py / 100,
                                       w * pw / 100, h * ph / 100])
            s_ = slide.shapes.add_shape(mso, sx, sy, sw, sh)
            s_.name = nm()
            if fill:
                s_.fill.solid()
                s_.fill.fore_color.rgb = rgb(fill)
            else:
                s_.fill.background()
            if line_:
                s_.line.color.rgb = rgb(col or color)
                s_.line.width = Pt(stroke)
            else:
                s_.line.fill.background()
            s_.shadow.inherit = False
            if adj is not None and s_.adjustments:
                s_.adjustments[0] = adj
            return s_

        def ln(p1, p2, wpt=None, col=None):
            a = self.pt_xy(x + w * p1[0] / 100, y + h * p1[1] / 100)
            b = self.pt_xy(x + w * p2[0] / 100, y + h * p2[1] / 100)
            c_ = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, a[0], a[1], b[0], b[1])
            c_.name = nm()
            c_.line.color.rgb = rgb(col or color)
            c_.line.width = Pt(wpt or stroke)

        def poly(pts, closed=False, fill=None, wpt=None, col=None):
            p0 = self.pt_xy(x + w * pts[0][0] / 100, y + h * pts[0][1] / 100)
            fb = slide.shapes.build_freeform(p0[0], p0[1])
            fb.add_line_segments(
                [self.pt_xy(x + w * px / 100, y + h * py / 100) for px, py in pts[1:]],
                close=closed)
            s_ = fb.convert_to_shape()
            s_.name = nm()
            if fill:
                s_.fill.solid()
                s_.fill.fore_color.rgb = rgb(fill)
            else:
                s_.fill.background()
            s_.line.color.rgb = rgb(col or color)
            s_.line.width = Pt(wpt or stroke)
            s_.shadow.inherit = False

        def glyph(host, ch):
            tf = host.text_frame
            tf.word_wrap = False
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            for a_ in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
                setattr(tf, a_, 0)
            para = tf.paragraphs[0]
            para.alignment = PP_ALIGN.CENTER
            run = para.add_run()
            run.text = ch
            run.font.bold = True
            run.font.name = self.body_font
            run.font.size = Pt(max(h * 3.0, 8))
            run.font.color.rgb = rgb(color)

        C = concept
        if C in ("market", "globe"):
            shp(MSO_SHAPE.OVAL, 0, 0, 100, 100)
            shp(MSO_SHAPE.OVAL, 32, 0, 36, 100)
            ln((0, 50), (100, 50))
        elif C == "team":
            shp(MSO_SHAPE.OVAL, 8, 6, 30, 30, fill=color, line_=False)
            shp(MSO_SHAPE.OVAL, 58, 12, 28, 28, fill=color, line_=False)
            poly([(4, 88), (14, 52), (42, 52), (50, 88)], closed=True, fill=color)
            poly([(52, 88), (60, 56), (86, 56), (96, 88)], closed=True, fill=color)
        elif C == "cost":
            shp(MSO_SHAPE.OVAL, 0, 0, 100, 100)
            glyph(shp(MSO_SHAPE.RECTANGLE, 10, 10, 80, 80, line_=False),
                  spec.get("glyph", "$"))
        elif C == "risk":
            shp(MSO_SHAPE.ISOSCELES_TRIANGLE, 0, 4, 100, 88)
            glyph(shp(MSO_SHAPE.RECTANGLE, 20, 30, 60, 62, line_=False),
                  spec.get("glyph", "!"))
        elif C == "checkmark":
            shp(MSO_SHAPE.OVAL, 0, 0, 100, 100)
            poly([(24, 52), (44, 72), (78, 30)], wpt=stroke * 1.5)
        elif C == "rejected":
            shp(MSO_SHAPE.OVAL, 0, 0, 100, 100)
            ln((30, 30), (70, 70), stroke * 1.4)
            ln((70, 30), (30, 70), stroke * 1.4)
        elif C == "clock":
            shp(MSO_SHAPE.OVAL, 0, 0, 100, 100)
            ln((50, 50), (50, 22), stroke * 1.2)
            ln((50, 50), (70, 60), stroke * 1.2)
        elif C == "location":
            shp(MSO_SHAPE.OVAL, 22, 2, 56, 56)
            poly([(31, 52), (50, 96), (69, 52)], closed=True, fill=color)
            shp(MSO_SHAPE.OVAL, 43, 24, 14, 14, fill=color, line_=False)
        elif C == "mobile":
            shp(MSO_SHAPE.ROUNDED_RECTANGLE, 26, 0, 48, 100, adj=0.18)
            ln((42, 87), (58, 87))
        elif C == "analytics":
            ln((14, 6), (14, 88))
            ln((14, 88), (92, 88))
            poly([(22, 72), (42, 50), (60, 60), (86, 24)], wpt=stroke * 1.2)
        elif C == "partnership":
            shp(MSO_SHAPE.OVAL, 4, 26, 52, 52)
            shp(MSO_SHAPE.OVAL, 44, 26, 52, 52)
        elif C == "process":
            shp(MSO_SHAPE.OVAL, 24, 24, 52, 52)
            import math as _m
            for k in range(8):
                a = _m.radians(k * 45)
                ln((50 + 34 * _m.cos(a), 50 + 34 * _m.sin(a)),
                   (50 + 48 * _m.cos(a), 50 + 48 * _m.sin(a)))
        elif C == "security":
            poly([(50, 2), (90, 16), (90, 48), (76, 78), (50, 98), (24, 78), (10, 48), (10, 16)],
                 closed=True, fill=color)
            poly([(32, 48), (46, 64), (72, 32)], wpt=stroke * 1.5, col="#FFFFFF")
        elif C == "cloud":
            shp(MSO_SHAPE.OVAL, 4, 40, 44, 38, fill=color, line_=False)
            shp(MSO_SHAPE.OVAL, 26, 16, 48, 52, fill=color, line_=False)
            shp(MSO_SHAPE.OVAL, 52, 40, 42, 36, fill=color, line_=False)
        elif C == "communication":
            shp(MSO_SHAPE.RECTANGLE, 4, 18, 92, 64)
            poly([(4, 18), (50, 58), (96, 18)], wpt=stroke)
        elif C == "connection":
            shp(MSO_SHAPE.OVAL, 8, 8, 22, 22, fill=color, line_=False)
            shp(MSO_SHAPE.OVAL, 70, 18, 22, 22, fill=color, line_=False)
            shp(MSO_SHAPE.OVAL, 34, 66, 22, 22, fill=color, line_=False)
            ln((22, 22), (78, 30))
            ln((22, 22), (44, 74))
            ln((78, 30), (44, 74))
        elif C == "research":
            shp(MSO_SHAPE.OVAL, 8, 8, 56, 56)
            ln((58, 58), (92, 92), stroke * 1.6)
        elif C == "document":
            shp(MSO_SHAPE.RECTANGLE, 16, 0, 68, 100)
            poly([(62, 0), (84, 22), (62, 22)], closed=True, fill=color)
            ln((28, 46), (72, 46))
            ln((28, 62), (72, 62))
            ln((28, 78), (58, 78))
        elif C == "growth":
            poly([(6, 80), (34, 52), (54, 64), (86, 26)], wpt=stroke * 1.3)
            poly([(92, 12), (68, 24), (88, 42)], closed=True, fill=color)
        elif C == "decline":
            poly([(6, 26), (34, 52), (54, 42), (86, 76)], wpt=stroke * 1.3)
            poly([(92, 88), (68, 78), (88, 58)], closed=True, fill=color)
        elif C == "revenue":
            shp(MSO_SHAPE.RECTANGLE, 8, 56, 22, 34, fill=color, line_=False)
            shp(MSO_SHAPE.RECTANGLE, 39, 34, 22, 56, fill=color, line_=False)
            shp(MSO_SHAPE.RECTANGLE, 70, 10, 22, 80, fill=color, line_=False)
        elif C == "company":
            shp(MSO_SHAPE.RECTANGLE, 18, 4, 64, 96)
            for wy in (16, 38, 60):
                shp(MSO_SHAPE.RECTANGLE, 30, wy, 14, 12, fill=color, line_=False)
                shp(MSO_SHAPE.RECTANGLE, 56, wy, 14, 12, fill=color, line_=False)
            shp(MSO_SHAPE.RECTANGLE, 42, 80, 16, 20, fill=color, line_=False)
        elif C == "quality":
            shp(MSO_SHAPE.STAR_5_POINT, 2, 4, 96, 92, fill=color, line_=False)
        elif C == "milestone":
            ln((30, 4), (30, 96), stroke * 1.3)
            poly([(30, 8), (78, 21), (30, 34)], closed=True, fill=color)
        elif C == "timeline":
            shp(MSO_SHAPE.ROUNDED_RECTANGLE, 4, 16, 92, 74, adj=0.15)
            ln((4, 44), (96, 44))
            ln((32, 4), (32, 22))
            ln((68, 4), (68, 22))
        elif C == "idea":
            shp(MSO_SHAPE.OVAL, 24, 2, 52, 54)
            ln((40, 66), (60, 66))
            ln((42, 76), (58, 76))
            ln((45, 86), (55, 86))
        elif C == "arrow-right":
            ln((4, 50), (74, 50), stroke * 1.4)
            poly([(68, 32), (96, 50), (68, 68)], closed=True, fill=color)
        elif C == "target":
            shp(MSO_SHAPE.OVAL, 0, 0, 100, 100)
            shp(MSO_SHAPE.OVAL, 22, 22, 56, 56)
            shp(MSO_SHAPE.OVAL, 42, 42, 16, 16, fill=color, line_=False)
        else:
            self.warnings.append(
                f"s{self.slide_no} {name}: unknown icon concept {concept!r} — omitted per the "
                f"vocabulary's rule (omit rather than guess)")

    def check_overlaps(self, placed):
        """Warn when shapes from DIFFERENT sections overlap substantially.

        Overlap within one section is usually deliberate — a header chip sits on its panel, a label
        sits over its own diagram. Overlap *across* sections almost never is: it means two zones
        were sized without reference to each other. That is exactly what happened on the first
        serpentine render, where nodes 27% wide spanned three-across into the neighbouring panel and
        drew straight over it. Nothing went off-canvas, so the bounds check stayed silent.
        """
        for i, (n1, s1, b1, u1) in enumerate(placed):
            for n2, s2, b2, u2 in placed[i + 1:]:
                if s1 == s2 or not s1 or not s2:
                    continue
                # A full-bleed background band is an UNDERLAY, not a competing zone: title text
                # sitting on its own navy field is the whole point of a bookend. Flagging it was a
                # false positive on the first real deck.
                if u1 or u2:
                    continue
                ox = min(b1[0] + b1[2], b2[0] + b2[2]) - max(b1[0], b2[0])
                oy = min(b1[1] + b1[3], b2[1] + b2[3]) - max(b1[1], b2[1])
                if ox <= 0.5 or oy <= 0.5:
                    continue
                area = ox * oy
                smaller = min(b1[2] * b1[3], b2[2] * b2[3]) or 1
                if area / smaller > 0.25:
                    self.warnings.append(
                        f"{n1} ({s1}) overlaps {n2} ({s2}) by {area / smaller:.0%} — "
                        f"different sections should not collide")

    def box(self, pct):
        x, y, w, h = pct
        return (Emu(int(self.prs.slide_width * x / 100)),
                Emu(int(self.prs.slide_height * y / 100)),
                Emu(int(self.prs.slide_width * w / 100)),
                Emu(int(self.prs.slide_height * h / 100)))

    def write_text(self, frame, spec, name, chrome=False):
        frame.word_wrap = spec.get("wrap", True)
        frame.vertical_anchor = ANCHOR.get(spec.get("v_align", "top"), MSO_ANCHOR.TOP)
        # Margins default to a chunky 0.1"/0.05" which visibly wastes space in tight panels.
        for attr, val in (("margin_left", 0.04), ("margin_right", 0.04),
                          ("margin_top", 0.02), ("margin_bottom", 0.02)):
            setattr(frame, attr, Emu(int(914400 * val)))
        para = frame.paragraphs[0]
        para.alignment = ALIGN.get(spec.get("align", "left"), PP_ALIGN.LEFT)
        for i, run_spec in enumerate(spec.get("runs") or []):
            run = para.add_run() if i or para.runs else para.add_run()
            run.text = str(run_spec.get("text", ""))
            f = run.font
            f.name = run_spec.get("font", self.body_font)
            pt = float(run_spec.get("size_pt", 12))
            # Page furniture is exempt. The floor exists so a reader can take in the ARGUMENT at
            # distance; footers, page numbers and nav labels are wayfinding you glance at, and
            # holding them to body size makes them shout. Content must never claim this exemption.
            # A run with no visible glyphs — a "\n" or spaces used as a vertical spacer — has
            # nothing to read, so the floor does not apply to it. Flagging those was a false
            # positive by the check's own purpose, and false positives are what teach an author
            # to skim past real ones.
            if pt < self.min_pt and run.text.strip() and not (chrome or spec.get("chrome")):
                self.warnings.append(
                    f"s{self.slide_no} {name}: {pt}pt is below the {self.min_pt}pt legibility floor "
                    f"(text: {run.text[:40]!r})")
            f.size = Pt(pt)
            f.bold = bool(run_spec.get("bold", False))
            f.italic = bool(run_spec.get("italic", False))
            if run_spec.get("color"):
                f.color.rgb = rgb(run_spec["color"])

    def style(self, shape, spec):
        if spec.get("fill"):
            shape.fill.solid()
            shape.fill.fore_color.rgb = rgb(spec["fill"])
        else:
            shape.fill.background()
        line = spec.get("line")
        if line:
            shape.line.color.rgb = rgb(line.get("color", "#000000"))
            shape.line.width = Pt(float(line.get("width_pt", 1)))
            apply_dash(shape.line._get_or_add_ln(), line.get("dash"))
        else:
            shape.line.fill.background()
        if hasattr(shape, "shadow"):
            shape.shadow.inherit = False

    def add_table(self, slide, spec, name):
        rows_in = spec["table"]["rows"]
        nrows, ncols = len(rows_in), len(rows_in[0])
        x, y, w, h = self.box(spec["xywh_pct"])
        gt = slide.shapes.add_table(nrows, ncols, x, y, w, h)
        gt.name = name
        table = gt.table
        # A new table inherits PowerPoint's default style, which paints its own blue row banding
        # over whatever palette the deck declared — the same silent-override class of bug as
        # per-series colour on a donut. Banding is opt-in here, and the corpus agrees: the ruled
        # table's zebra tint is recorded as optional and deck-owned, never an Office default.
        table.horz_banding = bool(spec["table"].get("banding", False))
        table.first_row = bool(spec["table"].get("header_row", True))
        # Strip the inherited table style outright. Suppressing its banding (above) was only half
        # the fix: the style also draws white cell borders, which slice a solid navy header band
        # into five detached chips and — worse — cut the zebra tint into per-column blocks. That
        # directly violates the ruled-comparison-table block's own visual rule, "row tint runs
        # across all option columns so the eye tracks a criterion horizontally". Borders are now
        # opt-in via `rules`, exactly as banding is.
        style_el = table._tbl.find(qn("a:tblPr"))
        if style_el is not None:
            sid = style_el.find(qn("a:tableStyleId"))
            if sid is not None:
                sid.text = spec["table"].get("table_style_id", TABLE_NO_STYLE)
        band_fill = spec["table"].get("body_fill")
        widths = spec["table"].get("col_widths_pct")
        if widths:
            for i, pct in enumerate(widths):
                table.columns[i].width = Emu(int(w * pct / 100))
        header_fill = spec["table"].get("header_fill")
        body_fs = float(spec["table"].get("body_size_pt", 11))
        head_fs = float(spec["table"].get("header_size_pt", 11))
        has_header = bool(spec["table"].get("header_row", True))
        # Vertical anchoring defaults to MIDDLE, not TOP. PowerPoint distributes the table's
        # height across rows, so a row is almost always taller than its one line of text; anchored
        # TOP, that surplus collects as a block of dead space *below* every line. It is invisible
        # on a white table and glaring the moment a fill is applied — a navy header row renders as
        # text pinned to the ceiling above an empty navy band, and zebra rows read as broken,
        # uneven row heights when the rows are in fact uniform. TOP remains available for cells
        # holding genuinely multi-line content, where ragged middles look worse.
        v_body = ANCHOR.get(spec["table"].get("v_align", "middle"), MSO_ANCHOR.MIDDLE)
        v_head = ANCHOR.get(spec["table"].get("header_v_align", "middle"), MSO_ANCHOR.MIDDLE)
        for r, row in enumerate(rows_in):
            is_head = has_header and r == 0
            for c, val in enumerate(row):
                cell = table.cell(r, c)
                cell.text = str(val)
                cell.vertical_anchor = v_head if is_head else v_body
                cell.margin_left = cell.margin_right = Emu(int(914400 * 0.06))
                cell.margin_top = cell.margin_bottom = Emu(int(914400 * 0.04))
                para = cell.text_frame.paragraphs[0]
                for run in para.runs:
                    run.font.size = Pt(head_fs if is_head else body_fs)
                    run.font.name = spec["table"].get("font", self.body_font)
                    run.font.bold = is_head or (c == 0 and spec["table"].get("bold_first_col"))
                    run.font.color.rgb = rgb(
                        spec["table"].get("header_text", "#FFFFFF") if is_head
                        else spec["table"].get("body_text", "#15202B"))
                # Work out this cell's fill *before* its borders, because the seam fix needs it.
                if is_head and header_fill:
                    fills = spec["table"].get("header_fills")
                    cell_fill = fills[c] if fills and c < len(fills) else header_fill
                elif not is_head:
                    tint = spec["table"].get("zebra_fill")
                    cell_fill = tint if (tint and r % 2 == 0) else (band_fill or "#FFFFFF")
                else:
                    cell_fill = None

                # Borders: explicit none everywhere, then `rules` on top. `horizontal` draws
                # between body rows (the corpus's ruled look); `vertical` between columns, which
                # the corpus uses far more sparingly.
                #
                # Seam fix: a filled cell also gets a hairline border in *its own fill colour*.
                # Removing the inherited style killed the white gridlines but left a one-pixel
                # lighter seam at every column boundary — measured at 300dpi as (76,108,136)
                # against a (18,60,98) band. That is not a drawn border, it is two adjacent
                # rectangles meeting on a fractional coordinate and each antialiasing against the
                # page. No border setting removes it; painting the boundary in the fill colour
                # covers it. Set `seam_fix: false` to see the raw geometry.
                edges = {e: None for e in "LRTB"}
                if cell_fill and spec["table"].get("seam_fix", True):
                    edges = {e: (cell_fill, 0.75) for e in "LRTB"}
                hr = spec["table"].get("rules", {}).get("horizontal")
                vr = spec["table"].get("rules", {}).get("vertical")
                # Apply each rule to *both* cells sharing the edge. Setting only the upper cell's
                # bottom let the lower cell's seam-fix border paint its own fill straight over the
                # rule — a dashed amber rule under a navy header simply vanished, because the body
                # cell below was drawing a white top edge on the same boundary.
                if hr:
                    rule = (hr.get("color", "#C7D2DC"), hr.get("width_pt", 0.75), hr.get("dash"))
                    if r < nrows - 1:
                        edges["B"] = rule
                    if r > 0:
                        edges["T"] = rule
                if vr:
                    rule = (vr.get("color", "#C7D2DC"), vr.get("width_pt", 0.75), vr.get("dash"))
                    if c < ncols - 1:
                        edges["R"] = rule
                    if c > 0:
                        edges["L"] = rule
                set_cell_borders(cell, edges)
                if is_head and header_fill:
                    fills = spec["table"].get("header_fills")
                    cell.fill.solid()
                    cell.fill.fore_color.rgb = rgb(
                        fills[c] if fills and c < len(fills) else header_fill)
                elif not is_head:
                    cell.fill.solid()
                    tint = spec["table"].get("zebra_fill")
                    if tint and r % 2 == 0:
                        cell.fill.fore_color.rgb = rgb(tint)
                    else:
                        cell.fill.fore_color.rgb = rgb(band_fill or "#FFFFFF")
        fs = min(body_fs, head_fs) if has_header else body_fs
        if fs < self.min_pt:
            self.warnings.append(f"{name}: table text {fs}pt is below the {self.min_pt}pt floor")

    def add_chart(self, slide, spec, name):
        c = spec["chart"]
        data = CategoryChartData()
        data.categories = c["categories"]
        for s in c["series"]:
            data.add_series(s["name"], s["values"])
        x, y, w, h = self.box(spec["xywh_pct"])
        gf = slide.shapes.add_chart(CHARTS[c["type"]], x, y, w, h, data)
        gf.name = name
        chart = gf.chart
        chart.has_title = False
        n_series = len(c["series"])
        chart.has_legend = n_series > 1
        if chart.has_legend:
            chart.legend.position = XL_LEGEND_POSITION.BOTTOM
            chart.legend.include_in_layout = False
            chart.legend.font.size = Pt(float(c.get("legend_pt", 11)))
        # Colour assignment differs by chart family and getting it wrong is silent: a donut built
        # with per-SERIES colour keeps Office's default blue/red/green and quietly discards the
        # deck's palette. Pie and doughnut have one series whose *points* are the categories, so
        # colour belongs per point.
        if c["type"] in ("pie", "donut"):
            colors = c.get("point_colors") or []
            for i, col in enumerate(colors):
                pt_fmt = chart.plots[0].series[0].points[i].format
                pt_fmt.fill.solid()
                pt_fmt.fill.fore_color.rgb = rgb(col)
        else:
            for i, s in enumerate(c["series"]):
                if s.get("color"):
                    chart.series[i].format.fill.solid()
                    chart.series[i].format.fill.fore_color.rgb = rgb(s["color"])
        # The corpus labels the marks, not the axes (59 records vs 9) — so labels on, and
        # for bar/line the value axis becomes redundant furniture.
        if c.get("value_labels", True):
            plot = chart.plots[0]
            plot.has_data_labels = True
            labels = plot.data_labels
            labels.show_value = True           # not implied by has_data_labels for every type
            labels.show_category_name = False
            labels.show_series_name = False
            labels.font.size = Pt(float(c.get("label_pt", 12)))
            labels.font.bold = bool(c.get("label_bold", False))
            if c.get("label_color"):
                labels.font.color.rgb = rgb(c["label_color"])
            labels.number_format = c.get("number_format", "0.0")
            labels.number_format_is_linked = False

        # The corpus strips chart furniture: 59 records put the value on the mark, only 9 carry an
        # axis title. Once every mark is labelled the value axis is redundant ink, so drop it —
        # unless the spec asks to keep it.
        if c["type"] not in ("pie", "donut"):
            if c.get("value_labels", True) and not c.get("keep_value_axis", False):
                chart.value_axis.visible = False
            chart.value_axis.has_major_gridlines = c.get("gridlines", False)
            chart.category_axis.tick_labels.font.size = Pt(float(c.get("axis_pt", 12)))
            chart.category_axis.format.line.color.rgb = rgb(c.get("axis_color", "#C7D2DC"))
        marks = len(c["categories"]) * n_series
        if c.get("value_labels", True) and marks > 12:
            self.warnings.append(
                f"{name}: {marks} labelled marks exceeds the 12-mark budget in "
                f"blk.chart-zone.001 — labels will be unreadable at slide scale")

    def pt_xy(self, x_pct, y_pct):
        return (Emu(int(self.prs.slide_width * x_pct / 100)),
                Emu(int(self.prs.slide_height * y_pct / 100)))

    def add_freeform(self, slide, spec, name):
        """Arbitrary polygon from percent points.

        `diagram-construction.md` prefers this over MSO_SHAPE.TRAPEZOID for funnel and pyramid
        tiers because the preset trapezoid's taper is controlled by one adjustment handle and
        cannot express a per-tier `taper_ratio`. Freeform gives exact control of all four corners,
        which is what a funnel narrowing across N tiers actually needs.
        """
        pts = spec["points_pct"]
        x0, y0 = self.pt_xy(*pts[0])
        fb = slide.shapes.build_freeform(x0, y0)
        fb.add_line_segments([self.pt_xy(*p) for p in pts[1:]],
                             close=spec.get("closed", True))
        shape = fb.convert_to_shape()
        shape.name = name
        self.style(shape, spec)
        return shape

    def add_line(self, slide, spec, name):
        """A connector: 2x2 axis cross-hairs, issue-tree links, timeline spines.

        `diagram-construction.md` calls for ELBOW connectors on the issue tree so branches leave
        the root orthogonally rather than as diagonals.
        """
        # Connectors are given as two points, not a box, so the xywh bounds check never saw them.
        # A feedback loop's closing return path ran to 100.2% and was silently clipped at the slide
        # edge with no warning at all — the circuit simply did not close.
        for label, pt in (("from", spec["from_pct"]), ("to", spec["to_pct"])):
            if not (-0.01 <= pt[0] <= 100.01) or not (-0.01 <= pt[1] <= 100.01):
                self.warnings.append(
                    f"s{self.slide_no} {name}: {label} point ({pt[0]:.1f}%, {pt[1]:.1f}%) is off-canvas")
        x1, y1 = self.pt_xy(spec["from_pct"][0], spec["from_pct"][1])
        x2, y2 = self.pt_xy(spec["to_pct"][0], spec["to_pct"][1])
        kind = MSO_CONNECTOR.ELBOW if spec.get("connector") == "elbow" else MSO_CONNECTOR.STRAIGHT
        conn = slide.shapes.add_connector(kind, x1, y1, x2, y2)
        conn.name = name
        line = spec.get("line") or {}
        conn.line.color.rgb = rgb(line.get("color", "#5C6B79"))
        conn.line.width = Pt(float(line.get("width_pt", 1.25)))
        # Connectors honour `dash` too. They did not until a family whose defining device is a
        # "dashed colour-matched connector line" rendered every one of them solid — the dash was
        # accepted in the JSON and silently dropped, the same failure class as the Office-default
        # overrides. Shapes got apply_dash; connectors were simply forgotten.
        apply_dash(conn.line._get_or_add_ln(), line.get("dash"))
        # Arrowheads are not exposed by python-pptx's line API, so the DrawingML is written
        # directly. `blk.process-flow-diagram.001` needs them: direction IS its content, and an
        # undirected node-link picture is a relationship map, not a process flow.
        arrow = spec.get("arrow")
        if arrow:
            ln = conn.line._get_or_add_ln()
            for tag, wanted in (("a:headEnd", arrow in ("start", "both")),
                                ("a:tailEnd", arrow in ("end", "both"))):
                if not wanted:
                    continue
                el = ln.makeelement(qn(tag), {"type": "triangle", "w": "med", "len": "med"})
                ln.append(el)
        return conn

    def build(self) -> Presentation:
        """Build every slide in the document.

        Accepts either a single-slide doc (`shapes` at the top level) or a deck
        (`slides: [{design_ref, shapes}, ...]`). Multi-slide support was added when the first real
        deck was generated — until then every test had been one slide at a time, which is exactly
        the case where "every slide came out looking the same" cannot be seen.
        """
        decks = self.doc.get("slides")
        if decks is None:
            decks = [{"shapes": self.doc.get("shapes", []),
                      "design_ref": self.doc.get("design_ref", {})}]
        families = []
        for i, sl in enumerate(decks, 1):
            self.slide_no = i
            families.append((i, (sl.get("design_ref") or {}).get("spec_id"),
                             (sl.get("design_ref") or {}).get("purpose")))
            self.build_slide(sl.get("shapes", []))
        self.check_family_variety(families)
        self.check_palette_drift(decks)
        self.check_stroke_drift(decks)
        self.check_anchor_coverage(decks)
        return self.prs

    def check_family_variety(self, families):
        """Flag the 'one uniform template for every slide' failure the generate skill forbids.

        A repeated family is only a defect when the slides' *purposes* differ — a deck may
        legitimately reuse one family across, say, two appendix pages.
        """
        seen: dict[str, list] = {}
        for n, spec, purpose in families:
            if spec:
                seen.setdefault(spec, []).append((n, purpose))
        for spec, uses in seen.items():
            purposes = {p for _, p in uses if p}
            if len(uses) > 1 and len(purposes) > 1:
                nums = ", ".join(str(n) for n, _ in uses)
                self.warnings.append(
                    f"family {spec} reused on slides {nums} with differing purposes "
                    f"({'; '.join(sorted(purposes))}) — check this is not the uniform-template "
                    f"anti-pattern")

    def check_anchor_coverage(self, decks):
        """Require one colour that appears on every slide — the corpus's clearest polish signal.

        Derived from the 89-deck corpus by correlating each deck's `consistency_score` against the
        page-coverage of its most-persistent colour role (`shared-tokens/colors.md`, "anchor
        colour"). Across 77 scored decks the correlation is +0.48, and it survives every
        confound cut: +0.40 excluding Asian-Paints/Canvas, +0.55 excluding test1-9, +0.49
        excluding both, +0.43 with each multi-deck team collapsed to one voice. High-consistency
        decks carry their anchor on 98-99% of pages; fragmented ones on 77-87%.

        **The two null results are what make this worth checking.** Colour *count* does not
        predict consistency (4.6 roles in high decks vs 4.2 in low), and neither does mean
        coverage across all roles (0.60 vs 0.59). So "use fewer colours" and "apply the whole
        palette everywhere" are both unsupported by this corpus. What separates a deck that reads
        as one artefact from one that reads as three is a single unbroken spine — and that is
        exactly the property a slide-at-a-time generator loses, because no single slide can
        show it.
        """
        if len(decks) < 3:
            return                       # a spine is not a meaningful idea on one or two slides
        per_slide = []
        for i, sl in enumerate(decks, 1):
            found = set()

            def collect(node):
                if isinstance(node, dict):
                    vals = node.values()
                elif isinstance(node, list):
                    vals = node
                elif isinstance(node, str):
                    if len(node) == 7 and node.startswith("#"):
                        try:
                            int(node[1:], 16)
                            found.add(node.upper())
                        except ValueError:
                            pass
                    return
                else:
                    return
                for v in vals:
                    collect(v)
            collect(sl)
            per_slide.append(found)
        n = len(per_slide)
        tally: dict[str, int] = {}
        for s in per_slide:
            for c in s:
                # White/black are page background and default text, not a deck spine.
                if c not in ("#FFFFFF", "#FEFEFE", "#000000"):
                    tally[c] = tally.get(c, 0) + 1
        if not tally:
            return
        best, hits = max(tally.items(), key=lambda kv: kv[1])
        coverage = hits / n
        # Threshold sits between the corpus cohorts (low 0.77-0.87, high 0.98-0.99). Measured as
        # a *ratio*, not as "does some colour appear everywhere": a themed six-slide deck has
        # seven universal colours, so a binary test can never fire and would measure nothing.
        if coverage >= 0.90:
            return
        missing = [str(i) for i, s in enumerate(per_slide, 1) if best not in s]
        self.warnings.append(
            f"anchor: the deck's most persistent colour {best} reaches only {hits}/{n} slides "
            f"({coverage:.0%}) — absent from slide {','.join(missing)}. Corpus decks that read as "
            f"one artefact carry an anchor on 98-99% of pages; fragmented ones 77-87% (n=77, "
            f"corr +0.48, robust to team and sponsor confounds — see shared-tokens/colors.md). "
            f"Colour *count* is not the issue; an unbroken spine is.")

    def check_stroke_drift(self, decks):
        """Flag one border colour drawn at several weights across a deck.

        Same family as palette drift, and deliberately quieter about it. A 1.0 vs 1.25pt rule in
        the same hue is suspicious — nobody picks a 25% weight change for one panel among six —
        but it is *not* the open-and-shut case a 1/765 colour difference is, because weight
        legitimately encodes hierarchy: a 2pt callout border beside a 1pt panel border is good
        design, not drift. So this reports only when one colour carries several weights, never
        when several colours differ in weight, and it names the majority so the fix is obvious.
        """
        by_colour: dict[str, dict] = {}

        def collect(node, sl):
            if isinstance(node, dict):
                ln = node.get("line")
                if isinstance(ln, dict) and ln.get("color"):
                    key = str(ln["color"]).upper()
                    w = round(float(ln.get("width_pt", 1)), 2)
                    by_colour.setdefault(key, {}).setdefault(w, set()).add(sl)
                for v in node.values():
                    collect(v, sl)
            elif isinstance(node, list):
                for v in node:
                    collect(v, sl)

        for i, sl in enumerate(decks, 1):
            collect(sl, i)
        for colour, weights in sorted(by_colour.items()):
            if len(weights) < 2:
                continue
            ranked = sorted(weights.items(), key=lambda kv: (-len(kv[1]), kv[0]))
            (maj, maj_sl), rest = ranked[0], ranked[1:]
            detail = "; ".join(
                f"{w}pt on slide {','.join(str(s) for s in sorted(sl))}" for w, sl in rest)
            self.warnings.append(
                f"stroke: {colour} is drawn at {len(weights)} different weights — {maj}pt on "
                f"{len(maj_sl)} slide(s), then {detail}. If they are the same role, pick one; if "
                f"the weight is carrying hierarchy, it is fine.")

    def check_palette_drift(self, decks):
        """Flag colours that are *nearly* the same across a deck — the mirror of family variety.

        `check_family_variety` catches too much sameness (one template on every slide). This
        catches too little consistency, which is the harder defect to see: a deck's navy rendered
        as `#123D63` on five slides and `#1B3A5C` on the sixth, its body grey as `#5C6B79` and
        `#5D6B78`, its ink as `#15202B` and `#16202B`. Nobody *chooses* a one-unit colour
        difference — that is a model transcribing hex by hand, one slide at a time, with nothing
        holding the palette. Individually invisible; across a deck it is why an otherwise correct
        set of slides feels subtly unfinished.

        Reported as review items, not errors, in the same spirit as `check_text_fits`: distinct
        tints can be legitimate (a blue panel and a green panel differ by little in RGB but a lot
        in meaning). The distance is printed so the judgement is the reader's. A pair 3 units apart
        is drift; 19 apart may be intent.

        The real fix is `theme.palette` + `@token` references, which makes drift unrepresentable.
        This check exists to find decks written before that, and to catch hand-edited hex after.
        """
        seen: dict[str, set] = {}

        def collect(node, sl):
            if isinstance(node, dict):
                vals = node.values()
            elif isinstance(node, list):
                vals = node
            elif isinstance(node, str):
                if len(node) == 7 and node.startswith("#"):
                    try:
                        int(node[1:], 16)
                        seen.setdefault(node.upper(), set()).add(sl)
                    except ValueError:
                        pass
                return
            else:
                return
            for v in vals:
                collect(v, sl)

        for i, sl in enumerate(decks, 1):
            collect(sl, i)
        if len(seen) < 2:
            return
        tol = 20

        def dist(a, b):
            return sum(abs(int(a[i:i + 2], 16) - int(b[i:i + 2], 16)) for i in (1, 3, 5))

        cols = sorted(seen)
        pairs = []
        for i, a in enumerate(cols):
            for b in cols[i + 1:]:
                d = dist(a, b)
                if 0 < d <= tol:
                    # Rank outliers above near-misses. Sorting by distance alone buries the most
                    # consequential case: a deck's primary navy on five slides against a different
                    # navy on the sixth sits 19 units apart and would fall off the end of the list,
                    # while a pair of deliberately distinct panel tints 8 units apart leads it. The
                    # majority-vs-one shape of the evidence matters more than the numeric gap.
                    # Disjointness is what separates an outlier from a deliberate accent. Two
                    # tints that both appear *on the same slide* coexist on purpose — a blue panel
                    # beside a green one differs by little in RGB and a lot in meaning. Only when
                    # the minority spelling appears on slides that never use the majority one is
                    # it a substitution rather than a companion.
                    na, nb = len(seen[a]), len(seen[b])
                    disjoint = not (seen[a] & seen[b])
                    outlier = disjoint and ((na >= 3 and nb == 1) or (nb >= 3 and na == 1))
                    pairs.append(((0 if outlier else 1), d, a, b))
        cap = 15
        for rank, d, a, b in sorted(pairs)[:cap]:
            sa = ",".join(str(x) for x in sorted(seen[a]))
            sb = ",".join(str(x) for x in sorted(seen[b]))
            if rank == 0:
                lead, tail = ("one slide is off-palette: ",
                              " — the majority spelling is almost certainly the intended one")
            else:
                lead, tail = ("", " — almost certainly transcription drift" if d <= 5 else "")
            self.warnings.append(
                f"palette: {lead}{a} (slide {sa}) and {b} (slide {sb}) differ by only "
                f"{d}/765{tail}. If they mean the same thing, declare one `theme.palette` token "
                f"and use it.")
        if len(pairs) > cap:
            self.warnings.append(
                f"palette: {len(pairs) - cap} further near-duplicate pair(s) not shown.")
        if self.palette:
            named = {v.upper() for v in self.palette.values()}
            stray = [c for c in cols if c not in named]
            if stray:
                self.warnings.append(
                    f"palette: {len(stray)} literal colour(s) bypass the declared theme "
                    f"({', '.join(stray[:6])}{'…' if len(stray) > 6 else ''}) — a theme that only "
                    f"some shapes honour cannot hold a deck together.")

    def build_slide(self, shapes_in) -> None:
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        placed: list[tuple] = []
        for spec in shapes_in:
            name = spec.get("name") or spec.get("meta", {}).get("section_id", "shape")
            kind = spec["shape_type"]
            if kind == "table":
                self.add_table(slide, spec, name)
                continue
            if kind == "chart":
                self.add_chart(slide, spec, name)
                continue
            if kind == "freeform":
                shape = self.add_freeform(slide, spec, name)
                if spec.get("text"):
                    self.write_text(shape.text_frame, spec["text"], name, spec.get("chrome", False))
                continue
            if kind == "line":
                self.add_line(slide, spec, name)
                continue
            if kind == "icon":
                self.check_bounds(
                    self.rotated_box(spec["xywh_pct"], spec.get("rotation")), name)
                self.add_icon(slide, spec, name)
                continue
            box = self.rotated_box(spec["xywh_pct"], spec.get("rotation"))
            self.check_bounds(box, name)
            self.check_text_fits(spec, name)
            placed.append((name, (spec.get("meta") or {}).get("section_id"), box,
                           bool(spec.get("underlay"))))
            x, y, w, h = self.box(spec["xywh_pct"])
            if kind == "textbox":
                shape = slide.shapes.add_textbox(x, y, w, h)
                if spec.get("fill"):
                    shape.fill.solid()
                    shape.fill.fore_color.rgb = rgb(spec["fill"])
            elif kind in SHAPES:
                shape = slide.shapes.add_shape(SHAPES[kind], x, y, w, h)
                self.style(shape, spec)
                # `adjusts` sets several handles: BLOCK_ARC needs all three
                # ([start_angle_deg, end_angle_deg, ring_thickness]) to become a flywheel segment.
                if spec.get("adjusts") and shape.adjustments:
                    for i, val in enumerate(spec["adjusts"][:len(shape.adjustments)]):
                        shape.adjustments[i] = float(val)
                elif spec.get("adjust") is not None and shape.adjustments:
                    shape.adjustments[0] = float(spec["adjust"])
            else:
                self.warnings.append(f"{name}: unsupported shape_type {kind!r} — skipped")
                continue
            shape.name = name
            if spec.get("rotation") is not None:
                shape.rotation = float(spec["rotation"])
            if spec.get("text"):
                self.write_text(shape.text_frame, spec["text"], name, spec.get("chrome", False))
        self.check_overlaps(placed)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("-o", "--out")
    ap.add_argument("--min-pt", type=float, default=12.0,
                    help="legibility floor; text below this is reported")
    args = ap.parse_args()

    src = Path(args.source)
    doc = json.loads(src.read_text(encoding="utf-8"))
    b = Builder(doc, args.min_pt)
    prs = b.build()
    out = Path(args.out) if args.out else src.with_suffix("").with_suffix(".pptx")
    prs.save(str(out))

    # Warnings quote slide text, and slide text contains arrows, rupee signs and dashes. On a
    # Windows cp1252 console that crashes the CLI *after* a successful build — the deck is on disk
    # and the run looks like a failure. Report through a codec-safe writer instead.
    def say(msg):
        enc = getattr(sys.stdout, "encoding", None) or "utf-8"
        sys.stdout.write(str(msg).encode(enc, "replace").decode(enc) + "\n")

    ref = doc.get("design_ref", {})
    print = say  # noqa: A001 - deliberate shadow for the rest of this function
    print(f"wrote {out}")
    sl = doc.get("slides")
    if sl:
        n = sum(len(x.get("shapes", [])) for x in sl)
        print(f"  {len(sl)} slides, {n} shapes  ({ref.get('deck', 'deck')})")
        for i, x in enumerate(sl, 1):
            d = x.get("design_ref") or {}
            print(f"    s{i:<2} {d.get('spec_id', '(composed)')}")
    else:
        print(f"  spec: {ref.get('spec_id', '(none)')}  shapes: {len(doc.get('shapes', []))}")
    if b.warnings:
        print(f"  {len(b.warnings)} warning(s):")
        for w in b.warnings:
            print(f"    - {w}")
    else:
        print(f"  no warnings (legibility floor {args.min_pt}pt)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
