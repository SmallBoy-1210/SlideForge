"""Spec conformance: did the generator actually draw the family it claimed?

The failure this exists to catch, found on a delivered deck: slide 5 of the BDC deck declared
`spec.diagnosis.pink-border-pill-quadrant.001` and rendered navy-and-amber rounded rectangles.
No pink. No pills. Retrieval had chosen a distinctive family and the generator drew its own
house style over the top — and every other check passed, because the *shapes* were fine.

That deck used 12 distinct families across 12 slides. Family selection was not the problem;
the renderer collapsing 12 identities into one was. Nothing in the pipeline noticed, because
every existing check validates a slide against itself (geometry in bounds, text fits, type
legible) and none validates it against the spec it claims to implement.

**Method.** A family's `design_family` slug is a hyphen-delimited list of its defining traits
(`pink-border-pill-quadrant` = pink + border + pill + quadrant). Each trait that maps to
something observable in `pptx-json` becomes a testable assertion about the built deck. Traits
with no mechanical mapping are listed as unchecked rather than silently passed.

**Match slug tokens on word boundaries, never as substrings.** Naive substring matching finds
"red" in 13 family slugs; 12 of them are *sco-red*, *colo-red*, *mirro-red*, *numbe-red*. One
is the colour. The same trap turned "Syne" into "Synergies" elsewhere in this repo. Split on
hyphens and compare whole tokens.

**The ceiling of this method, measured.** Slug-token checking catches devices the slug NAMES. It
structurally cannot catch two other kinds, both found by probing the first delivered deck by hand:

1. *Devices declared only in prose.* `scenario-results-chassis` says nothing about donuts in its
   slug, while its replication_rules name a multi-ring donut with a centre total as the family's
   shared cost device. The deck drew none. No slug predicate will ever see that.
2. *Conjunctions.* `pill-banner-diagnosis-recap` wants a banner that is a rounded pill. Checked
   token-wise, `pill` passes on any roundrect anywhere and `banner` passes on any wide filled
   band, so a plain rectangular band under unrelated rounded cards satisfies both — and the
   family's actual device is absent.

Hand-probing put true drift on that deck at 6 of 12 slides; the slug pass reports 4.

**That gap is why `design_ref.chassis` exists, and why it is the authoritative check.** When a
generator declares its devices (`chassis.declare()`), each device stamps `meta.device` on the
shapes it draws, and `check_chassis` requires every declared device to appear with its declared
parameters. All three failure classes the slug method misses are then caught, verified against the
real artifacts:

- *prose-only device* — a `cost_device: {shape: donut}` a slug never mentions is reported missing;
- *conjunction* — `banner: {shape: roundrect}` drawn as a plain rect reports
  "declared shape 'roundrect', drew ['rect']";
- *parameter evaporation* — `container: {dash: dash}` rendered solid reports
  "declared dash 'dash', drew solid", which is precisely the add_line bug that shipped silently.

Slides carrying a chassis use that path; slides without one fall back to the slug pass, so decks
built before this still get the weaker check rather than none. Treat a clean *slug* run as "no
slug-named device is missing" — only a clean *chassis* run means the deck drew what it claimed.

Usage:
    python workflows/generation/conformance.py <deck>.pptx.json [--verbose]
"""
import argparse
import colorsys
import json
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
FAMILIES = REPO / "design-library" / "families"

# Trait token -> how to detect it in a built slide. Only traits with an honest mechanical
# test appear here; everything else is reported as unchecked.
COLOR_TRAITS = {
    "pink": (300, 350), "red": (350, 10), "orange": (10, 40), "gold": (40, 55),
    "amber": (35, 50), "yellow": (50, 65), "green": (80, 160), "teal": (160, 200),
    "blue": (200, 250), "navy": (210, 250), "purple": (250, 300), "crimson": (340, 360),
    "maroon": (340, 360),
}
SHAPE_TRAITS = {
    "chevron": lambda s: s.get("shape_type") == "chevron",
    # A "pill" header is a rounded or tagged label shape. Corner radius does not survive into
    # pptx-json, so pentagon/chevron (the tagged, arrow-tailed variants several families
    # describe) and roundrect all satisfy it.
    #
    # KNOWN WEAKNESS, stated rather than hidden: because plain roundrect counts, a house-style
    # slide built entirely from rounded cards passes this trait without drawing a pill header at
    # all — the original BDC slide 5 did exactly that. This check is reliable on colour drift and
    # on wholly-absent devices (chevron, dashed, photo, gradient); it is weak on shape nuance.
    # Tightening it needs corner radius in the contract, not a cleverer predicate here.
    "pill": lambda s: s.get("shape_type") in ("roundrect", "pentagon", "chevron"),
    "rounded": lambda s: s.get("shape_type") == "roundrect",
    "donut": lambda s: s.get("shape_type") == "donut"
    or (s.get("chart") or {}).get("type") == "donut",
    "table": lambda s: s.get("shape_type") == "table",
    "chart": lambda s: s.get("shape_type") == "chart",
    "arrow": lambda s: "arrow" in str(s.get("shape_type", "")) or s.get("arrow"),
    "dashed": lambda s: bool((s.get("line") or {}).get("dash")),
    "dotted": lambda s: str((s.get("line") or {}).get("dash", "")).startswith("dot"),
    "outline": lambda s: bool(s.get("line")) and not s.get("fill"),
    "border": lambda s: bool(s.get("line")),
    "photo": lambda s: s.get("shape_type") in ("image", "picture"),
    "gradient": lambda s: isinstance(s.get("fill"), dict),
}
# Traits that describe arrangement rather than any single shape.
def _grid_like(shapes, cols):
    """A grid can be drawn as repeated boxes OR as one native table/chart.

    Caught as a false positive on a real deck: `plain-captioned-grid` rendered its grid as a
    single `table` shape — structurally a grid, and correct — while a box-position test saw
    one filled rectangle and cried drift. A table IS the arrangement.
    """
    if any(s.get("shape_type") in ("table", "chart") for s in shapes):
        return True
    boxes = [s["xywh_pct"] for s in shapes if s.get("xywh_pct") and s.get("fill")]
    xs = {round(b[0]) for b in boxes}
    ys = {round(b[1]) for b in boxes}
    return len(xs) >= cols and len(ys) >= 2


def _rail(shapes):
    """A colour rail is a filled edge-hugging band taller than it is wide."""
    for s in shapes:
        b, f = s.get("xywh_pct"), s.get("fill")
        if b and f and (b[0] < 4 or b[0] + b[2] > 96) and b[3] > 40 and b[2] < 12:
            return True
    return False


def _banner(shapes):
    """A banner spans most of the canvas width as a filled band."""
    return any(s.get("fill") and s.get("xywh_pct") and s["xywh_pct"][2] > 70
               and s["xywh_pct"][3] < 20 for s in shapes)


ARRANGEMENT_TRAITS = {
    "quadrant": lambda sh: _grid_like(sh, 2),
    "matrix": lambda sh: _grid_like(sh, 2),
    "grid": lambda sh: _grid_like(sh, 2),
    # These three were in UNCHECKABLE and should not have been. Removing them from the blind spot
    # doubled the measured drift on the first delivered deck, from 3 of 12 slides to 6: a
    # `color-rail` family with no rail, a `pill-banner` family with no banner, a
    # `scenario-results-chassis` whose declared cost device is a multi-ring donut and which drew
    # none. Every one of those passed the checker while missing the family's identity, which is
    # worse than not checking at all — it reads as a clean bill of health.
    "rail": _rail,
    "banner": _banner,
    "stack": lambda sh: sum(1 for s in sh if s.get("fill") and s.get("xywh_pct")
                            and s["xywh_pct"][2] > 25) >= 3,
}
# Vocabulary that is real but carries no mechanical test — reported, never guessed.
UNCHECKABLE = {
    "dashboard", "pitch", "hero", "plain", "nav", "evidence", "dense", "closer",
    "band", "persona", "diagram", "card", "research", "financial", "feature",
    "chassis", "benefit", "appendix", "annotated", "timeline", "suite", "brief", "block",
    "segment", "pair", "anchored", "shared", "compression", "invert", "split",
}


def hex_to_hue(h):
    h = str(h).lstrip("#")
    if len(h) != 6:
        return None
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hue, light, sat = colorsys.rgb_to_hls(r, g, b)
    if sat < 0.12 or light < 0.06 or light > 0.96:
        return None                      # greys and near-black/white carry no hue
    return hue * 360


def in_range(hue, lo, hi):
    return (lo <= hue <= hi) if lo <= hi else (hue >= lo or hue <= hi)


def slug_tokens(slug):
    return [t for t in re.split(r"[-_]", str(slug).lower()) if t]


def load_families():
    out = {}
    for p in FAMILIES.glob("*.md"):
        m = re.match(r"^---\n(.*?)\n---", p.read_text(encoding="utf-8", errors="replace"), re.S)
        if not m:
            continue
        try:
            fm = yaml.safe_load(m.group(1))
        except yaml.YAMLError:
            continue
        if isinstance(fm, dict) and fm.get("spec_id"):
            out[fm["spec_id"]] = (p, fm)
    return out


def check_slide(shapes, fm):
    """-> (missing[], satisfied[], unchecked[])"""
    traits = slug_tokens(fm.get("design_family", ""))
    hues = [h for h in (hex_to_hue(s.get("fill")) for s in shapes) if h is not None]
    hues += [h for h in (hex_to_hue((s.get("line") or {}).get("color")) for s in shapes)
             if h is not None]
    missing, ok, unchecked = [], [], []
    for t in traits:
        if t in COLOR_TRAITS:
            lo, hi = COLOR_TRAITS[t]
            (ok if any(in_range(h, lo, hi) for h in hues) else missing).append(f"{t} (colour)")
        elif t in SHAPE_TRAITS:
            (ok if any(SHAPE_TRAITS[t](s) for s in shapes) else missing).append(f"{t} (shape)")
        elif t in ARRANGEMENT_TRAITS:
            (ok if ARRANGEMENT_TRAITS[t](shapes) else missing).append(f"{t} (arrangement)")
        elif t not in UNCHECKABLE:
            unchecked.append(t)
    return missing, ok, unchecked


def check_chassis(shapes, chassis):
    """Verify a built slide against the chassis its generator declared.

    This is the authoritative check; the slug pass below is a fallback for decks predating it.
    It is stronger in exactly the two places the slug method fails:

    - A device named only in a family's prose is still checked, because the author had to declare
      it in the chassis to draw it at all.
    - Conjunctions hold. A chassis saying `banner: {shape: "roundrect"}` is satisfied only by a
      shape stamped `device: banner` that is actually a roundrect, so a plain rectangular band
      beside unrelated rounded cards no longer passes.

    Returns (missing[], undefined[], mismatched[]).
    """
    drawn = {}
    for s in shapes:
        dev = (s.get("meta") or {}).get("device")
        if dev:
            drawn.setdefault(dev, []).append(s)
    missing, undefined, mismatched = [], [], []
    for dev, cfg in (chassis or {}).items():
        if cfg == "undefined":
            undefined.append(dev)
            continue
        got = drawn.get(dev)
        if not got:
            missing.append(dev)
            continue
        if not isinstance(cfg, dict):
            continue
        # Declared parameters must survive into the artifact. `dash` is checked explicitly
        # because it was silently dropped on connectors for every deck built before it was
        # fixed — declaring a device is worthless if its defining parameter evaporates.
        want_shape = cfg.get("shape")
        if want_shape and not any(s.get("shape_type") == want_shape for s in got):
            mismatched.append(f"{dev}: declared shape {want_shape!r}, drew "
                              f"{sorted({s.get('shape_type') for s in got})}")
        if cfg.get("dash") and not any((s.get("line") or {}).get("dash") for s in got):
            mismatched.append(f"{dev}: declared dash {cfg['dash']!r}, drew solid")
        for key in ("color", "fill", "line_color", "active_fill"):
            want = cfg.get(key)
            if not isinstance(want, str) or not want.startswith("#"):
                continue
            seen = {str(s.get("fill", "")).upper() for s in got}
            seen |= {str((s.get("line") or {}).get("color", "")).upper() for s in got}
            if want.upper() not in seen:
                mismatched.append(f"{dev}: declared {key} {want}, not present in what it drew")
    return missing, undefined, mismatched


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("deck")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args()

    doc = json.loads(Path(a.deck).read_text(encoding="utf-8"))
    fams = load_families()
    lines, offenders = [], 0

    for i, sl in enumerate(doc["slides"], 1):
        ref = sl.get("design_ref") or {}
        spec_id = ref.get("spec_id", "")
        declared = ref.get("chassis")
        if declared:
            miss, undef, bad = check_chassis(sl["shapes"], declared)
            if miss or undef or bad:
                offenders += 1
                lines.append(f"s{i}  CHASSIS DRIFT  {spec_id}")
                for d in miss:
                    lines.append(f"       declared device '{d}' was never drawn")
                for d in undef:
                    lines.append(f"       device '{d}' left undefined — the family declares it "
                                 f"and this slide draws nothing for it")
                for m in bad:
                    lines.append(f"       {m}")
            elif a.verbose:
                lines.append(f"s{i}  ok     chassis: {', '.join(sorted(declared))}")
            continue
        if spec_id not in fams:
            lines.append(f"s{i}  {spec_id or '(no design_ref)'} — not a library family, skipped")
            continue
        path, fm = fams[spec_id]
        missing, ok, unchecked = check_slide(sl["shapes"], fm)
        if missing:
            offenders += 1
            lines.append(
                f"s{i}  DRIFT  claims '{fm.get('design_family')}' but drew none of: "
                f"{', '.join(missing)}")
            if ok:
                lines.append(f"       honoured: {', '.join(ok)}")
        elif a.verbose:
            lines.append(f"s{i}  ok     {fm.get('design_family')} — {', '.join(ok) or 'no testable traits'}")
        if unchecked and a.verbose:
            lines.append(f"       unchecked traits (no mechanical test): {', '.join(unchecked)}")

    n = len(doc["slides"])
    lines.append(f"\n{offenders} of {n} slide(s) drew none of a defining trait their family names.")
    if offenders:
        lines.append(
            "A missing trait is not automatically a bug — the deck's own brand may legitimately "
            "override a family's colour. It IS a bug when the trait is the family's identity and "
            "nothing replaced it: that is the renderer drawing house style over the spec.")
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("utf-8", "replace"))
    sys.exit(1 if offenders else 0)


if __name__ == "__main__":
    main()
