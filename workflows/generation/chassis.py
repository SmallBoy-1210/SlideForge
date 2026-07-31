"""Device renderers driven by a family's declared chassis, not by module constants.

**The problem this exists to solve.** The first delivered deck retrieved twelve distinct families
across twelve slides and rendered them as one look, because its generator defined `card()` to draw
a roundrect with a fixed neutral fill and a fixed border — constants copied from the previous
deck. Conformance testing put a number on it: three of twelve slides drew *none* of a device their
family is named for. A `chevron-nav` slide with no chevron; a `pink-border` slide with no pink.
Retrieval was choosing variety and the renderer was erasing it.

**The fix is to make the devices data.** A chassis is a dict describing how one family's structural
devices are drawn — frame weight and colour, nav tab count and fills, pill shape, connector dash,
container style. Every function here takes that dict. Swap the chassis, and identical content draws
as a different family. Nothing here has a house default that survives being copied to the next
deck, because there are no drawing constants to copy.

**Authoring a chassis is a reading act, not an inference act.** `starter_chassis()` pre-fills what
can be read mechanically from a family's slug and returns the rest as explicit `None`s for the
author to fill from `visual_summary` and `replication_rules`. It never guesses a value and calls it
derived — an invented device is worse than an absent one, because conformance will happily pass it.

Verify with `conformance.py`, which tests the built deck against the same family's traits.
"""
import re
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
FAMILIES = REPO / "design-library" / "families"

# Devices a slug token implies. Used only to pre-fill a starter chassis for a human/model to
# complete — never to assert that a family has a device it never declared.
SLUG_DEVICE = {
    "pill": "pill", "chevron": "chevron_strip", "dashed": "container",
    "outline": "container", "border": "frame", "nav": "nav_strip",
    "banner": "banner", "rule": "rule", "ruled": "rule",
}


def starter_chassis(spec_id):
    """Read a family spec -> a partially filled chassis + the prose the author must still read.

    Returns (chassis, todo) where `todo` names devices the slug implies but whose parameters only
    the prose can supply. Fill them before generating; a `None` left in place will draw nothing.
    """
    hits = [p for p in FAMILIES.glob("*.md")
            if f"spec_id: {spec_id}" in p.read_text(encoding="utf-8", errors="replace")]
    if not hits:
        raise SystemExit(f"no family spec for {spec_id}")
    text = hits[0].read_text(encoding="utf-8", errors="replace")
    fm = yaml.safe_load(re.match(r"^---\n(.*?)\n---", text, re.S).group(1))
    tokens = [t for t in re.split(r"[-_]", str(fm.get("design_family", "")).lower()) if t]
    wanted = {SLUG_DEVICE[t] for t in tokens if t in SLUG_DEVICE}
    ch = {"_spec_id": spec_id, "_family": fm.get("design_family"),
          "_confidence": fm.get("confidence"), "_status": fm.get("status")}
    for d in wanted:
        ch[d] = None
    return ch, {
        "devices_to_define": sorted(wanted),
        "read_these": {"visual_summary": fm.get("visual_summary"),
                       "replication_rules": fm.get("replication_rules"),
                       "token_overrides": fm.get("token_overrides")},
    }


def _need(ch, key):
    if not ch.get(key):
        raise ValueError(
            f"chassis has no '{key}' device defined for {ch.get('_family')!r}. Read the family's "
            f"replication_rules and fill it — drawing a house default here is the exact failure "
            f"this module exists to prevent.")
    return ch[key]


# ── devices ──────────────────────────────────────────────────────────────────────────────────
def frame(ch, sec="sec-frame"):
    """Outer border frame. `underlay` so the cross-section overlap check ignores it."""
    f = _need(ch, "frame")
    return [{"shape_type": "rect", "name": f"{sec}/border",
             "xywh_pct": f.get("inset_box", [0.8, 0.8, 98.4, 98.4]),
             "line": {"color": f["color"], "width_pt": f.get("width_pt", 6.0)},
             "underlay": True, "meta": {"section_id": sec, "device": "frame"}}]


def nav_strip(ch, labels, active, y=3.4, sec="sec-nav-tabs"):
    """Tabbed wayfinding strip, active tab distinguished by fill."""
    n = _need(ch, "nav_strip")
    count = n.get("tabs", len(labels))
    w = (n.get("span", 91.6) - (count - 1) * 0.35) / count
    out = []
    for i in range(count):
        out.append({"shape_type": "rect", "name": f"{sec}/t{i+1}",
                    "xywh_pct": [n.get("x", 4.2) + i * (w + 0.35), y, w, n.get("h", 4.2)],
                    "fill": n["active_fill"] if i == active else n["fill"],
                    "text": {"align": "center", "v_align": "middle", "runs": [
                        {"text": labels[i] if i < len(labels) else f"{i+1:02d}",
                         "size_pt": n.get("size_pt", 12), "bold": i == active,
                         "color": n.get("text", "#FFFFFF")}]},
                    "chrome": True, "meta": {"section_id": sec, "device": "nav_strip"}})
    return out


def chevron_strip(ch, labels, active, y=3.4, sec="sec-nav-tabs"):
    """Phase/nav chevrons — directional wayfinding, distinct from square tabs."""
    c = _need(ch, "chevron_strip")
    n = len(labels)
    w = (c.get("span", 91.6) + (n - 1) * c.get("overlap", 1.1)) / n
    out = []
    for i, lab in enumerate(labels):
        out.append({"shape_type": "chevron", "name": f"{sec}/c{i+1}",
                    "xywh_pct": [c.get("x", 4.2) + i * (w - c.get("overlap", 1.1)), y, w,
                                 c.get("h", 4.6)],
                    "fill": c["active_fill"] if i == active else c["fill"],
                    "text": {"align": "center", "v_align": "middle", "runs": [
                        {"text": lab, "size_pt": c.get("size_pt", 12), "bold": i == active,
                         "color": c.get("text", "#FFFFFF")}]},
                    "chrome": True, "meta": {"section_id": sec, "device": "chevron_strip"}})
    return out


def banner(ch, text, box, sec="sec-key-message"):
    """Full-width key-message banner — the claim, immediately below the nav strip."""
    b = _need(ch, "banner")
    return [{"shape_type": "rect", "name": f"{sec}/banner", "xywh_pct": box, "fill": b["fill"],
             "line": ({"color": b["line"], "width_pt": b.get("line_pt", 1.2)}
                      if b.get("line") else None),
             "text": {"align": b.get("align", "left"), "v_align": "middle", "wrap": True,
                      "runs": [{"text": "  " + text, "size_pt": b.get("size_pt", 14),
                                "bold": True, "color": b.get("text", "#FFFFFF")}]},
             "meta": {"section_id": sec, "device": "banner"}}]


def pill_header(ch, name, box, label, color, sec):
    """Zone header. `shape` carries the family's own geometry — pentagon/chevron have the
    arrow tail several families describe; roundrect is the plain pill."""
    p = _need(ch, "pill")
    return [{"shape_type": p.get("shape", "roundrect"), "name": name, "xywh_pct": box,
             "fill": color,
             "text": {"align": "left", "v_align": "middle", "runs": [
                 {"text": "  " + label, "size_pt": p.get("size_pt", 12), "bold": True,
                  "color": p.get("text", "#FFFFFF")}]},
             "meta": {"section_id": sec, "block": "blk.section-header-chip.001", "device": "pill"}}]


def connector(ch, name, frm, to, color, sec):
    """Zone spine / link. Dash comes from the chassis; solid is a deliberate value, not a default."""
    c = _need(ch, "connector")
    return [{"shape_type": "line", "name": name, "from_pct": frm, "to_pct": to,
             "line": {"color": color, "width_pt": c.get("width_pt", 1.5), "dash": c.get("dash")},
             "meta": {"section_id": sec, "device": "connector"}}]


def container(ch, name, box, runs, color, sec, block="blk.insight-card.001"):
    """Content container in the family's own idiom — dashed outline, solid card, or plain rule box.

    The `dashed-outline-persona-dashboard` family's entire identity is that its containers are
    *unfilled with a dashed outline* rather than filled cards, so `fill` defaults to absent.
    """
    c = _need(ch, "container")
    s = {"shape_type": c.get("shape", "roundrect"), "name": name, "xywh_pct": box,
         "line": {"color": c.get("line_color") or color, "width_pt": c.get("line_pt", 1.2),
                  "dash": c.get("dash")},
         "text": {"align": "left", "v_align": "top", "wrap": True, "runs": runs},
         "meta": {"section_id": sec, "block": block, "device": "container"}}
    if c.get("fill"):
        s["fill"] = c["fill"]
    return [s]


def rail(ch, name, box, label, color, sec):
    """Edge-hugging colour rail carrying rotated category text — a per-band wayfinding device.

    `rotation` is -90 so the label reads bottom-to-top, the orientation the source decks use.
    The rail is a *band label*, not decoration: its colour is what distinguishes one content band
    from the next, so each band gets its own.
    """
    r = _need(ch, "rail")
    return [{"shape_type": "rect", "name": name, "xywh_pct": box, "fill": color,
             "rotation": 0,
             "meta": {"section_id": sec, "device": "rail"}},
            {"shape_type": "textbox", "name": name + "/label",
             "xywh_pct": [box[0] + box[2] / 2 - box[3] / 2, box[1] + box[3] / 2 - box[2] / 2,
                          box[3], box[2]],
             "rotation": -90,
             "text": {"align": "center", "v_align": "middle", "runs": [
                 {"text": label, "size_pt": r.get("size_pt", 12), "bold": True,
                  "color": r.get("text", "#FFFFFF")}]},
             "chrome": True, "meta": {"section_id": sec, "device": "rail"}}]


def chip_strip(ch, labels, y, sec, colors=None):
    """Preview chips in a bottom strip — one per idea the deck goes on to pitch."""
    c = _need(ch, "chip_strip")
    n = len(labels)
    w = (c.get("span", 91.6) - (n - 1) * 1.0) / n
    out = []
    for i, lab in enumerate(labels):
        out.append({"shape_type": c.get("shape", "roundrect"), "name": f"{sec}/chip{i+1}",
                    "xywh_pct": [c.get("x", 4.2) + i * (w + 1.0), y, w, c.get("h", 5.4)],
                    "fill": (colors[i] if colors else c["fill"]),
                    "text": {"align": "center", "v_align": "middle", "runs": [
                        {"text": lab, "size_pt": c.get("size_pt", 12), "bold": True,
                         "color": c.get("text", "#FFFFFF")}]},
                    "meta": {"section_id": sec, "device": "chip_strip"}})
    return out


def rule(ch, name, x0, x1, y, color, sec):
    """Thin separator between stacked sub-blocks. Between them — never through their text."""
    r = _need(ch, "rule")
    return [{"shape_type": "line", "name": name, "from_pct": [x0, y], "to_pct": [x1, y],
             "line": {"color": color, "width_pt": r.get("width_pt", 0.9), "dash": r.get("dash")},
             "meta": {"section_id": sec, "device": "rule"}}]


def declare(ch):
    """The JSON-safe chassis to embed in a slide's `design_ref.chassis`.

    This is what makes a deck self-verifying. `conformance.py` reads it and requires that every
    device declared here actually appears in the built shapes, with its declared parameters — a
    far stronger test than guessing devices from the family slug, which sees only the words that
    happen to be in the name and cannot express a conjunction like "a banner that is a pill".

    Devices left `None` are emitted as `undefined` rather than dropped, so an unfinished chassis
    is visible in the artifact instead of looking like a family with fewer devices.

    **A chassis is a claim about THIS slide, not a catalogue of the family's vocabulary.** Declare
    only the devices this slide draws; conformance requires every one of them to appear. The first
    run of the chassis check failed both worked examples for exactly this — they declared a
    `connector` device neither slide used. That is the check earning its keep: a device you named
    and did not draw is either a device you forgot to draw, or a claim you should not have made.
    If a family device has no place on this slide, leaving it out is the honest signal, and worth
    a moment's thought about whether the family still fits.
    """
    out = {}
    for k, v in ch.items():
        if k.startswith("_"):
            continue
        out[k] = "undefined" if v is None else v
    return out
