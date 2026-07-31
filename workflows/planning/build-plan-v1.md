# SlideForge — Design Intelligence Library: Build Plan (Planning Only, v1)

## Context

The PRD ([src/SlideForge_PRD.md](src/SlideForge_PRD.md)) calls for a Claude Code-native, project-agnostic slide design intelligence system that learns from sample decks/PDFs, organizes findings into an archetype-based design library, and exposes it via reusable skills/commands. Design intelligence is captured at two linked levels — slide archetype and section archetype. This library **learns and serves** design options; the **downstream project's orchestrator** always makes the final design choice. This run is planning only — no files created until approval.

**Note on repo state:** `src/SlideForge_Design_Spec.md`, `src/SlideForge_Tech_Stack.md`, and `src/SlideForge_TODO.md` are staged in git but deleted from the working tree, and they describe a *different* product (a SlideForge web application with Next.js/Supabase). The working-tree PRD is the master instruction per your directive; the web-app docs are treated as out of scope (confirmation requested in §9).

---

## 1. Project understanding

This project builds a **design intelligence and retrieval layer** inside Claude Code: it ingests the 24 case-competition PPT/PDF files in `Case Competition PPT/`, classifies every slide at two levels (slide archetype = the slide's overall purpose; section archetype = the purpose of each major zone within the slide), extracts shared design tokens, layout rules, block schemas, and replication rules, and synthesizes everything into a human-readable, machine-queryable design library served through reusable skills and commands.

**Library-building vs. downstream generation:** This workflow *builds and maintains* the library (learning → storage → indexing → retrieval APIs). It never finalizes a design decision for a target project. Downstream slide-generation projects query the library for candidate designs with slide-level and section-level fit notes, and *that project's orchestrator* selects the final design and drives generation using the library's output contracts.

## 2. Proposed system architecture

### Core layers (per NFR-5, strictly separated)

1. **Ingestion layer** — file inventory, PPTX→PDF conversion, manifest creation, page/slide accounting. Output: `source-materials/manifests/`.
2. **Learning layer** — per-slide classification (slide archetype + section archetypes), design extraction (tokens, layout zones, blocks, rules), producing raw per-slide *observation records* before any synthesis.
3. **Storage layer** — the design library: shared tokens, archetype specs, family variants, section-archetype library, block schemas — all as markdown-with-YAML-frontmatter specs validated against JSON schemas.
4. **Retrieval layer** — indexes + a `retrieve-design-options` skill that returns *candidates* with dual-level fit scores (slide fit + section fit), mismatch warnings, and confidence — never a single auto-final answer (FR-9/9A).
5. **Generation layer** — output contracts only (structured slide-spec JSON, PPTX-compatible JSON, VBA, HTML preview) plus a `generate-slide-from-spec` skill that consumes a spec *already chosen* by a downstream orchestrator.

### Role of the downstream orchestrator
A future project imports/references this repo, calls `retrieve-design-options` with a content brief, receives ranked candidates with slide-archetype fit, section-structure fit, gaps, and warnings, chooses one (possibly composing section patterns when full-slide matches are weak, per FR-5A), then calls `generate-slide-from-spec`. Decision authority lives entirely downstream (FR-9, §21).

### Data flow
```
source files → manifest → per-page renders/reads → observation records (per slide)
→ synthesis (families, section library, tokens) → design-library specs → indexes
→ retrieval (candidates + fit) → [downstream orchestrator decides] → generation contracts
```

## 3. Repository structure

```
/
├── CLAUDE.md                        # project memory: mission, conventions, workflow entry points
├── .claude/
│   ├── skills/                      # learn-slide-design, build-design-library,
│   │                                #   retrieve-design-options, generate-slide-from-spec
│   ├── commands/                    # learn-design, build-library, retrieve-design, make-slide,
│   │                                #   ingest-samples, rebuild-index
│   └── agents/                      # subagent definitions (see §5) with model tiers
├── source-materials/
│   ├── decks/                       # PPTX sources (moved from "Case Competition PPT/")
│   ├── pdfs/                        # PDF sources
│   ├── images/                      # exported slide images / screenshots
│   ├── converted/                   # PPTX→PDF/PNG conversions (generated, gitignored if large)
│   └── manifests/                   # per-source YAML manifests + master inventory
├── design-library/
│   ├── shared-tokens/               # Level 1: palettes, typography, spacing, icon/chart tendencies
│   ├── archetypes/                  # Level 2: one folder per slide archetype (spec + notes)
│   ├── sections/                    # Level 3: reusable section-archetype library (FR-5A)
│   ├── families/                    # Level 4: variants within archetypes
│   ├── blocks/                      # Level 5: component block schemas
│   ├── indexes/                     # JSON indexes: by-archetype, by-section, by-family, by-source
│   └── schemas/                     # JSON Schemas: design-spec, section-entry, block, manifest
├── workflows/
│   ├── planning/                    # this plan, phase checklists, review checkpoints
│   ├── ingestion/                   # conversion scripts/notes
│   ├── learning/
│   │   └── observations/            # raw per-slide observation records (pre-synthesis)
│   ├── retrieval/                   # retrieval logic docs, fit-scoring rules
│   └── generation/                  # output contracts (slide-spec JSON, PPTX JSON, VBA, HTML)
├── examples/                        # worked retrieval + generation examples
├── output/                          # generated artifacts from test runs
└── docs/                            # taxonomy, conventions, naming, review checklist
```

**Rationale:** mirrors PRD §13 with two deliberate additions — `design-library/sections/` (required by FR-5A but missing from the PRD tree) and `workflows/learning/observations/` (keeps raw per-slide records separate from synthesized specs, enabling incremental re-synthesis per FR-10 and traceability per NFR-4). `source-materials/converted/` isolates generated renders from originals.

## 4. Taxonomy proposal

### Slide archetypes (v1 — PRD Level 2 + case-competition extensions)

PRD baseline: `title`, `executive-summary`, `agenda`, `diagnosis`, `recommendation`, `implementation`, `process`, `comparison`, `roadmap`, `timeline`, `market-sizing`, `org-structure`, `kpi-dashboard`, `financial-waterfall`, `quote-callout`, `conclusion`.

Proposed additions (motivated by the actual source corpus — case-competition solution decks):
- `problem-framing` — restating the case problem / context setting
- `research-methodology` — surveys, sample sizes, approach
- `customer-persona` / `segmentation` — target-user profiles
- `competitive-landscape` — competitor mapping, positioning grids
- `solution-overview` — the "big idea" pitch slide
- `go-to-market` — channel/launch strategy
- `financial-projection` — revenue/cost projections, ROI, unit economics
- `risk-mitigation` — risk matrix with mitigations
- `appendix` / `backup` — dense supporting detail
- `team-intro` — team credentials (common in competition decks)

Each archetype gets: definition, discriminating signals, typical section composition (required vs. optional section archetypes + common ordering, per FR-4B), and known families. The taxonomy is **open**: classifiers may propose `candidate:` archetypes, which only the orchestrator can promote.

### Section archetypes (v1 — PRD Level 3, adopted as-is plus extensions)

PRD baseline: slide title/kicker, key message banner, executive takeaway, supporting rationale, evidence block, insight card, stat cluster, timeline band, phase row, workstream lane, owner/responsibility box, dependency note, comparison criterion row, option column, chart zone, recommendation panel, implementation step, risk/mitigation box, next-step callout, source/footnote strip.

Proposed additions: `logo-strip / branding zone`, `page-number / deck-navigation tab`, `framework diagram zone` (2×2s, funnels, pyramids — endemic in consulting decks), `persona card`, `assumption note`, `annotation layer` (callout arrows/highlights over charts).

### Relationship model (linked layers)

```
Slide Archetype (purpose of the whole slide)
  1 ── n  Design Family (visual variant of that archetype, e.g. recommendation/clean-consulting)
             each family spec declares:
  n ── m       Section Archetypes (purpose of each zone; required/optional, ordering, position)
                  each section entry links to:
  n ── m           Block Schemas (concrete reusable component structures)
Shared Tokens cut across everything; brand systems live as family-level overrides referencing tokens.
```

- **Slide archetype ↔ section archetype** are separate but linked vocabularies: the same section archetype (e.g. `stat cluster`) appears across many slide archetypes; each slide-archetype spec records which sections are required/optional and their common orderings (FR-4B).
- **Design family** = a slide archetype + a coherent visual treatment; the same section archetype can look different across families (recorded as per-family section treatments).
- **Block schema** = the concrete, generation-ready component contract a section instantiates. Retrieval works at any level: full spec, family, or section-composition when full-slide matches are weak (FR-5A).

## 5. Subagent strategy

### Principle
The orchestrator (Fable/Opus tier — this session) owns architecture, taxonomy, synthesis, conflict resolution, and review gates. High-volume, narrow, rubric-driven work is delegated to Haiku; per-slide visual analysis requiring moderate judgment goes to Sonnet; nothing above Sonnet runs in bulk.

### Delegated to lighter subagents

| Task | Tier |
|---|---|
| File inventory, hashes, duplicate detection, manifest YAML | Haiku |
| Page/slide counting, PPTX→PDF conversion driving | Haiku |
| First-pass slide-archetype classification against the frozen taxonomy rubric | Haiku |
| First-pass section labeling (coarse zones + candidate archetype tags) | Haiku |
| Naming normalization, index generation/rebuild | Haiku |
| Schema conformance checking of every spec/observation record | Haiku |
| Detailed per-slide observation records: layout zones, visual weights, section→block links, token readings | Sonnet |
| Deck-level token extraction (palette, typography, spacing rhythm per source) | Sonnet |
| Re-classification of low-confidence slides (escalated from Haiku) | Sonnet |
| Drafting replication-rule candidates per family (for orchestrator review) | Sonnet |

### Retained by the orchestrator (strong model)

- Taxonomy design and any promotion of `candidate:` archetypes
- Ambiguous/hybrid slide interpretation (final say after Sonnet escalation)
- Synthesis of design families from clustered observations; merging conflicting evidence across decks
- Defining replication rules, fixed-vs-flexible rules, anti-patterns, confidence assignment
- Architecting skills, commands, schemas, and library structure
- Escalation criteria definition; retrieval fit-scoring logic; downstream orchestration contract
- All review/approval checkpoints with you

### Recommended subagents to create later (`.claude/agents/`)

| Subagent | Model | Responsibility |
|---|---|---|
| `source-inventory` | Haiku 4.5 | Inventory files, sizes, hashes, dupes; emit manifests; count pages/slides |
| `slide-classifier` | Haiku 4.5 | Batch first-pass slide-archetype + coarse section labels with confidence scores |
| `section-extractor` | Sonnet 5 | Full observation record per slide: sections, positions, visual weight, block links |
| `token-extractor` | Sonnet 5 | Per-deck shared-token readings (colors, type, spacing, icon/chart style) |
| `spec-validator` | Haiku 4.5 | Validate every record/spec against JSON schemas; report violations |
| `index-builder` | Haiku 4.5 | Rebuild all design-library indexes from specs |
| `family-synthesizer` | Sonnet 5 (drafts) | Cluster observations into candidate families; orchestrator approves/merges |

### Escalation rules (lighter → stronger)

1. Haiku classification confidence **< 0.70**, or two Haiku passes disagree → re-run at Sonnet.
2. Sonnet confidence still **< 0.70**, hybrid slide (two archetypes fit), or a proposed new `candidate:` archetype/section → escalate to orchestrator.
3. Schema validation failure persisting after 2 correction attempts → orchestrator.
4. Any conflict between decks on family definition or token values → orchestrator (never auto-merged).
5. Slides that are unreadable/low-quality renders → flagged in manifest, orchestrator decides skip/rerender.

## 6. Plan of action

**Phase 0 — Approvals & source hygiene** (blocked on §9 answers): resolve corrupt/duplicate files, confirm scope of problem-statement PDFs, confirm PPTX conversion method.

**Phase 1 — Scaffolding** (first thing created after approval): CLAUDE.md, full folder tree, JSON schemas (design-spec per PRD §15, section entry, block, manifest, observation record), taxonomy v1 doc, conventions/naming docs, subagent files, output-contract stubs. *Schemas and taxonomy come first because every downstream record validates against them.*

**Phase 2 — Ingestion**: move/organize sources, convert 3 PPTX files, `source-inventory` builds manifests with page counts and dedupe report. *Checkpoint: manifest review.*

**Phase 3 — Classification**: `slide-classifier` (Haiku) first pass over all pages in ≤20-page batches → escalation ladder → every slide has archetype + coarse sections + confidence. *Checkpoint: classification coverage report + candidate-archetype review with you.*

**Phase 4 — Extraction**: `section-extractor` + `token-extractor` (Sonnet) produce observation records for all classified slides; `spec-validator` gates each batch.

**Phase 5 — Synthesis** (orchestrator-led): cluster into families, build section library, merge tokens, assign confidence, write archetype/family/section/block specs, build indexes. *Checkpoint: library review with you before skills are written against it.*

**Phase 6 — Skills & commands**: implement the 4 skills + 6 commands against the now-stable structure.

**Phase 7 — Validation**: retrieval tests by slide archetype and by section structure; generation-readiness dry run on 2–3 specs; weak-archetype gap report (success metrics from PRD §17).

**What waits until after review:** all of Phases 2–7; within Phase 1, only structure/schemas/taxonomy are created first — no library content, no skills, until their upstream artifacts are reviewed.

## 7. Learning workflow

**Ingestion.** PDFs are read directly with Claude's native PDF vision (Read tool, ≤20 pages per request — large decks like the 61 MB Diageo file are processed in chunks, rendered to page images if the PDF is scan-heavy). PPTX files are converted once to PDF (proposed: PowerPoint COM automation on this Windows machine; fallback LibreOffice) into `source-materials/converted/`. `source-inventory` emits one YAML manifest per source (file, type, pages, hash, quality flags) plus a master index.

**Slide classification (two-pass ladder).** Pass 1: Haiku `slide-classifier` processes page batches against the frozen taxonomy rubric, emitting `{page, slide_archetype, confidence, coarse_sections[], candidate_flags[]}`. Pass 2: low-confidence/hybrid slides re-run at Sonnet. Residual ambiguity and all `candidate:` archetype proposals go to the orchestrator. Every slide ends with an archetype, even if `unclassified` (tracked as a coverage metric).

**Section-archetype extraction.** For each classified slide, Sonnet `section-extractor` writes an observation record implementing FR-4A: `section_id`, `section_archetype`, `parent_slide_archetype`, `relative_position` (grid-zone notation), `visual_weight`, `content_role`, `repeated_or_unique`, `linked_block_schemas`, plus layout-zone geometry and local token readings. Records are stored per-slide in `workflows/learning/observations/` and schema-validated by Haiku before acceptance — raw observations stay separate from the synthesized library so new decks can be added incrementally (FR-10).

**Library synthesis.** The orchestrator clusters observation records: recurring visual treatments within an archetype → design families; recurring section patterns across archetypes → the reusable section library with required/optional status and common orderings per slide archetype (FR-4B); recurring components → block schemas; cross-deck signals → shared tokens, with institution-specific styles kept as family-level overrides. Each synthesized spec follows PRD §15 exactly, including `source_references` (traceability), `confidence`, `replication_rules`, `flexible_rules`, and `anti_patterns` (explainability). Indexes are rebuilt by Haiku at the end.

## 8. Key artifacts to create after approval

- **CLAUDE.md** — mission, the two-level design principle, orchestrator-authority rule, workflow entry points, conventions pointers
- **Skills** — `learn-slide-design`, `build-design-library`, `retrieve-design-options`, `generate-slide-from-spec`
- **Commands** — `learn-design`, `build-library`, `retrieve-design`, `make-slide`, plus `ingest-samples`, `rebuild-index`
- **Schemas** — `design-spec.schema.json` (PRD §15), `section-entry.schema.json`, `block-schema.schema.json`, `manifest.schema.json`, `observation-record.schema.json`, and the four output contracts (slide-spec JSON, PPTX-compatible JSON, VBA notes, HTML preview)
- **Indexes** — `by-archetype.json`, `by-section.json`, `by-family.json`, `by-source.json`, master `library-index.json`
- **Conventions** — naming conventions, library conventions, review checklist, confidence rubric
- **Design-library structure** — token docs, archetype folders, family folders, section library, block docs (populated in Phases 4–5)
- **Subagent files** — the 7 agents in §5 with model frontmatter and escalation instructions
- **Docs** — slide-archetype taxonomy, section-archetype taxonomy, this plan archived under `workflows/planning/`

## 9. Open questions and assumptions

**Questions needing your confirmation:**

1. **Stale web-app docs**: `SlideForge_Design_Spec.md` / `Tech_Stack.md` / `TODO.md` (staged in git, deleted from disk) describe a SlideForge *web application*. Confirm they're out of scope and the PRD alone governs. Should I unstage/remove them from the index during scaffolding, or leave git state untouched?
2. **Corrupt files**: `Accenture Problem Statement.pdf` and `Accenture Solution.pdf` are **0 bytes**. Drop them (the 3 MB `Accenture B-School Challenge- National Finalist.pdf` remains usable), or will you re-supply?
3. **Likely duplicates**: `Publicis Sapienet Product Spotlight- National Finalist.pdf` (2.4 MB) vs `Publicis Sapient Product Spotlight National Finalist.pdf` (1.8 MB) — keep one, or are they different rounds?
4. **Problem-statement PDFs** (~7 files, company-authored): include as learning sources (they carry corporate brand-design signals) or learn only from solution decks? *Recommendation: include, tagged `source_class: brand-exemplar`, lower priority.*
5. **PPTX conversion**: is desktop PowerPoint installed (COM export)? Otherwise LibreOffice or python-pptx+render fallback.
6. **Confidence threshold**: propose **0.70** as the usable/review-required cut (PRD §19). OK?
7. **Brand systems**: propose storing institutional styles as **family-level overrides** referencing shared tokens (not separate token sets). OK?
8. **First-release bias**: corpus is 100% consulting/case-competition — optimize v1 taxonomy for that (as proposed in §4)?
9. **Storage format**: markdown + YAML frontmatter for specs (human-editable, NFR-2) with JSON indexes/schemas. OK?
10. **Source relocation**: move files from `Case Competition PPT/` into `source-materials/{decks,pdfs}/` (renamed per naming conventions, originals preserved), or leave in place and reference?

**Assumptions (proceeding on these unless corrected):**
- Corpus is the 24 files in `Case Competition PPT/`; no other sources at build time.
- Slide extraction happens inside Claude Code (native PDF vision + local PPTX→PDF conversion); no external preprocessing service.
- Model tiers available for subagents: Haiku 4.5, Sonnet 5; orchestrator remains this session's strong model.
- The library is consumed by downstream projects via file reference/import of this repo; no server/API layer in this phase.
- Estimated corpus size ≈ 300–500 pages total (exact counts produced by Phase 2 inventory).

## 10. Approval checkpoint

Before creating any files, I need your approval on: **(a)** the repository structure (§3), **(b)** the two-level taxonomy v1 including the proposed archetype additions (§4), **(c)** the subagent roster, model tiers, and escalation rules (§5), **(d)** the phase order with its three review checkpoints (§6), and **(e)** answers to questions 1–10 in §9 — at minimum questions 1, 2, 4, and 5, which block Phase 0/2. On approval, I will begin with Phase 1 scaffolding only (structure, schemas, taxonomy, conventions, subagent files) and pause at the manifest-review checkpoint before any classification runs.
