# -*- coding: utf-8 -*-
"""BDC slide 5, regenerated to honour spec.diagnosis.pink-border-pill-quadrant.001.

The point of this file is the CHASSIS dict below. In the original generator, `card()` drew a
roundrect with a NEUTRAL fill and a BORDER line because those were module constants copied from
the previous deck — so twelve different families rendered as one house grammar. Here every
drawing decision is read from the family spec's own declared devices, and the helpers take the
chassis as an argument. Swap the spec, swap the chassis, and the same content draws differently.

Devices, straight from the spec's replication_rules:
  1. thick magenta/pink outer border frame, on every slide in the family
  2. 6-tab purple nav strip, active tab lighter-filled
  3. per-zone colour-coded PILL header with an ARROW TAIL
  4. dashed colour-matched connector line tracing down each zone
  5. right-column sub-blocks keep pill headers and thin-rule separators

Note the governance status: confidence 0.69, `review-required`, single-source (src.test5). Under
the two-tier retrieval rule this is a REVIEW candidate — usable, but only with written rationale.
Rationale recorded here: the deck needs a diagnosis chassis that visibly separates "what the rule
says" from "where the gap opens", and this family's colour-coded pill zoning does exactly that.
Its palette is source-scoped per token_overrides, but it is adopted rather than replaced because
the BDC deck has no mandated brand of its own — the navy house palette was a free choice, and
keeping it here would erase the family's identity for no reason.
"""
import json
from pathlib import Path

OUT = Path(r"C:\Users\soura\AppData\Local\Temp\claude\c--Users-soura-Documents-SlideForge"
           r"\7d78d939-3139-4bb0-b33c-7f3faf65f382\scratchpad\s5.pptx.json")
AR = 16 / 9

# ── the family's own palette (token_overrides: source-scoped, adopted deliberately) ──────────
PINK, PURPLE, PURPLE_LT = "#C2185B", "#5B3A80", "#8E6BB0"
MAGENTA, NAVY, GREEN = "#B02A6B", "#1E2761", "#2F6B3A"
INK, MUTED, W = "#2B2B33", "#6B7280", "#FFFFFF"
TINT_M, TINT_N = "#FBEDF3", "#EDF0F7"

# ── CHASSIS: the family's devices as data. Helpers read this; nothing is hard-coded. ─────────
CHASSIS = {
    "frame":     {"color": PINK, "width_pt": 6.5},
    "nav":       {"tabs": 6, "fill": PURPLE, "active_fill": PURPLE_LT, "text": W},
    "pill":      {"shape": "pentagon", "arrow_tail": True, "text": W, "size_pt": 12},
    "connector": {"dash": "dash", "width_pt": 1.5, "match_pill_color": True},
    "subblock":  {"rule_dash": "dash", "rule_pt": 0.9},
}
ZONES = {"rules": MAGENTA, "gap": NAVY, "cost": GREEN}

sh = []


def frame(ch):
    """Device 1 — the outer border frame. Underlay so the overlap check ignores it."""
    return [{"shape_type": "rect", "name": "sec-frame/border", "xywh_pct": [0.8, 0.8, 98.4, 98.4],
             "line": {"color": ch["frame"]["color"], "width_pt": ch["frame"]["width_pt"]},
             "underlay": True, "meta": {"section_id": "sec-frame"}}]


def nav_strip(ch, labels, active):
    """Device 2 — the n-tab nav strip, active tab lighter-filled."""
    out, n = [], ch["nav"]["tabs"]
    w = 88.0 / n
    for i in range(n):
        lab = labels[i] if i < len(labels) else f"{i + 1:02d}"
        out.append({"shape_type": "rect", "name": f"sec-nav-tabs/t{i+1}",
                    "xywh_pct": [4.2 + i * (w + 0.35), 3.4, w, 4.2],
                    "fill": ch["nav"]["active_fill"] if i == active else ch["nav"]["fill"],
                    "text": {"align": "center", "v_align": "middle", "runs": [
                        {"text": lab, "size_pt": 12, "bold": i == active,
                         "color": ch["nav"]["text"]}]},
                    "chrome": True, "meta": {"section_id": "sec-nav-tabs"}})
    return out


def pill_header(ch, name, box, label, color, sec):
    """Device 3 — colour-coded pill header with an arrow tail (pentagon = tag-with-point)."""
    return [{"shape_type": ch["pill"]["shape"], "name": name, "xywh_pct": box, "fill": color,
             "text": {"align": "left", "v_align": "middle", "runs": [
                 {"text": "  " + label, "size_pt": ch["pill"]["size_pt"], "bold": True,
                  "color": ch["pill"]["text"]}]},
             "meta": {"section_id": sec, "block": "blk.section-header-chip.001"}}]


def connector(ch, name, x, y0, y1, color, sec):
    """Device 4 — dashed, colour-matched, tracing down the zone."""
    return [{"shape_type": "line", "name": name, "from_pct": [x, y0], "to_pct": [x, y1],
             "line": {"color": color, "width_pt": ch["connector"]["width_pt"],
                      "dash": ch["connector"]["dash"]},
             "meta": {"section_id": sec}}]


def subblock(ch, name, box, head, body, color, sec, tint, rule=True):
    """Device 5 — evidence sub-block: pill-matched heading + thin dashed rule separator."""
    x, y, w, h = box
    out = [
        {"shape_type": "rect", "name": name, "xywh_pct": box, "fill": tint,
         "line": {"color": color, "width_pt": 1.0},
         "text": {"align": "left", "v_align": "top", "runs": [
             {"text": f"  {head}\n", "size_pt": 12.5, "bold": True, "color": color},
             {"text": f"  {body}", "size_pt": 12, "color": INK}]},
         "meta": {"section_id": sec, "block": "blk.insight-card.001"}},
        {"shape_type": "line", "name": name + "/rule",
         "from_pct": [x + 1.2, y + h + 0.6], "to_pct": [x + w - 1.2, y + h + 0.6],
         "line": {"color": color, "width_pt": ch["subblock"]["rule_pt"],
                  "dash": ch["subblock"]["rule_dash"]},
         "meta": {"section_id": sec}},
    ]
    return out if rule else out[:1]


# ── build ────────────────────────────────────────────────────────────────────────────────────
sh += frame(CHASSIS)
sh += nav_strip(CHASSIS, ["01 CONTEXT", "02 DEMAND", "03 SLICING", "04 THE GAP",
                          "05 OPTIONS", "06 THE ASK"], active=3)
sh += [
    {"shape_type": "textbox", "name": "sec-slide-title/claim", "xywh_pct": [4.2, 9.5, 91.6, 8],
     "text": {"align": "left", "v_align": "middle", "wrap": True, "runs": [
         {"text": "Airtel is not breaking the rules. It is operating somewhere the rules never "
                  "reached.", "size_pt": 19, "bold": True, "color": MAGENTA}]},
     "meta": {"section_id": "sec-slide-title"}},
    {"shape_type": "textbox", "name": "sec-slide-title/sub", "xywh_pct": [4.2, 17.6, 91.6, 4.6],
     "text": {"align": "left", "v_align": "top", "wrap": True, "runs": [
         {"text": "Priority Postpaid tested against both instruments — and both miss it",
          "size_pt": 12, "italic": True, "color": MUTED}]},
     "meta": {"section_id": "sec-slide-title"}},
]

RULES = [("2016 rule — does not apply",
          "On a Priority plan every website costs the same. Price varies by plan, not by "
          "destination, so the discriminatory-tariff test is not met."),
         ("2018 Clause 2.3 — does not apply on its face",
          "No content is slowed or favoured. A customer buys a faster lane for everything they "
          "do, which the clause does not name."),
         ("Even a rival concedes it",
          "Jio's president: the 2016 regulation is about tariffs, 2018 about traffic — neither "
          "speaks to selling a subscriber a better lane.")]
GAPS = [("Subscriber-class tiering is unaddressed",
         "The framework is silent on guaranteeing faster lanes to one class of subscriber while "
         "everyone else shares what remains."),
        ("\u201cSpecialised services\u201d has no test",
         "The 2018 carve-out lacks technical thresholds. The EU requires proof of necessity and "
         "spare capacity; India requires neither."),
        ("The stakes are structural",
         "~90% of users are prepaid. A postpaid-only fast lane sorts the internet by who can pay "
         "a monthly bill.")]

for col, (label, items, color, tint, key) in enumerate([
        ("WHAT THE RULES SAY", RULES, ZONES["rules"], TINT_M, "sec-definition"),
        ("WHERE THE GAP OPENS", GAPS, ZONES["gap"], TINT_N, "sec-gap")]):
    x = 4.2 + col * 47.4
    sh += pill_header(CHASSIS, f"{key}/pill", [x, 23.5, 40, 5.4], label, color, key)
    sh += connector(CHASSIS, f"{key}/spine", x + 1.4, 29.4, 78.5, color, key)
    for i, (h_, b_) in enumerate(items):
        sh += subblock(CHASSIS, f"{key}/e{i+1}", [x + 3.2, 30.6 + i * 16.2, 40.8, 15],
                       h_, b_, color, key, tint, rule=(i < len(items) - 1))

sh += [
    {"shape_type": "rect", "name": "sec-takeaway/band", "xywh_pct": [4.2, 80.5, 91.6, 8.6],
     "fill": TINT_M, "line": {"color": PINK, "width_pt": 1.6},
     "text": {"align": "left", "v_align": "middle", "wrap": True, "runs": [
         {"text": "  THE FINDING:  ", "size_pt": 12.5, "bold": True, "color": PINK},
         {"text": "Airtel told a DoT panel the service is content-neutral and consistent with "
                  "the rules — and on the text of both instruments, it is. The gap is the "
                  "regulation's, not the operator's.", "size_pt": 12.5, "bold": True,
          "color": INK}]},
     "meta": {"section_id": "sec-takeaway"}},
    {"shape_type": "textbox", "name": "sec-footer/strip", "xywh_pct": [4.2, 90.4, 91.6, 3.4],
     "text": {"align": "left", "v_align": "middle", "runs": [
         {"text": "Neutral Skies  ·  04 — The 5G slicing gap", "size_pt": 10.5, "color": MUTED}]},
     "chrome": True, "meta": {"section_id": "sec-footer"}},
]

json.dump({"contract": "pptx-json/v0",
           "deck": {"title": "BDC slide 5 — spec-conformant rebuild"},
           "slides": [{"design_ref": {
               "spec_id": "spec.diagnosis.pink-border-pill-quadrant.001",
               "purpose": "slicing-gap",
               "match_basis": "primary",
               "tier": "review",
               "review_rationale": "confidence 0.69, single-source (src.test5); adopted because "
                                   "the colour-coded pill zoning is exactly the rule-vs-gap "
                                   "separation this slide argues, and the deck has no mandated "
                                   "brand that its source-scoped palette would conflict with.",
               "blocks": ["blk.section-header-chip.001", "blk.insight-card.001"]},
               "shapes": sh}]},
          open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"wrote {OUT}  ({len(sh)} shapes)")
