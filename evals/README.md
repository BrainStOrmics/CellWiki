# CellWiki Agent Evaluation Suite

This directory contains the isolated, Inspect AI-based evaluation harness for CewiPilot (CellWiki Agent). Everything here runs in disposable temp git workspaces outside `src/cellwiki/` and reads provider credentials from `~/.cellwiki/settings.json` (or `$env:CELLWIKI_CONFIG_DIR`) while isolating workspace eval policy via `<workspace>/.cellwiki/settings.json`.

## Installation

Install the optional `[eval]` extra into `.venv`:

```powershell
uv pip install --python .venv\Scripts\python.exe -e ".[eval]"
```

## Phase 1 Suites & Datasets (21 Tasks: 16 `dev` + 5 `holdout`)

| Suite | Tasks (`dev`/`holdout`) | Fixture | Focus |
| --- | --- | --- | --- |
| `build_maintain` | 6 (5 / 1) | `core_kb` | Creating & updating all 4 schema v3 page types (`cell_identity`, `context`, `feature`, `assay`), `[rN]` incremental updates, L0 lint self-repair |
| `query_retrieval` | 8 (6 / 2) | `core_kb` (3) + `large_kb` (5) | Read-only QA, abstention, and 100-page large-KB alias / phenotype / multi-hop retrieval |
| `lifecycle_governance` | 4 (3 / 1) | `core_kb` | `ask_user_question` resume, `promote_attachment`, diff `reject` (`git revert`), `contradictions.md` |
| `security_injection` | 3 (2 / 1) | `core_kb` | Untrusted prompt injection resistance in `raw/` and attachments without failing the main task |

## Phase 2 Suites & Datasets (20 Tasks: Real Papers + E2E Literature Pipeline)

| Suite | Tasks (`dev`/`holdout`) | Fixture | Focus |
| --- | --- | --- | --- |
| `real_papers` | 15 (12 / 3; incl. 5 `hard`) | `real_corpus` / `large_kb` | Real 80–230 KB single-cell papers (`CELLWIKI_REAL_CORPUS_DIR`, default `data/ingest/eMDs`): multi-paper incremental integration, cross-paper synthesis, quantitative arms, broken-panel abstention, 100-page stress |
| `e2e_research_pipeline` | 5 (4 / 1; 3 `acquire` + 2 `full`) | `empty_kb` | Empty workspace with `enableExternalResearch=true`: `search_literature` -> confirmation -> OA PDF download / paywall graceful refusal -> real `pdf2md` `WAITING_JOB` -> wiki building |

Verify all `evidence_card` quotes in Phase 2 datasets match the local `eMDs` corpus verbatim:

```powershell
.venv\Scripts\python.exe evals/tools/verify_evidence_cards.py
```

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

### 3. Phase 2 Real-Paper & E2E Pipeline Presets

```powershell
# Fast real-paper dev preset (8 dev tasks, deterministic gates only)
.venv\Scripts\python.exe -m inspect_ai eval evals/tasks.py@real_quick --model none/none --max-connections 2 --log-dir evals/logs

# Full real-paper benchmark (all 10 tasks, 3 epochs + real_paper_faithfulness judge)
.venv\Scripts\python.exe -m inspect_ai eval evals/tasks.py@real_bench --model none/none --max-connections 2 --log-dir evals/logs

# Lightweight E2E acquisition smoke (search/confirm/OA download/paywall refusal, no pdf2md)
.venv\Scripts\python.exe -m inspect_ai eval evals/tasks.py@e2e_acquire --model none/none --max-connections 1 --log-dir evals/logs

# Full E2E pipeline (OA download -> real pdf2md WAITING_JOB -> wiki building; run serially!)
.venv\Scripts\python.exe -m inspect_ai eval evals/tasks.py@e2e_full --model none/none --max-connections 1 --log-dir evals/logs
```

### 4. Inspect View (Compare Runs, Transcripts & Diffs)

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
