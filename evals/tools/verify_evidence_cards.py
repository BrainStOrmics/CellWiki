"""Verify that every evidence_card quote in Phase 2 datasets matches local eMDs verbatim."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

EVALS_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = EVALS_ROOT.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
DATASETS_DIR = EVALS_ROOT / "datasets"
DEFAULT_DATASET_FILES = ("real_papers.jsonl", "e2e_research_pipeline.jsonl")


def _resolve_corpus_dir(corpus_dir: Path | None = None) -> Path:
    if corpus_dir is not None:
        return Path(corpus_dir).resolve()
    from evals.harness.fixtures import resolve_real_corpus_dir

    return resolve_real_corpus_dir()


def _load_paper_text(corpus_dir: Path, paper_dir: str) -> str:
    target_dir = corpus_dir / paper_dir
    if not target_dir.is_dir():
        raise FileNotFoundError(f"Missing paper directory: {target_dir}")
    candidates = sorted(target_dir.glob("*_complete.md"))
    if not candidates:
        raise FileNotFoundError(f"No '*_complete.md' file inside {target_dir}")
    return candidates[0].read_text(encoding="utf-8", errors="replace")


def verify_evidence_cards(
    *,
    datasets_dir: Path = DATASETS_DIR,
    corpus_dir: Path | None = None,
    dataset_files: tuple[str, ...] = DEFAULT_DATASET_FILES,
) -> dict[str, Any]:
    """Verify all evidence_card quotes across Phase 2 JSONL datasets."""
    resolved_corpus = _resolve_corpus_dir(corpus_dir)
    if not resolved_corpus.is_dir():
        raise FileNotFoundError(
            f"Real paper corpus directory not found: {resolved_corpus}. "
            "Set CELLWIKI_REAL_CORPUS_DIR or pass --corpus-dir."
        )

    text_cache: dict[str, str] = {}
    checked = 0
    passed = 0
    failures: list[dict[str, str]] = []

    for fname in dataset_files:
        path = datasets_dir / fname
        if not path.is_file():
            failures.append(
                {
                    "dataset": fname,
                    "scenario_id": "<dataset>",
                    "paper_dir": "",
                    "reason": f"Dataset file missing: {path}",
                }
            )
            continue
        for line_no, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            stripped = raw_line.strip()
            if not stripped:
                continue
            scenario = json.loads(stripped)
            sid = str(scenario.get("id") or f"{fname}:{line_no}")
            cards = list(scenario.get("evidence_card") or [])
            if not cards and scenario.get("require_evidence_card", True):
                # Allow lightweight acquire-only tasks (tier == "acquire") without evidence_card
                if scenario.get("tier") != "acquire":
                    failures.append(
                        {
                            "dataset": fname,
                            "scenario_id": sid,
                            "paper_dir": "",
                            "reason": "Missing evidence_card entries",
                        }
                    )
                continue
            for idx, card in enumerate(cards):
                checked += 1
                paper_dir = str(card.get("paper_dir") or "").strip()
                claim = str(card.get("claim") or "").strip()
                quote = str(card.get("quote") or "")
                if not paper_dir or not claim or not quote:
                    failures.append(
                        {
                            "dataset": fname,
                            "scenario_id": sid,
                            "paper_dir": paper_dir,
                            "reason": f"Card #{idx} missing paper_dir, claim, or quote",
                        }
                    )
                    continue
                if paper_dir not in text_cache:
                    try:
                        text_cache[paper_dir] = _load_paper_text(resolved_corpus, paper_dir)
                    except FileNotFoundError as exc:
                        failures.append(
                            {
                                "dataset": fname,
                                "scenario_id": sid,
                                "paper_dir": paper_dir,
                                "reason": str(exc),
                            }
                        )
                        continue
                if quote in text_cache[paper_dir]:
                    passed += 1
                else:
                    failures.append(
                        {
                            "dataset": fname,
                            "scenario_id": sid,
                            "paper_dir": paper_dir,
                            "reason": f"Card #{idx} quote not found verbatim: {quote[:100]!r}",
                        }
                    )

    return {
        "corpus_dir": str(resolved_corpus),
        "checked": checked,
        "passed": passed,
        "failed": len(failures),
        "failures": failures,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify that Phase 2 evidence_card quotes match local eMDs verbatim."
    )
    parser.add_argument(
        "--corpus-dir",
        type=Path,
        default=None,
        help="Optional override for local eMDs directory (defaults to CELLWIKI_REAL_CORPUS_DIR).",
    )
    args = parser.parse_args(argv)
    try:
        report = verify_evidence_cards(corpus_dir=args.corpus_dir)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(
        f"Verified evidence cards in {report['corpus_dir']}: "
        f"checked={report['checked']} passed={report['passed']} failed={report['failed']}"
    )
    for err in report["failures"]:
        print(
            f"  FAIL [{err['dataset']}::{err['scenario_id']}] ({err['paper_dir']}): {err['reason']}",
            file=sys.stderr,
        )
    return 0 if report["failed"] == 0 and report["checked"] > 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
