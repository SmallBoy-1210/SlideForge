# Product Requirements Document
## Product Name
Universal Slide Design Library for Claude Code

## Version
0.1

## Status
Draft for build planning

## Owner
Sourav

## Primary Build Environment
Claude Code

## 1. Product Vision
Build a reusable, project-agnostic slide design intelligence system inside Claude Code that learns from sample presentations and PDFs, converts them into a comprehensive design library, and exposes that library through reusable skills and commands for future slide-generation projects.

The system should not directly make the final design decision for every downstream project.
Instead, it should:
1. learn design patterns from source materials,
2. organize them into reusable archetype-based design specs,
3. provide retrieval and generation capabilities,
4. allow the orchestrator of a target project to choose which learned design to apply.

## 2. Problem Statement
Current AI infographic generation workflows are too generic for serious consulting, academic, and business presentation use cases.
Slides differ heavily by purpose: recommendation slides, implementation slides, market-sizing slides, process slides, executive summaries, diagnostics, and timelines all require different layout logic, hierarchy, and visual rhetoric.

A generic image-generation workflow cannot reliably produce:
- editable PowerPoint-ready structures,
- slide-type-aware design choices,
- reusable institutional design patterns,
- controllable outputs across projects.

There is a need for a Claude Code-native system that can:
- learn from existing high-quality decks and PDFs,
- extract repeatable slide design rules,
- build a reusable design library,
- support downstream generation without hardcoding one design style.

## 3. Core Objective
Create a Claude Code project that analyzes all provided PPT/PDF source materials into a comprehensive and reusable design library.
This library must be usable across future projects through skills, commands, and structured design specs.
The final decision of which design to use in a target project will always be made by that project’s orchestrator.

## 4. Goals
### Primary Goals
- Analyze sample presentations and PDFs into structured slide design knowledge.
- Separate design knowledge by slide archetype rather than using one universal design pattern.
- Build a reusable design library that can be imported or referenced by other Claude Code projects.
- Generate Claude Code project artifacts required to operate the library:
  - CLAUDE.md
  - skills
  - command files
  - taxonomy files
  - design spec schemas
  - output contracts
  - indexing files
- Support editable downstream outputs such as structured slide JSON, PPTX-compatible JSON, VBA, and HTML previews.
- Keep design selection separate from design storage; downstream orchestrators choose the final design.

### Secondary Goals
- Identify shared tokens across decks such as color systems, typography tendencies, spacing patterns, and icon styles.
- Detect institution-specific or author-specific slide families.
- Enable multiple design variants within the same slide archetype.
- Make the library maintainable and incrementally expandable as new sample decks are added.

## 5. Non-Goals
- Do not build a final end-user slide editor in this phase.
- Do not attempt to auto-perfect every slide from a single prompt without structured inputs.
- Do not rely on NotebookLM infographic generation as the primary design engine.
- Do not flatten everything into image-only output.
- Do not let the learning engine unilaterally decide the design for downstream projects.

## 6. Key Product Principle
The system is a design intelligence and retrieval layer, not the final project lead.
It learns, stores, indexes, and serves design options.
The orchestrator in the target project decides which design archetype, family, or template should be used.

The system must reason at two structural levels:
1. slide archetype: the overall purpose of the slide
2. section archetype: the purpose of each major section within the slide

Design learning is incomplete unless both levels are captured.

## 7. Target Users
### Primary Users
- Builders using Claude Code to automate presentation creation
- Consulting / case competition workflows
- Students and professionals building editable slide decks
- AI workflow designers creating multi-agent slide systems

### Secondary Users
- Teams maintaining institutional slide libraries
- Product teams generating structured presentations from project documents
- Researchers and educators creating reusable presentation formats

## 8. Main User Stories
- As a project builder, I want Claude Code to analyze my sample decks and PDFs so that I can build a reusable design library from them.
- As a downstream orchestrator, I want to query design options by slide type so that I can choose the most appropriate design for a given slide objective.
- As a slide-generation workflow owner, I want reusable skills and commands so that future projects can use the library without re-learning design from scratch.
- As a reviewer, I want learned specs to include confidence, fixed rules, flexible rules, and anti-patterns so that I can trust or edit them.
- As a PowerPoint-focused user, I want editable output formats rather than image-only outputs.
- As a project builder, I want Claude Code to identify the internal section archetypes of a slide so that generation can preserve not just the outer layout but also the logic of the slide’s internal composition.
- As a downstream orchestrator, I want to retrieve designs based on both slide archetype and section archetype so that I can choose a design that fits the intended structure of the content.

## 9. Source Inputs
The system must support learning from:
- PowerPoint decks
- PDFs
- exported slide images
- screenshots of slides
- folders containing mixed slide assets

Where possible, the system should separate:
- entire deck-level style signals,
- slide-level layout patterns,
- block-level component schemas.

## 10. Core Conceptual Model
The system should organize design learning at five levels:

### Level 1: Shared Design Tokens
Reusable signals that span many samples:
- color palette tendencies
- typography patterns
- spacing rhythm
- border/shadow usage
- icon style
- chart treatment tendencies

### Level 2: Slide Archetypes
High-level purpose categories such as:
- title
- executive-summary
- agenda
- diagnosis
- recommendation
- implementation
- process
- comparison
- roadmap
- timeline
- market-sizing
- org-structure
- KPI dashboard
- financial waterfall
- quote callout
- conclusion

### Level 3: Section Archetypes
Reusable intra-slide section purposes that may appear inside many different slide archetypes.
Examples include:
- slide title / kicker
- key message banner
- executive takeaway
- supporting rationale
- evidence block
- insight card
- stat cluster
- timeline band
- phase row
- workstream lane
- owner/responsibility box
- dependency note
- comparison criterion row
- option column
- chart zone
- recommendation panel
- implementation step
- risk / mitigation box
- next-step callout
- source / footnote strip

A single slide archetype may contain multiple section archetypes.
For example:
- a recommendation slide may include recommendation panel, rationale blocks, evidence chart, and next-step callout
- an implementation slide may include phase row, owner box, milestone timeline, and dependency note

### Level 4: Design Families
Variants within an archetype, for example:
- recommendation / clean consulting
- recommendation / data-heavy academic
- implementation / swimlane
- implementation / phased roadmap
- comparison / matrix
- comparison / side-by-side card layout

### Level 5: Block Schemas
Component-level reusable structures:
- title bars
- stat cards
- phase blocks
- comparison columns
- annotated charts
- quote callouts
- icon bullets
- milestone rows
- dependency connectors
- recommendation rationale blocks

## 11. Functional Requirements
### FR-1: Planning First
Claude Code must begin by producing a plan of action before generating project artifacts.
The plan must include:
- repository structure,
- file creation order,
- learning workflow,
- review checkpoints,
- artifact dependencies,
- assumptions and open questions.

### FR-2: Repository Scaffolding
Claude Code must create the core project structure required for this system, including:
- CLAUDE.md
- .claude/skills/
- .claude/commands/
- source input folders
- design-library folders
- schemas
- output contracts
- index files

### FR-3: Slide Archetype Taxonomy
Claude Code must create and maintain a canonical taxonomy of slide archetypes.
The taxonomy must be reusable across projects and used during both design learning and slide generation.

### FR-4: Design Learning Workflow
Claude Code must analyze source files and convert them into reusable design specs.
For each relevant sample, the system should:
1. classify slide archetype,
2. identify design family,
3. extract layout zones,
4. extract visual system,
5. extract block schemas,
6. identify content-fit rules,
7. identify replication rules,
8. capture anti-patterns,
9. assign confidence.

### FR-4A: Section Archetype Detection
Claude Code must analyze each slide not only for overall slide archetype but also for the section archetype of each major layout zone or content section.

For each slide, the system should identify:
- section_id
- section_archetype
- parent slide archetype
- relative position
- visual weight
- content role
- repeated or unique status
- linked block schemas

### FR-4B: Section-Aware Design Learning
The design learning workflow must store section archetypes as reusable design intelligence.
The system should learn:
- which section archetypes commonly appear within each slide archetype
- common ordering of section archetypes
- visual treatment differences for the same section archetype across families
- optional versus required section archetypes for a slide type

### FR-5: Comprehensive Design Library
Claude Code must build a design library that stores:
- shared tokens,
- archetype-level specs,
- family-level variants,
- block schemas,
- indexes and metadata,
- source attribution.

### FR-5A: Comprehensive Section Library
The design library must store not only slide archetypes and design families but also a reusable section-archetype library.
This library should support:
- cross-slide reuse of section patterns
- retrieval of section designs independently of full-slide designs
- composition of new slides from section-compatible patterns when full-slide matches are weak

### FR-6: Reusable Skill Creation
Claude Code must generate reusable skills that operate on the design library.
At minimum, it should create skills for:
- learning slide design,
- building the design library,
- retrieving design candidates,
- generating slides from a selected design spec.

### FR-7: Reusable Command Creation
Claude Code must generate project commands that simplify common workflows such as:
- ingesting new samples,
- rebuilding indexes,
- learning design from a folder,
- generating a slide from a given archetype and content brief.

### FR-8: Output Contract
Claude Code must define machine-readable output contracts for downstream generation.
Supported downstream outputs should include:
- structured slide spec JSON,
- PPTX-compatible JSON,
- PowerPoint VBA,
- HTML/CSS preview.

### FR-9: Orchestrator Authority
The system must not auto-finalize the chosen design for a new project.
It must instead return candidate design options, fit notes, and warnings so that the project orchestrator can choose the final design.

### FR-9A: Orchestrator Decision Support
When returning candidate designs, the system must provide fit information at both levels:
- slide archetype fit
- section archetype fit

The orchestrator of the downstream project must be able to see:
- whether the overall slide type matches
- whether the internal section structure matches
- where mismatches or missing sections exist

### FR-10: Incremental Learning
The system must support adding new source decks over time without rebuilding everything manually.
It should support:
- appending new specs,
- merging shared tokens,
- creating new variants,
- updating indexes.

## 12. Non-Functional Requirements
### NFR-1: Reusability
The design library must be usable across multiple Claude Code projects.

### NFR-2: Maintainability
Artifacts must be human-readable and editable.

### NFR-3: Explainability
Each learned design spec must explain:
- why it belongs to an archetype,
- what makes it reusable,
- what should remain fixed,
- what can flex.

### NFR-4: Traceability
Each learned spec must reference its source files or source slides.

### NFR-5: Separation of Concerns
Learning, storage, retrieval, and generation must remain distinct layers.

### NFR-6: Editable Output Bias
Generated downstream outputs should favor editable structure over flattened visuals.

## 13. Information Architecture
Recommended project structure:

/
├── CLAUDE.md
├── .claude/
│   ├── skills/
│   ├── commands/
│   └── agents/ (optional for downstream orchestrators)
├── source-materials/
│   ├── decks/
│   ├── pdfs/
│   ├── images/
│   └── manifests/
├── design-library/
│   ├── shared-tokens/
│   ├── archetypes/
│   ├── families/
│   ├── blocks/
│   ├── indexes/
│   └── schemas/
├── workflows/
│   ├── planning/
│   ├── ingestion/
│   ├── learning/
│   ├── retrieval/
│   └── generation/
├── examples/
├── output/
└── docs/

## 14. Required Artifact List
Claude Code should generate at least the following artifacts:

### Core project memory
- CLAUDE.md

### Skills
- learn-slide-design
- build-design-library
- retrieve-design-options
- generate-slide-from-spec

### Commands
- learn-design
- build-library
- retrieve-design
- make-slide

### Design documents
- slide archetype taxonomy
- design spec schema
- output contract
- library conventions
- naming conventions
- review checklist

### Library assets
- shared token documents
- archetype folders
- family folders
- block schema docs
- index manifests

## 15. Design Spec Standard
Each learned design spec should include:

- spec_id
- spec_name
- slide_archetype
- design_family
- source_references
- confidence
- visual_summary
- use_cases
- canvas
- layout_zones
- reading_flow
- color_palette
- typography
- iconography
- chart_patterns
- section_archetypes
- block_schemas
- content_fit_rules
- replication_rules
- flexible_rules
- anti_patterns
- downstream_generation_notes

Each section_archetypes entry should include:
- section_id
- section_name
- section_archetype
- parent_slide_archetype
- relative_position
- section_purpose
- expected_content_type
- visual_priority
- linked_block_schema_ids
- required_or_optional
- repeat_behavior
- section_specific_rules

## 16. Learning Pipeline
Claude Code should implement the following staged workflow:

### Stage 1: Discovery and planning
- inspect available source materials
- propose repository structure
- propose archetype taxonomy
- propose artifact creation order
- ask clarifying questions if critical gaps exist

### Stage 2: Scaffolding
- create CLAUDE.md
- create skill folders
- create command files
- create taxonomy and schema docs
- create folder structure

### Stage 3: Source ingestion
- inventory all source files
- create manifest of decks, PDFs, and pages/slides
- separate by source and likely slide family

### Stage 4: Slide and Section Classification
- classify each slide into a slide archetype
- identify all major sections within the slide
- classify each section into a section archetype
- cluster likely variants
- detect repeated structures
- identify common section ordering patterns

### Stage 5: Design Extraction
- extract shared tokens
- extract slide-level layout rules
- extract section-level layout and purpose rules
- extract block schemas
- extract section-to-block mappings
- extract replication rules at both slide and section level

### Stage 6: Library synthesis
- merge findings into the design library
- create variant families
- create indexes and references

### Stage 7: Skill and command integration
- ensure skills and commands use the resulting library structure and schema

### Stage 8: Validation
- test retrieval by slide archetype
- test generation readiness
- identify weak archetypes needing more examples

## 17. Success Metrics
### Primary Success Metrics
- percentage of source slides classified into archetypes
- number of reusable archetype specs created
- number of family variants created
- percentage of learned specs with confidence above agreed threshold
- ability to retrieve suitable design options for a new slide request

### Secondary Success Metrics
- reduction in manual design selection effort
- number of downstream projects that reuse the library
- number of editable output formats successfully supported

### Additional success metrics:
- percentage of slides with section archetypes successfully identified
- average number of reusable section archetypes learned per slide family
- retrieval quality based on combined slide-level and section-level matching

## 18. Acceptance Criteria
This project is successful when:
1. Claude Code can inspect the provided PDFs/PPTs and create a build plan.
2. Claude Code can scaffold the repository and required artifacts.
3. Claude Code can convert sample materials into a comprehensive design library.
4. The library is organized by archetype, family, and block schema.
5. Skills and commands can use the library in future projects.
6. A downstream orchestrator can review candidate designs and make the final selection.
7. The workflow does not depend on NotebookLM infographic generation.
8. The system can classify both slide archetypes and section archetypes from the sample materials.
9. The design library supports retrieval by overall slide type as well as by internal section structure.
10. A downstream orchestrator can review candidate designs using both slide-level and section-level fit before making the final selection.

## 19. Open Questions
- What exact sample file formats are available at build time: PPTX, PDF, images, or all three?
- Will slide extraction from PPT/PDF happen inside Claude Code or through a helper preprocessing step?
- What confidence threshold should separate “usable” from “review required” specs?
- Should institutional brand systems be stored as shared tokens or family-level overrides?
- Should the first release optimize for consulting-style decks, academic decks, or mixed sources?

## 20. Initial Build Instruction for Claude Code
Start by reading this PRD and do not create final skills or commands immediately.
First:
1. inspect the repository and available source materials,
2. propose a step-by-step plan of action,
3. propose the folder structure,
4. propose the archetype taxonomy,
5. propose the artifact generation order,
6. identify assumptions and questions,
7. wait for approval.

After approval:
- scaffold the project,
- create the core artifacts,
- begin design library construction from the source materials,
- then create the reusable skills and command files against the approved structure.

## 21. Final Decision Rule
For any future target project, this system may recommend candidate designs and fit scores, but the final decision of which design to implement must be made by the orchestrator of that project.