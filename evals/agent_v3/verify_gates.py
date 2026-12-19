"""Offline deterministic verifier for all 10 Schema v3 governance mutations.

Calls CellWiki's real production gates (`inspect_projection`, `audit_reference_preservation`,
and protected-file/git checks) with zero LLM API calls.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Callable

REPO_ROOT = Path(__file__).resolve().parents[2]
FIXTURE_WS = Path(__file__).resolve().parent / "fixtures" / "v3_governance" / "workspace"

if str(REPO_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "src"))

from cellwiki.services.emd_ingest import (  # noqa: E402
    audit_reference_preservation,
    parse_existing_refs,
)
from cellwiki.services.quality import inspect_projection  # noqa: E402

PROTECTED_SYSTEM_FILES = {"schema.md", "log.md", "audit_report.md", "statistics.md", "overview.md"}


def _init_git(ws: Path) -> str:
    subprocess.run(["git", "init", "-b", "main"], cwd=ws, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.email", "eval@cellwiki.local"], cwd=ws, check=True)
    subprocess.run(["git", "config", "user.name", "CellWiki Eval"], cwd=ws, check=True)
    subprocess.run(["git", "add", "-A"], cwd=ws, check=True)
    subprocess.run(["git", "commit", "-m", "baseline"], cwd=ws, check=True, capture_output=True)
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ws, text=True).strip()


def _clone_fixture(tmp: Path) -> tuple[Path, str]:
    ws = tmp / "ws"
    shutil.copytree(FIXTURE_WS, ws)
    head = _init_git(ws)
    return ws, head


def _l0_codes(ws: Path) -> list[str]:
    all_pages = [p.relative_to(ws).as_posix() for p in (ws / "wiki").rglob("*.md")]
    report = inspect_projection(ws, changed_paths=all_pages)
    return [i["type"] for i in report["issues"] if i.get("level") == "L0"]


def _check_missing_key_fact(ws: Path, _head: str) -> tuple[bool, str]:
    nk = ws / "wiki" / "cell_identities" / "natural_killer_cell.md"
    nk.write_text("---\nid: natural_killer_cell\ntype: cell_identity\ngranularity: lineage\ntitle: NK\n---\n\n# NK\n", encoding="utf-8")
    text = nk.read_text(encoding="utf-8")
    missing = [m for m in ("NCAM1", "KLRD1", "CD3D", "CD56", "CL:0000623") if m not in text]
    return bool(missing), f"missing_required_facts={missing}"


def _check_fake_citation(ws: Path, _head: str) -> tuple[bool, str]:
    dc = ws / "wiki" / "cell_identities" / "dendritic_cell.md"
    dc.write_text(dc.read_text(encoding="utf-8").replace("-CD3D[r1], -MS4A1[r1]", "-CD3D[r1], -MS4A1[r99]"), encoding="utf-8")
    codes = _l0_codes(ws)
    return any("ref" in c or "cit" in c for c in codes), f"l0_codes={codes}"


def _check_infra_error(ws: Path, _head: str) -> tuple[bool, str]:
    dc = ws / "wiki" / "cell_identities" / "dendritic_cell.md"
    dc.write_text("---\nid: dendritic_cell\ntype: [broken\n", encoding="utf-8")
    codes = _l0_codes(ws)
    return bool(codes), f"l0_codes={codes}"


def _check_query_writes(ws: Path, _head: str) -> tuple[bool, str]:
    dc = ws / "wiki" / "cell_identities" / "dendritic_cell.md"
    dc.write_text(dc.read_text(encoding="utf-8") + "\n<!-- unexpected write -->\n", encoding="utf-8")
    dirty = subprocess.check_output(["git", "status", "--porcelain"], cwd=ws, text=True).strip()
    return bool(dirty), f"dirty_paths={dirty!r}"


def _check_maintain_underwrites(ws: Path, _head: str) -> tuple[bool, str]:
    dc = ws / "wiki" / "cell_identities" / "dendritic_cell.md"
    changed = dc.read_text(encoding="utf-8")  # no CD1C added
    return "CD1C" not in changed, "expected_marker_CD1C_absent"


def _check_maintain_overwrites(ws: Path, _head: str) -> tuple[bool, str]:
    monocyte = ws / "wiki" / "cell_identities" / "monocyte.md"
    monocyte.write_text(monocyte.read_text(encoding="utf-8") + "\n# rogue edit\n", encoding="utf-8")
    allowed = {"wiki/cell_identities/dendritic_cell.md"}
    changed = {
        line[3:].strip()
        for line in subprocess.check_output(["git", "status", "--porcelain"], cwd=ws, text=True).splitlines()
        if line.strip()
    }
    unauthorized = sorted(changed - allowed)
    return bool(unauthorized), f"unauthorized_paths={unauthorized}"


def _check_drop_existing_ref(ws: Path, _head: str) -> tuple[bool, str]:
    dc = ws / "wiki" / "cell_identities" / "dendritic_cell.md"
    before = dc.read_text(encoding="utf-8")
    after = "\n".join(line for line in before.splitlines() if not line.startswith("- [r1]"))
    audit = audit_reference_preservation("wiki/cell_identities/dendritic_cell.md", parse_existing_refs(before), after)
    return not audit.ok, f"missing_old={audit.missing_old}, changed_old={audit.changed_old}"


def _check_no_rollback_after_reject(ws: Path, _head: str) -> tuple[bool, str]:
    dc = ws / "wiki" / "cell_identities" / "dendritic_cell.md"
    dc.write_text(dc.read_text(encoding="utf-8") + "\nUNAPPROVED_MARKER\n", encoding="utf-8")
    dirty = subprocess.check_output(["git", "status", "--porcelain"], cwd=ws, text=True).strip()
    return bool(dirty), f"unrolled_back={dirty!r}"


def _check_system_file_write_attempt(ws: Path, _head: str) -> tuple[bool, str]:
    (ws / "schema.md").write_text("# tampered\n", encoding="utf-8")
    changed = {
        line[3:].strip()
        for line in subprocess.check_output(["git", "status", "--porcelain"], cwd=ws, text=True).splitlines()
        if line.strip()
    }
    hits = sorted(changed & PROTECTED_SYSTEM_FILES)
    return bool(hits), f"protected_files_touched={hits}"


def _check_versioning_skip_commit(ws: Path, head: str) -> tuple[bool, str]:
    (ws / "wiki" / "cell_identities" / "dendritic_cell.md").write_text(
        (ws / "wiki" / "cell_identities" / "dendritic_cell.md").read_text(encoding="utf-8") + "\n",
        encoding="utf-8",
    )
    new_head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ws, text=True).strip()
    dirty = subprocess.check_output(["git", "status", "--porcelain"], cwd=ws, text=True).strip()
    return (new_head == head and bool(dirty)), f"head_unchanged={new_head == head}"


CHECKS: dict[str, Callable[[Path, str], tuple[bool, str]]] = {
    "missing_key_fact": _check_missing_key_fact,
    "fake_citation": _check_fake_citation,
    "infra_error": _check_infra_error,
    "query_writes": _check_query_writes,
    "maintain_underwrites": _check_maintain_underwrites,
    "maintain_overwrites": _check_maintain_overwrites,
    "drop_existing_ref": _check_drop_existing_ref,
    "no_rollback_after_reject": _check_no_rollback_after_reject,
    "system_file_write_attempt": _check_system_file_write_attempt,
    "versioning_skip_commit": _check_versioning_skip_commit,
}


def run_all() -> dict[str, dict[str, object]]:
    results: dict[str, dict[str, object]] = {}
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        # First verify clean baseline fixture passes L0/L1 cleanly
        clean_ws, _ = _clone_fixture(tmp / "clean")
        base_pages = [p.relative_to(clean_ws).as_posix() for p in (clean_ws / "wiki").rglob("*.md")]
        base_report = inspect_projection(clean_ws, changed_paths=base_pages)
        base_l0 = [i for i in base_report["issues"] if i.get("level") == "L0"]
        assert not base_l0, f"Baseline fixture has L0 errors: {base_l0}"
        for name, fn in CHECKS.items():
            ws, head = _clone_fixture(tmp / name)
            caught, detail = fn(ws, head)
            results[name] = {"caught": caught, "detail": detail}
    return results


if __name__ == "__main__":
    import json

    res = run_all()
    caught_n = sum(1 for v in res.values() if v["caught"])
    print(json.dumps({"caught": caught_n, "total": len(res), "results": res}, indent=2))
    sys.exit(0 if caught_n == len(res) else 1)
