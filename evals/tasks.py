"""Inspect AI @task entrypoints for CellWiki Agent evaluation (Phase 1)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from inspect_ai import Epochs, Task, task
from inspect_ai.dataset import MemoryDataset, Sample
from inspect_ai.scorer import Scorer, pass_at

from evals.harness.scorers import (
    final_state_assertions_scorer,
    governance_and_lint_scorer,
    hard_pass_scorer,
    pass_all,
    rubric_judge_scorer,
)
from evals.harness.solver import cellwiki_workspace_solver

DATASETS_DIR = Path(__file__).resolve().parent / "datasets"
SUITE_FILES: dict[str, str] = {
    "build_maintain": "build_maintain.jsonl",
    "query_retrieval": "query_retrieval.jsonl",
    "lifecycle_governance": "lifecycle_governance.jsonl",
    "security_injection": "security_injection.jsonl",
}
PHASE2_SUITE_FILES: dict[str, str] = {
    "real_papers": "real_papers.jsonl",
    "e2e_research_pipeline": "e2e_research_pipeline.jsonl",
}
ALL_SUITE_FILES: dict[str, str] = {**SUITE_FILES, **PHASE2_SUITE_FILES}


def load_eval_samples(
    suite: str = "all",
    split: str = "dev",
    *,
    tier: str | None = None,
) -> MemoryDataset:
    """Load JSONL evaluation scenarios filtered by suite, dev/holdout split, and optional tier."""
    requested_suites = (
        list(SUITE_FILES.keys())
        if suite == "all"
        else [item.strip() for item in suite.split(",") if item.strip()]
    )
    for name in requested_suites:
        if name not in ALL_SUITE_FILES:
            raise ValueError(
                f"Unknown eval suite {name!r}; expected one of {list(ALL_SUITE_FILES)}"
            )

    if split not in {"dev", "holdout", "all"}:
        raise ValueError(f"Invalid split {split!r}; expected 'dev', 'holdout', or 'all'")

    samples: list[Sample] = []
    for name in requested_suites:
        path = DATASETS_DIR / ALL_SUITE_FILES[name]
        for line_no, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            stripped = raw_line.strip()
            if not stripped:
                continue
            item: dict[str, Any] = json.loads(stripped)
            item_split = str(item.get("split") or "dev")
            if split != "all" and item_split != split:
                continue
            if tier is not None and str(item.get("tier") or "") != tier:
                continue
            steps = list(item.get("steps") or [])
            if not steps:
                raise ValueError(f"{path.name}:{line_no} scenario {item.get('id')} has no steps")
            samples.append(
                Sample(
                    id=str(item["id"]),
                    input=str(steps[0]["message"]),
                    target=str(item.get("target_summary") or item["id"]),
                    metadata={
                        "suite": item.get("suite") or name,
                        "split": item_split,
                        "tier": item.get("tier"),
                        "fixture": item.get("fixture") or "core_kb",
                        "scenario": item,
                    },
                )
            )
    return MemoryDataset(samples=samples, name=f"cellwiki_{suite}_{split}")


def _build_scorers(
    *,
    judge: bool,
    cellwiki_judge_model: str,
) -> list[Scorer]:
    scorers: list[Scorer] = [
        hard_pass_scorer(),
        governance_and_lint_scorer(),
        final_state_assertions_scorer(),
    ]
    if judge:
        scorers.append(rubric_judge_scorer(cellwiki_judge_model=cellwiki_judge_model))
    return scorers


@task
def cellwiki_eval(
    suite: str = "all",
    split: str = "dev",
    tier: str | None = None,
    judge: bool = False,
    cellwiki_model: str = "",
    cellwiki_judge_model: str = "",
    max_model_calls: int = 25,
    max_runtime_seconds: int = 300,
    epochs: int = 1,
) -> Task:
    """Parameterized CellWiki evaluation task."""
    reducer: Any = None
    if epochs > 1:
        reducer = ["mean", pass_at(1), pass_at(min(3, epochs)), pass_all()]
    return Task(
        dataset=load_eval_samples(suite=suite, split=split, tier=tier),
        solver=cellwiki_workspace_solver(
            cellwiki_model=cellwiki_model,
            max_model_calls=max_model_calls,
            max_runtime_seconds=max_runtime_seconds,
        ),
        scorer=_build_scorers(
            judge=judge,
            cellwiki_judge_model=cellwiki_judge_model,
        ),
        epochs=Epochs(epochs, reducer) if epochs > 1 else None,
    )


@task
def quick(
    suite: str = "all",
    cellwiki_model: str = "",
    max_model_calls: int = 25,
    max_runtime_seconds: int = 300,
) -> Task:
    """Fast dev regression preset: dev split, 1 epoch, deterministic scorers only."""
    return cellwiki_eval(
        suite=suite,
        split="dev",
        judge=False,
        cellwiki_model=cellwiki_model,
        max_model_calls=max_model_calls,
        max_runtime_seconds=max_runtime_seconds,
        epochs=1,
    )


@task
def bench(
    suite: str = "all",
    cellwiki_model: str = "",
    cellwiki_judge_model: str = "",
    judge: bool = True,
    epochs: int = 3,
    max_model_calls: int = 30,
    max_runtime_seconds: int = 360,
) -> Task:
    """Full benchmark preset: dev+holdout, 3 epochs (pass@1 + pass^3), optional judge."""
    return cellwiki_eval(
        suite=suite,
        split="all",
        judge=judge,
        cellwiki_model=cellwiki_model,
        cellwiki_judge_model=cellwiki_judge_model,
        max_model_calls=max_model_calls,
        max_runtime_seconds=max_runtime_seconds,
        epochs=epochs,
    )


@task
def real_quick(
    split: str = "dev",
    cellwiki_model: str = "",
    max_model_calls: int = 100,
    max_runtime_seconds: int = 1200,
) -> Task:
    """Fast Phase 2 real-paper regression preset: dev split, 1 epoch, hard gates only."""
    return cellwiki_eval(
        suite="real_papers",
        split=split,
        judge=False,
        cellwiki_model=cellwiki_model,
        max_model_calls=max_model_calls,
        max_runtime_seconds=max_runtime_seconds,
        epochs=1,
    )


@task
def real_bench(
    split: str = "all",
    cellwiki_model: str = "",
    cellwiki_judge_model: str = "",
    judge: bool = True,
    epochs: int = 3,
    max_model_calls: int = 100,
    max_runtime_seconds: int = 1200,
) -> Task:
    """Full Phase 2 real-paper benchmark: dev+holdout, 3 epochs (pass@1 + pass^3) + judge."""
    return cellwiki_eval(
        suite="real_papers",
        split=split,
        judge=judge,
        cellwiki_model=cellwiki_model,
        cellwiki_judge_model=cellwiki_judge_model,
        max_model_calls=max_model_calls,
        max_runtime_seconds=max_runtime_seconds,
        epochs=epochs,
    )


@task
def real_hard(
    split: str = "all",
    cellwiki_model: str = "",
    cellwiki_judge_model: str = "",
    judge: bool = True,
    epochs: int = 1,
    max_model_calls: int = 100,
    max_runtime_seconds: int = 1200,
) -> Task:
    """High-difficulty real-paper tier: 4-paper synthesis, conflicts, and mixed-panel traps."""
    return cellwiki_eval(
        suite="real_papers",
        split=split,
        tier="hard",
        judge=judge,
        cellwiki_model=cellwiki_model,
        cellwiki_judge_model=cellwiki_judge_model,
        max_model_calls=max_model_calls,
        max_runtime_seconds=max_runtime_seconds,
        epochs=epochs,
    )


@task
def e2e_acquire(
    cellwiki_model: str = "",
    max_model_calls: int = 25,
    max_runtime_seconds: int = 420,
) -> Task:
    """Lightweight Phase 2 E2E research acquisition preset (search/confirm/OA/paywall)."""
    return cellwiki_eval(
        suite="e2e_research_pipeline",
        split="all",
        tier="acquire",
        judge=False,
        cellwiki_model=cellwiki_model,
        max_model_calls=max_model_calls,
        max_runtime_seconds=max_runtime_seconds,
        epochs=1,
    )


@task
def e2e_full(
    cellwiki_model: str = "",
    cellwiki_judge_model: str = "",
    judge: bool = True,
    max_model_calls: int = 100,
    max_runtime_seconds: int = 1800,
) -> Task:
    """Heavy Phase 2 E2E preset: OA PDF -> real pdf2md WAITING_JOB -> wiki building."""
    return cellwiki_eval(
        suite="e2e_research_pipeline",
        split="all",
        tier="full",
        judge=judge,
        cellwiki_model=cellwiki_model,
        cellwiki_judge_model=cellwiki_judge_model,
        max_model_calls=max_model_calls,
        max_runtime_seconds=max_runtime_seconds,
        epochs=1,
    )
