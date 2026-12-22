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
from cellwiki.services.workspace_maintenance import rebuild_derived_indices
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
    rebuild_derived_indices(dest)
    return _git_initial_commit(dest)


def _write_md(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.replace("\r\n", "\n"), encoding="utf-8", newline="\n")


def _v3_ref_line(item: dict[str, Any]) -> str:
    paper_id = item["paper_id"]
    year = int(item.get("paper_year") or 2024)
    return (
        f"- [r1] {item['paper_title']} ({year}). Reference Atlas ({paper_id}). "
        f"https://doi.org/10.1000/{paper_id} | year: {year} | if: 35.0 | weight: 34.0"
    )


def _render_large_cell_identity(
    item: dict[str, Any],
    *,
    parent_id: str | None = None,
) -> str:
    pos_markers = list(item["positive_markers"])
    neg_markers = list(item.get("negative_markers", []))
    species_list = list(item.get("species", ["Homo sapiens"]))
    aliases = json.dumps(item.get("aliases", []), ensure_ascii=False)
    pos_yaml = ", ".join(pos_markers)
    neg_yaml = ", ".join(neg_markers)
    if neg_markers:
        sig_line = f"  rna: {{ pos: [{pos_yaml}], neg: [{neg_yaml}] }}"
    else:
        sig_line = f"  rna: {{ pos: [{pos_yaml}] }}"
    marker_tokens = [f"+{m}[r1]" for m in pos_markers] + [f"-{m}[r1]" for m in neg_markers]
    marker_expr = ", ".join(marker_tokens)
    tissue_links = ", ".join(f"[[{t}]]" for t in item["tissues"])
    disease_links = ", ".join(f"[[{d}]]" for d in item["diseases"])
    primary_tissue = item["tissues"][0].replace("_", " ").title()
    primary_disease = item["diseases"][0].replace("_", " ")
    context_blocks = "\n\n".join(
        f"### {sp} · {primary_tissue} ({primary_disease})\n"
        f"- **RNA** (`scRNA`): {marker_expr} (tissues: {tissue_links}; diseases: {disease_links})[r1]"
        for sp in species_list
    )
    func = item["function_summary"]
    pathway = item.get("pathway", "Immune regulation")
    parent_yaml = parent_id if parent_id else "null"
    parent_note = (
        f"- **Lineage**: Derived from [[{parent_id}]] in the reference hierarchy[r1].\n"
        if parent_id
        else ""
    )
    return (
        f"---\n"
        f"id: {item['id']}\n"
        f"type: cell_identity\n"
        f"granularity: cell_type\n"
        f"title: {item['display_name']}\n"
        f"aliases: {aliases}\n"
        f"cl_id: null\n"
        f"parent: {parent_yaml}\n"
        f"core_signature:\n"
        f"{sig_line}\n"
        f"---\n\n"
        f"# {item['display_name']}\n\n"
        f"> {item['summary']}\n\n"
        f"## Contexts\n\n"
        f"{context_blocks}\n\n"
        f"## Distinguishing\n\n"
        f"{parent_note}"
        f"- **{func}** ({pathway})[r1].\n\n"
        f"## References\n\n"
        f"{_v3_ref_line(item)}\n\n"
        f"## Notes\n\n"
        f"- Recorded across {tissue_links} and {disease_links}[r1].\n"
    )


def _render_large_feature_gene(item: dict[str, Any]) -> str:
    fid = item["id"].lower()
    symbol = item["id"]
    pos_cts = item.get("pos_cell_types") or item.get("cell_types") or []
    neg_cts = item.get("neg_cell_types") or []
    key_cells = json.dumps(list(dict.fromkeys([*pos_cts, *neg_cts])), ensure_ascii=False)
    pos_links = ", ".join(f"[[{ct}]]" for ct in pos_cts) or "none recorded"
    neg_links = ", ".join(f"[[{ct}]]" for ct in neg_cts)
    neg_bullet = f"- **Negative exclusion**: Absent in {neg_links}[r1].\n" if neg_links else ""
    return (
        f"---\n"
        f"id: {fid}\n"
        f"type: feature\n"
        f"feature_kind: gene\n"
        f"title: {symbol} ({item['gene_name']})\n"
        f"modalities: [rna]\n"
        f"aliases: [{symbol}]\n"
        f"key_cells: {key_cells}\n"
        f"---\n\n"
        f"# {symbol} ({item['gene_name']})\n\n"
        f"> {item['summary']}\n\n"
        f"## Composition / Mapping\n\n"
        f"- **Positive expression**: `{symbol}` is positively expressed in {pos_links}[r1].\n"
        f"{neg_bullet}\n"
        f"## Cross-modal Behavior\n\n"
        f"- Measured consistently in single-cell RNA profiles across the linked contexts[r1].\n\n"
        f"## Specificity & Pitfalls\n\n"
        f"- Interpret `{symbol}` alongside multi-marker `core_signature` gates on each cell identity page[r1].\n\n"
        f"## References\n\n"
        f"{_v3_ref_line(item)}\n\n"
        f"## Notes\n\n"
        f"- Gene symbol `{symbol}` cross-referenced with `feature_index.json`[r1].\n"
    )


def _render_large_context(item: dict[str, Any], *, kind: str) -> str:
    ct_links = ", ".join(f"[[{ct}]]" for ct in item["cell_types"])
    tissue_field = item["display_name"] if kind == "tissue" else "Multi-tissue"
    cond_yaml = f"[{item['id']}]" if kind == "disease" else "[normal]"
    roster_heading = item["display_name"] if kind == "disease" else "baseline"
    return (
        f"---\n"
        f"id: {item['id']}\n"
        f"type: context\n"
        f"title: {item['display_name']}\n"
        f"species: Homo sapiens\n"
        f"tissue: {tissue_field}\n"
        f"conditions: {cond_yaml}\n"
        f"---\n\n"
        f"# {item['display_name']}\n\n"
        f"> {item['summary']}\n\n"
        f"## Spatial Compartments\n\n"
        f"- Primary compartment hosting {ct_links}[r1].\n\n"
        f"## Cell Roster\n\n"
        f"### {roster_heading}\n"
        f"- **Populations**: {ct_links}[r1]\n\n"
        f"## Annotation Pitfalls\n\n"
        f"- Verify cell identity assignments against context-specific marker panels[r1].\n\n"
        f"## References\n\n"
        f"{_v3_ref_line(item)}\n\n"
        f"## Notes\n\n"
        f"- Reference {kind} context prior in `large_kb`[r1].\n"
    )


def _render_large_assay(item: dict[str, Any]) -> str:
    cat = str(item.get("category") or "")
    modality = "multiome" if cat == "multimodal_omics" else "rna"
    return (
        f"---\n"
        f"id: {item['id']}\n"
        f"type: assay\n"
        f"title: {item['display_name']}\n"
        f"modality: {modality}\n"
        f"aliases: [{cat}]\n"
        f"---\n\n"
        f"# {item['display_name']}\n\n"
        f"> {item['summary']}\n\n"
        f"## Detection Biases\n\n"
        f"- **Input** (`{item.get('input_type', 'h5ad')}` — `{item['input_desc']}`): {item['input_detail']}[r1].\n\n"
        f"## QC & Artifact Signals\n\n"
        f"- **Output** (`{item.get('output_type', 'embedding')}` — `{item['output_desc']}`): {item['output_detail']}[r1].\n\n"
        f"## Cross-modal Alignment\n\n"
        f"- **Workflow**: {item['workflow_step']}[r1].\n\n"
        f"## References\n\n"
        f"{_v3_ref_line(item)}\n\n"
        f"## Notes\n\n"
        f"- Reference assay/workflow card in `large_kb`[r1].\n"
    )


def _render_large_lineage_program(item: dict[str, Any]) -> str:
    inter = list(item.get("intermediate_states", []))
    chain = [item["start_state"], *inter, item["end_state"]]
    chain_links = " -> ".join(f"[[{s}]]" for s in chain)
    key_cells = json.dumps(chain, ensure_ascii=False)
    inter_desc = ", ".join(f"[[{s}]]" for s in inter) if inter else "direct transition"
    return (
        f"---\n"
        f"id: {item['id']}\n"
        f"type: feature\n"
        f"feature_kind: program\n"
        f"title: {item['display_name']}\n"
        f"modalities: [rna]\n"
        f"key_cells: {key_cells}\n"
        f"---\n\n"
        f"# {item['display_name']}\n\n"
        f"> {item['summary']}\n\n"
        f"## Composition / Mapping\n\n"
        f"- **Differentiation path**: {chain_links}[r1].\n"
        f"- **Start**: [[{item['start_state']}]] · **Intermediate**: {inter_desc} · **End**: [[{item['end_state']}]][r1].\n\n"
        f"## Cross-modal Behavior\n\n"
        f"- Reconstructed along transcriptional state transitions across linked populations[r1].\n\n"
        f"## Specificity & Pitfalls\n\n"
        f"- Confirm progenitor vs terminal gates before projecting intermediate states[r1].\n\n"
        f"## References\n\n"
        f"{_v3_ref_line(item)}\n\n"
        f"## Notes\n\n"
        f"- Lineage transition program paired with `lineage_tree.md`[r1].\n"
    )


def generate_large_kb(
    dest: Path,
    *,
    spec_path: Path = LARGE_KB_SPEC_PATH,
    policy_overrides: dict[str, Any] | None = None,
) -> str:
    """Deterministically build the 100-page schema-v3 large_kb workspace."""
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
    parent_by_cell: dict[str, str] = {}
    for traj in spec["trajectories"]:
        chain = [traj["start_state"], *traj.get("intermediate_states", []), traj["end_state"]]
        for idx in range(1, len(chain)):
            parent_by_cell.setdefault(chain[idx], chain[idx - 1])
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
        _write_md(
            dest / "wiki" / "cell_identities" / f"{item['id']}.md",
            _render_large_cell_identity(item, parent_id=parent_by_cell.get(item["id"])),
        )
    for item in spec["marker_genes"]:
        enriched = {
            **item,
            "pos_cell_types": pos_by_marker.get(item["id"], []),
            "neg_cell_types": neg_by_marker.get(item["id"], []),
        }
        _write_md(
            dest / "wiki" / "features" / f"{item['id'].lower()}.md",
            _render_large_feature_gene(enriched),
        )
    for item in spec["tissues"]:
        _write_md(
            dest / "wiki" / "contexts" / f"{item['id']}.md",
            _render_large_context(item, kind="tissue"),
        )
    for item in spec["diseases"]:
        _write_md(
            dest / "wiki" / "contexts" / f"{item['id']}.md",
            _render_large_context(item, kind="disease"),
        )
    for item in spec["methods"]:
        _write_md(
            dest / "wiki" / "assays" / f"{item['id']}.md",
            _render_large_assay(item),
        )
    for item in spec["trajectories"]:
        _write_md(
            dest / "wiki" / "features" / f"{item['id']}.md",
            _render_large_lineage_program(item),
        )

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
        "> 知识库包含 cell_identities、contexts、features 与 assays 四类页面（共 100 页，配套 `lineage_tree.md` 与 `feature_index.json`）。\n"
        "> 请使用 `glob` / `grep` / `read_file` 检索具体条目。\n\n"
        "<!-- cellwiki:stats:start -->\n"
        f"- 知识条目总数：{total_pages}\n"
        "<!-- cellwiki:stats:end -->\n"
    )
    _write_md(dest / "index.md", index_text)
    _write_eval_workspace_policy(dest, policy_overrides=policy_overrides)
    rebuild_derived_indices(dest)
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


def _make_tree_writable(target: Path) -> None:
    """Ensure owner read/write (and execute on dirs) before rmtree on POSIX/Windows."""
    try:
        os.chmod(target, stat.S_IRWXU)
    except OSError:
        pass
    for dirpath, dirnames, filenames in os.walk(target):
        for dirname in dirnames:
            try:
                os.chmod(os.path.join(dirpath, dirname), stat.S_IRWXU)
            except OSError:
                pass
        for filename in filenames:
            try:
                os.chmod(os.path.join(dirpath, filename), stat.S_IRUSR | stat.S_IWUSR)
            except OSError:
                pass


def _on_rm_error(func: Any, path: str, exc_info: Any) -> None:
    try:
        is_dir = os.path.isdir(path)
        os.chmod(path, stat.S_IRWXU if is_dir else (stat.S_IRUSR | stat.S_IWUSR))
        if func in (os.unlink, os.remove, os.rmdir):
            func(path)
    except OSError:
        pass


def cleanup_workspace(path: Path) -> None:
    """Best-effort cross-platform directory cleanup for temp eval workspaces."""
    target = Path(path)
    if not target.exists():
        return
    for attempt in range(3):
        try:
            _make_tree_writable(target)
            shutil.rmtree(target, onerror=_on_rm_error)
            if not target.exists():
                return
        except OSError:
            pass
        time.sleep(0.1 * (attempt + 1))
