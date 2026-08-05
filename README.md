# SlideForge

A Claude Code plugin that turns a slide brief into a **real, editable PowerPoint file** — native
shapes, real tables, real charts, and parametric diagrams (funnel, flywheel, pyramid, issue-tree,
2×2, process-flow) drawn as editable geometry rather than pasted pictures.

The design decisions are not invented. They are learned from **89 consulting and case-competition
decks** (857 pages), synthesised into 127 design-family specs, 33 section archetypes, and 27
component blocks — each carrying its source references, a confidence score, replication rules and
anti-patterns.

---

## Install

```
/plugin marketplace add <your-github-user>/SlideForge
/plugin install slideforge@slideforge
```

Then install the Python dependencies — **the plugin cannot do this for you**:

```
pip install -r requirements.txt
```

Without them the generation scripts fail with an `ImportError` and nothing in the plugin will
explain why.

**Prerequisites:** Python 3.10+, and the packages in [requirements.txt](requirements.txt).

---

## Quick start

```
/slideforge:retrieve-design  a slide arguing our conversion problem is stock, not demand
```

You get ranked design candidates with slide-level and section-level fit scores, confidence,
warnings, and gaps. **It will not pick one for you** — see *Who decides* below.

Then:

```
/slideforge:make-slide  spec.diagnosis.chevron-nav-dense-evidence-dashboard.001  pptx
```

### What's available

| Command | Does |
|---|---|
| `/slideforge:retrieve-design` | Ranked design candidates for a slide intent |
| `/slideforge:make-slide` | Generate the slide (spec JSON / PPTX / VBA / HTML preview) |
| `/slideforge:learn-design` | Learn from **your own** sample decks |
| `/slideforge:build-library` | Re-synthesise the library after learning |
| `/slideforge:rebuild-index` | Rebuild indexes after any library change |
| `/slideforge:ingest-samples` | Manifests + renders only, no classification |

---

## Who decides the design

**SlideForge never finalises a design choice.** Retrieval returns *candidates* with fit detail and
warnings; the choice belongs to you (or to your project's orchestrating agent). This is deliberate
— a library that silently picks for you produces decks where every slide looks the same, which is
the single most common failure mode this project has observed in real use.

---

## Platform notes

- **Building `.pptx` works everywhere** — pure `python-pptx`, no Office required.
- **Render verification is Windows-only.** Exporting a built deck to PDF uses PowerPoint COM
  automation. On macOS or Linux you can still build decks; you just can't run the automated
  look-at-it step. Open the file in PowerPoint or LibreOffice and check it by eye instead.
- Icons are SVG parsed into native editable shapes, so they work on every platform.

---

## What you get, and what you don't

**Ships (~21 MB):** the full design library — 127 family specs, 33 sections, 27 blocks, 5
shared-token files, indexes, schemas, generation contracts, the PPTX builder, the pre-fit checker,
and three MIT icon sets (Feather, Tabler, Phosphor with six weights).

**Does not ship:** the 89 source decks they were learned from. They are gitignored and not
redistributable. `learn-design` and `build-library` therefore work only on **your own** corpus —
point them at your decks and the library extends. The observation records ship for traceability,
not for re-derivation.

---

## Honest limits

- **The corpus is concentrated.** 62 of the 75 decks that name an institution are from one
  business school (83%), and 14 teams authored more than one deck. Treat this as a strong
  *consulting/case-competition* vocabulary, not a universal design system.
- **A third of the specs are `usable`.** 42 of 127 clear the 0.70 confidence bar; the rest are
  marked `review_required` and retrieval says so. Three archetypes — `agenda`, `timeline`,
  `financial-waterfall` — have no spec at all yet.
- **Look at the render.** A slide can pass every schema check, honour every replication rule, and
  still be visually wrong. The build step catches the mechanical subset (legibility floor,
  off-canvas geometry, overlap, palette drift); none of that replaces opening the file.

---

## Licence

Icon sets are MIT (Feather, Tabler, Phosphor) — see
[design-library/assets/icons/LICENSE.md](design-library/assets/icons/LICENSE.md). The learned
design specs describe patterns observed across many decks; no source deck content is redistributed.
