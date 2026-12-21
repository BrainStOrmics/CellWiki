# CellWiki

CellWiki is a local-first, human-audited, multi-omics knowledge base platform for cell identity: **the directory you select is the knowledge base**. It initializes a Git repository with `wiki/`, `raw/`, and root maintenance files. The built-in agent reads and proposes edits inside that workspace, deterministic gates validate structure and citations, and **every committed knowledge change goes through human diff review** (`accept` or `reject`/revert).

The cross-platform Web UI, Windows desktop app (Tauri), and terminal client (`cellwiki-tui`) share the same local runtime and knowledge bases.

> [!NOTE]
> Read-only browsing, multi-KB hot switching, Sigma.js graph exploration, and `POST /api/v1/annotation-support` work **without any LLM API key**. External LLM API keys are only required when compiling new literature or running interactive agent curation.
> Processing sensitive or unpublished materials with an external model sends chunks to your configured provider; see [SECURITY.md](SECURITY.md).

## Quick Start

| Interface | Platforms | Guide |
| --- | --- | --- |
| Cross-platform Web UI (`--web`) | Linux, macOS, Windows | [DEPLOYMENT.md](DEPLOYMENT.md#cross-platform-web-mode) |
| Terminal UI (TUI) | Linux, Windows | [DEPLOYMENT.md](DEPLOYMENT.md#linux-tui) |
| Desktop App (Tauri + NSIS) | Windows | [DEPLOYMENT.md](DEPLOYMENT.md#windows-desktop) |
| Docker | Linux, macOS, Windows | `docker compose up --build` |

### Minimal Install & Seed (Linux / macOS)

Prerequisites: Git, [uv](https://docs.astral.sh/uv/), Python >= 3.12, and Node.js 22+ (for Web/TUI builds).

```bash
git clone -b main https://github.com/BrainStOrmics/CellWiki.git
cd CellWiki
uv tool install "$PWD"

# Build optional TUI client
cd terminal && npm ci && npm run build && npm link && cd ..

# Initialize and seed a v3 workspace (schema.md + 39 CL-anchored seed pages + indices)
cellwiki kb seed --workspace "$HOME/kb/my-kb" --commit
```

Configure a model provider (only needed for curation/chat) in `~/.cellwiki/settings.json` (shared across desktop, web, TUI, and daemon; see Settings UI or set temporary `OPENAI_API_KEY` / `OPENAI_BASE_URL` / `OPENAI_MODEL` / `OPENAI_API_PROTOCOL` environment variables). For optional image/panel-level PDF conversion, install the isolated converter environment:

```bash
cellwiki converter install
```

Run CellWiki:

```bash
# Headless loopback daemon (for annotation API and external agents)
cellwiki serve --workspace "$HOME/kb/my-kb" --detach

# Cross-platform foreground Web UI (after building frontend/)
cellwiki serve --workspace "$HOME/kb/my-kb" --host 127.0.0.1 --port 8765 --web

# Terminal UI
cd "$HOME/kb/my-kb" && cellwiki

# 3-stage literature eMD ingestion pipeline
cellwiki kb ingest-emd paper.md --workspace "$HOME/kb/my-kb" \
  --source-id author_2025 --authors "Author, A., et al." --year 2025 \
  --title "Paper title" --journal "Cancer Cell" --doi "10.xxxx/..."
```

## Workspace Structure

```text
my-kb/
├── wiki/
│   ├── cell_identities/  # Lineages / cell types / cell states (multi-omics, +/- markers, distinguishing)
│   ├── contexts/         # Tissue / disease / atlas priors and Cell Roster links
│   ├── features/         # Shared programs, cross-modal blind spots, and recurring artifacts
│   └── assays/           # Sequencing and spatial platform handbooks (biases, QC, alignment)
├── raw/                  # Raw literature & Stage 1 dossier.md / manifest.json
├── schema.md             # Schema v3 page contract (zero HTML DSL), user-owned, agent read-only
├── index.md              # Navigation body (agent-maintained; stats injected by system)
├── contradictions.md     # Cross-paper conflict ledger (non-destructive dual retention)
├── lineage_tree.md       # Cell lineage tree (system-derived, read-only)
├── feature_index.json    # Marker inverted index (system-derived, read-only)
├── overview.md           # Overview (system-rebuilt)
├── statistics.md         # Statistics (system-rebuilt)
├── log.md                # Review & maintenance log (append-only)
├── audit_report.md       # Audit report (append-only)
├── .gitignore            # Keeps data/runtime/ and .env* out of Git history
└── data/runtime/         # SQLite runtime DB and checkpoints (untracked)
```

Ownership invariants:
- `schema.md`, `log.md`, and `audit_report.md` are read-only to the agent; `overview.md`, `statistics.md`, `lineage_tree.md`, and `feature_index.json` are deterministically rebuilt by the system.
- Git history is never rewritten; rollbacks use `revert` only.

## Agent Skills (Claude, Codex, DeepSeek Harness, Antigravity)

Modular skills live under [`skills/`](skills/README.md):
- `cellwiki-query` — read-only multi-omics evidence lookup (`POST /api/v1/annotation-support` + `X-CellWiki-KB`)
- `cellwiki-kb` — KB registry, hot switching, seeding, daemon & web runtime
- `cellwiki-ingest` — 3-stage literature eMD ingestion pipeline
- `cellwiki-audit` — L0/L1 gates, `[rN]` preservation, conflict ledger, and `PendingDiff` review

Install to all supported harnesses:

```bash
python3 skills/install.py --target all
```

## Read-Only Annotation Evidence API

External single-cell annotation agents consume committed, human-approved knowledge through `POST /api/v1/annotation-support` (authenticated with an independent `CELLWIKI_ANNOTATION_API_TOKEN`, zero LLM calls, supports positive + `low_or_absent_markers`, modality filtering, cross-modal synonym bridging, `X-CellWiki-KB` hot switching, and line-anchored DOI citations). See [ANNOTATION_API.md](ANNOTATION_API.md).

## Security & Privacy

- All services bind to `127.0.0.1` by default; desktop sidecar uses a per-launch bearer token and daemon control tokens use mode `0600`.
- `CELLWIKI_ANNOTATION_API_TOKEN` is independent of model API keys and desktop tokens (disabled with `503 SERVICE_DISABLED` when unset).
- See [SECURITY.md](SECURITY.md) for data flow, credential handling, and known risks.

## Development & Verification

```bash
uv sync --extra dev
.venv/bin/pytest -q
uv run ruff check src tests
uv run mypy src
cd frontend && npm ci && npm test && npm run build
cd ../terminal && npm ci && npm run typecheck && npm test
```

## Documentation

- [Schema v3 Contract & Page Templates](schema.md)
- [Design Document](docs/DESIGN.md)
- [Engineering Document](docs/ENGINEERING.md)
- [Annotation Evidence API](ANNOTATION_API.md)
- [Deployment Guide](DEPLOYMENT.md)
- [Domain Context & Invariants](CONTEXT.md)
- [Agent Skills](skills/README.md)
- [Contributing](CONTRIBUTING.md)
- [Security](SECURITY.md)
- [Changelog](CHANGELOG.md)

*(Original Chinese documentation snapshots are preserved under `docs/zh-CN/`.)*
