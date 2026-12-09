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


def load_eval_samples(
    suite: str = "all",
    split: str = "dev",
) -> MemoryDataset:
    """Load JSONL evaluation scenarios filtered by suite and dev/holdout split."""
    requested_suites = (
        list(SUITE_FILES.keys())
        if suite == "all"
        else [item.strip() for item in suite.split(",") if item.strip()]
    )
    for name in requested_suites:
        if name not in SUITE_FILES:
            raise ValueError(f"Unknown eval suite {name!r}; expected one of {list(SUITE_FILES)}")

    if split not in {"dev", "holdout", "all"}:
        raise ValueError(f"Invalid split {split!r}; expected 'dev', 'holdout', or 'all'")

    samples: list[Sample] = []
    for name in requested_suites:
        path = DATASETS_DIR / SUITE_FILES[name]
        for line_no, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            stripped = raw_line.strip()
            if not stripped:
                continue
            item: dict[str, Any] = json.loads(stripped)
            item_split = str(item.get("split") or "dev")
            if split != "all" and item_split != split:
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
        dataset=load_eval_samples(suite=suite, split=split),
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
