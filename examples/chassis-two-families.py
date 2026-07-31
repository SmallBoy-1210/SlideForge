# -*- coding: utf-8 -*-
"""BDC slides 4 and 8, rebuilt on their own families' chassis via workflows/generation/chassis.py.

Two families, two completely different device vocabularies, one shared device module. Neither
slide defines a drawing constant of its own: everything structural comes out of its CHASSIS dict,
which was authored by reading that family's replication_rules (starter_chassis names the devices;
the prose supplies their parameters).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(r"C:\Users\soura\Documents\SlideForge\workflows\generation")))
from chassis import banner, chevron_strip, connector, container, pill_header, rule  # noqa: E402

OUT = Path(r"C:\Users\soura\AppData\Local\Temp\claude\c--Users-soura-Documents-SlideForge"
           r"\7d78d939-3139-4bb0-b33c-7f3faf65f382\scratchpad\s4s8.pptx.json")

INK, MUTED, W = "#2B2B33", "#6B7280", "#FFFFFF"

# ══ slide 4 — solution-overview / chevron-nav-diagram-pitch (purple chrome, chevron strip,
#    full-width key-message banner, centrepiece framework diagram, flanking rationale column) ══
PURPLE, PURPLE_LT, PLUM = "#4A2A6B", "#7A5AA0", "#6B3F8C"
TINT_P, AMBER = "#F2EDF7", "#B8860B"
CH4 = {
    "_family": "chevron-nav-diagram-pitch",
    "chevron_strip": {"fill": PURPLE, "active_fill": PURPLE_LT, "text": W, "overlap": 1.1,
                      "h": 4.6},
    "banner": {"fill": PLUM, "text": W, "size_pt": 14},          # replication_rule 1
    "pill": {"shape": "roundrect", "size_pt": 12, "text": W},
    "connector": {"dash": None, "width_pt": 1.4},                # thin rule dividers, solid
    "container": {"shape": "rect", "fill": TINT_P, "line_pt": 1.0},
    "rule": {"width_pt": 0.9, "dash": None},
}
sh4 = []
sh4 += chevron_strip(CH4, ["01 CONTEXT", "02 DEMAND", "03 THE OSI LENS", "04 THE GAP",
                           "05 OPTIONS", "06 THE ASK"], active=2)
sh4 += banner(CH4, "Our rules ask \u201cwhat is this traffic?\u201d  Slicing answers a question "
                   "they never ask.", [4.2, 9.4, 91.6, 7.6])
sh4 += [{"shape_type": "textbox", "name": "sec-slide-title/sub", "xywh_pct": [4.2, 17.6, 91.6, 4.4],
         "text": {"align": "left", "v_align": "top", "wrap": True, "runs": [
             {"text": "The internet as a postal system: India's rulebook polices the letter, "
                      "slicing sorts the trucks.", "size_pt": 12, "italic": True,
              "color": MUTED}]},
         "meta": {"section_id": "sec-slide-title"}}]
# centrepiece framework diagram — the stacked OSI lens, priority 1 (replication_rule 2)
LAYERS = [("CONTENT — the letter itself", "Which website, which app, which video.", PURPLE_LT),
          ("India's rules live HERE", "2016: no discriminatory tariffs by content. "
           "2018 UL 2.3: no blocking or throttling of content.", AMBER),
          ("DELIVERY — sorting and routing", "Who gets loaded onto the truck first.", PURPLE_LT),
          ("Slicing operates HERE", "One physical network split into virtual lanes; customers "
           "assigned to a lane by plan.", PLUM)]
sh4 += pill_header(CH4, "sec-framework/pill", [4.2, 23.4, 34, 5.0], "THE OSI LENS, PLAIN",
                   PURPLE, "sec-framework")
for i, (h_, b_, acc) in enumerate(LAYERS):
    y = 29.8 + i * 12.4
    sh4 += container(CH4, f"sec-framework/layer-{i+1}", [4.2, y, 52, 11.4], [
        {"text": f"  {h_}\n", "size_pt": 12.5, "bold": True, "color": acc},
        {"text": f"  {b_}", "size_pt": 12, "color": INK}], acc, "sec-framework",
        block="blk.layered-stack.001")
    if i < 3:
        sh4 += rule(CH4, f"sec-framework/div{i+1}", 5.4, 55, y + 11.8, "#C9BBD8", "sec-framework")
sh4 += pill_header(CH4, "sec-rationale/pill", [60.2, 23.4, 30, 5.0], "WHY THAT MATTERS",
                   PLUM, "sec-rationale")
RAT = [("Both texts are built on one word",
        "\u201cContent.\u201d 2016 says content, 2018 says content. Neither text reaches a lane "
        "sold to a subscriber."),
       ("Same video, different service",
        "Slicing can treat identical traffic differently purely by which slice carries it."),
       ("So the rule never fires",
        "Content-blind discrimination is invisible to a content-based rule.")]
for i, (h_, b_) in enumerate(RAT):
    y = 29.8 + i * 16.6
    sh4 += container(CH4, f"sec-rationale/r{i+1}", [60.2, y, 35.6, 15.4], [
        {"text": f"  {h_}\n", "size_pt": 12.5, "bold": True, "color": PLUM},
        {"text": f"  {b_}", "size_pt": 12, "color": INK}], PLUM, "sec-rationale")
    if i < 2:
        sh4 += rule(CH4, f"sec-rationale/div{i+1}", 61.4, 95, y + 15.8, "#C9BBD8", "sec-rationale")
sh4 += [{"shape_type": "rect", "name": "sec-takeaway/band", "xywh_pct": [4.2, 80.8, 91.6, 8.2],
         "fill": TINT_P, "line": {"color": PLUM, "width_pt": 1.6},
         "text": {"align": "left", "v_align": "middle", "wrap": True, "runs": [
             {"text": "  THE LENS:  ", "size_pt": 12.5, "bold": True, "color": PLUM},
             {"text": "India's rules police WHAT you access. Slicing discriminates on WHOSE "
                      "traffic moves first. Different layer, different question — same outcome "
                      "for the user.", "size_pt": 12.5, "bold": True, "color": INK}]},
         "meta": {"section_id": "sec-takeaway"}},
        {"shape_type": "textbox", "name": "sec-footer/strip", "xywh_pct": [4.2, 90.4, 91.6, 3.4],
         "text": {"align": "left", "v_align": "middle", "runs": [
             {"text": "Neutral Skies  ·  03 — The OSI lens", "size_pt": 10.5, "color": MUTED}]},
         "chrome": True, "meta": {"section_id": "sec-footer"}}]

# ══ slide 8 — customer-persona / dashed-outline-persona-dashboard ═══════════════════════════
#    Defining device: rounded BLACK DASHED outline containers, unfilled — not solid cards.
#    Segment name on a yellow highlighter background instead of a header bar.
DASH_INK, HILITE, NAVY_D = "#1A1A1A", "#FFE873", "#1E2761"
CH8 = {
    "_family": "dashed-outline-persona-dashboard",
    "container": {"shape": "roundrect", "dash": "dash", "line_color": DASH_INK, "line_pt": 1.3},
    "pill": {"shape": "rect", "size_pt": 12, "text": INK},
    "connector": {"dash": "dash", "width_pt": 1.1},
    "rule": {"width_pt": 0.9, "dash": "dash"},
}
sh8 = [{"shape_type": "textbox", "name": "sec-slide-title/claim", "xywh_pct": [4, 5.5, 92, 7.5],
        "text": {"align": "center", "v_align": "middle", "wrap": True, "runs": [
            {"text": "EVERYONE AGREES ON TRANSPARENCY. NOBODY AGREES ON WHO MAY BE PRIORITISED.",
             "size_pt": 17, "bold": True, "color": "#4A4A4A"}]},
        "meta": {"section_id": "sec-slide-title"}},
       {"shape_type": "textbox", "name": "sec-slide-title/sub", "xywh_pct": [4, 13.2, 92, 4.4],
        "text": {"align": "center", "v_align": "top", "wrap": True, "runs": [
            {"text": "Public alignment masks a structural fight over monetisation and spectrum",
             "size_pt": 12, "italic": True, "color": MUTED}]},
        "meta": {"section_id": "sec-slide-title"}}]
PERSONAS = [("Incumbent Telcos", "COAI", "Infrastructure transparency",
             "Slicing as a paid product"),
            ("Satcom Entrants", "Starlink · OneWeb · Jio-SES", "Rural connectivity",
             "Administrative spectrum"),
            ("OTTs & Startups", "IAMAI · BIF · SFLC", "Open internet principles",
             "Any tiered access"),
            ("Regulators", "TRAI · DoT", "Universal digital access",
             "Defining a necessary slice")]
for i, (name_, orgs, aligns, collides) in enumerate(PERSONAS):
    x = 4 + i * 23.5
    sh8 += container(CH8, f"sec-persona/card-{i+1}", [x, 19.5, 22.6, 26], [
        {"text": "\n", "size_pt": 8, "color": INK},
        {"text": f"  {orgs}\n\n", "size_pt": 12, "color": MUTED},
        {"text": "  ALIGNS ON\n", "size_pt": 12, "bold": True, "color": "#2F6B3A"},
        {"text": f"  {aligns}\n\n", "size_pt": 12, "color": INK},
        {"text": "  COLLIDES ON\n", "size_pt": 12, "bold": True, "color": "#B3261E"},
        {"text": f"  {collides}", "size_pt": 12, "color": INK}],
        DASH_INK, "sec-persona", block="blk.persona-card.001")
    # segment name on a highlighter background, not a header bar (replication rule)
    sh8 += [{"shape_type": "rect", "name": f"sec-persona/hl-{i+1}",
             "xywh_pct": [x + 1.4, 21.2, 19.8, 4.6], "fill": HILITE,
             "text": {"align": "left", "v_align": "middle", "runs": [
                 {"text": " " + name_, "size_pt": 12.5, "bold": True, "color": INK}]},
             "meta": {"section_id": "sec-persona"}}]
for col, (label, rows, accent, key) in enumerate([
        ("WHERE THEY AGREE", [("Transparency", "TSPs must disclose traffic-management practices."),
                              ("Security & localisation",
                               "MHA gateway scrutiny; India-based routing under the 2023 Act.")],
         "#2F6B3A", "sec-alignment"),
        ("WHERE THEY COLLIDE", [("Paid prioritisation",
                                 "Are priority slices for subscriber classes illegal fast lanes?"),
                                ("Spectrum & definitions",
                                 "Auction vs administrative; no test for a necessary slice.")],
         "#B3261E", "sec-collision")]):
    x = 4 + col * 48
    sh8 += pill_header(CH8, f"{key}/pill", [x, 49, 44, 4.8], label, accent, key)
    sh8[-1]["text"]["runs"][0]["color"] = W
    for j, (h_, b_) in enumerate(rows):
        y = 55 + j * 9.8
        sh8 += container(CH8, f"{key}/z{j+1}", [x, y, 44, 9], [
            {"text": f"  {h_}  ", "size_pt": 12, "bold": True, "color": accent},
            {"text": b_, "size_pt": 12, "color": INK}], DASH_INK, key)
sh8 += [{"shape_type": "rect", "name": "sec-takeaway/band", "xywh_pct": [4, 76, 92, 8.4],
         "fill": HILITE, "line": {"color": DASH_INK, "width_pt": 1.3, "dash": "dash"},
         "text": {"align": "left", "v_align": "middle", "wrap": True, "runs": [
             {"text": "  Every alignment zone is procedural; every collision zone is economic. "
                      "Agreement is cheap where nobody pays.", "size_pt": 12.5, "bold": True,
              "color": INK}]},
         "meta": {"section_id": "sec-takeaway"}},
        {"shape_type": "textbox", "name": "sec-footer/strip", "xywh_pct": [4, 94.6, 92, 3.4],
         "text": {"align": "left", "v_align": "middle", "runs": [
             {"text": "Neutral Skies  ·  07 — Stakeholder collision map", "size_pt": 10.5,
              "color": MUTED}]},
         "chrome": True, "meta": {"section_id": "sec-footer"}}]

json.dump({"contract": "pptx-json/v0",
           "deck": {"title": "BDC slides 4 & 8 — chassis rebuild"},
           "slides": [
               {"design_ref": {"spec_id": "spec.solution-overview.chevron-nav-diagram-pitch.001",
                               "purpose": "osi-lens", "tier": "review",
                               "review_rationale": "confidence 0.62, single-source; adopted for "
                                                   "its centrepiece-diagram-plus-rationale-column "
                                                   "structure, which is exactly this argument.",
                               "blocks": ["blk.section-header-chip.001"]}, "shapes": sh4},
               {"design_ref": {"spec_id": "spec.customer-persona.dashed-outline-persona-dashboard.001",
                               "purpose": "stakeholder-map", "tier": "review",
                               "review_rationale": "confidence 0.69, n=1 source; its unfilled "
                                                   "dashed containers keep four parallel "
                                                   "stakeholders visually equal, which a filled "
                                                   "card grid does not.",
                               "blocks": ["blk.persona-card.001"]}, "shapes": sh8}]},
          open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"wrote {OUT}  (s4: {len(sh4)} shapes, s8: {len(sh8)} shapes)")
