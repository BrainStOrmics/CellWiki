# CellWiki Domain Context

This file defines domain terminology and invariants enforced by the runtime and tests. Stop and report if code conflicts with this contract rather than silently diverging.

## Glossary

- **Workspace**: User-selected directory managed as a Git repository containing `wiki/`, `raw/`, root maintenance files, and `.gitignore`. All agent path resolution stays within this root.
- **raw/**: Source papers, atlases, and Stage 1 artifacts (`dossier.md`, `manifest.json`), tracked in Git.
- **wiki/**: Typed knowledge pages (`cell_identities/`, `contexts/`, `features/`, `assays/`).
- **Root files**:
  - `index.md`: Navigation body maintained by agent; stats injected by system.
  - `contradictions.md`: Non-destructive cross-paper conflict ledger maintained by agent.
  - `overview.md`, `statistics.md`, `lineage_tree.md`, `feature_index.json`: Deterministically rebuilt by system; agent read-only.
  - `log.md`, `audit_report.md`: Append-only system logs; agent read-only.
  - `.gitignore`: Protects `data/runtime/` and `.env*` from entering immutable Git history.
- **Run**: One agent execution scoped to `{thread_id}::{run_id}` with bounded budget, timeout, event stream, checkpoint, and terminal state (`succeeded`, `unfinished`, `failed`, `cancelled`).
- **PendingDiff (review unit)**: Git diff record (`diff_<run_id>_<n>`) awaiting a single irreversible verdict (`accept` keeps commit and triggers deterministic maintenance commit; `reject` reverts the unit's commit).
- **Query run**: Read-only run that produces no diff and cites file paths/lines directly.
- **schema.md**: User-owned Schema v3 contract; agent read-only. Missing or invalid contracts block new `wiki/` publication without falling back to an older schema.
- **lint_knowledge_base (`inspect_projection`)**: Deterministic checker enforcing L0 (blocking) and L1 (advisory) rules; never mutates pages.
- **Workspace memory**: Optional, off-by-default collaborative notes under `data/runtime/memory/`. Never treated as scientific evidence and excluded from formal Git/approval flows.
- **Attachment / promote**: Temporary thread uploads (PDF/MD/TXT) promoted into `raw/<source_id>/` only after explicit user confirmation.
- **System maintenance commit**: Deterministic commit (`chore(system): maintenance after run <id> (<verdict>)`) bundling rebuilt derived indices and append-only logs after diff acceptance.

## Invariants

1. Formal knowledge changes flow strictly through `Run -> PendingDiff -> human accept/reject` (or explicitly authorized auto-accept policy recorded via `data.resolved_by`).
2. Git history is never rewritten; undo uses `revert` only (`reset --hard`, `clean`, `rebase`, `amend`, `push`, and `checkout --` are forbidden).
3. `schema.md`, `log.md`, and `audit_report.md` are read-only to the agent; `overview.md`, `statistics.md`, `lineage_tree.md`, and `feature_index.json` are system-rebuilt.
4. Runs execute strictly serially (at most one active run and one pending approval unit per workspace).
5. Query runs are read-only and generate zero diffs.
6. L0 lint gates frontmatter, path/ID consistency, and `[rN]` citation integrity; L1 warnings do not block. Failed L0 blocks diff publication and leaves the run `unfinished`.
7. Interruption (`unfinished`) preserves commits and checkpoints for resumption; `cancelled` explicitly abandons an interrupted run.
8. Ownership separation: content proposals belong to the agent, derived indices and gates belong to the system, and approval verdicts belong to the human.
9. System-owned files are mutated only by the system during verdict maintenance events; agent writes are rejected.
10. Workspace memory never enters formal knowledge Git history or serves as citation evidence.
