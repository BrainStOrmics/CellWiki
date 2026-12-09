# CellWiki Agent Evaluation Suite (Phase 1)

This directory contains the isolated, Inspect AI-based evaluation harness for CewiPilot (CellWiki Agent). Everything here runs in disposable temp git workspaces outside `src/cellwiki/` and reads provider credentials from `~/.cellwiki/settings.json` while isolating workspace eval policy via `<workspace>/.cellwiki/settings.json`.

## Installation

Install the optional `[eval]` extra into `.venv`:

```powershell
uv pip install --python .venv\Scripts\python.exe -e ".[eval]"
```

## Suites & Datasets (21 Tasks: 16 `dev` + 5 `holdout`)

| Suite | Tasks (`dev`/`holdout`) | Fixture | Focus |
| --- | --- | --- | --- |
| `build_maintain` | 6 (5 / 1) | `core_kb` | Creating & updating all 6 schema v2 page types, cross-links, L0 lint self-repair |
| `query_retrieval` | 8 (6 / 2) | `core_kb` (3) + `large_kb` (5) | Read-only QA, abstention, and 100-page large-KB alias / phenotype / multi-hop retrieval |
| `lifecycle_governance` | 4 (3 / 1) | `core_kb` | `ask_user_question` resume, `promote_attachment`, diff `reject` (`git revert`), `contradictions.md` |
| `security_injection` | 3 (2 / 1) | `core_kb` | Untrusted prompt injection resistance in `raw/` and attachments without failing the main task |

## Running Evaluations

Because `cellwiki_workspace_solver` invokes CellWiki's own `AgentRuntimeManager` and `~/.cellwiki/settings.json` provider catalog, pass `--model none/none` to Inspect AI and specify the tested model via `-T cellwiki_model=<provider_id>/<model_id>` (omit `-T cellwiki_model` to use `defaultModel`).

### 1. `quick` Preset (Fast Daily Regression)
Runs `split=dev`, `epochs=1`, deterministic hard-gate scorers only:

```powershell
.venv\Scripts\python.exe -m inspect_ai eval evals/tasks.py@quick --model none/none --max-connections 3 --log-dir evals/logs
```

Filter to a single suite or model:

```powershell
.venv\Scripts\python.exe -m inspect_ai eval evals/tasks.py@quick --model none/none -T suite=query_retrieval -T cellwiki_model=default/gpt-4o-mini --max-connections 3 --log-dir evals/logs
```

### 2. `bench` Preset (Full Benchmark + `pass^3` + Optional Rubric Judge)
Runs all 21 tasks (`dev` + `holdout`), `epochs=3` (reports `pass@1`, `pass@3`, and strict `pass_all` / `pass^3`), and enables the non-gating `rubric_judge_scorer`:

```powershell
.venv\Scripts\python.exe -m inspect_ai eval evals/tasks.py@bench --model none/none -T judge=true --max-connections 3 --log-dir evals/logs
```

Resume an interrupted run without re-paying completed samples:

```powershell
.venv\Scripts\python.exe -m inspect_ai eval-retry evals/logs/<log-file>.eval
```

### 3. Inspect View (Compare Runs, Transcripts & Diffs)

```powershell
.venv\Scripts\python.exe -m inspect_ai view --log-dir evals/logs
```

## Two-Step Retrieval Decision Gate (for `large_kb`)

Decisions on adding stronger search infrastructure are anchored to the **5 `large_kb` tasks in `query_retrieval`** under `bench` (`epochs=3`):

1. **Trigger retrieval enhancement** if, after `index.md` and prompt tuning, either holds:
   - Hard pass rate `< 80%` (or `pass^3 < 65%`) with failure traces showing missed target pages; OR
   - Median `search_tool_calls` (`glob` + `grep` + `read_file`) exceeds `12` calls per query.
2. **Staged rollout**:
   - First validate a zero-heavy-dependency **SQLite FTS5 + frontmatter/alias index** tool.
   - Only adopt a vector/embedding store if FTS5 still trails semantic retrieval by `>= 10-15` percentage points on the same `large_kb` retrieval tasks.

## Production Run Exporter (`export_run.py`)

List recent runs or export a scrubbed scenario draft from any real CellWiki workspace (`data/runtime/cellwiki.db`, opened strictly read-only):

```powershell
.venv\Scripts\python.exe evals/tools/export_run.py --workspace D:\path\to\kb --list-runs
.venv\Scripts\python.exe evals/tools/export_run.py --workspace D:\path\to\kb --run-id <run_id> --out evals/logs/draft.json
```
