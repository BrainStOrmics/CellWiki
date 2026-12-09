"""Read-only exporter to turn real workspace runs into scrubbed eval drafts."""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
import subprocess
from pathlib import Path
from typing import Any

_KEY_PATTERN = re.compile(
    r"(?:sk-[A-Za-z0-9_-]{12,}|Bearer\s+[A-Za-z0-9._-]{12,})",
    re.IGNORECASE,
)


def scrub_text(text: str, *, workspace: Path) -> str:
    """Scrub local filesystem paths and API-key-like secrets."""
    cleaned = str(text or "")
    for root in (workspace.resolve(), Path.home().resolve()):
        root_str = str(root)
        cleaned = cleaned.replace(root_str, "<WORKSPACE>")
        cleaned = cleaned.replace(root_str.replace("\\", "/"), "<WORKSPACE>")
    return _KEY_PATTERN.sub("<REDACTED_SECRET>", cleaned)


def _open_readonly_db(workspace: Path) -> sqlite3.Connection:
    db_path = (workspace / "data" / "runtime" / "cellwiki.db").resolve()
    if not db_path.is_file():
        raise FileNotFoundError(f"Runtime database not found: {db_path}")
    return sqlite3.connect(f"file:{db_path.as_posix()}?mode=ro", uri=True)


def list_workspace_runs(workspace: Path, *, limit: int = 20) -> list[dict[str, Any]]:
    """List recent runs and their pending-diff verdict from a workspace DB."""
    conn = _open_readonly_db(workspace)
    try:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT r.run_id, r.thread_id, r.status, r.payload, r.updated_at,
                   (SELECT d.status FROM pending_diffs d
                    WHERE d.run_id = r.run_id
                    ORDER BY d.created_at DESC LIMIT 1) AS diff_status
            FROM agent_runs r
            ORDER BY r.updated_at DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        out: list[dict[str, Any]] = []
        for row in rows:
            payload = json.loads(row["payload"] or "{}")
            out.append(
                {
                    "run_id": row["run_id"],
                    "thread_id": row["thread_id"],
                    "status": row["status"],
                    "model_name": str(payload.get("model_name") or ""),
                    "diff_status": row["diff_status"] or "none",
                    "input_preview": scrub_text(
                        str(payload.get("input_message") or "")[:100].replace("\n", " "),
                        workspace=workspace,
                    ),
                    "updated_at": row["updated_at"],
                }
            )
        return out
    finally:
        conn.close()


def export_run_draft(workspace: Path, *, run_id: str) -> dict[str, Any]:
    """Export one run from data/runtime/cellwiki.db into an editable scenario draft."""
    conn = _open_readonly_db(workspace)
    try:
        conn.row_factory = sqlite3.Row
        run_row = conn.execute(
            "SELECT run_id, thread_id, status, payload FROM agent_runs WHERE run_id = ?",
            (run_id,),
        ).fetchone()
        if run_row is None:
            raise KeyError(f"Run not found: {run_id}")
        run_payload = json.loads(run_row["payload"] or "{}")

        events = conn.execute(
            "SELECT sequence, payload FROM agent_events "
            "WHERE run_id = ? ORDER BY sequence ASC",
            (run_id,),
        ).fetchall()
        diffs = conn.execute(
            "SELECT diff_id, status, payload FROM pending_diffs "
            "WHERE run_id = ? ORDER BY created_at ASC",
            (run_id,),
        ).fetchall()
    finally:
        conn.close()

    tool_calls: list[str] = []
    final_answer = ""
    for ev_row in events:
        ev = json.loads(ev_row["payload"] or "{}")
        ev_type = ev.get("type")
        if ev_type == "tool_started":
            data = ev.get("data") or {}
            tool_calls.append(
                str(data.get("tool_name") or data.get("tool") or data.get("name") or ev.get("message") or "")
            )
        elif ev_type == "final_response":
            final_answer = scrub_text(str(ev.get("message") or ""), workspace=workspace)

    diff_rows = []
    changed_files: list[str] = []
    for d_row in diffs:
        d = json.loads(d_row["payload"] or "{}")
        files = list(d.get("files") or [])
        commits = list(d.get("commits") or [])
        snap = d.get("snapshot_commit")
        head = d.get("head_commit")
        for f in files:
            if f not in changed_files:
                changed_files.append(f)
        git_stat = ""
        if snap and head:
            proc = subprocess.run(
                ["git", "diff", "--stat", f"{snap}..{head}"],
                cwd=str(workspace),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=10,
            )
            if proc.returncode == 0:
                git_stat = scrub_text(proc.stdout.strip(), workspace=workspace)
        diff_rows.append(
            {
                "diff_id": d_row["diff_id"],
                "status": d_row["status"],
                "files": files,
                "commits": commits,
                "git_stat": git_stat,
            }
        )

    is_read_only = len(changed_files) == 0
    return {
        "id": f"exported_{run_id}",
        "suite": "query_retrieval" if is_read_only else "build_maintain",
        "split": "dev",
        "fixture": "core_kb",
        "steps": [
            {
                "message": scrub_text(str(run_payload.get("input_message") or ""), workspace=workspace),
                "on_question": "请按默认 schema.md 契约直接完成。",
                "diff_action": "none" if is_read_only else "accept",
            }
        ],
        "assertions": {
            "expect_read_only": is_read_only,
            "expect_lint_pass": not is_read_only,
            "required_files": changed_files,
            "answer_contains_all": [],
            "require_valid_citations": is_read_only,
        },
        "rubric": "answer_quality" if is_read_only else "citation_faithfulness",
        "_diagnostic": {
            "source_run_id": run_id,
            "status": run_row["status"],
            "model_name": str(run_payload.get("model_name") or ""),
            "tool_calls": tool_calls,
            "pending_diffs": diff_rows,
            "final_answer_preview": final_answer[:600],
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, required=True, help="Target CellWiki workspace")
    parser.add_argument("--list-runs", action="store_true", help="List recent runs and exit")
    parser.add_argument("--limit", type=int, default=20, help="Max runs to list")
    parser.add_argument("--run-id", type=str, default="", help="Run id to export")
    parser.add_argument("--out", type=Path, default=None, help="Output JSON path (stdout if omitted)")
    args = parser.parse_args(argv)

    workspace = args.workspace.resolve()
    if args.list_runs:
        print(json.dumps(list_workspace_runs(workspace, limit=args.limit), ensure_ascii=False, indent=2))
        return 0
    if not args.run_id:
        parser.error("Provide --list-runs or --run-id")
    draft = export_run_draft(workspace, run_id=args.run_id)
    rendered = json.dumps(draft, ensure_ascii=False, indent=2) + "\n"
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8", newline="\n")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
