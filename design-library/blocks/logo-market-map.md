---
block_id: blk.logo-market-map.001
provenance: corpus
block_name: Logo market map
block_purpose: Place real company logos into labelled groups — categories, brackets, tiers, or quadrant zones — so the competitive field is read at a glance from brands rather than from names in a table.
typical_section_archetypes: [framework-diagram-zone, evidence-block, logo-strip]
anatomy:
  - "real third-party logos in their native colours, sized to roughly equal visual weight"
  - "grouping device: a labelled bracket, a tinted band, a bordered category box, or quadrant zones"
  - "a category label per group, naming what the group has in common"
  - "optional per-logo annotation — market share, positioning note, or a tier marker"
  - "optional legend where group membership is colour-coded rather than spatially enclosed"
content_slots:
  - { slot_id: logos, content_type: image, constraints: "4-20 brand marks; native colours, normalised optical size", required: true }
  - { slot_id: groups, content_type: short-label, constraints: "2-6 category labels; every logo belongs to exactly one", required: true }
  - { slot_id: grouping-device, content_type: short-label, constraints: "bracket | band | bordered-box | quadrant", required: true }
  - { slot_id: annotations, content_type: short-label, constraints: "optional per-logo share or positioning note", required: false }
visual_rules:
  - "Normalise optical size, not bounding-box size. Logos have wildly different aspect ratios, and a wordmark scaled to a roundel's box dwarfs it — this is the block's defining craft problem."
  - "Every logo belongs to exactly one group. A logo floating between brackets is the reader's problem, not an ambiguity worth preserving."
  - "Logos keep their native colours — they are content, not iconography. Recolouring a competitor's mark to fit the deck palette misrepresents it, and their colours must never enter the deck's own token set."
  - "Name what each group has in common. An unlabelled logo cluster is decoration; the category label is the analysis."
  - "Where logos are placed on axes rather than in brackets, that is a positioning map — use blk.two-by-two-matrix.001, which owns the axis semantics."
variants:
  - "category brackets: rounded-bracket groups, each holding an ungridded logo cluster (exchequer-iima-netmeds p054)"
  - "tiered bands: horizontal bands by scale or segment, logos ranged within each"
  - "logos as table column headers, standing in for entity names — see blk.ruled-comparison-table.001, which owns the table; this block covers only the header treatment"
  - "logo strip as deck chrome (sponsor/partner lockup) — that is blk.dual-logo-header.001, not this"
anti_patterns:
  - "Do not treat a sponsor or institution lockup as a market map; deck chrome is blk.dual-logo-header.001."
  - "Do not let competitor brand colours enter the shared palette — 16 decks paste logos in native colour, and every one of them is borrowed collateral."
  - "Do not group by anything the label does not state. Spatial proximity implies a claim, and an unstated one cannot be checked."
  - "Do not use for logos plotted against two measured axes; that is a positioning matrix."
source_references:
  - { source_id: src.finance-exchequer-iima-netmeds, pages: [19, 29, 54] }
  - { source_id: src.finance-hdfc-life-aspire, pages: [1, 3] }
  - { source_id: src.strategy-unstop-talent-park, pages: [2, 3] }
  - { source_id: src.finance-exchequer-iima-submission, pages: [3] }
  - { source_id: src.finance-hul-finace-finals-2024-watermarked, pages: [2] }
  - { source_id: src.finance-idfc-fame-2024, pages: [2] }
  - { source_id: src.finance-idfc-submission, pages: [3] }
  - { source_id: src.marketing-airtelicreate, pages: [6] }
confidence: 0.80
confidence_basis: "16 decks. Held below the table/chip blocks because the grouping device varies freely (bracket, band, box, quadrant) and only the logo-plus-category-label pairing is constant."
corpus_evidence:
  decks: 16
  note: "Counted from records describing a logo map, logo cluster, or bracket-grouped brand set. Not a link count — the block did not exist when extraction ran."
---

# Block: logo-market-map

Authored to close `competitive-landscape--breadcrumb-logo-market-map`, whose framework zone
render-verified as *"a flat category-bracket logo market map — five rounded-bracket groups, each an
ungridded logo cluster"* and matched none of the six parametric diagram blocks.

**The corpus's own rule about logos makes this block necessary.** `tok.iconography` records that
real third-party logos are **content, not iconography** — they intentionally break icon uniformity
and must never contribute to shared-token colour. That rule tells a generator what *not* to do with
a logo; it says nothing about how to lay a field of them out. This block is that missing half.

## The craft problem it exists to state

**Normalise optical size, not bounding box.** A wordmark and a roundel scaled to the same box look
nothing alike — the roundel reads tiny and the wordmark dominates. Every logo grid in the corpus
that reads well has been optically balanced, and every one that reads badly has not. It is the
single most common failure in the block and the least obvious from a spec.

## Boundaries

- **Axes, not brackets** → `blk.two-by-two-matrix.001`. Once logos are positioned against two
  measured or conceptual axes, the axes carry the argument and that block owns them.
- **Deck chrome** → `blk.dual-logo-header.001`. A sponsor or institution lockup repeated on every
  page is wayfinding, not analysis.
- **Logos as table headers** → `blk.ruled-comparison-table.001` owns the table; this block covers
  only the header treatment where brand marks replace entity names.
