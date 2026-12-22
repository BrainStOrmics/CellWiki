# CellWiki Domain Context

This file defines domain terminology and invariants enforced by the runtime and tests. Stop and report if code conflicts with this contract rather than silently diverging.

## Glossary

- **Knowledge Base (internal code: `Workspace`)**: User-facing UI and docs refer to a local CellWiki directory exclusively as a **Knowledge Base (知识库)** (internal code retains `workspace` identifiers). Each KB is a Git repository containing `wiki/`, `raw/`, root maintenance files, `.gitignore`, and default v3 `schema.md` (written once on initial setup without overwriting existing contracts or silently recreating a deleted `schema.md`). All agent path resolution stays within this root. Switching KBs via `POST /api/kbs/switch` (zero-restart, supporting `create_if_missing` and `auto_register`) or `cellwiki kb use` keeps `databases.json` (`active`) and `state.json` (`lastWorkspace`) synchronized under `~/.cellwiki/` (`CELLWIKI_CONFIG_DIR`).
- **raw/**: Source papers, atlases, and Stage 1 artifacts (`dossier.md`, `manifest.json`). Text and metadata (`meta.json` with `source_pdf_sha256`/`converter`, `*_complete.md`, `*.extracted.txt`) are tracked in Git; raw `.pdf` binaries and extracted figure crops (`images/`, image files) stay local and are ignored by `.gitignore`; conversion scratch files stay isolated in `data/runtime/conversions/<source_id>/`.
- **wiki/**: Typed Schema v3 knowledge pages (`cell_identities/`, `contexts/`, `features/`, `assays/`).
- **Root files**:
  - `index.md`: Navigation body maintained by agent; stats injected by system.
  - `contradictions.md`: Non-destructive cross-paper conflict ledger maintained by agent.
  - `overview.md`, `statistics.md`, `lineage_tree.md`, `feature_index.json`: Deterministically rebuilt by system; agent read-only.
  - `log.md`, `audit_report.md`: Append-only system logs; agent read-only.
  - `.gitignore`: Protects `data/runtime/`, `.cellwiki/`, `.env*`, and `raw/` binaries (`.pdf`, images, `images/`) from entering immutable Git history.
- **Run**: One agent execution scoped to `{thread_id}::{run_id}` with bounded budget, timeout, event stream, checkpoint (`data/runtime/checkpoints.sqlite`), and terminal state (`succeeded`, `unfinished`, `failed`, `cancelled`). `resume` continues from the run's own checkpoint; `retry` deletes that run's checkpoint key and replays from the bounded model transcript.
- **PendingDiff (review unit)**: Git diff record (`diff_<run_id>_<n>`) awaiting a single irreversible verdict (`accept` keeps commit and triggers deterministic maintenance commit; `reject` reverts only that unit's commits). Optional `autoAcceptPendingDiffs` lets the system auto-accept `succeeded`/`unfinished` units with `data.resolved_by` recorded.
- **Query run**: Read-only run that produces no diff and cites file paths/lines directly.
- **schema.md**: User-owned Schema v3 contract; agent read-only. Missing or invalid contracts block new `wiki/` publication without falling back to an older schema.
- **lint_knowledge_base (`inspect_projection`)**: Deterministic Schema v3 checker enforcing L0 (blocking: valid `schema.md`, unique page `id`, path/`type`/`id` consistency, duplicate-free frontmatter + required fields, active bundled `cl_id` or `null`, H1 + non-empty body, defined `[rN]` references with valid `| year | if | weight` metadata) and L1 (advisory warnings); never mutates pages. Unchanged legacy pages are skipped.
- **Unified settings (`settings.json`)**: Two-tier JSON configuration plus process environment overrides shared across desktop, web, TUI, and local daemon under `~/.cellwiki/` (`CELLWIKI_CONFIG_DIR` override; also hosts `credentials.json`, `state.json`, and `databases.json` unless `CELLWIKI_KB_REGISTRY` overrides the registry path):
  - `~/.cellwiki/settings.json` (global): `providers`, `defaultModel`, `vlmModel`, `converters.pdf2md`, `research`, `ui` (`language`, `theme`, `editor`), and global runtime/memory defaults.
  - `<kb>/.cellwiki/settings.json` (optional per-KB override): allows only runtime/memory policies and `defaultModel`; forbids `providers`, `ui`, `vlmModel`, `converters`, `research`, and plaintext `apiKey`; excluded by `.gitignore` and `path_guard`.
  - Secrets resolve cross-workspace by `provider_id`: `apiKeyEnv` > OS keyring (packaged) / `~/.cellwiki/credentials.json` (unpacked) > global inline `apiKey`.
  - Declared model input window defaults to `262_144` (`256K`) when unset (`min(agent.contextMaxTokens, declared_or_fallback)`), hot-reloaded via `SettingsStore` and frozen per run at launch.
- **Background jobs (`background_jobs`) & managed `pdf2md` worker**: Persistent SQLite jobs (`pdf2md`, `pdf2md_setup`, `literature_download`) independent of the run serial lock. `pdf2md` scripts live statically in `src/cellwiki/converters/pdf2md_bundle/`; `Pdf2MdEnvironmentManager` (`cellwiki converter status|install|uninstall`) manages an isolated Python 3.12 venv under `~/.cellwiki/venvs/pdf2md` and model cache under `~/.cellwiki/models/pdf2md` so the main `.venv` and sidecar never import/bundle heavy ML dependencies. `pdf2md` and `pdf2md_setup` share a `max_workers=1` pool and never run `git commit` directly.
- **WAITING_JOB (zero-token suspension)**: Run state entered when calling a background job tool with `wait=True`. Persists to `checkpoints.sqlite`, releases the model connection and stream watchdog, auto-resumes on job terminal state under the serial lock, and can be detached anytime (`/detach` or UI action) without interrupting the background job.
- **Agent tool surface**: Single source of truth in `src/cellwiki/domain/agent_tools.py`, enforced solely by `_CellWikiToolBoundaryMiddleware` allowlist: 14 base tools (including `convert_source_to_markdown` and `background_jobs`), +4 workspace memory tools when enabled, +2 OA literature tools (`search_literature`, `acquire_literature` with HTTPS/SSRF/magic-byte guards and paywall refusal) only when `enableExternalResearch=true`.
- **Workspace memory**: Optional, off-by-default collaborative notes under `data/runtime/memory/`. Never treated as scientific evidence and excluded from formal Git/approval flows.
- **Attachment / promote**: Temporary thread uploads (PDF/MD/TXT) promoted into `raw/<source_id>/` only after explicit user confirmation (`ask_user_question`), staging only non-ignored text/metadata files.
- **System maintenance commit**: Deterministic path-scoped commit (`chore(system): maintenance after run <id> (<verdict>)`) bundling rebuilt derived indices (`overview.md`, `statistics.md`, `lineage_tree.md`, `feature_index.json`), `index.md` stats injection, and append-only logs after diff acceptance.

## Invariants

1. Formal knowledge changes flow strictly through `Run -> PendingDiff -> human accept/reject` (or explicitly authorized auto-accept policy recorded via `data.resolved_by`).
2. Git history is never rewritten; undo uses `revert` only (`reset --hard`, `clean`, `rm`, `rebase`, `amend`, `push`, `fetch`, and `checkout --` are forbidden).
3. `.git/` and `.cellwiki/` are path-guard forbidden zones; `schema.md`, `log.md`, and `audit_report.md` are read-only to the agent; `overview.md`, `statistics.md`, `lineage_tree.md`, and `feature_index.json` are system-rebuilt.
4. Runs execute strictly serially (at most one active run and one pending approval unit per workspace).
5. Query runs are read-only and generate zero diffs.
6. L0 lint gates Schema v3 frontmatter, path/ID consistency, active bundled `cl_id` (or `null`), and `[rN]` citation integrity; L1 warnings do not block. Failed L0 blocks diff publication and leaves the run `unfinished`. Unchanged historical pages are skipped.
7. Interruption (`unfinished`) preserves commits and checkpoints for resumption; `cancelled` explicitly abandons an interrupted run.
8. Ownership separation: content proposals belong to the agent, derived indices and gates belong to the system, and approval verdicts belong to the human (or explicitly authorized auto-accept).
9. System-owned files are mutated only by the system during verdict maintenance events; agent writes are rejected.
10. Workspace memory never enters formal knowledge Git history or serves as citation evidence.
11. Brand and compatibility symbols (`CewiPilot`, `WikiAgentContext`, `build_wiki_agent`, `cellwiki-agent`) are preserved across refactors.
