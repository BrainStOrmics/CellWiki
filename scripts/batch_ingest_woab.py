#!/usr/bin/env python3
"""Resumable batch ingestion of cataloged eMD papers into a CellWiki v3 workspace."""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
import time
from pathlib import Path

from cellwiki.services.emd_ingest import (
    HttpAnthropicTransport,
    PaperSource,
    ingest_emd_paper,
    resolve_anthropic_config,
)
from cellwiki.services.workspace_maintenance import (
    _collect_stats,
    _inject_index_stats,
    _overview_content,
    _statistics_content,
    _stats_block,
    rebuild_derived_indices,
)

ROOT = Path.home() / "CellWiki"
DEFAULT_CATALOG = ROOT / "data" / "papers_catalog.csv"
DEFAULT_WS = ROOT / "data" / "CellWiki-woAB"
DEFAULT_LOG = ROOT / "data" / "CellWiki-woAB_ingest_log.jsonl"


def format_apa_authors(first_author: str) -> str:
    s = first_author.strip()
    if not s:
        return "Unknown, et al."
    if "consortium" in s.lower() or "atlas" in s.lower() or "network" in s.lower():
        return s
    parts = [p for p in s.split() if p]
    if len(parts) == 1:
        return f"{parts[0]}, et al."
    family = parts[-1]
    initials = " ".join(f"{p[0]}." for p in parts[:-1] if p)
    return f"{family}, {initials}, et al."


def load_rows(catalog: Path) -> tuple[list[str], list[dict[str, str]]]:
    with catalog.open("r", encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        assert r.fieldnames is not None
        return list(r.fieldnames), list(r)


def save_rows(catalog: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    tmp = catalog.with_suffix(".csv.tmp")
    with tmp.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    tmp.replace(catalog)


def add_version(existing: str, version_tag: str) -> str:
    tags = [t.strip() for t in existing.split(";") if t.strip() and t.strip().lower() != "none"]
    if version_tag not in tags:
        tags.append(version_tag)
    return ";".join(tags)


def refresh_workspace_summary(ws: Path) -> None:
    rebuild_derived_indices(ws)
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ws, capture_output=True, text=True).stdout.strip() or None
    stats = _collect_stats(ws)
    (ws / "overview.md").write_text(_overview_content(stats, head), encoding="utf-8")
    (ws / "statistics.md").write_text(_statistics_content(stats, head), encoding="utf-8")
    idx = ws / "index.md"
    if idx.is_file():
        _inject_index_stats(idx, _stats_block(stats))


def git_commit_workspace(ws: Path, msg: str) -> None:
    subprocess.run(["git", "add", "-A"], cwd=ws, check=True)
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ws)
    if diff.returncode != 0:
        subprocess.run(["git", "commit", "-m", msg], cwd=ws, check=True, stdout=subprocess.DEVNULL)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    ap.add_argument("--workspace", type=Path, default=DEFAULT_WS)
    ap.add_argument("--version-tag", default="CellWiki-woAB")
    ap.add_argument("--log", type=Path, default=DEFAULT_LOG)
    ap.add_argument("--model", default="deepseek-v4.1-flash-1214")
    ap.add_argument("--limit", type=int, default=0, help="Max papers to ingest this run (0=all)")
    ap.add_argument("--only-batch", default="", help="Optional filter on collection_batch")
    ap.add_argument("--skip-ids", default="", help="Comma-separated paper_ids to skip")
    args = ap.parse_args()

    skip_set = {s.strip() for s in args.skip_ids.split(",") if s.strip()}
    base_url, api_key = resolve_anthropic_config()
    transport = HttpAnthropicTransport(base_url=base_url, api_key=api_key, model=args.model, timeout_s=300.0, max_retries=5)

    fieldnames, rows = load_rows(args.catalog)
    done_this_run = 0
    errors_this_run = 0
    for idx, row in enumerate(rows, 1):
        pid = row["paper_id"]
        if pid in skip_set:
            continue
        if args.only_batch and row.get("collection_batch") != args.only_batch:
            continue
        if row.get("has_emd") != "yes" or not row.get("emd_path"):
            continue
        versions = [t.strip() for t in row.get("ingested_cellwiki_versions", "").split(";") if t.strip()]
        source_id = pid.lower()
        manifest_file = args.workspace / "raw" / source_id / "manifest.json"
        if args.version_tag in versions and manifest_file.is_file():
            continue

        emd_path = (ROOT / row["emd_path"]).resolve()
        if not emd_path.is_file():
            print(f"[SKIP missing eMD] {pid}: {emd_path}", flush=True)
            continue

        year = int(row["year"]) if row.get("year", "").isdigit() else 2025
        paper = PaperSource(
            source_id=source_id,
            emd_path=emd_path,
            authors=format_apa_authors(row.get("first_author", "")),
            year=year,
            title=row.get("title") or pid,
            journal=row.get("journal") or "Unknown",
            doi=row.get("doi") or None,
        )
        print(f"[{idx}/{len(rows)}] START {pid} ({paper.journal}, {paper.year})", flush=True)
        t0 = time.monotonic()
        try:
            report = ingest_emd_paper(args.workspace, paper, transport)
            refresh_workspace_summary(args.workspace)
            git_commit_workspace(args.workspace, f"ingest({args.version_tag}): {pid}")

            fieldnames, rows = load_rows(args.catalog)
            for r2 in rows:
                if r2["paper_id"] == pid:
                    r2["ingested_cellwiki_versions"] = add_version(r2.get("ingested_cellwiki_versions", ""), args.version_tag)
                    break
            save_rows(args.catalog, fieldnames, rows)

            l0 = len(report.lint_report.get("l0_errors") or [])
            l1 = len(report.lint_report.get("l1_warnings") or [])
            ref_ok = all(a.ok for a in report.ref_audits)
            rec = {
                "paper_id": pid,
                "source_id": source_id,
                "status": "ok",
                "elapsed_s": report.elapsed_s,
                "manifest_count": len(report.manifest),
                "touched_count": len(report.touched_paths),
                "l0_errors": l0,
                "l1_warnings": l1,
                "ref_audit_ok": ref_ok,
                "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
            }
            with args.log.open("a", encoding="utf-8") as lf:
                lf.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print(
                f"  OK {pid}: {report.elapsed_s:.1f}s | manifest={len(report.manifest)} | touched={len(report.touched_paths)} | L0={l0} L1={l1} ref_ok={ref_ok}",
                flush=True,
            )
            done_this_run += 1
        except Exception as exc:
            elapsed = round(time.monotonic() - t0, 2)
            errors_this_run += 1
            rec = {
                "paper_id": pid,
                "source_id": source_id,
                "status": "error",
                "elapsed_s": elapsed,
                "error": repr(exc),
                "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
            }
            with args.log.open("a", encoding="utf-8") as lf:
                lf.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print(f"  ERROR {pid} ({elapsed}s): {exc}", file=sys.stderr, flush=True)
            subprocess.run(["git", "checkout", "--", "."], cwd=args.workspace)
            subprocess.run(["git", "clean", "-fd"], cwd=args.workspace)

        if args.limit and done_this_run >= args.limit:
            break

    refresh_workspace_summary(args.workspace)
    git_commit_workspace(args.workspace, f"chore({args.version_tag}): refresh derived stats after batch ({done_this_run} ingested)")
    print(f"Batch run complete. Newly ingested: {done_this_run}, errors: {errors_this_run}", flush=True)


if __name__ == "__main__":
    main()
