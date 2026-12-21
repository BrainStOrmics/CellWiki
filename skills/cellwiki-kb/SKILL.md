---
name: cellwiki-kb
description: >-
  Manage CellWiki v3 knowledge bases: list, register, hot-switch, seed CL-anchored
  lineage templates, and start/stop the local daemon or cross-platform web viewer.
whenToUse: >-
  Use when setting up a new CellWiki workspace, registering or switching between
  multiple knowledge bases (e.g. CellWiki-woAB vs CellWiki-wAB), seeding schema.md
  and lineage scaffolds, or launching the CellWiki server/TUI.
metadata:
  version: "1.0.0"
  author: "CellWiki"
invocation:
  modelInvocable: true
  userInvocable: true
---

# CellWiki KB Management & Runtime

Manage multi-KB workspaces and the local loopback daemon/web runtime without restarting
clients unnecessarily.

## Commands

### 1. Inspect and Switch Registered KBs

```bash
cellwiki kb list                          # list registered KBs and page counts
cellwiki kb current                       # show active default KB
cellwiki kb register CellWiki-wAB /path/to/CellWiki-wAB --description "With Allen Brain"
cellwiki kb use CellWiki-wAB              # switch active default KB
cellwiki kb unregister <name>             # remove registry entry only (files stay on disk)
```

For zero-restart switching on a running server:
- Global switch: `POST /api/kbs/switch` with `{"target": "<kb_name>"}`
- Per-request switch: send header `X-CellWiki-KB: <kb_name>` to `POST /api/v1/annotation-support`.

### 2. Initialize and Seed a Fresh v3 Workspace

```bash
cellwiki kb seed --workspace /path/to/new-kb --commit
```

Populates `schema.md` (Schema v3 contract), 11 `assays/`, 5 `features/`, and 23 Cell Ontology–anchored top-level `cell_identities/` so new subtype pages have valid `parent` anchors.

### 3. Run Daemon or Cross-Platform Web Viewer (No LLM Key Required for Read-Only)

```bash
# Headless loopback daemon (writes daemon.json with port)
cellwiki serve --workspace /path/to/kb --detach
cellwiki daemon status --workspace /path/to/kb
cellwiki daemon restart --workspace /path/to/kb
cellwiki daemon stop --workspace /path/to/kb

# Foreground server + built web UI (Linux / macOS / Windows)
cellwiki serve --workspace /path/to/kb --host 127.0.0.1 --port 8765 --web
```

## Guardrails

- Never combine `--web` with `--detach`.
- Do not bind to `0.0.0.0` unless the user explicitly requests network exposure; the annotation API has no TLS.
- Keep `.env` out of git commits; never echo API keys or tokens.
