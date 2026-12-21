#!/usr/bin/env python3
"""Zero-dependency HTTP client for CellWiki's read-only annotation-support API."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


def discover_port(workspace: Path) -> int:
    digest = hashlib.sha256(str(workspace.resolve()).encode("utf-8")).hexdigest()[:16]
    xdg = os.getenv("XDG_RUNTIME_DIR")
    candidates = [
        Path(xdg) / "cellwiki" / "daemon" / digest / "daemon.json" if xdg else None,
        Path.home() / ".cellwiki" / "daemon" / digest / "daemon.json",
    ]
    for path in candidates:
        if path and path.is_file():
            data = json.loads(path.read_text(encoding="utf-8"))
            if "port" in data:
                return int(data["port"])
    raise FileNotFoundError(f"No daemon.json found for workspace {workspace}; pass --url explicitly.")


def query_support(
    *,
    base_url: str,
    token: str,
    species: str,
    tissue: str,
    top_markers: list[str],
    low_or_absent_markers: list[str] | None = None,
    disease: str | None = None,
    modality: str | None = None,
    parent_cell_type: str | None = None,
    cluster_id: str = "cluster_1",
    max_candidates: int = 3,
    kb: str | None = None,
    request_id: str = "skill-query-1",
    timeout: float = 15.0,
) -> dict[str, Any]:
    cluster: dict[str, Any] = {"id": cluster_id}
    if parent_cell_type:
        cluster["parent_cell_type"] = parent_cell_type
    payload: dict[str, Any] = {
        "request_id": request_id,
        "species": species,
        "tissue": tissue,
        "disease": disease,
        "cluster": cluster,
        "top_markers": top_markers,
        "low_or_absent_markers": low_or_absent_markers or [],
        "max_candidates": max_candidates,
    }
    if modality:
        payload["modality"] = modality
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {token}"}
    if kb:
        headers["X-CellWiki-KB"] = kb
    req = urllib.request.Request(
        f"{base_url.rstrip('/')}/api/v1/annotation-support",
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def format_compact(resp: dict[str, Any]) -> str:
    ev_map = {e["evidence_id"]: e for e in resp.get("evidence") or [] if "evidence_id" in e}
    lines = [
        f"status={resp.get('status')} | commit={resp.get('knowledge_version')} | algo={resp.get('algorithm_version')}"
    ]
    cands = ([resp["recommendation"]] if resp.get("recommendation") else []) + list(
        resp.get("alternative_candidates") or []
    )
    if not cands:
        lines.append("  No grounded candidates matched.")
    for i, c in enumerate(cands, 1):
        name = c.get("display_name") or c.get("standard_name") or c.get("candidate_id")
        cl = c.get("ontology_id") or "unmapped"
        sup = ",".join(c.get("supporting_markers") or []) or "none"
        absent = ",".join(c.get("expected_absent_markers") or [])
        contra = ",".join(c.get("contradictory_markers") or [])
        line = f"  {i}. {name} ({cl}, support={c.get('support_level')}) | +{sup}"
        if absent:
            line += f" | absent:{absent}"
        if contra:
            line += f" | contra:{contra}"
        lines.append(line)
        cites = []
        for eid in (c.get("evidence_ids") or [])[:3]:
            e = ev_map.get(eid)
            if e:
                cites.append(f"{e.get('doi') or e.get('paper_id')} ({e.get('locator')})")
        if cites:
            lines.append("     refs: " + "; ".join(cites))
    for w in resp.get("warnings") or []:
        lines.append(f"  WARNING: {w}")
    return "\n".join(lines)


def _split_csv(value: str | None) -> list[str]:
    return [item.strip() for item in (value or "").split(",") if item.strip()]


def _self_test() -> int:
    sample = {
        "status": "matched",
        "knowledge_version": "deadbeef",
        "algorithm_version": "annotation-v1",
        "recommendation": {
            "candidate_id": "nk_cell",
            "display_name": "Natural killer cell",
            "ontology_id": "CL:0000623",
            "support_level": "strong",
            "supporting_markers": ["FCGR3A", "NKG7"],
            "expected_absent_markers": ["CD3D"],
            "contradictory_markers": [],
            "evidence_ids": ["e1"],
        },
        "alternative_candidates": [],
        "evidence": [{"evidence_id": "e1", "doi": "10.1000/demo", "locator": "wiki/cell_identities/nk_cell.md:L18"}],
        "warnings": [],
    }
    text = format_compact(sample)
    assert "status=matched" in text and "CL:0000623" in text and "absent:CD3D" in text and "10.1000/demo" in text
    print("self-test OK\n" + text)
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Query CellWiki read-only annotation-support API.")
    p.add_argument("--self-test", action="store_true")
    p.add_argument("--url", default=os.getenv("CELLWIKI_API_URL"))
    p.add_argument("--workspace", type=Path, default=None)
    p.add_argument("--kb", default=None, help="Optional X-CellWiki-KB header for zero-restart switching")
    p.add_argument("--species", default="Homo sapiens")
    p.add_argument("--tissue", default="")
    p.add_argument("--disease", default=None)
    p.add_argument("--modality", default=None)
    p.add_argument("--parent-cell-type", default=None)
    p.add_argument("--cluster-id", default="cluster_1")
    p.add_argument("--markers", default="", help="Comma-separated positive markers (1-50)")
    p.add_argument("--absent", default="", help="Comma-separated confirmed low/absent markers (0-30)")
    p.add_argument("--max-candidates", type=int, default=3)
    p.add_argument("--json", action="store_true", help="Print raw JSON response")
    args = p.parse_args(argv)

    if args.self_test:
        return _self_test()
    token = os.getenv("CELLWIKI_ANNOTATION_API_TOKEN", "").strip()
    if not token:
        print("ERROR: set CELLWIKI_ANNOTATION_API_TOKEN in environment.", file=sys.stderr)
        return 2
    base_url = args.url
    if not base_url:
        if not args.workspace:
            print("ERROR: pass --url or --workspace (or set CELLWIKI_API_URL).", file=sys.stderr)
            return 2
        base_url = f"http://127.0.0.1:{discover_port(args.workspace)}"
    markers = _split_csv(args.markers)
    if not markers or not args.tissue:
        print("ERROR: --tissue and --markers are required.", file=sys.stderr)
        return 2
    try:
        resp = query_support(
            base_url=base_url,
            token=token,
            species=args.species,
            tissue=args.tissue,
            disease=args.disease,
            modality=args.modality,
            parent_cell_type=args.parent_cell_type,
            cluster_id=args.cluster_id,
            top_markers=markers,
            low_or_absent_markers=_split_csv(args.absent),
            max_candidates=args.max_candidates,
            kb=args.kb,
        )
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        print(f"HTTP {exc.code}: {body}", file=sys.stderr)
        return 1
    print(json.dumps(resp, indent=2, ensure_ascii=False) if args.json else format_compact(resp))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
