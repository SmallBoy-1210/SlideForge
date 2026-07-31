# Checkpoint 6 — Extraction Review (2026-07-26)

**Status:** awaiting owner rulings.
**Scope:** full Sonnet extraction of the 80-deck compendium corpus, complete.

---

## 1. Completion

| | Result |
|---|---|
| Pages extracted | **857 / 857 (100%)** |
| Decks | **80 / 80** |
| Duplicate pages skipped | 58 (canonical copy extracted instead) |
| Unparseable records | **0** |
| Schema failures | **0** |

Including the v1 corpus: **956 pages carrying full `sections` arrays, 5,258 sections**, mean 5.5
per page. 36 slide archetypes, 75 section archetypes, 16 block schemas linked by ID in use.

---

## 2. Extraction was corrective, not merely additive

**261 pages corrected across 60 of the 80 decks** — three-quarters of the corpus had at least one
error that no schema check could have caught. Six defect classes, detailed in
`workflows/learning/extraction-progress.md`:

| Defect | Scale |
|---|---|
| Topic labels tagged `key-message-banner` instead of `slide-title` | largest single category; true ratio is 3:1 favouring `slide-title` |
| Page-index shifts | **4 decks**, worst losing a page's content entirely |
| **Fabricated** record for a page that does not exist | 1 deck (`others-renew` p011) |
| Rationales swapped between adjacent pages | several decks |
| Tables tagged `chart-zone` | widespread |
| Title-banner blindness | 1 deck, and it **manufactured a false 50/50 hybrid** |

**Consequence for synthesis, non-negotiable:** section aggregates must be rebuilt from extracted
`sections`, never from pass-1 `coarse_sections`. The existing `section-aggregate.json` over-counts
`key-message-banner` and under-counts `slide-title`, and any spec derived from it inherits that
inversion into every generated slide header.

---

## 3. The engineered blocks are grounded

The stated purpose of expanding the corpus. Counting **only `linked_block_schema_ids` entries**
(prose mentions and rejections excluded — an earlier looser count was wrong in both directions):

| Block | Before | Now |
|---|---|---|
| `blk.two-by-two-matrix.001` | **zero** | **12 decks** |
| `blk.funnel-diagram.001` | 1 deck, capped 0.55 | 7 decks |
| `blk.flywheel-diagram.001` | 1 deck, capped 0.55 | 7 decks |
| `blk.issue-tree.001` | **zero** | 6 decks |
| `blk.pyramid-diagram.001` | **zero** | 3 decks |

All five clear a multi-source bar. `pyramid-diagram` is materially the weakest and should be
scored lower rather than grouped with the others. The two previously corpus-grounded blocks were
capped at 0.55 *because* they were single-source; that cap is no longer justified.

The evidence is trustworthy because agents consistently **declined** near-misses with stated
reasons: a descending bar chart is not a funnel, fan-out spokes are not a flywheel, a land-parcel
schematic is not a pin map, a slide labelled "funnel" with no taper is not a funnel.

---

## 4. Rulings requested

### 4a. Promote `legend-key`? — **24 decks**
A colour/icon key mapping symbols to meanings. Recommend **yes**; the best-evidenced candidate in
the corpus by a wide margin. Sub-question: are the *colour-band* legend and the *icon* legend one
archetype or two?

### 4b. Promote `closing-valediction`? — **15 decks**
Measured by content, since agents had no slug for it. Currently scattered across five archetypes:
`slide-title` (7), `executive-takeaway` (7), `hero-visual` (2), `reference-list` (1),
`next-step-callout` (1). Includes two v1 decks, so not a compendium artefact.

Recommend **yes**, and note the damage is not the miscount: **`executive-takeaway` is supposed to
mean the condensed conclusion, and half its occurrences here are the word "Thanks"**. Generation
built on those counts could place a valediction where the argument's conclusion belongs.

### 4c. Re-parameterise `blk.two-by-two-matrix.001` to N x N?
**Three decks** produced 3x3 grids that agents correctly rejected because the block specifies four
quadrants (`tatasteel` p006, `asianpaintschainreaction` p007, `flipkart-wired` p006). Two more
produced *plotted-point* variants with continuous axes and no drawn cross-lines (`renew-relead`
p012 with 21 plotted points; `itc-interrobang` p010 with 13).

Recommend **yes** — widen to an `N x N` parameter and allow a plotted variant. The construction
geometry is unchanged; only the cell count and marker style differ. This is the best-evidenced
block, so its scope being too narrow costs the most.

### 4d. Appendix register — position or content? *(no recommendation is obviously right)*
`strategy-renew-relead-8-0` p016-p019, p022, p023 sit after the appendix divider and are visually
degraded — no deck chrome, pasted third-party screenshots, one carrying **another organisation's
logo**. An agent reclassified all six to `appendix` primary and asked for a policy ruling.

What makes it hard: **p020 is in the same run but uses the deck's own native header chips.** So
"after the divider" and "visually degraded" are different sets.

- **Position rule** — anything after the divider is `appendix`. Simple; flattens six real archetypes.
- **Content rule** — keep the archetype, add an `appendix-register` flag. Preserves retrieval.

Recommend **content**, because retrieval is the library's purpose. But this decides how much of
the corpus's back half is reachable at all.

### 4e. Logo-only divider — widen `section-divider`, or new archetype?
`renew-relead` p004 is a bare logo canvas with **no text**. The `section-divider` definition I
wrote requires "one large section name". The agent kept the call at 0.65 and proposed
`candidate:brand-bumper` rather than silently stretching the definition. Either widen the
definition or add the candidate — but not by erasing the discriminating signal.

### 4f. Rewrite `blk.chevron-nav-strip.001` — **two documented properties contradicted**
The most-linked block in the corpus.
1. Its `replication_rules` state the strip is *"dropped on the closing slide in every deck"*.
   Corroborated in four decks, **broken** by `accenture-b-school-challenge-2023`.
2. Its `typical_section_archetypes` assume deck wayfinding. At least three decks reuse the exact
   anatomy as a content `phase-row`, one without any active/inactive contrast.

Recommend a full rewrite at synthesis: demote rule 1 to `flexible_rules`, widen the archetype list,
and split or parameterise the wayfinding vs. content-sequence use.

**General lesson:** a rule asserted as *fixed* on 9 decks is more dangerous than a low confidence
score — generation treats it as a constraint, not a default. Every absolute rule in the v1 library
should be re-tested against the expanded corpus.

### 4g. The 62 single-deck candidates — hold?
Recommend **hold, do not promote**. One sighting is not evidence; that is the bar `section-divider`
and `ui-wireframe` had to clear. `candidate:annex-reference-tag` (2 decks) is the only other
multi-deck candidate and is still thin.

Also recorded: two candidates were correctly **dismissed as artefacts** because their slugs merely
restated the slide's topic rather than naming a communicative purpose. That test should be applied
to the whole list before any future promotion round.

---

## 5. Also corrected during this stage

- **`ui-wireframe` is not domain-restricted.** Promoted on 9 pages / 6 decks, all Prod-Analytics,
  and described in the taxonomy as "endemic" to that domain. Final: **26 pages / 14 decks** across
  Marketing, Finance, Strategy and Prod-Analytics — the largest single contributor is a marketing
  deck. Two of the original evidence pages were also wrong: blank "Wire-Frames" placeholders over
  empty space. Taxonomy corrected on both points.
- **`section-divider` evidence corrected.** The promotion note cited a page that is a competitor
  matrix, not a divider. Re-verified; the promotion strengthened rather than weakened.
- **De-duplication was too weak.** Exact hashing found 23 duplicate pages; near-duplicate matching
  found **60**, including five decks that re-export decks already in the corpus — three of them v1
  decks. Corpus is **~81 distinct decks, not 86**.
- **A second watermark survived de-watermarking** — raster-baked, not text. Checkpoint 4's "0
  residual watermark" claim was verified against *text* and could not have detected it. Mitigation
  is instruction-based and working; agents exclude it unprompted.

---

## 6. New block candidates (the 5-block diagram set is incomplete)

Each arrived *with* a documented rejection of the nearest existing block — which is the reasoning a
new block spec needs:

- **3x3 / N x N grid** — 3 decks (see 4c)
- **Rectangular process-flow chain** — 3 decks; linear and loop-back variants
- **Radial hub-and-spoke** — rejected against flywheel: spokes fan out, they do not close
- **Site-plan / land-use schematic** — rejected against pin-marker-map
- Smaller: `testimonial-card`, `dashboard-widget-card`, currency-pill stat badge, and a
  **`persona-card` block** — the library has a `persona-card` *section archetype* but no block.

---

## 7. Open escalations

**79 pages** carry an escalation flag; **40** sit below the 0.70 confidence threshold. Most cluster
into the candidate archetypes above (`business-model-canvas` ×4 pages in one deck,
`company-profile` ×2, `solution-video-showcase`, `global-benchmark-showcase`,
`business-model-pricing`, `incomplete-slide`).

**Before ruling on any hybrid escalation, check whether the page carries an explicit label pass-1
failed to read.** One escalated "genuine 50/50 hybrid" dissolved entirely once the APPENDIX banner
was read. Low pass-1 confidence does not reliably indicate genuine difficulty — it can equally mean
the header was not looked at.

---

## Decisions needed

1. Promote `legend-key`? (24 decks)
2. Promote `closing-valediction`? (15 decks)
3. Re-parameterise `two-by-two-matrix` to N x N + plotted variant?
4. Appendix register: position rule or content rule?
5. Logo-only divider: widen `section-divider` or add `brand-bumper`?
6. Approve the `chevron-nav-strip` rewrite?
7. Hold all 62 single-deck candidates?
8. Proceed to token extraction (84 reports) now, or run synthesis on sections first?
