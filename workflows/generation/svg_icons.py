"""SVG → freeform: turn the bundled icon sets into native, editable PowerPoint shapes.

The icon sets in `design-library/assets/icons/` (Feather, Tabler, Phosphor — all MIT) are
stroke-based flat-line icons, exactly the register the corpus uses (`tok.iconography`: stock
line packs, 53 of 87 decks). This module parses their SVGs into sampled polylines that
`build_pptx.py` emits as freeforms — stroked subpaths become open freeforms with line colour,
filled subpaths become closed filled freeforms. Nothing is rasterised (NFR-6), and every icon
recolours to the deck's accent by changing one hex.

Why sampling rather than true béziers: python-pptx's FreeformBuilder only takes line segments.
At icon sizes (~0.4in) a curve sampled at 10-12 points is visually indistinguishable from the
true path, and the result stays a plain editable shape in PowerPoint.

Supported: path (M L H V C S Q T A Z, absolute and relative), circle, ellipse, rect, line,
polyline, polygon. Elements with no visible paint (Phosphor's `<rect fill="none"/>` canvas
placeholder) are skipped. `transform` attributes are not supported — none of the three bundled
sets use them; a file that does will render wrong, so a warning is returned rather than silence.
"""
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

_NUM = re.compile(r"[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?")
_CMD = re.compile(r"([MmLlHhVvCcSsQqTtAaZz])")

CURVE_STEPS = 10
ARC_STEP_DEG = 12


def _tokens(d):
    out = []
    for part in _CMD.split(d):
        part = part.strip()
        if not part:
            continue
        if _CMD.fullmatch(part):
            out.append(part)
        else:
            out.extend(float(m.group(0)) for m in _NUM.finditer(part))
    return out


def _sample_cubic(p0, c1, c2, p1):
    pts = []
    for i in range(1, CURVE_STEPS + 1):
        t = i / CURVE_STEPS
        mt = 1 - t
        pts.append((mt**3 * p0[0] + 3 * mt**2 * t * c1[0] + 3 * mt * t**2 * c2[0] + t**3 * p1[0],
                    mt**3 * p0[1] + 3 * mt**2 * t * c1[1] + 3 * mt * t**2 * c2[1] + t**3 * p1[1]))
    return pts


def _sample_quad(p0, c, p1):
    pts = []
    for i in range(1, CURVE_STEPS + 1):
        t = i / CURVE_STEPS
        mt = 1 - t
        pts.append((mt**2 * p0[0] + 2 * mt * t * c[0] + t**2 * p1[0],
                    mt**2 * p0[1] + 2 * mt * t * c[1] + t**2 * p1[1]))
    return pts


def _sample_arc(p0, rx, ry, phi_deg, large, sweep, p1):
    """SVG endpoint arc -> sampled points (W3C F.6.5 endpoint-to-center conversion)."""
    if rx == 0 or ry == 0 or p0 == p1:
        return [p1]
    phi = math.radians(phi_deg)
    cosp, sinp = math.cos(phi), math.sin(phi)
    dx, dy = (p0[0] - p1[0]) / 2, (p0[1] - p1[1]) / 2
    x1p = cosp * dx + sinp * dy
    y1p = -sinp * dx + cosp * dy
    rx, ry = abs(rx), abs(ry)
    lam = x1p**2 / rx**2 + y1p**2 / ry**2
    if lam > 1:
        s = math.sqrt(lam)
        rx, ry = rx * s, ry * s
    num = rx**2 * ry**2 - rx**2 * y1p**2 - ry**2 * x1p**2
    den = rx**2 * y1p**2 + ry**2 * x1p**2
    coef = math.sqrt(max(num / den, 0)) * (-1 if large == sweep else 1)
    cxp, cyp = coef * rx * y1p / ry, -coef * ry * x1p / rx
    cx = cosp * cxp - sinp * cyp + (p0[0] + p1[0]) / 2
    cy = sinp * cxp + cosp * cyp + (p0[1] + p1[1]) / 2

    def ang(ux, uy, vx, vy):
        d = math.hypot(ux, uy) * math.hypot(vx, vy)
        a = math.acos(max(-1, min(1, (ux * vx + uy * vy) / d)))
        return -a if ux * vy - uy * vx < 0 else a

    th1 = ang(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry)
    dth = ang((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry)
    if not sweep and dth > 0:
        dth -= 2 * math.pi
    elif sweep and dth < 0:
        dth += 2 * math.pi
    steps = max(2, int(abs(math.degrees(dth)) / ARC_STEP_DEG))
    pts = []
    for i in range(1, steps + 1):
        th = th1 + dth * i / steps
        px = cx + rx * math.cos(th) * cosp - ry * math.sin(th) * sinp
        py = cy + rx * math.cos(th) * sinp + ry * math.sin(th) * cosp
        pts.append((px, py))
    return pts


def _parse_path(d):
    """Path data -> list of (points, closed) subpaths in user units."""
    toks = _tokens(d)
    subs, pts = [], []
    cur = start = (0.0, 0.0)
    prev_c = prev_q = None
    i, cmd = 0, None
    while i < len(toks):
        if isinstance(toks[i], str):
            cmd = toks[i]
            i += 1
            if cmd in "Zz":
                if pts:
                    subs.append((pts, True))
                cur, pts = start, []
                continue
        rel = cmd.islower()
        C = cmd.upper()

        def pt(ix):
            x, y = toks[ix], toks[ix + 1]
            return (cur[0] + x, cur[1] + y) if rel else (x, y)

        if C == "M":
            cur = pt(i); i += 2
            if pts:
                subs.append((pts, False))
            pts = [cur]
            start = cur
            cmd = "l" if rel else "L"
        elif C == "L":
            cur = pt(i); i += 2
            pts.append(cur)
        elif C == "H":
            x = toks[i]; i += 1
            cur = (cur[0] + x if rel else x, cur[1])
            pts.append(cur)
        elif C == "V":
            y = toks[i]; i += 1
            cur = (cur[0], cur[1] + y if rel else y)
            pts.append(cur)
        elif C == "C":
            c1, c2, p1 = pt(i), pt(i + 2), pt(i + 4); i += 6
            pts.extend(_sample_cubic(cur, c1, c2, p1))
            prev_c, cur = c2, p1
            i2 = None
        elif C == "S":
            c2, p1 = pt(i), pt(i + 2); i += 4
            c1 = (2 * cur[0] - prev_c[0], 2 * cur[1] - prev_c[1]) if prev_c else cur
            pts.extend(_sample_cubic(cur, c1, c2, p1))
            prev_c, cur = c2, p1
        elif C == "Q":
            c, p1 = pt(i), pt(i + 2); i += 4
            pts.extend(_sample_quad(cur, c, p1))
            prev_q, cur = c, p1
        elif C == "T":
            p1 = pt(i); i += 2
            c = (2 * cur[0] - prev_q[0], 2 * cur[1] - prev_q[1]) if prev_q else cur
            pts.extend(_sample_quad(cur, c, p1))
            prev_q, cur = c, p1
        elif C == "A":
            rx, ry, rot, la, sw = toks[i], toks[i + 1], toks[i + 2], toks[i + 3], toks[i + 4]
            p1 = pt(i + 5); i += 7
            pts.extend(_sample_arc(cur, rx, ry, rot, bool(la), bool(sw), p1))
            cur = p1
        else:
            break
        if C not in ("C", "S"):
            prev_c = None
        if C not in ("Q", "T"):
            prev_q = None
    if pts:
        subs.append((pts, False))
    return subs


def _circle_pts(cx, cy, rx, ry, n=24):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n))
            for i in range(n)]


def parse_svg_icon(path: Path):
    """Parse one icon file -> {"subpaths": [...], "warnings": [...]}.

    Each subpath: {"pts": [(x, y) normalised 0..1], "closed": bool, "mode": "stroke"|"fill",
    "sw": stroke width as a fraction of the viewBox}. Root-level presentation attributes are
    inherited (Feather sets stroke on <svg>); element attributes override.
    """
    text = path.read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)         # Tabler ships XML comments
    text = re.sub(r'\sxmlns="[^"]+"', "", text, count=1)       # drop default ns for findall
    root = ET.fromstring(text)
    vb = root.get("viewBox")
    if vb:
        minx, miny, vw, vh = (float(v) for v in vb.replace(",", " ").split())
    else:
        minx = miny = 0.0
        vw = float(root.get("width", 24))
        vh = float(root.get("height", 24))

    inh = {"stroke": root.get("stroke", "none"), "fill": root.get("fill", "black"),
           "sw": float(root.get("stroke-width", 1))}
    out, warns = [], []

    def norm(pts):
        return [((px - minx) / vw, (py - miny) / vh) for px, py in pts]

    def visible(el):
        stroke = el.get("stroke", inh["stroke"])
        fill = el.get("fill", inh["fill"])
        return stroke != "none" or fill != "none"

    def mode_of(el):
        stroke = el.get("stroke", inh["stroke"])
        fill = el.get("fill", inh["fill"])
        return "stroke" if fill == "none" and stroke != "none" else "fill"

    for el in root.iter():
        tag = el.tag.split("}")[-1]
        if el.get("transform"):
            warns.append(f"{path.name}: transform attribute unsupported — icon may render wrong")
        if tag not in ("path", "circle", "ellipse", "rect", "line", "polyline", "polygon"):
            continue
        if not visible(el):
            continue
        sw = float(el.get("stroke-width", inh["sw"])) / vw
        mode = mode_of(el)
        opacity = float(el.get("opacity", el.get("fill-opacity", 1)))
        if tag == "path":
            for pts, closed in _parse_path(el.get("d", "")):
                if len(pts) >= 2:
                    out.append({"pts": norm(pts), "closed": closed, "mode": mode, "sw": sw, "opacity": opacity})
        elif tag in ("circle", "ellipse"):
            cx, cy = float(el.get("cx", 0)), float(el.get("cy", 0))
            r = float(el.get("r", 0))
            rx = float(el.get("rx", r)); ry = float(el.get("ry", r))
            out.append({"pts": norm(_circle_pts(cx, cy, rx, ry)), "closed": True,
                        "mode": mode, "sw": sw, "opacity": opacity})
        elif tag == "rect":
            rx0, ry0 = float(el.get("x", 0)), float(el.get("y", 0))
            rw, rh = float(el.get("width", 0)), float(el.get("height", 0))
            out.append({"pts": norm([(rx0, ry0), (rx0 + rw, ry0), (rx0 + rw, ry0 + rh),
                                     (rx0, ry0 + rh)]), "closed": True, "mode": mode, "sw": sw, "opacity": opacity})
        elif tag == "line":
            out.append({"pts": norm([(float(el.get("x1", 0)), float(el.get("y1", 0))),
                                     (float(el.get("x2", 0)), float(el.get("y2", 0)))]),
                        "closed": False, "mode": "stroke", "sw": sw, "opacity": opacity})
        elif tag in ("polyline", "polygon"):
            nums = [float(m.group(0)) for m in _NUM.finditer(el.get("points", ""))]
            pts = list(zip(nums[::2], nums[1::2]))
            if len(pts) >= 2:
                out.append({"pts": norm(pts), "closed": tag == "polygon", "mode": mode, "sw": sw, "opacity": opacity})
    return {"subpaths": out, "warnings": warns}
