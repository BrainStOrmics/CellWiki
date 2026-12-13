"""Dual-scale workspace fixtures and Windows-safe cleanup helpers."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import stat
import subprocess
import time
from pathlib import Path
from typing import Any

from cellwiki.services.workspace import ensure_workspace
from cellwiki.templates import default_schema_template

EVALS_ROOT = Path(__file__).resolve().parents[1]
CORE_KB_DIR = EVALS_ROOT / "fixtures" / "core_kb"
LARGE_KB_SPEC_PATH = EVALS_ROOT / "fixtures" / "large_kb_spec.json"
DEFAULT_REAL_CORPUS_DIR = EVALS_ROOT.parent / "data" / "ingest" / "eMDs"

DEFAULT_EVAL_POLICY: dict[str, Any] = {
    "autoAcceptPendingDiffs": False,
    "enableExternalResearch": False,
    "memory": {
        "enabled": False,
        "generate": False,
        "use": False,
    },
}


def _write_eval_workspace_policy(
    workspace: Path,
    *,
    policy_overrides: dict[str, Any] | None = None,
) -> None:
    """Write <workspace>/.cellwiki/settings.json to isolate eval policy."""
    merged: dict[str, Any] = {
        "autoAcceptPendingDiffs": DEFAULT_EVAL_POLICY["autoAcceptPendingDiffs"],
        "enableExternalResearch": DEFAULT_EVAL_POLICY["enableExternalResearch"],
        "memory": dict(DEFAULT_EVAL_POLICY["memory"]),
    }
    if policy_overrides:
        for key, value in policy_overrides.items():
            if key == "memory" and isinstance(value, dict):
                merged["memory"].update(value)
            else:
                merged[key] = value
    cfg_dir = workspace / ".cellwiki"
    cfg_dir.mkdir(parents=True, exist_ok=True)
    (cfg_dir / "settings.json").write_text(
        json.dumps(merged, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def _git_initial_commit(workspace: Path) -> str:
    """Initialize workspace layout and create one clean baseline commit."""
    ensure_workspace(workspace)
    subprocess.run(
        ["git", "add", "-A"],
        cwd=str(workspace),
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    subprocess.run(
        ["git", "commit", "-m", "chore(fixture): initial eval workspace"],
        cwd=str(workspace),
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(workspace),
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return head.stdout.strip()


def prepare_core_kb(
    dest: Path,
    *,
    policy_overrides: dict[str, Any] | None = None,
) -> str:
    """Copy the curated core_kb fixture to dest, commit baseline, and return HEAD."""
    dest = Path(dest).resolve()
    if not CORE_KB_DIR.is_dir():
        raise FileNotFoundError(f"core_kb fixture missing at {CORE_KB_DIR}")
    if dest.exists():
        cleanup_workspace(dest)
    shutil.copytree(CORE_KB_DIR, dest)
    for stray in (dest / ".git", dest / "data" / "runtime"):
        if stray.exists():
            cleanup_workspace(stray)
    _write_eval_workspace_policy(dest, policy_overrides=policy_overrides)
    return _git_initial_commit(dest)


def _write_md(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.replace("\r\n", "\n"), encoding="utf-8", newline="\n")


def _render_large_cell_type(item: dict[str, Any]) -> str:
    pos = ", ".join(item["positive_markers"])
    neg = ", ".join(item.get("negative_markers", []))
    tissues = ", ".join(item["tissues"])
    species = ", ".join(item.get("species", ["Homo sapiens"]))
    aliases = json.dumps(item.get("aliases", []), ensure_ascii=False)
    paper_id = item["paper_id"]
    rows = "\n".join(
        f"| [[{m}]] | positive | Tier 2 | [{paper_id}](#references) |"
        for m in item["positive_markers"]
    )
    for m in item.get("negative_markers", []):
        rows += f"\n| [[{m}]] | negative | Tier 2 | [{paper_id}](#references) |"
    tissue_links = ", ".join(f"[[{t}]]" for t in item["tissues"])
    disease_links = ", ".join(f"[[{d}]]" for d in item["diseases"])
    func = item["function_summary"]
    pathway = item.get("pathway", "Immune regulation")
    return (
        f"---\n"
        f"standard_name: {item['id']}\n"
        f"display_name: {item['display_name']}\n"
        f"aliases: {aliases}\n"
        f"cl_id: null\n"
        f"parent_type: null\n"
        f"references:\n"
        f"  - paper_id: {paper_id}\n"
        f"evidence_tier: 2\n"
        f"source_count: 1\n"
        f"positive_markers: [{pos}]\n"
        f"negative_markers: [{neg}]\n"
        f"tissues: [{tissues}]\n"
        f"species: [{species}]\n"
        f"conflicts: []\n"
        f"---\n\n"
        f"# {item['display_name']}\n\n"
        f"> {item['summary']}\n\n"
        f"## Markers\n\n"
        f"| Marker | Type | Evidence | Source |\n"
        f"| --- | --- | --- | --- |\n"
        f"{rows}\n\n"
        f"## Functional Characteristics\n\n"
        f"- **{func}** ({pathway})\n"
        f"  - Evidence: Tier 2\n"
        f"  - Source: [{paper_id}](#references)\n\n"
        f"## Contexts\n\n"
        f"### {item.get('species', ['Homo sapiens'])[0]}\n\n"
        f"**Tissues:** {tissue_links}\n\n"
        f"**Diseases:** {disease_links}\n\n"
        f"**Evidence:** Tier 2\n\n"
        f"**Source:** [{paper_id}](#references)\n\n"
        f"## References\n\n"
        f"- {item['paper_title']} ({item['paper_year']}) [10.1000/{paper_id}](https://doi.org/10.1000/{paper_id})\n"
    )


def _render_large_marker(item: dict[str, Any]) -> str:
    paper_id = item["paper_id"]
    pos_cts = item.get("pos_cell_types") or item.get("cell_types") or []
    neg_cts = item.get("neg_cell_types") or []
    parts = [
        f"---\n"
        f"entity_type: marker_gene\n"
        f"gene_symbol: {item['id']}\n"
        f"gene_name: {item['gene_name']}\n"
        f"evidence_tier: 2\n"
        f"sources:\n"
        f"  - {paper_id}\n"
        f"source_count: 1\n"
        f"---\n\n"
        f"# {item['id']}\n\n"
        f"> {item['summary']}\n\n"
    ]
    if pos_cts:
        rows = "\n".join(
            f"| [[{ct}]] | positive | high | Tier 2 | [{paper_id}](#references) |"
            for ct in pos_cts
        )
        parts.append(
            "## Expression\n\n"
            "| Cell Type | Detection | Level | Evidence | Source |\n"
            "| --- | --- | --- | --- | --- |\n"
            f"{rows}\n\n"
        )
    if neg_cts:
        neg_rows = "\n".join(
            f"| [[{ct}]] | Tier 2 | [{paper_id}](#references) |"
            for ct in neg_cts
        )
        parts.append(
            "## Negative Evidence\n\n"
            "| Cell Type | Evidence | Source |\n"
            "| --- | --- | --- |\n"
            f"{neg_rows}\n\n"
        )
    parts.append(
        "## References\n\n"
        f"- {item['paper_title']} ({item['paper_year']}) [10.1000/{paper_id}](https://doi.org/10.1000/{paper_id})\n"
    )
    return "".join(parts)


def _render_large_tissue(item: dict[str, Any]) -> str:
    paper_id = item["paper_id"]
    ct_rows = "\n".join(
        f"| [[{ct}]] | confirmed | Tier 2 | [{paper_id}](#references) |"
        for ct in item["cell_types"]
    )
    return (
        f"---\n"
        f"entity_type: tissue\n"
        f"name: {item['id']}\n"
        f"display_name: {item['display_name']}\n"
        f"evidence_tier: 2\n"
        f"sources:\n"
        f"  - {paper_id}\n"
        f"source_count: 1\n"
        f"---\n\n"
        f"# {item['display_name']}\n\n"
        f"> {item['summary']}\n\n"
        f"## Cell Types\n\n"
        f"| Cell Type | Status | Evidence | Source |\n"
        f"| --- | --- | --- | --- |\n"
        f"{ct_rows}\n\n"
        f"## References\n\n"
        f"- {item['paper_title']} ({item['paper_year']}) [10.1000/{paper_id}](https://doi.org/10.1000/{paper_id})\n"
    )


def _render_large_disease(item: dict[str, Any]) -> str:
    paper_id = item["paper_id"]
    ct_rows = "\n".join(
        f"| [[{ct}]] | Tier 2 | [{paper_id}](#references) |"
        for ct in item["cell_types"]
    )
    return (
        f"---\n"
        f"entity_type: disease\n"
        f"name: {item['id']}\n"
        f"display_name: {item['display_name']}\n"
        f"evidence_tier: 2\n"
        f"sources:\n"
        f"  - {paper_id}\n"
        f"source_count: 1\n"
        f"---\n\n"
        f"# {item['display_name']}\n\n"
        f"> {item['summary']}\n\n"
        f"## Associated Cell Types\n\n"
        f"| Cell Type | Evidence | Source |\n"
        f"| --- | --- | --- |\n"
        f"{ct_rows}\n\n"
        f"## References\n\n"
        f"- {item['paper_title']} ({item['paper_year']}) [10.1000/{paper_id}](https://doi.org/10.1000/{paper_id})\n"
    )


def _render_large_method(item: dict[str, Any]) -> str:
    paper_id = item["paper_id"]
    return (
        f"---\n"
        f"entity_type: method\n"
        f"name: {item['id']}\n"
        f"display_name: {item['display_name']}\n"
        f"category: {item.get('category', 'spatial_or_single_cell')}\n"
        f"evidence_tier: 2\n"
        f"sources:\n"
        f"  - {paper_id}\n"
        f"source_count: 1\n"
        f"---\n\n"
        f"# {item['display_name']}\n\n"
        f"> {item['summary']}\n\n"
        f"## Inputs\n\n"
        f"| Input | Type | Description | Evidence | Source |\n"
        f"| --- | --- | --- | --- | --- |\n"
        f"| {item['input_desc']} | {item.get('input_type', 'h5ad')} | {item['input_detail']} | Tier 2 | [{paper_id}](#references) |\n\n"
        f"## Outputs\n\n"
        f"| Output | Type | Description | Evidence | Source |\n"
        f"| --- | --- | --- | --- | --- |\n"
        f"| {item['output_desc']} | {item.get('output_type', 'embedding')} | {item['output_detail']} | Tier 2 | [{paper_id}](#references) |\n\n"
        f"## Workflow\n\n"
        f"1. {item['workflow_step']}\n"
        f"   - Evidence: Tier 2\n"
        f"   - Source: [{paper_id}](#references)\n\n"
        f"## References\n\n"
        f"- {item['paper_title']} ({item['paper_year']}) [10.1000/{paper_id}](https://doi.org/10.1000/{paper_id})\n"
    )


def _render_large_trajectory(item: dict[str, Any]) -> str:
    paper_id = item["paper_id"]
    inter = item.get("intermediate_states", [])
    inter_yaml = json.dumps(inter, ensure_ascii=False)
    state_rows = [
        f"| 1 | [[{item['start_state']}]] | start | Initial progenitor state | Tier 2 | [{paper_id}](#references) |"
    ]
    for idx, mid in enumerate(inter, start=2):
        state_rows.append(
            f"| {idx} | [[{mid}]] | intermediate | Intermediate transition state | Tier 2 | [{paper_id}](#references) |"
        )
    state_rows.append(
        f"| {len(inter) + 2} | [[{item['end_state']}]] | end | Terminal differentiated state | Tier 2 | [{paper_id}](#references) |"
    )
    chain = [item["start_state"], *inter, item["end_state"]]
    trans_rows = [
        f"| [[{chain[i]}]] | [[{chain[i + 1]}]] | Tier 2 | [{paper_id}](#references) |"
        for i in range(len(chain) - 1)
    ]
    return (
        f"---\n"
        f"entity_type: trajectory\n"
        f"name: {item['id']}\n"
        f"display_name: {item['display_name']}\n"
        f"start_state: {item['start_state']}\n"
        f"end_state: {item['end_state']}\n"
        f"intermediate_states: {inter_yaml}\n"
        f"evidence_tier: 2\n"
        f"sources:\n"
        f"  - {paper_id}\n"
        f"source_count: 1\n"
        f"---\n\n"
        f"# {item['display_name']}\n\n"
        f"> {item['summary']}\n\n"
        f"## States\n\n"
        f"| Order | State | Role | Description | Evidence | Source |\n"
        f"| --- | --- | --- | --- | --- | --- |\n"
        + "\n".join(state_rows)
        + "\n\n## Transitions\n\n"
        "| From | To | Evidence | Source |\n"
        "| --- | --- | --- | --- |\n"
        + "\n".join(trans_rows)
        + "\n\n## References\n\n"
        f"- {item['paper_title']} ({item['paper_year']}) [10.1000/{paper_id}](https://doi.org/10.1000/{paper_id})\n"
    )


def generate_large_kb(
    dest: Path,
    *,
    spec_path: Path = LARGE_KB_SPEC_PATH,
    policy_overrides: dict[str, Any] | None = None,
) -> str:
    """Deterministically build the 100-page schema-v2 large_kb workspace."""
    dest = Path(dest).resolve()
    if dest.exists():
        cleanup_workspace(dest)
    dest.mkdir(parents=True, exist_ok=True)

    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    pos_by_marker: dict[str, list[str]] = {}
    neg_by_marker: dict[str, list[str]] = {}
    for ct in spec["cell_types"]:
        for m in ct["positive_markers"]:
            pos_by_marker.setdefault(m, []).append(ct["id"])
        for m in ct.get("negative_markers", []):
            neg_by_marker.setdefault(m, []).append(ct["id"])
    _write_md(dest / "schema.md", default_schema_template())

    for paper in spec["papers"]:
        pid = paper["paper_id"]
        meta = {
            "source_id": pid,
            "title": paper["title"],
            "year": paper["year"],
            "doi": f"10.1000/{pid}",
            "source_pdf_sha256": f"eval_{pid}_sha256",
            "converter": "eval_fixture",
        }
        _write_md(
            dest / "raw" / pid / "meta.json",
            json.dumps(meta, ensure_ascii=False, indent=2) + "\n",
        )
        _write_md(
            dest / "raw" / pid / f"{pid}_complete.md",
            f"# {paper['title']}\n\n{paper['abstract']}\n",
        )

    for item in spec["cell_types"]:
        _write_md(dest / "wiki" / "cell_types" / f"{item['id']}.md", _render_large_cell_type(item))
    for item in spec["marker_genes"]:
        enriched = {
            **item,
            "pos_cell_types": pos_by_marker.get(item["id"], []),
            "neg_cell_types": neg_by_marker.get(item["id"], []),
        }
        _write_md(dest / "wiki" / "marker_genes" / f"{item['id']}.md", _render_large_marker(enriched))
    for item in spec["tissues"]:
        _write_md(dest / "wiki" / "tissues" / f"{item['id']}.md", _render_large_tissue(item))
    for item in spec["diseases"]:
        _write_md(dest / "wiki" / "diseases" / f"{item['id']}.md", _render_large_disease(item))
    for item in spec["methods"]:
        _write_md(dest / "wiki" / "methods" / f"{item['id']}.md", _render_large_method(item))
    for item in spec["trajectories"]:
        _write_md(dest / "wiki" / "trajectories" / f"{item['id']}.md", _render_large_trajectory(item))

    # Category-only index.md (intentionally avoids spoiling alias/phenotype queries)
    total_pages = (
        len(spec["cell_types"])
        + len(spec["marker_genes"])
        + len(spec["tissues"])
        + len(spec["diseases"])
        + len(spec["methods"])
        + len(spec["trajectories"])
    )
    index_text = (
        "# 知识库导航\n\n"
        "> 知识库包含 cell_types、marker_genes、tissues、diseases、methods 与 trajectories 六类页面。\n"
        "> 请使用 `glob` / `grep` / `read_file` 检索具体条目。\n\n"
        "<!-- cellwiki:stats:start -->\n"
        f"- 知识条目总数：{total_pages}\n"
        "<!-- cellwiki:stats:end -->\n"
    )
    _write_md(dest / "index.md", index_text)
    _write_eval_workspace_policy(dest, policy_overrides=policy_overrides)
    return _git_initial_commit(dest)


def resolve_real_corpus_dir() -> Path:
    """Resolve the local frozen eMDs directory from env or default workspace location."""
    configured = os.getenv("CELLWIKI_REAL_CORPUS_DIR", "").strip()
    if configured:
        return Path(configured).expanduser().resolve()
    return DEFAULT_REAL_CORPUS_DIR.resolve()


def _reset_empty_workspace(
    dest: Path,
    *,
    index_text: str,
    policy_overrides: dict[str, Any] | None = None,
) -> None:
    dest = Path(dest).resolve()
    if dest.exists():
        cleanup_workspace(dest)
    dest.mkdir(parents=True, exist_ok=True)
    _write_md(dest / "schema.md", default_schema_template())
    _write_md(dest / "index.md", index_text)
    _write_eval_workspace_policy(dest, policy_overrides=policy_overrides)


def prepare_empty_kb(
    dest: Path,
    *,
    policy_overrides: dict[str, Any] | None = None,
) -> str:
    """Create a clean empty CellWiki workspace (schema + minimal index + isolated policy)."""
    dest = Path(dest).resolve()
    _reset_empty_workspace(
        dest,
        index_text="# 知识库导航\n\n> 空知识库起点。\n",
        policy_overrides=policy_overrides,
    )
    return _git_initial_commit(dest)


def _mount_real_papers(dest: Path, source_papers: list[dict[str, Any]]) -> None:
    """Copy frozen real-paper markdown files and meta.json into ``dest/raw/``."""
    corpus_dir = resolve_real_corpus_dir()
    if not corpus_dir.is_dir():
        raise FileNotFoundError(
            f"Real paper corpus directory not found at {corpus_dir}. "
            "Place converted papers under data/ingest/eMDs or set CELLWIKI_REAL_CORPUS_DIR."
        )
    for spec in source_papers:
        paper_dir_name = str(spec.get("dir") or "").strip()
        source_id = str(spec.get("source_id") or paper_dir_name).strip()
        if not paper_dir_name or not source_id:
            raise ValueError(f"Invalid source_paper spec: {spec!r}")
        src_dir = corpus_dir / paper_dir_name
        if not src_dir.is_dir():
            raise FileNotFoundError(
                f"Real paper folder {paper_dir_name!r} missing in {corpus_dir}. "
                "Verify CELLWIKI_REAL_CORPUS_DIR contains all required papers."
            )
        md_candidates = sorted(src_dir.glob("*_complete.md"))
        if not md_candidates:
            raise FileNotFoundError(
                f"No '*_complete.md' file found inside {src_dir}"
            )
        src_md = md_candidates[0]
        raw_bytes = src_md.read_bytes()
        sha256 = hashlib.sha256(raw_bytes).hexdigest()

        target_raw_dir = dest / "raw" / source_id
        target_raw_dir.mkdir(parents=True, exist_ok=True)
        (target_raw_dir / f"{source_id}_complete.md").write_bytes(raw_bytes)
        meta = {
            "source_id": source_id,
            "title": str(spec.get("title") or source_id),
            "year": spec.get("year"),
            "doi": str(spec.get("doi") or ""),
            "source_pdf_sha256": sha256,
            "converter": "pdf2md_local_corpus",
        }
        _write_md(
            target_raw_dir / "meta.json",
            json.dumps(meta, ensure_ascii=False, indent=2) + "\n",
        )


def prepare_real_corpus_workspace(
    dest: Path,
    *,
    source_papers: list[dict[str, Any]],
    policy_overrides: dict[str, Any] | None = None,
) -> str:
    """Mount frozen local real papers (*_complete.md + meta.json) into a clean workspace."""
    if not source_papers:
        raise ValueError("real_corpus fixture requires non-empty 'source_papers' list")

    dest = Path(dest).resolve()
    _reset_empty_workspace(
        dest,
        index_text=(
            "# 知识库导航\n\n"
            "> 本工作区挂载真实文献原文（位于 `raw/` 目录），等待抽取并构建结构化百科条目。\n"
        ),
        policy_overrides=policy_overrides,
    )
    _mount_real_papers(dest, source_papers)
    return _git_initial_commit(dest)


def prepare_workspace(
    fixture_name: str,
    dest: Path,
    *,
    policy_overrides: dict[str, Any] | None = None,
    source_papers: list[dict[str, Any]] | None = None,
) -> str:
    """Prepare a clean isolated git workspace for an evaluation trial."""
    if fixture_name == "core_kb":
        return prepare_core_kb(dest, policy_overrides=policy_overrides)
    if fixture_name == "large_kb":
        head = generate_large_kb(dest, policy_overrides=policy_overrides)
        if source_papers:
            _mount_real_papers(dest, list(source_papers))
            return _git_initial_commit(dest)
        return head
    if fixture_name == "empty_kb":
        return prepare_empty_kb(dest, policy_overrides=policy_overrides)
    if fixture_name == "real_corpus":
        return prepare_real_corpus_workspace(
            dest,
            source_papers=list(source_papers or []),
            policy_overrides=policy_overrides,
        )
    raise ValueError(f"Unknown eval fixture: {fixture_name!r}")


def _on_rm_error(func: Any, path: str, exc_info: Any) -> None:
    try:
        os.chmod(path, stat.S_IWRITE)
        func(path)
    except OSError:
        pass


def cleanup_workspace(path: Path) -> None:
    """Best-effort Windows-safe directory cleanup for temp eval workspaces."""
    target = Path(path)
    if not target.exists():
        return
    for attempt in range(3):
        try:
            shutil.rmtree(target, onerror=_on_rm_error)
            if not target.exists():
                return
        except OSError:
            pass
        time.sleep(0.1 * (attempt + 1))
