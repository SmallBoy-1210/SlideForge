# Review Checklist

Used at the three human checkpoints (manifest review, classification review, library review)
and whenever a spec is promoted to `usable`.

## Checkpoint 1 — Manifest review (after ingestion)

- [ ] Every source file in `Case Competition PPT/` appears in exactly one manifest
- [ ] Page counts present for every non-excluded source
- [ ] Corrupt/zero-byte files are `status: excluded` with a quality flag
- [ ] Duplicate suspects hash-compared and flagged
- [ ] `source_class` (solution-deck vs brand-exemplar) assigned and sensible
- [ ] Learning priorities agreed by owner

## Checkpoint 2 — Classification review (after Stage 4)

- [ ] Coverage: % of pages with a non-`unclassified` archetype meets expectation (target ≥ 90%)
- [ ] Confidence distribution reviewed; review-required queue triaged
- [ ] All `candidate:` archetype/section proposals decided (promote / map to existing / reject)
- [ ] Hybrid slides carry `secondary_archetype`
- [ ] Spot-check ≥ 1 slide per source against its record

## Checkpoint 3 — Library review (after synthesis, before skills)

- [ ] Every spec validates against its schema (spec-validator clean run)
- [ ] Every spec traceable: `source_references` resolve to real manifest IDs and pages
- [ ] Explainability present: archetype rationale, fixed vs flexible rules, anti-patterns non-empty
- [ ] Section composition (required/optional + ordering) recorded per family spec
- [ ] Section library entries exist for every section archetype observed ≥ 2 times
- [ ] Single-source specs capped at review-required unless explicitly promoted
- [ ] Shared tokens vs family overrides split reviewed (no brand values leaked into shared tokens)
- [ ] Indexes rebuilt and consistent with specs on disk
- [ ] Weak-archetype gap list produced (archetypes with 0-1 usable specs)

## After any agent edits library files (added 2026-07-28)

- [ ] **Re-parse every touched file's frontmatter.** Agents write prose list items as unquoted YAML
      scalars, and a sentence containing `": "` then parses as a mapping key — the document stops
      loading and the file looks fine to the eye. Two of three agents in one anatomy-verification
      wave produced this, in blocks whose evidence fields were otherwise perfect. Run
      `python workflows/learning/repair_block_yaml.py --check`, and `--only <files>` to repair.
- [ ] **Never repair a file while its agent is still running.** Scope repairs to files whose agent
      has reported. A concurrent edit in this project once had an agent read the harness's
      file-modified notice as an instruction and strip a correct flag.
- [ ] **Check for defensive boilerplate that was not observed.** One agent added a "do not record
      the Crack Tank watermark" anti-pattern to blocks in decks that carry no watermark, and said
      so. Corpus-hygiene rules belong in `token-synthesis-rules.md`, not replicated into every
      block's `anti_patterns`, where they crowd out real design boundaries.
- [ ] **Confirm the agent stayed in its lane** — `source_references`, `confidence`,
      `corpus_evidence`, `provenance` and `block_id` are derived mechanically and must survive an
      anatomy edit unchanged.

## Per-spec promotion (review-required → usable)

- [ ] Confidence justified per [confidence-rubric.md](confidence-rubric.md)
- [ ] Replication rules sufficient for a stranger to reproduce the layout
- [ ] Content-fit rules state volume limits (e.g. max options, max stats)
- [ ] Downstream generation notes mention any format-specific traps (PPTX/VBA/HTML)
