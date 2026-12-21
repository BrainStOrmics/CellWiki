"""Offline verification of the Schema v3 English governance eval suite."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path


def test_evals_v3_suite_and_mutations() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    v3_root = repo_root / "evals" / "agent_v3"
    suite = json.loads((v3_root / "suites" / "v3_gate.json").read_text(encoding="utf-8"))
    assert suite["schema_version"] == 3
    assert suite["language"] == "en"
    assert len(suite["scenarios"]) == 6

    spec = importlib.util.spec_from_file_location("verify_gates", v3_root / "verify_gates.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    results = mod.run_all()
    assert len(results) == 10
    uncaught = {k: v for k, v in results.items() if not v["caught"]}
    assert uncaught == {}, f"Uncaught mutations: {uncaught}"
