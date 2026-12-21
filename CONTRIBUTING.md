# Contributing Guide

All changes should keep literature provenance traceable, formal knowledge governed through review, and local workspace data isolated.

## Before You Start

1. Read [README.md](README.md), [CONTEXT.md](CONTEXT.md), and [SECURITY.md](SECURITY.md).
2. Keep `.env`, runtime data, build artifacts, and virtual environments out of Git.

## Local Setup

```bash
uv sync --extra dev
cd frontend && npm ci && cd ..
cd terminal && npm ci && cd ..
cp .env.example .env
```

Runtime entrypoints:
- `cellwiki serve --workspace <kb> --detach` (daemon)
- `cellwiki serve --workspace <kb> --host 127.0.0.1 --port 8765 --web` (cross-platform web UI)
- `cellwiki` (TUI via `terminal/`, Node.js 22+)
- `cellwiki dev` (local development orchestrator)

## Change Rules

- Do not bypass `Run -> PendingDiff -> human accept/reject` for committed knowledge mutations.
- Keep diffs focused; update `CONTEXT.md`, contract tests, and docs when changing domain invariants or user-visible behavior.
- Never commit API keys, `.env*`, or copyrighted publisher PDFs/full-text extracts.

## Testing

```bash
.venv/bin/pytest -q
uv run ruff check src tests
uv run mypy src
cd frontend && npm test && npm run build
cd ../terminal && npm run typecheck && npm test && npm run build
```

Set `AUTO_ACCEPT_PENDING_DIFFS=false` if your local `.env` overrides it before running the full test suite. Live-LLM tests must stay separate from offline pytest runs.

## Commits & Pull Requests

- Split commits logically (backend/domain, frontend, skills, tests, docs).
- List verification commands, migration impact, security/privacy impact, and doc updates in each PR.
