# Output Contract: Structured Slide Spec JSON (stub — finalized in Phase 6)

The primary machine-readable handoff between a downstream orchestrator's chosen design and any
renderer. All other output formats (PPTX JSON, VBA, HTML) are derived from this.

## Envelope (v0 draft)

```json
{
  "contract": "slide-spec-json/v0",
  "design_ref": {
    "spec_id": "spec.recommendation.clean-consulting.001",
    "library_version": "<git ref or index timestamp>"
  },
  "slide": {
    "archetype": "recommendation",
    "canvas": { "aspect_ratio": "16:9" },
    "sections": [
      {
        "section_id": "sec-key-message",
        "section_archetype": "key-message-banner",
        "zone": "top-band",
        "block": "blk.title-bar.001",
        "content": { "<slot_id>": "<value per block content_slots>" }
      }
    ],
    "tokens": { "resolved": "shared tokens + family token_overrides flattened" }
  },
  "provenance": { "chosen_by": "downstream-orchestrator", "fit_notes": "..." }
}
```

## Rules

- Content is supplied per block `content_slots` — the contract carries **content into slots**,
  never freeform drawing instructions.
- Required sections of the spec must be present; optional ones may be omitted; extra sections
  require `"deviation": true` with a note.
- Token values arrive fully resolved (no references) so renderers stay library-agnostic.

## Open items for Phase 6

- Versioning/compatibility policy; slot-level validation errors format; multi-slide batch envelope.
