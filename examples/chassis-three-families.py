# -*- coding: utf-8 -*-
"""BDC slides 2, 9 and 10 rebuilt on their families' chassis — the last three drifting slides.

Each declares its chassis into design_ref, so conformance checks the built shapes against the
devices this author intended rather than against whatever words the family slug happens to contain.

Slide 10 is the interesting one. `scenario-results-chassis` names a multi-ring donut with a centre
total as its shared cost device — and this slide's content is four rewritten principles with no
cost figures anywhere. Drawing a donut would be fabricating data to satisfy a checker. So the
chassis declares only what the family's rules call "the one confirmed constant" (nav strip + pink
chassis border), the donut is deliberately absent, and that absence is the honest signal the
chassis semantics are meant to produce.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(r"C:\Users\soura\Documents\SlideForge\workflows\generation")))
from chassis import (banner, chip_strip, container, declare, frame,  # noqa: E402
                     nav_strip, pill_header, rail, rule)

OUT = Path(r"C:\Users\soura\AppData\Local\Temp\claude\c--Users-soura-Documents-SlideForge"
           r"\7d78d939-3139-4bb0-b33c-7f3faf65f382\scratchpad\s2s9s10.pptx.json")
INK, MUTED, W = "#2B2B33", "#6B7280", "#FFFFFF"


def txt(name, box, runs, sec, align="left", v="middle", chrome=False):
    s = {"shape_type": "textbox", "name": name, "xywh_pct": box,
         "text": {"align": align, "v_align": v, "wrap": True, "runs": runs},
         "meta": {"section_id": sec}}
    if chrome:
        s["chrome"] = True
    return [s]


def footer(label):
    return txt("sec-footer/strip", [4, 94.6, 92, 3.4],
               [{"text": f"Neutral Skies  ·  {label}", "size_pt": 10.5, "color": MUTED}],
               "sec-footer", chrome=True)


# ══ s2 — problem-framing / color-rail-research-stack ════════════════════════════════════════
# Defining device: left-edge vertical colour rail with rotated white text, distinct per band.
RAIL_P, RAIL_T, RAIL_N = "#5B3A80", "#127A7A", "#1E2761"
CH2 = {"_family": "color-rail-research-stack",
       "rail": {"size_pt": 12, "text": W},
       "container": {"shape": "rect", "fill": "#F7F5FA", "line_color": "#DDE2EA", "line_pt": 1.0}}
sh2 = txt("sec-slide-title/claim", [4, 5.2, 92, 7.4],
          [{"text": "ALMOST ALL OF INDIA'S INTERNET GROWTH IS RURAL, PREPAID AND PRICE-SENSITIVE",
            "size_pt": 17, "bold": True, "color": "#4A4A4A"}], "sec-slide-title", align="center")
sh2 += txt("sec-slide-title/sub", [4, 12.8, 92, 4.2],
           [{"text": "Exactly the segment a paid fast lane would leave behind",
             "size_pt": 12, "italic": True, "color": MUTED}], "sec-slide-title", align="center",
           v="top")
BANDS = [
    ("THE MARKET", RAIL_P, [
        ("958M active internet users", "in India, growing 8% year on year."),
        ("57% of them rural", "roughly 548M people, growing four times faster than urban."),
        ("~90% prepaid", "the segment least able to buy into a priority tier.")]),
    ("WHY NOW", RAIL_T, [
        ("Live before the rules", "Airtel Priority Postpaid launched 19 May 2026 — commercially "
         "live while the framework is still silent."),
        ("A second axis, same year", "Three LEO satellite licensees are finalising clearance — "
         "priority questions arrive by orbit as well as by cell.")]),
    ("THE PATTERN", RAIL_N, [
        ("Third attempt in a decade", "2015 Airtel Zero, 2020 Airtel Thanks and Vi RedX, "
         "2026 Priority Postpaid — the commercial pull is structural, not opportunistic.")]),
]
y = 18.6
for band, (label, color, rows) in enumerate(BANDS):
    h = max(2.4 + len(rows) * 9.0, 14.0)
    sh2 += rail(CH2, f"sec-band{band+1}/rail", [4, y, 4.2, h], label, color, f"sec-band{band+1}")
    for j, (lead, rest) in enumerate(rows):
        sh2 += container(CH2, f"sec-band{band+1}/e{j+1}", [9.4, y + 1.2 + j * 9.0, 86.6, 8.4],
                         [{"text": f"  {lead}  ", "size_pt": 12.5, "bold": True, "color": color},
                          {"text": rest, "size_pt": 12, "color": INK}], color,
                         f"sec-band{band+1}")
    y += h + 1.6
sh2 += txt("sec-takeaway/band", [4, 87.0, 92, 6.4],
           [{"text": "  Total telecom subscribers 1,330.58M (TRAI Q1 CY26). ", "size_pt": 12.5,
             "bold": True, "color": RAIL_N},
            {"text": "The people a fast lane would sort to the back are the market.",
             "size_pt": 12.5, "color": INK}], "sec-takeaway")
sh2 += footer("01 — Why now")

# ══ s9 — executive-summary / pill-banner-diagnosis-recap ════════════════════════════════════
# Defining device: title banner and mid-page strategy banner share an IDENTICAL rounded purple
# pill treatment — the repetition is what links them. Thin gold rule under the title banner.
PURP, GOLD_R, HOLD_G, GAP_A = "#4A2A6B", "#C9962C", "#2F6B3A", "#B35309"
CH9 = {"_family": "pill-banner-diagnosis-recap",
       "banner": {"shape": "roundrect", "fill": PURP, "text": W, "size_pt": 14, "align": "center"},
       "rule": {"width_pt": 2.0, "dash": None},
       "chip_strip": {"shape": "roundrect", "fill": PURP, "text": W, "size_pt": 12, "h": 5.6},
       "container": {"shape": "rect", "fill": "#F7F5FA", "line_pt": 1.0},
       "pill": {"shape": "roundrect", "size_pt": 12, "text": W}}
sh9 = banner(CH9, "The spirit of the framework holds. The instrument fails.", [4, 4.6, 92, 7.2],
             sec="sec-slide-title")
sh9[0]["shape_type"] = "roundrect"
sh9 += rule(CH9, "sec-slide-title/gold", 4, 96, 12.6, GOLD_R, "sec-slide-title")
sh9 += txt("sec-slide-title/sub", [4, 13.4, 92, 4.2],
           [{"text": "Bright-line prohibitions survive; the new managed services slip between them",
             "size_pt": 12, "italic": True, "color": MUTED}], "sec-slide-title", v="top")
COLS = [("WHAT IT PROHIBITS — THE HOLDS", HOLD_G, "sec-hold", [
            ("No blocking", "Operators cannot prevent access to lawful content."),
            ("No throttling", "Intentional degradation of specific traffic by content is barred."),
            ("No paid prioritisation", "Charging content providers for fast lanes is banned.")]),
        ("WHAT IT IS SILENT ON — THE GAPS", GAP_A, "sec-gap", [
            ("5G slicing as a specialised service",
             "No clarity whether a priority slice for a postpaid class qualifies."),
            ("Subscriber-class prioritisation",
             "No rule on prioritising postpaid over prepaid during congestion."),
            ("LEO resilience and D2D",
             "ISL routing bans block satellite resilience; direct-to-device is unaddressed.")])]
for col, (label, accent, sec, rows) in enumerate(COLS):
    x = 4 + col * 48
    sh9 += pill_header(CH9, f"{sec}/pill", [x, 18.6, 44, 5.0], label, accent, sec)
    for j, (h_, b_) in enumerate(rows):
        sh9 += container(CH9, f"{sec}/r{j+1}", [x, 24.8 + j * 12.4, 44, 11.6],
                         [{"text": f"  {h_}\n", "size_pt": 12.5, "bold": True, "color": accent},
                          {"text": f"  {b_}", "size_pt": 12, "color": INK}], accent, sec)
# mid-page strategy banner — identical pill treatment to the title (replication_rule 1)
sh9 += banner(CH9, "VERDICT — hold the principles, amend the instrument",
              [4, 63.5, 92, 7.2], sec="sec-verdict")
sh9[-1]["shape_type"] = "roundrect"
sh9 += txt("sec-verdict/detail", [4, 72.0, 92, 8.6],
           [{"text": "  Adapt the BEREC necessity and non-detriment test: a slice is lawful only "
                     "where the service genuinely requires it and no ordinary user is measurably "
                     "worse off. Three instruments follow.", "size_pt": 12.5, "color": INK}],
           "sec-verdict")
# idea-preview chips, immediately after the strategy banner (replication_rule 2)
sh9 += chip_strip(CH9, ["1 · QUALITY FLOOR", "2 · FUNCTION-NOT-IDENTITY", "3 · PUBLIC DISCLOSURE"],
                  82.5, "sec-preview")
sh9 += footer("08 — Gap analysis and verdict")

# ══ s10 — recommendation / scenario-results-chassis ═════════════════════════════════════════
# The family's one CONFIRMED constant is the nav strip inside the pink chassis border. Its donut
# cost device is deliberately NOT declared: this slide carries no cost figures, and drawing one
# would be inventing data to satisfy a check.
PINK_C, NAV_P, NAV_LT = "#C2185B", "#4A2A6B", "#7A5AA0"
CH10 = {"_family": "scenario-results-chassis",
        "frame": {"color": PINK_C, "width_pt": 6.0},
        "nav_strip": {"tabs": 6, "fill": NAV_P, "active_fill": NAV_LT, "text": W, "h": 4.2},
        "pill": {"shape": "roundrect", "size_pt": 12, "text": W},
        "container": {"shape": "rect", "fill": "#FBEDF3", "line_pt": 1.0}}
sh10 = frame(CH10)
sh10 += nav_strip(CH10, ["01 CONTEXT", "02 DEMAND", "03 SLICING", "04 THE GAP", "05 OPTIONS",
                         "06 THE ASK"], active=4)
sh10 += txt("sec-slide-title/claim", [4.2, 9.4, 91.6, 6.6],
            [{"text": "Four principles, rewritten for 5G and satellite", "size_pt": 19,
              "bold": True, "color": PINK_C}], "sec-slide-title")
sh10 += txt("sec-slide-title/sub", [4.2, 16.2, 91.6, 4.2],
            [{"text": "Different services may need different networks; every user keeps a floor "
                      "worth having", "size_pt": 12, "italic": True, "color": MUTED}],
            "sec-slide-title", v="top")
PRIN = [("1 · ACCESS TO LAWFUL CONTENT",
         "Set a relative minimum quality floor. A slice is allowed only while ordinary traffic "
         "stays above it."),
        ("2 · FREEDOM TO USE APPS",
         "Priority may depend on a technical function — never on the identity of the app or who "
         "pays for it."),
        ("3 · DEVICE & NETWORK CHOICE",
         "The neutrality test follows the internet service across cellular, fixed and satellite "
         "alike."),
        ("4 · COMPETITION & INNOVATION",
         "Equal terms, no self-preferencing, and public disclosure of every slice sold.")]
for i, (h_, b_) in enumerate(PRIN):
    col, row = i % 2, i // 2
    x, y10 = 4.2 + col * 46.4, 21.8 + row * 22.6
    sh10 += pill_header(CH10, f"sec-recommendation/p{i+1}/pill", [x, y10, 44, 5.0], h_,
                        PINK_C if row == 0 else NAV_P, "sec-recommendation")
    sh10 += container(CH10, f"sec-recommendation/p{i+1}", [x, y10 + 5.6, 44, 15.4],
                      [{"text": f"  {b_}", "size_pt": 12, "color": INK}],
                      PINK_C if row == 0 else NAV_P, "sec-recommendation")
sh10 += txt("sec-takeaway/strip", [4.2, 68.5, 91.6, 8.4],
            [{"text": "  ONE TEST ACROSS ALL FOUR:  ", "size_pt": 12.5, "bold": True,
              "color": PINK_C},
             {"text": "is the differentiation necessary for the service, and is any ordinary user "
                      "measurably worse off?", "size_pt": 12.5, "bold": True, "color": INK}],
            "sec-takeaway")
sh10 += txt("sec-analogy/line", [4.2, 78.5, 91.6, 8.4],
            [{"text": "  An ambulance lane is justified by necessity. A paid VIP lane is not — "
                      "and the difference is testable, not rhetorical.", "size_pt": 12.5,
              "italic": True, "color": MUTED}], "sec-analogy")
sh10 += footer("09 — Four principles")

json.dump({"contract": "pptx-json/v0", "deck": {"title": "BDC s2/s9/s10 — chassis rebuild"},
           "slides": [
               {"design_ref": {"spec_id": "spec.problem-framing.color-rail-research-stack.001",
                               "purpose": "why-now", "tier": "review", "chassis": declare(CH2),
                               "review_rationale": "conf 0.60, n=1 source; adopted for its "
                                                   "per-band colour rails, which separate market "
                                                   "evidence from timing evidence."},
                "shapes": sh2},
               {"design_ref": {"spec_id": "spec.executive-summary.pill-banner-diagnosis-recap.001",
                               "purpose": "gap-verdict", "tier": "review", "chassis": declare(CH9),
                               "review_rationale": "conf 0.60, n=1, classifier scored it hybrid; "
                                                   "its twin-pill banner device is exactly the "
                                                   "claim-then-verdict structure of this slide."},
                "shapes": sh9},
               {"design_ref": {"spec_id": "spec.recommendation.scenario-results-chassis.001",
                               "purpose": "principles", "tier": "review", "chassis": declare(CH10),
                               "review_rationale": "conf 0.65, single source, members disagree on "
                                                   "chrome below the nav strip. Adopted for its "
                                                   "one confirmed constant. Its donut cost device "
                                                   "is not declared: this slide has no cost data "
                                                   "and inventing some to satisfy a check would "
                                                   "be worse than the device being absent."},
                "shapes": sh10}]},
          open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"wrote {OUT}  (s2 {len(sh2)}, s9 {len(sh9)}, s10 {len(sh10)} shapes)")
