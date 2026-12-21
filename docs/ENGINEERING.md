# CellWiki v3 Engineering Document

> Developer and operations reference covering repository layout, daemon architecture, quality gates, 3-stage eMD ingestion pipeline, and test workflows. See [DESIGN.md](DESIGN.md) and [../CONTEXT.md](../CONTEXT.md) for invariants.

## 1. Repository Layout

- `schema.md`: Single machine-readable Schema v3 contract.
- `pyproject.toml`: Python `>=3.12` packaging, ruff, and mypy config.
- `Dockerfile` / `docker-compose.yml`: Cross-platform container bundling clean `woAB`/`wAB` snapshots.
- `skills/`: Modular Agent Skills (`cellwiki-query`, `cellwiki-kb`, `cellwiki-ingest`, `cellwiki-audit`) + `install.py`.
- `src/cellwiki/product_cli.py`: Main CLI (`cellwiki`, `dev`, `serve`, `daemon`, `kb`).
- `src/cellwiki/services/`: `schema_contract.py`, `quality.py`, `reference_base.py`, `workspace.py`, `workspace_maintenance.py`, `annotation_support.py`, `emd_ingest.py`, `kb_registry.py`, `agent_runtime.py`, `local_daemon.py`, `git_executor.py`.
- `src/cellwiki/api/`: FastAPI routes (`/api/v1/annotation-support`, `/api/kbs/*`, `/api/pending-diffs/*`).
- `frontend/`: React + Vite + Sigma.js Web UI & Windows Tauri shell.
- `terminal/`: Ink 8 + React 19 + Node 22+ TUI (`cellwiki-tui`).
- `evals/agent_v3/`: 6 English governance scenarios & 10-mutation verification suite.
- `tests/`: Unit, integration, web-mode, and governance tests.

## 2. Runtime Governance & Daemon

- **Agent-writable**: `wiki/`, `raw/`, `index.md` body, `contradictions.md`.
- **System-owned (writes rejected)**: `overview.md`, `statistics.md`, `lineage_tree.md`, `feature_index.json`, `log.md`, `audit_report.md`, and user-owned `schema.md`.
- **Untracked**: `data/runtime/` and `.env*`.
- **Daemon**: `cellwiki serve --workspace <dir> --detach` binds `127.0.0.1:0` with a per-launch `control.token` (`0600`) recorded in `daemon.json`. Add `--host`, `--port`, and `--web` (foreground only) to serve the built React frontend cross-platform.

## 3. Quality Gates (`quality.py`)

Always pass explicit `changed_paths` to `inspect_projection(root, changed_paths=...)` (omitting `changed_paths` skips page validation).

| Level | Behavior | Checks |
| --- | --- | --- |
| **L0 (blocking)** | Blocks publication | Valid `schema_version: 3` contract; unique page IDs; path/type/ID consistency; valid YAML frontmatter without duplicate keys; H1 & non-empty body; every `[rN]` defined in `## References` with valid `\| year \| if \| weight` |
| **L1 (advisory)** | Warning only | Missing recommended sections; unresolved `[[wikilink]]`; unreferenced `[rN]`; ungrounded `core_signature`; missing `Cell Roster` links; unknown `cl_id`; non-`cell_identity` `parent`; short stubs |

## 4. Three-Stage Manifest eMD Ingestion (`emd_ingest.py`)

1. **Stage 0 (`clean_emd_file`)**: Deterministic stripping of VLM error blocks, References/Key Resources/Author Contributions, selective STAR Methods retention, and `<!-- orig:L... -->` line anchors (typically 18%–52% noise reduction).
2. **Stage 1 (Dossier + Entity Manifest)**: 75K-char fact extraction, existing KB catalog injection for deduplication, `raw/<source_id>/dossier.md` + `manifest.json`, CL validation, and invalid-parent blocking.
3. **Stage 2 (Parallel Compilation)**: Mutually exclusive write batches (`meta`, `cells_a`, `cells_b`), preloaded existing content with next `[r(K+1)]` hint, L0 gate check, `audit_reference_preservation()`, and derived index rebuild.

```bash
cellwiki kb seed --workspace /path/to/kb --commit
cellwiki kb ingest-emd paper.md --workspace /path/to/kb \
  --source-id chen_2025_cc --authors "Chen, X., et al." --year 2025 \
  --title "PDAC neural invasion" --journal "Cancer Cell" --stage0-only
```

## 5. Development & Testing

```bash
uv sync --extra dev
.venv/bin/ruff check --select F,E4,E7,E9 src/cellwiki
.venv/bin/mypy src/cellwiki
.venv/bin/pytest -q
cd terminal && npm ci && npm run typecheck && npm run build && npm test
```
