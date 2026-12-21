---
name: cellwiki-ingest
description: >-
  Ingest enhanced Markdown literature (eMD) or curated source files into a CellWiki v3
  workspace using the 3-stage Manifest compilation pipeline while preserving existing
  references and avoiding duplicate entity pages.
whenToUse: >-
  Use when adding new scientific papers, updating existing cell-identity pages from
  newly selected literature, running Stage 0 paper cleaning/token-reduction checks, or
  expanding a custom CellWiki knowledge base.
metadata:
  version: "1.0.0"
  author: "CellWiki"
invocation:
  modelInvocable: true
  userInvocable: true
---

# CellWiki Literature Ingest (3-Stage Manifest Pipeline)

Compile user-selected literature into Schema v3 pages using **Stage 0** (deterministic
cleaning + line anchors) -> **Stage 1** (dossier + deduplicated Entity Manifest) ->
**Stage 2** (parallel compilation + L0 gate + reference preservation audit + index rebuild).

## Pre-Flight Checks

1. Verify the target workspace contains a valid `schema.md` (`schema_version: 3`). If missing, run `cellwiki kb seed --workspace <kb>`.
2. Collect exact bibliographic metadata before ingesting: `--source-id`, `--authors` (APA style), `--year`, `--title`, `--journal` (must match `journal_if.tsv` when available), and optional `--doi`.
3. **Zero-LLM-cost dry check first**: always run `--stage0-only` when testing a new paper or measuring noise reduction.

## Workflow

### Step 1: Deterministic Stage 0 Cleaning (No API Call)

```bash
cellwiki kb ingest-emd /path/to/paper.md \
  --workspace /path/to/kb \
  --source-id author_year_journal \
  --authors "Author, A., et al." \
  --year 2025 \
  --title "Exact paper title" \
  --journal "Cancer Cell" \
  --stage0-only
```

### Step 2: Full 3-Stage Compilation (Requires Configured Model API)

Confirm with the user before triggering paid LLM calls. Then run without `--stage0-only` (omit `--commit` if the user wants to review `git diff` first):

```bash
cellwiki kb ingest-emd /path/to/paper.md \
  --workspace /path/to/kb \
  --source-id author_year_journal \
  --authors "Author, A., et al." \
  --year 2025 \
  --title "Exact paper title" \
  --journal "Cancer Cell" \
  --doi "10.1016/xxx" \
  --model <model-id>
```

### Step 3: Post-Ingest Verification

Always run the `cellwiki-audit` workflow after ingestion to confirm:
- `L0 = 0` blocking issues;
- zero lost or altered pre-existing `[rN]` references;
- any conflicting claims are recorded in `contradictions.md` with both citations retained;
- derived indices (`lineage_tree.md`, `feature_index.json`) are rebuilt.

## Hard Rules

- **Deduplicate before creating**: biologically equivalent entities must `UPDATE` the existing page (`aliases` absorbs paper-specific cluster names).
- **Append-only `[rN]`**: never renumber, overwrite, or delete existing citations.
- **Copyright hygiene**: never commit raw copyrighted publisher PDFs or verbatim full-text copies into public repositories.
