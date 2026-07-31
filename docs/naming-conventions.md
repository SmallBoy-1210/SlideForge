# Naming Conventions

All identifiers are lowercase kebab-case. IDs are stable once published; renames are
orchestrator decisions and require an index rebuild.

## ID formats

| Entity | Format | Example |
|---|---|---|
| Source | `src.<company>-<event-or-round>` | `src.kotak-national-finale` |
| Observation | `obs.<source-suffix>.p<NNN>` | `obs.kotak-national-finale.p007` |
| Slide archetype | `<slug>` from taxonomy | `recommendation` |
| Section archetype | `<slug>` from taxonomy | `stat-cluster` |
| Design family | `<slug>` (scoped to archetype) | `clean-consulting` |
| Design spec | `spec.<archetype>.<family>.<nnn>` | `spec.recommendation.clean-consulting.001` |
| Block schema | `blk.<name>.<nnn>` | `blk.stat-card.001` |
| Shared token set | `tok.<domain>` | `tok.color-palettes` |
| Section (within a spec/record) | `sec-<slug>` | `sec-key-message` |
| Candidate archetype | `candidate:<slug>` | `candidate:award-wall` |

- `<nnn>` is a zero-padded 3-digit counter scoped to the prefix.
- Source suffix in observation IDs = the part of `source_id` after `src.`.
- Page numbers are 1-based and refer to the **converted/readable PDF**, zero-padded to 3 digits.

## File naming

| Artifact | Location & name |
|---|---|
| Manifest | `source-materials/manifests/<source_id-without-prefix>.yaml` |
| Master inventory | `source-materials/manifests/_inventory.yaml` |
| Observation record | `workflows/learning/observations/<source-suffix>/p<NNN>.yaml` |
| Archetype spec | `design-library/archetypes/<archetype>/README.md` |
| Family spec | `design-library/families/<archetype>--<family>.md` |
| Section library entry | `design-library/sections/<section-archetype>.md` |
| Block schema | `design-library/blocks/<blk-id-without-prefix>.md` |
| Shared tokens | `design-library/shared-tokens/<domain>.md` |
| Index | `design-library/indexes/by-<dimension>.json` + `library-index.json` |

## Text conventions

- Spec files: markdown with YAML frontmatter (frontmatter = the schema-validated record;
  body = human-readable explanation and visual notes).
- YAML: 2-space indent, no tabs. JSON: 2-space indent, UTF-8, LF endings.
- Colors as uppercase hex (`#1A2B3C`) with a plain-language name alongside.
- Positions use a two-part grammar (revised 2026-07-15 after extraction showed strict
  vocabulary destroyed geometry information): `<base-zone> [(qualifier)]`.
  - **Base zones**: `top-band`, `bottom-strip`, `center`, `full-bleed`, `rXcY`; thirds/halves/
    two-thirds of `left|right|top|bottom|upper|lower`; corner compounds `top-left`,
    `top-right`, `bottom-left`, `bottom-right`, `center-left`, `center-right`, `top-center`,
    `bottom-center`; `left-column`/`right-column`; `background`.
  - **Qualifier** (optional, parenthesized): free text refining the zone, e.g.
    `left-third (upper)`, `center (cols 2-6)`, `bottom-strip (full-width, 3-col row)`.
  - Validation warns (does not fail) on unknown bases; synthesis normalizes positions when
    writing `layout_zones` into specs.
