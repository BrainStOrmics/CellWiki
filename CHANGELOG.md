# Changelog

Follows a simplified Keep a Changelog format. Version source of truth: [`VERSION`](VERSION).

## Unreleased

### Added
- **Unified two-tier settings (`~/.cellwiki/settings.json`)**: Shared global provider catalog, credentials store, UI preferences, and optional workspace overrides (`<workspace>/.cellwiki/settings.json`) with hot reload, per-run snapshots, and `256K` fallback input window.
- **Background jobs, managed `pdf2md` converter & OA literature pipeline**: Persistent `background_jobs` queue, isolated `cellwiki converter status|install|uninstall` Python 3.12 venv + bundled `pdf2md_bundle/`, zero-token `WAITING_JOB` suspension (`/detach`), and conditional SSRF-guarded OA literature search/acquire tools.
- **Cross-platform `--web` mode**: FastAPI serves built `frontend/dist` with path-traversal protection; `cellwiki serve` accepts `--host`, `--port`, `--web`, and `--web-dist`.
- **English default UI**: Default `APP_LANGUAGE` and frontend i18n switched from `zh-CN` to `en` (bilingual toggle preserved).
- **Modular cross-harness Agent Skills (`skills/`)**: `cellwiki-query`, `cellwiki-kb`, `cellwiki-ingest`, and `cellwiki-audit` with cross-platform `install.py` supporting Claude Code, OpenAI Codex CLI, DeepSeek Harness, and Google Antigravity.
- **Container packaging**: Multi-stage `Dockerfile`, `docker-compose.yml`, and `.dockerignore` bundling clean `CellWiki-woAB`/`wAB` snapshots without copyrighted raw PDFs or credentials.
- **Schema v3 governance eval suite (`evals/agent_v3/`)**: 6 English scenarios and 10 negative mutations verifying L0 gates, reference preservation, prompt-injection blocking, and Git rollback.
- **Multi-KB registry & hot switching**: `POST /api/kbs/switch`, `X-CellWiki-KB` per-request header, and `cellwiki kb` CLI commands.
- **Read-only annotation evidence API**: `POST /api/v1/annotation-support` with independent `CELLWIKI_ANNOTATION_API_TOKEN`, positive/negative marker support, modality filtering, cross-modal synonym bridging, and `knowledge_version` commit pinning.
- **English documentation suite**: Main docs translated to English (original Chinese snapshots archived under `docs/zh-CN/`).
- **TypeScript/Ink TUI (`terminal/`)**: Fullscreen viewport, `/model`, `/theme`, `/resume`, `/attach`, `/tree`, `/search`, `/open`, `/edit`, `/diff`, `/settings`, `/memory`.

### Changed
- Relaxed `requires-python` in `pyproject.toml` from `>=3.12,<3.13` to `>=3.12` and refreshed `uv.lock`.
- Restored missing L0 citations in `CellWiki-woAB` (12) and `CellWiki-wAB` (11), bringing both snapshots and live KBs to `L0 = 0`.
- Retired legacy ChangeSet/CentralWriter/FTS5/KnowledgeGraph governance chain and `:2024` LangGraph debug entrypoint in favor of Git-backed `PendingDiff` review.

## 2.0.0-beta

### Added
- Initial Tauri Windows desktop workspace, Python sidecar, persistent `AgentRun` state machine, SSE streaming, and human approval workflow.

### Known Limitations
- Windows NSIS installer is unsigned.
- Full-KB wiki page prose translation from Chinese to English is tracked separately prior to journal release.
