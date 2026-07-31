"""Build archetype READMEs (Level 2) and all design-library indexes from specs on disk.

Deterministic: reads family/block/section frontmatter + section-aggregate.json + manifests.
Rebuild anytime with: python workflows/learning/build_indexes.py

Outputs:
  design-library/archetypes/<slug>/README.md   (one per archetype with >=1 family or observation)
  design-library/indexes/by-archetype.json
  design-library/indexes/by-family.json
  design-library/indexes/by-section.json
  design-library/indexes/by-source.json
  design-library/indexes/library-index.json
"""
import json
from datetime import datetime, timezone
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
LIB = REPO / "design-library"
AGG = json.loads((REPO / "workflows/learning/section-aggregate.json").read_text(encoding="utf-8"))


def frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    end = text.find("\n---", 3)
    return yaml.safe_load(text[3:end]) if text.startswith("---") and end > 0 else None


def main() -> int:
    issues = []

    blocks = {}
    for f in sorted((LIB / "blocks").glob("*.md")):
        fm = frontmatter(f)
        blocks[fm["block_id"]] = {
            "name": fm["block_name"], "file": f"blocks/{f.name}",
            "confidence": fm.get("confidence"),
            "provenance": fm.get("provenance", "corpus"),
            "sections": fm.get("typical_section_archetypes", []),
            "sources": sorted({r["source_id"] for r in fm.get("source_references", [])})}

    sections = {}
    for f in sorted((LIB / "sections").glob("*.md")):
        fm = frontmatter(f)
        sections[fm["section_archetype"]] = {
            "file": f"sections/{f.name}", "occurrences": fm["occurrences"],
            "confidence": fm["confidence"], "status": fm["status"],
            "parents": fm.get("parent_slide_archetypes", {})}

    families = {}
    for f in sorted((LIB / "families").glob("*.md")):
        fm = frontmatter(f)
        spec_sections = [s.get("section_archetype") for s in fm.get("section_archetypes", [])]
        fam = {
            "spec_id": fm["spec_id"], "name": fm["spec_name"], "file": f"families/{f.name}",
            "archetype": fm["slide_archetype"], "family": fm["design_family"],
            "confidence": fm["confidence"], "status": fm.get("status", "review-required"),
            "sources": sorted({r["source_id"] for r in fm["source_references"]}),
            "sections": spec_sections, "blocks": fm.get("block_schemas", [])}
        # A deliberately-unresolved component choice is a GAP, and FR-9 requires retrieval to
        # return gaps alongside candidates. Without this the index shows a spec whose sections
        # outnumber its blocks and gives no way to tell "nobody linked this yet" from "this zone
        # has several valid blocks and the choice is the caller's" — which is what it means here.
        if fm.get("block_links_pending"):
            fam["block_choice_required"] = fm["block_links_pending"]
        families[fm["spec_id"]] = fam
        for b in fam["blocks"]:
            if b not in blocks:
                issues.append(f"{fm['spec_id']} cites unknown block {b}")
        for s in spec_sections:
            if s and s not in sections and not str(s).startswith("candidate:"):
                issues.append(f"{fm['spec_id']} uses section '{s}' with no library entry")

    comp = AGG.get("composition_by_slide_archetype", {})
    by_archetype = {}
    for arch in sorted({f["archetype"] for f in families.values()} | set(comp.keys())):
        fams = [f for f in families.values() if f["archetype"] == arch]
        by_archetype[arch] = {
            "observations": comp.get(arch, {}).get("observations", 0),
            "families": [{k: f[k] for k in ("spec_id", "name", "confidence", "status", "file")}
                         for f in sorted(fams, key=lambda x: -x["confidence"])],
            "usable_specs": sum(f["status"] == "usable" for f in fams),
            "section_composition": comp.get(arch, {}).get("sections", {})}

    by_section = {}
    for slug, s in sections.items():
        by_section[slug] = dict(s)
        by_section[slug]["in_specs"] = sorted(
            f["spec_id"] for f in families.values() if slug in f["sections"])
        by_section[slug]["blocks"] = sorted(
            bid for bid, b in blocks.items() if slug in b["sections"])

    by_source = {}
    for mf in sorted((REPO / "source-materials/manifests").glob("*.yaml")):
        if mf.name.startswith("_"):
            continue
        m = yaml.safe_load(mf.read_text(encoding="utf-8"))
        sid = m["source_id"]
        by_source[sid] = {
            "original_path": m["original_path"], "pages": m["page_count"],
            "company": m.get("company"), "competition": m.get("competition"),
            "specs": sorted(f["spec_id"] for f in families.values() if sid in f["sources"]),
            "blocks": sorted(bid for bid, b in blocks.items() if sid in b["sources"])}

    weak = sorted(a for a, d in by_archetype.items() if d["usable_specs"] < 2)
    # A spec with no linked block is fully described and not buildable: retrieval returns it and
    # generation has nothing concrete to instantiate. Nothing else complains about this —
    # `block_schemas` is not schema-required, so validation and indexing both pass — and half the
    # library was in that state before anyone tried to build a slide. Surface it as a metric.
    unbuildable = sorted(f["spec_id"] for f in families.values()
                         if f["status"] == "usable" and not f.get("blocks"))
    master = {
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "taxonomy_version": "v1 (promotions of 2026-07-15 included)",
        "counts": {"sources": len(by_source),
                   "observations": AGG.get("pages_counted", 0),
                   "section_entries_observed": AGG.get("total_section_entries", 0),
                   "family_specs": len(families), "section_entries": len(sections),
                   "blocks": len(blocks), "shared_token_docs": 5,
                   "usable_family_specs": sum(f["status"] == "usable" for f in families.values()),
                   "review_required_family_specs": sum(
                       f["status"] != "usable" for f in families.values())},
        "review_required": sorted(f["spec_id"] for f in families.values()
                                  if f["status"] != "usable"),
        "weak_archetypes": weak,
        "usable_specs_without_blocks": unbuildable,
        "candidate_archetypes_pending_ruling": sorted(
            a for a in by_archetype if a.startswith("candidate:")),
        "integrity_issues": sorted(set(issues)),
    }

    out = LIB / "indexes"
    out.mkdir(exist_ok=True)
    for name, data in [("by-archetype", by_archetype), ("by-family", families),
                       ("by-section", by_section), ("by-source", by_source),
                       ("library-index", master)]:
        (out / f"{name}.json").write_text(json.dumps(data, indent=2, sort_keys=True) + "\n",
                                          encoding="utf-8")

    for arch, d in by_archetype.items():
        if arch.startswith("candidate:"):
            # Proposed, not promoted. No canonical folder until the orchestrator rules on it;
            # the colon is also an illegal path character on Windows.
            continue
        folder = LIB / "archetypes" / arch
        folder.mkdir(parents=True, exist_ok=True)
        lines = [f"# Slide Archetype: {arch}", "",
                 f"Definition: [docs/slide-archetype-taxonomy.md](../../../docs/slide-archetype-taxonomy.md). "
                 f"Observations in corpus: **{d['observations']}**. Generated by build_indexes.py — do not hand-edit.", "",
                 "## Families"]
        if d["families"]:
            lines += ["", "| Spec | Confidence | Status |", "|---|---|---|"]
            lines += [f"| [{x['name']}](../../{x['file']}) (`{x['spec_id']}`) | {x['confidence']} | {x['status']} |"
                      for x in d["families"]]
        else:
            lines.append("\n_No families yet — archetype observed only as secondary or not at all (weak archetype)._")
        lines += ["", "## Learned section composition (share of observations containing each section)", ""]
        secs = d["section_composition"]
        if secs:
            lines += ["| Section archetype | Present in | Required votes |", "|---|---|---|"]
            lines += [f"| {s} | {v['share']:.0%} ({v['present_in']}/{d['observations']}) | {v['required_votes']} |"
                      for s, v in list(secs.items())[:12]]
        else:
            lines.append("_No observation-level composition data._")
        lines.append("")
        (folder / "README.md").write_text("\n".join(lines), encoding="utf-8")

    print(f"archetypes: {len(by_archetype)}  families: {len(families)}  "
          f"sections: {len(sections)}  blocks: {len(blocks)}")
    print(f"usable specs: {master['counts']['usable_family_specs']}  "
          f"weak archetypes: {len(weak)}")
    print(f"usable specs with NO block (described but not buildable): {len(unbuildable)}")
    for s in unbuildable[:8]:
        print(f"  - {s}")
    print("integrity issues:", len(master["integrity_issues"]))
    for i in master["integrity_issues"][:12]:
        print(f"  - {i}")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
