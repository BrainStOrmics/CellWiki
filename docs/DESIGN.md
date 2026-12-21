# CellWiki v3 Design Document

> Describes the **CellWiki Schema v3** architecture, multi-omics inline syntax, static reference base, incremental merge protocol, and read-only annotation projection. See [ENGINEERING.md](ENGINEERING.md) for implementation details and [../schema.md](../schema.md) for page templates.

## 1. Design Goals

CellWiki adapts the generic **LLM Wiki** pattern (`Raw Sources / Wiki / Schema` + `Ingest / Lint / Query`) into a local-first, human-audited biomedical knowledge engine for multi-omics cell identity:

1. **Zero hidden DSL**: Removes legacy HTML/XML comment directives in favor of plain Markdown + lightweight YAML frontmatter.
2. **Human-editable & strictly bounded**: Direct `.md` edits work immediately; L0 gates enforce structural and citation integrity without over-constraining prose sections.
3. **Agent-ready**: Single source of truth with deterministic derived indices (`lineage_tree.md`, `feature_index.json`) reduces retrieval token cost and prevents duplicate pages.
4. **Transactional governance**: Every workspace is a Git repository; agent edits flow through `draft -> PendingDiff -> accept/reject` and the annotation API reads committed `HEAD` only.

## 2. Schema v3 Information Architecture

### 2.1 Four Non-Overlapping Page Types

| Directory | `type` | Responsibility |
| --- | --- | --- |
| `wiki/cell_identities/` | `cell_identity` | Multi-omics signatures, context entries, and distinguishing rules for lineages, cell types, and cell states |
| `wiki/contexts/` | `context` | Tissue/organ/disease/atlas priors, spatial compartments, and `[[cell_identity_id]]` `Cell Roster` links |
| `wiki/features/` | `feature` | Shared functional programs, cross-modal blind spots, and recurring technical artifacts (not single ordinary genes) |
| `wiki/assays/` | `assay` | Platform handbooks (detection biases, QC artifacts, cross-modal alignment rules) |

### 2.2 Multi-Omics Micro-Syntax & Single-Hop Inheritance

Inside `## Contexts`, blocks follow `### Species · Tissue (Condition)` (anatomical tissue in slot 2; disease/substate in parentheses using `Primary / Substate`). Modality lines use `+GENE[r1]`, `-GENE[r1]`, `hi:GENE[r1]`, `lo:GENE[r1]`, plus `motif:`, `open:`, `prog:`, `niche:`, `near:`, `tcr:`, `bcr:`. Derived contexts may inherit a baseline block via `*inherits <Baseline Context>*` (**max 1 hop**).

### 2.3 Three-Source Weighted Citations

In-page append-only `[rN]` references map to `## References` entries with deterministic weights:
- **Papers (APA)**: `weight = max(alpha * if - beta * (current_year - year), 0)` (preprints / unindexed: `weight = 1`).
- **Authoritative URLs**: fixed `weight = 20`.
- **Local primary notes**: fixed `weight = 40`.

## 3. Static Reference Base & 39 Seed Pages

| Asset | Scale | Purpose |
| --- | --- | --- |
| `cell_ontology.tsv` | 3,689 `CL:` terms (`cl-basic.obo` `v2026-11-13`) | Validates `cl_id` and suggests ontology anchors |
| `journal_if.tsv` | 184 biomedical/single-cell journals | Deterministic journal impact factor lookup |
| `feature_synonyms.tsv` | 99 RNA<->Protein / CD / TF mappings | Cross-modal synonym bridging (`CD25<->IL2RA`, `PD-1<->PDCD1`, `CD206<->MRC1`) |
| `seed_wiki/` | 11 assays, 5 features, 23 `cell_identities` | Prevents dangling `parent` pointers in fresh KBs |

## 4. Derived Navigation Layer

Rebuilt deterministically on diff acceptance, seeding, or ingestion (`SYSTEM_OWNED_FILES`):
- `lineage_tree.md`: Indented lineage tree built from `parent`, `granularity`, and `cl_id` plus `## Unresolved Parents`.
- `feature_index.json`: O(1) inverted index mapping `feature -> [{cell_id, modality, polarity, max_weight}]`.

## 5. Incremental Merge & Conflict Governance

1. Pre-write catalog deduplication (reuse existing entity `id`; append paper cluster names to `aliases`).
2. Append-only `[rN]` citations verified by `audit_reference_preservation()`.
3. Incremental context accumulation under existing `### Species · Tissue (Condition)` blocks.
4. Closed `parent` hierarchy pointing strictly to `cell_identity` or `null`.
5. Non-destructive conflict retention in entity pages and root `contradictions.md`.
6. Split `cell_state` subpages when a single page exceeds ~220 lines or >4 major substates.

## 6. Read-Only Annotation Projection (`AnnotationSupportService`)

External agents call `POST /api/v1/annotation-support`. Invariants:
- Reads committed Git `HEAD` only (`git ls-tree` / `git cat-file --batch`); returns `503 KNOWLEDGE_BUSY` during updates.
- Supports optional `modality` filtering, cross-modal synonym bridging, species/disease normalization, and `Primary / Substate` matching.
- Deterministically ranks candidates by `(supporting_markers, -contradictions, context_matches, parent_match, max_weight, idf_specificity, precision)`.
