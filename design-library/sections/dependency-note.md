---
section_archetype: dependency-note
occurrences: 3
deck_coverage: 3/89
confidence: 0.82
confidence_basis: 3 sources (mean 0.82, +0.00)
status: usable
required_share: 0.33
dominant_visual_priority: '2'
repeat_behavior_distribution:
  repeated-fixed: 2
  repeated-variable: 1
common_positions:
  r4: 1
  bottom-band: 1
  bottom-band, full-width, below the phase architecture: 1
parent_slide_archetypes:
  implementation: 2
  solution-overview: 1
linked_blocks: {}
sources:
- src.finance-sud-life
- src.marketing-itc-interrobang-2024
- src.strategy-natwest-2022
synthesized_by: orchestrator (script-assisted)
date: '2026-07-27'
---

# Section: dependency-note

## Observed purposes
- Specify the measurable condition that must hold before a phase can begin, gating sequential progression
- Justify why each initiative is scheduled when it is, referencing seasonal/behavioral dependencies (festival season, marriage season, school calendar, financial year-end).
- Show that two capabilities (ops and infrastructure) underlie and enable all three phases above, rather than belonging to any single phase.

## Treatment notes from observations
- Double-headed arrows between phase cells make the dependency direction explicit, distinguishing this from a plain workstream-lane
- Content reasons about external timing dependencies ("financial year-end in March", "marriages occur Nov-May", "Ganpati festival starts in August") rather than plain explanatory prose — matches dependency-note's "requires/after" signal in spirit (temporal prerequisite logic) better than a generic supporting-rationale; flagging the near-miss since the taxonomy's literal signal words ("requires", "after") are not present verbatim.
- Count (10) matches the Gantt row count 1:1 — each note anchors to exactly one roadmap row, though visually laid out as a separate grid below rather than inline per row.
- Double-headed arrow shape (points at both ends) visually signals 'spans/supports everything above' rather than a directional process step -- distinguishes this from the phase-row chevrons, which point one way.
- Labels: 'HOLISTIC OPERATIONS CAPABILITY -- DATA OPS, AI OPS, ML OPS, DEVOPS' and 'INFRASTRUCTURE SETUP MANAGEMENT'.

## Composition
Appears in 2 slide archetype(s); marked required in 1/3 observations. See indexes/by-section.json for retrieval.

## Evidence
Observation records (3 total): obs.finance-sud-life.p008, obs.marketing-itc-interrobang-2024.p011, obs.strategy-natwest-2022.p006
