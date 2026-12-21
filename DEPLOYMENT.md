# CellWiki Deployment Guide

CellWiki supports four deployment modes sharing the same runtime and knowledge bases:

| Mode | Platforms | Notes |
| --- | --- | --- |
| Cross-platform Web UI (`--web`) | Linux, macOS, Windows | FastAPI serves built `frontend/dist` over HTTP (no LLM key needed for read-only browsing) |
| Docker | Linux, macOS, Windows | Multi-stage image bundling Node 22 + Python 3.12 + clean `woAB`/`wAB` snapshots |
| Terminal UI (TUI) | Linux, Windows | Ink 8 + React 19 client connected to the local loopback daemon |
| Desktop App (Tauri + NSIS) | Windows | Native installer built from source |

## Cross-Platform Web Mode

```bash
git clone -b main https://github.com/BrainStOrmics/CellWiki.git
cd CellWiki
uv tool install "$PWD"

# Build the React/Sigma.js frontend once
cd frontend && npm ci && npm run build && cd ..

# Serve any v3 knowledge base on loopback
cellwiki serve --workspace /path/to/kb --host 127.0.0.1 --port 8765 --web
```

Open `http://127.0.0.1:8765` in any modern browser. Read-only browsing, graph exploration, multi-KB switching, and `POST /api/v1/annotation-support` work without an LLM API key.

## Docker

```bash
docker compose up --build
```

The container image excludes copyrighted raw PDFs, extracted full texts, and local credentials.

## Linux TUI

Prerequisites: Git, `curl`, `openssl`, `poppler-utils`, Node.js 22+, and `uv`.

```bash
uv python install 3.12
uv tool install "$PWD"
cd terminal && npm ci && npm run build && npm link && cd ..

cellwiki kb seed --workspace "$HOME/kb/my-kb" --commit

# Optional: configure LLM provider for ingestion/curation (mode 600)
cat > "$HOME/kb/my-kb/.env" <<'ENV'
OPENAI_API_KEY=...
OPENAI_BASE_URL=https://your-provider/v1
OPENAI_MODEL=your-model-id
OPENAI_API_PROTOCOL=chat_completions
ENV
chmod 600 "$HOME/kb/my-kb/.env"

cd "$HOME/kb/my-kb" && cellwiki
```

To enable the read-only annotation API for external agents:

```bash
TOKEN="$(openssl rand -hex 32)"
printf '\nCELLWIKI_ANNOTATION_API_TOKEN=%s\n' "$TOKEN" >> "$HOME/kb/my-kb/.env"
cellwiki daemon restart --workspace "$HOME/kb/my-kb"
cellwiki daemon status --workspace "$HOME/kb/my-kb"
python3 scripts/annotation_smoke.py --workspace "$HOME/kb/my-kb"
```

## Windows TUI

Use the same CLI and TUI commands in PowerShell (`uv tool install D:\path\to\CellWiki`, `npm ci; npm run build; npm link`, `cellwiki kb seed --workspace D:\KB\my-kb --commit`, then `cellwiki`). If Windows classic console renders poorly, use `cellwiki-tui --classic` or set `CELLWIKI_TUI_CLASSIC=1`.

## Windows Desktop

Prerequisites: Windows 10/11, Git, `uv`, Python 3.12+, Node.js 22+, Rust stable, and Tauri Windows build prerequisites.

```powershell
uv sync --extra desktop
Set-Location frontend; npm ci; Set-Location ..
uv run python scripts/build_sidecar.py
uv run python scripts/smoke_packaged_sidecar.py
Set-Location frontend
npm run desktop:build -- --bundles nsis
```

The unsigned NSIS installer is written to `frontend/src-tauri/target/release/bundle/nsis/`.

## Related Docs

- [README.md](README.md)
- [ANNOTATION_API.md](ANNOTATION_API.md)
- [terminal/README.md](terminal/README.md)
