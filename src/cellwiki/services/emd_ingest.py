"""Three-stage Manifest-coordinated eMD ingestion pipeline for CellWiki v3.

Stages:
  0. Deterministic eMD cleaning (`clean_emd_text` / `clean_emd_file`): strips VLM error
     figure blocks, non-scientific boilerplate sections, and irrelevant STAR Methods
     subsections while injecting original line anchors (`<!-- orig:L... -->`).
  1. Dossier & Entity-Manifest synthesis: chunks cleaned paper text, injects the
     workspace's Existing KB Catalog, extracts a grounded Markdown dossier + fenced
     `json entity-manifest` with explicit `create` vs `update` actions, and validates
     slugs, Cell Ontology IDs, and parent hierarchy against `reference_base`.
  2. Disjoint parallel batch compilation: splits the validated Manifest into disjoint
     batches (`meta`, `cells_a`, `cells_b`), pre-loads existing pages with explicit
     next `[rN]` IDs for `update` targets, runs schema-v3 tool loops with L0/L1 lint,
     audits append-only `[rN]` preservation, and rebuilds derived workspace indices.
"""

from __future__ import annotations

import concurrent.futures
import json
import os
import re
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Protocol

import httpx
import yaml

from cellwiki.services.quality import inspect_projection
from cellwiki.services.reference_base import (
    compute_reference_weight,
    is_valid_cl_id,
    lookup_journal_if,
    search_cl_terms,
)
from cellwiki.services.workspace import ensure_workspace
from cellwiki.services.workspace_maintenance import rebuild_derived_indices

TYPE_TO_DIR: dict[str, str] = {
    "cell_identity": "cell_identities",
    "context": "contexts",
    "feature": "features",
    "assay": "assays",
}

_DROP_SECTIONS_RE = re.compile(
    r"^#{1,3}\s+("
    r"REFERENCES|References|ACKNOWLEDGMENTS|Acknowledgements|Acknowledgments|"
    r"AUTHOR CONTRIBUTIONS|Author [Cc]ontributions|"
    r"DECLARATION OF INTERESTS|Competing [Ii]nterests|Conflict of [Ii]nterest|"
    r"SUPPLEMENTAL INFORMATION|Supplementary [Ii]nformation|"
    r"KEY RESOURCES TABLE|RESOURCE AVAILABILITY|LEAD CONTACT|MATERIALS AVAILABILITY|"
    r"DATA AND CODE AVAILABILITY|QUANTIFICATION AND STATISTICAL ANALYSIS|"
    r"Statistical analysis|Reporting summary|Data availability|Code availability|"
    r"Funding|Ethics|Correspondence|Authors"
    r")\b",
    re.IGNORECASE,
)
_METHODS_START_RE = re.compile(
    r"^#{1,3}\s+(STAR\s*[*+★]?\s*METHODS|METHODS|METHOD DETAILS|ONLINE METHODS|EXPERIMENTAL PROCEDURES)\b",
    re.IGNORECASE,
)
_KEEP_METHOD_SUB_RE = re.compile(
    r"(human|patient|sample|specimen|mouse|model|cohort|single[- ]cell|single[- ]nucleus|"
    r"scrna|snrna|spatial|tcr|bcr|cite|atac|multi[- ]?om|immunohisto|immunofluores|mIHC|"
    r"cluster|annotat|signature|subtyp|niche|communit|velocity|scenic|cellchat|nichenet|startrac|nmf)",
    re.IGNORECASE,
)
_NOISE_HEADING_RE = re.compile(
    r"^#{1,3}\s+(Article|Science|Nature|Cell|Report|Resource|Brief Communication)\s*$"
)
_MANIFEST_RE = re.compile(
    r"```json\s+entity-manifest\s*\r?\n(?P<body>.*?)\r?\n```",
    re.DOTALL | re.IGNORECASE,
)
_PAPER_PREFIX_RE = re.compile(r"^(?:[a-z]\d{2}|c\d{2}|m\d{2}|t\d{2}|s\d{2})_")
_REF_LINE_RE = re.compile(r"^\s*-\s*\[(r\d+)\]\s+(.+)$")


@dataclass(frozen=True)
class PaperSource:
    """Metadata describing one eMD paper to ingest."""

    source_id: str
    emd_path: Path
    authors: str
    year: int
    title: str
    journal: str
    doi: str | None = None


@dataclass(frozen=True)
class ManifestItem:
    """Validated target page entry in a paper's Stage 1 Entity Manifest."""

    page_type: str
    page_id: str
    path: str
    action: str  # "create" | "update"
    title: str
    cl_id: str | None = None
    cl_hint: str | None = None
    parent: str | None = None
    notes: str = ""


@dataclass(frozen=True)
class RefPreservationAudit:
    """Append-only `[rN]` preservation check for one updated page."""

    path: str
    old_refs: tuple[str, ...]
    new_refs: tuple[str, ...]
    missing_old: tuple[str, ...]
    changed_old: tuple[str, ...]
    added_new: tuple[str, ...]
    line_count: int

    @property
    def ok(self) -> bool:
        return not self.missing_old and not self.changed_old


@dataclass
class IngestReport:
    """Structured summary returned after ingesting one eMD paper."""

    source_id: str
    apa_line: str
    stage0_stats: dict[str, Any]
    manifest: list[ManifestItem]
    touched_paths: list[str]
    ref_audits: list[RefPreservationAudit]
    lint_report: dict[str, Any]
    derived_files: tuple[str, ...]
    elapsed_s: float
    usages: list[dict[str, Any]] = field(default_factory=list)


class MessagesTransport(Protocol):
    """Minimal Anthropic-compatible Messages transport (injectable for tests)."""

    def send(
        self,
        *,
        system: Any,
        messages: list[dict[str, Any]],
        tools: list[dict[str, Any]] | None = None,
        max_tokens: int = 16384,
    ) -> dict[str, Any]: ...


class HttpAnthropicTransport:
    """HTTP transport for Anthropic-compatible endpoints (including Bailian DeepSeek)."""

    def __init__(
        self,
        *,
        base_url: str,
        api_key: str,
        model: str = "deepseek-v4.1-flash-1214",
        timeout_s: float = 240.0,
        max_retries: int = 4,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.model = model
        self.timeout_s = timeout_s
        self.max_retries = max_retries

    def send(
        self,
        *,
        system: Any,
        messages: list[dict[str, Any]],
        tools: list[dict[str, Any]] | None = None,
        max_tokens: int = 16384,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "model": self.model,
            "max_tokens": max_tokens,
            # Disable extended thinking to avoid Bailian DeepSeek token exhaustion in non-tool/batch steps.
            "thinking": {"type": "disabled"},
            "system": system,
            "messages": messages,
        }
        if tools:
            payload["tools"] = tools
        last_err: Exception | None = None
        for attempt in range(self.max_retries):
            try:
                resp = httpx.post(
                    f"{self.base_url}/v1/messages",
                    headers={
                        "x-api-key": self.api_key,
                        "anthropic-version": "2023-06-01",
                        "content-type": "application/json",
                    },
                    json=payload,
                    timeout=self.timeout_s,
                )
                resp.raise_for_status()
                data = resp.json()
                assert isinstance(data, dict)
                return data
            except Exception as exc:  # noqa: BLE001
                last_err = exc
                if attempt + 1 < self.max_retries:
                    time.sleep(5 * (attempt + 1))
        raise RuntimeError(f"Anthropic messages request failed after {self.max_retries} attempts: {last_err}")


# ---------------------------------------------------------------------------
# Stage 0: Deterministic eMD cleaner
# ---------------------------------------------------------------------------
def clean_emd_text(raw: str, *, source_label: str = "<memory>") -> tuple[str, dict[str, Any]]:
    """Strip VLM error blocks and boilerplate sections while preserving original line anchors."""
    lines = raw.splitlines()
    n = len(lines)

    skip_mask = [False] * n
    error_blocks_removed = 0
    i = 0
    while i < n:
        if lines[i].strip().startswith("!["):
            j = i + 1
            is_err = False
            while j < min(n, i + 20):
                st = lines[j].strip()
                if st.startswith("**Type:**") and "error" in st.lower():
                    is_err = True
                if st == "---" or (st.startswith("![") and j > i + 1):
                    break
                j += 1
            if is_err:
                end_idx = j if (j < n and lines[j].strip() == "---") else j - 1
                for k in range(i, min(n, end_idx + 1)):
                    skip_mask[k] = True
                error_blocks_removed += 1
                i = end_idx + 1
                continue
        i += 1

    kept_blocks: list[dict[str, Any]] = []
    cur_title = "PREAMBLE"
    cur_start = 1
    cur_lines: list[str] = []
    in_methods = False
    keep_current = True

    def flush(end_line: int) -> None:
        nonlocal cur_lines
        if keep_current and cur_lines:
            text = "\n".join(cur_lines).strip()
            text = re.sub(r"\n{3,}", "\n\n", text)
            if text:
                kept_blocks.append(
                    {
                        "heading": cur_title,
                        "orig_start": cur_start,
                        "orig_end": end_line,
                        "chars": len(text),
                        "text": text,
                    }
                )
        cur_lines = []

    for idx, line in enumerate(lines, 1):
        if skip_mask[idx - 1]:
            continue
        st = line.strip()
        if _NOISE_HEADING_RE.match(st):
            continue
        if re.match(r"^#{1,3}\s+", st):
            flush(idx - 1)
            cur_title = st
            cur_start = idx
            if _METHODS_START_RE.match(st):
                in_methods = True
                keep_current = False
            elif _DROP_SECTIONS_RE.match(st):
                in_methods = False
                keep_current = False
            elif in_methods and re.match(r"^#{1,2}\s+", st):
                # Exit Methods scope at the next major section (e.g., ## Results, ## Discussion).
                in_methods = False
                keep_current = True
            elif in_methods:
                keep_current = bool(_KEEP_METHOD_SUB_RE.search(st))
            else:
                keep_current = True
            if keep_current:
                cur_lines.append(f"{line}  <!-- orig:L{idx} -->")
        elif keep_current:
            cur_lines.append(line)
    flush(n)

    cleaned_text = "\n\n".join(str(b["text"]) for b in kept_blocks)
    toc = [
        {
            "heading": b["heading"],
            "orig_lines": f"L{b['orig_start']}-L{b['orig_end']}",
            "chars": b["chars"],
        }
        for b in kept_blocks
    ]
    stats = {
        "source_file": source_label,
        "raw_chars": len(raw),
        "cleaned_chars": len(cleaned_text),
        "reduction_pct": round((1 - len(cleaned_text) / max(1, len(raw))) * 100, 1),
        "error_blocks_removed": error_blocks_removed,
        "kept_sections": len(kept_blocks),
        "toc": toc,
    }
    return cleaned_text, stats


def clean_emd_file(src_path: Path) -> tuple[str, dict[str, Any]]:
    raw = src_path.read_text(encoding="utf-8", errors="replace")
    return clean_emd_text(raw, source_label=str(src_path))


# ---------------------------------------------------------------------------
# Deterministic reference, catalog, manifest & batch helpers
# ---------------------------------------------------------------------------
def format_paper_reference(paper: PaperSource, *, reference_year: int | None = None) -> str:
    """Format a paper's exact v3 APA + trailing metadata line using `journal_if.tsv`."""
    jif = lookup_journal_if(paper.journal)
    weight = compute_reference_weight(
        year=paper.year,
        impact_factor=jif,
        kind="paper",
        reference_year=reference_year,
    )
    if_str = f"{jif:g}" if jif is not None else "na"
    doi_part = f" {paper.doi.strip()}" if paper.doi and paper.doi.strip() else ""
    return (
        f"{paper.authors.strip()} ({paper.year}). {paper.title.strip()}. {paper.journal.strip()}."
        f"{doi_part} | year: {paper.year} | if: {if_str} | weight: {weight:g}"
    )


def parse_existing_refs(text: str) -> dict[str, str]:
    refs: dict[str, str] = {}
    in_refs = False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("## "):
            in_refs = s[3:].strip().casefold() == "references"
            continue
        if in_refs:
            m = _REF_LINE_RE.match(line)
            if m:
                refs[m.group(1)] = m.group(2).strip()
    return refs


def next_ref_id(refs: dict[str, str]) -> str:
    if not refs:
        return "r1"
    nums = [int(k[1:]) for k in refs if k.startswith("r") and k[1:].isdigit()]
    return f"r{(max(nums) if nums else 0) + 1}"


def audit_reference_preservation(
    path: str,
    old_refs: dict[str, str],
    post_text: str,
) -> RefPreservationAudit:
    new_refs = parse_existing_refs(post_text)
    missing_old = tuple(sorted(r for r in old_refs if r not in new_refs))
    changed_old = tuple(
        sorted(r for r in old_refs if r in new_refs and new_refs[r] != old_refs[r])
    )
    added_new = tuple(sorted(r for r in new_refs if r not in old_refs))
    return RefPreservationAudit(
        path=path,
        old_refs=tuple(sorted(old_refs)),
        new_refs=tuple(sorted(new_refs)),
        missing_old=missing_old,
        changed_old=changed_old,
        added_new=added_new,
        line_count=len(post_text.splitlines()),
    )


def build_existing_kb_catalog(workspace: Path) -> str:
    """Build a compact catalog of existing wiki pages for Stage 1 entity deduplication."""
    wiki = workspace / "wiki"
    rows: list[str] = []
    for ptype, subdir in TYPE_TO_DIR.items():
        d = wiki / subdir
        if not d.is_dir():
            continue
        for p in sorted(d.glob("*.md")):
            txt = p.read_text(encoding="utf-8", errors="replace")
            meta: dict[str, Any] = {}
            if txt.startswith("---\n"):
                end = txt.find("\n---\n", 4)
                if end != -1:
                    try:
                        loaded = yaml.safe_load(txt[4:end])
                        if isinstance(loaded, dict):
                            meta = loaded
                    except yaml.YAMLError:
                        pass
            pid = meta.get("id") or p.stem
            title = meta.get("title") or pid
            aliases = meta.get("aliases") or []
            cl_id = meta.get("cl_id") or ""
            parent = meta.get("parent") or ""
            core_pos: list[str] = []
            cs = meta.get("core_signature")
            if isinstance(cs, dict):
                for grp in cs.values():
                    if isinstance(grp, dict) and isinstance(grp.get("pos"), list):
                        core_pos.extend(str(x) for x in grp["pos"][:4])
            rows.append(
                f"- [{ptype}] id=`{pid}` | title={title}"
                + (f" | aliases={aliases[:5]}" if aliases else "")
                + (f" | cl_id={cl_id}" if cl_id else "")
                + (f" | parent={parent}" if parent else "")
                + (f" | core_pos={core_pos[:6]}" if core_pos else "")
            )
    if not rows:
        return "(Empty workspace — no existing wiki pages yet.)"
    return "\n".join(rows)


def parse_and_validate_manifest(dossier_text: str, workspace: Path) -> list[ManifestItem]:
    """Extract, sanitize, and validate the fenced `json entity-manifest` from a Stage 1 dossier."""
    m = _MANIFEST_RE.search(dossier_text)
    if not m:
        raise ValueError("Stage 1 dossier did not contain a ```json entity-manifest``` block.")
    raw_manifest = json.loads(m.group("body"))
    if not isinstance(raw_manifest, list):
        raise ValueError("entity-manifest JSON must be a list of page objects.")

    existing_contexts = {
        p.stem for p in (workspace / "wiki" / "contexts").glob("*.md")
    } if (workspace / "wiki" / "contexts").is_dir() else set()
    planned_contexts = {
        re.sub(r"[^a-z0-9_]+", "_", str(item.get("id", "")).strip().lower()).strip("_")
        for item in raw_manifest
        if isinstance(item, dict) and str(item.get("type", "")).strip() == "context"
    }
    forbidden_parents = existing_contexts | planned_contexts

    manifest: list[ManifestItem] = []
    seen_paths: set[str] = set()
    for item in raw_manifest:
        if not isinstance(item, dict):
            continue
        ptype = str(item.get("type", "")).strip()
        if ptype not in TYPE_TO_DIR:
            continue
        pid = re.sub(r"[^a-z0-9_]+", "_", str(item.get("id", "")).strip().lower()).strip("_")
        pid = _PAPER_PREFIX_RE.sub("", pid)
        if not pid:
            continue
        rel = f"wiki/{TYPE_TO_DIR[ptype]}/{pid}.md"
        if rel in seen_paths:
            continue
        seen_paths.add(rel)

        action = "update" if (workspace / rel).is_file() else "create"
        raw_cl = item.get("cl_id")
        cl_id: str | None = None
        cl_hint: str | None = None
        if ptype == "cell_identity":
            if isinstance(raw_cl, str) and raw_cl.strip() and is_valid_cl_id(raw_cl):
                cl_id = raw_cl.strip().upper()
            else:
                hits = search_cl_terms(str(item.get("title", "")), limit=1)
                if hits:
                    cl_hint = f"{hits[0].cl_id} ({hits[0].name})"

        raw_parent = item.get("parent")
        parent: str | None = None
        if isinstance(raw_parent, str) and raw_parent.strip():
            norm_parent = re.sub(r"[^a-z0-9_]+", "_", raw_parent.strip().lower()).strip("_")
            if norm_parent and norm_parent != pid and norm_parent not in forbidden_parents:
                parent = norm_parent

        manifest.append(
            ManifestItem(
                page_type=ptype,
                page_id=pid,
                path=rel,
                action=action,
                title=str(item.get("title") or pid).strip(),
                cl_id=cl_id,
                cl_hint=cl_hint,
                parent=parent,
                notes=str(item.get("notes") or "").strip(),
            )
        )
    return manifest


def partition_manifest_batches(
    manifest: list[ManifestItem],
    *,
    max_cells_per_batch: int = 5,
) -> list[tuple[str, list[ManifestItem]]]:
    """Split manifest into disjoint batches: meta + cell_identity chunks of <= max_cells_per_batch."""
    meta_items = [m for m in manifest if m.page_type != "cell_identity"]
    cell_items = [m for m in manifest if m.page_type == "cell_identity"]
    batches: list[tuple[str, list[ManifestItem]]] = []
    if meta_items:
        batches.append(("meta", meta_items))
    for i in range(0, len(cell_items), max_cells_per_batch):
        idx = i // max_cells_per_batch + 1
        batches.append((f"cells_{idx}", cell_items[i : i + max_cells_per_batch]))
    return batches


def _extract_markdown_tables(text: str, max_chars: int = 24_000) -> str:
    """Collect contiguous Markdown table blocks with preceding heading so Stage 2 sees raw markers."""
    blocks: list[str] = []
    lines = text.splitlines()
    last_heading = ""
    i = 0
    total = 0
    while i < len(lines):
        st = lines[i].strip()
        if re.match(r"^#{1,3}\s+", st):
            last_heading = st
        if st.startswith("|") and st.count("|") >= 2:
            start = i
            while i < len(lines) and lines[i].strip().startswith("|"):
                i += 1
            if i - start >= 2:
                header = f"### Table under: {last_heading}\n" if last_heading else ""
                blk = header + "\n".join(lines[start:i])
                if total + len(blk) <= max_chars:
                    blocks.append(blk)
                    total += len(blk)
            continue
        i += 1
    return "\n\n".join(blocks)


def _split_chunks(text: str, max_chars: int = 75_000) -> list[str]:
    if len(text) <= max_chars:
        return [text]
    sections = re.split(r"\n(?=#{1,3}\s+)", text)
    chunks: list[str] = []
    buf: list[str] = []
    cur = 0
    for sec in sections:
        if buf and cur + len(sec) > max_chars:
            chunks.append("\n".join(buf))
            buf = [sec]
            cur = len(sec)
        else:
            buf.append(sec)
            cur += len(sec)
    if buf:
        chunks.append("\n".join(buf))
    return chunks


def _extract_text(resp: dict[str, Any]) -> str:
    return "\n".join(
        str(b.get("text", ""))
        for b in resp.get("content", [])
        if isinstance(b, dict) and b.get("type") == "text"
    ).strip()


def _record_usage(resp: dict[str, Any], latency: float, label: str) -> dict[str, Any]:
    u = resp.get("usage") or {}
    inp = int(u.get("input_tokens") or 0)
    cr = int(u.get("cache_read_input_tokens") or 0)
    cc = int(u.get("cache_creation_input_tokens") or 0)
    out = int(u.get("output_tokens") or 0)
    return {
        "label": label,
        "input_tokens": inp,
        "cache_read": cr,
        "cache_create": cc,
        "effective_ctx": inp + cr + cc,
        "output_tokens": out,
        "latency_s": round(latency, 2),
        "stop_reason": resp.get("stop_reason"),
    }


_STAGE2_TOOLS: list[dict[str, Any]] = [
    {
        "name": "write_files",
        "description": "Write multiple complete UTF-8 files under wiki/ in one call (preferred for batch writes).",
        "input_schema": {
            "type": "object",
            "properties": {
                "files": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {"path": {"type": "string"}, "content": {"type": "string"}},
                        "required": ["path", "content"],
                    },
                }
            },
            "required": ["files"],
        },
    },
    {
        "name": "write_file",
        "description": "Write a complete UTF-8 file under wiki/ (workspace-relative path).",
        "input_schema": {
            "type": "object",
            "properties": {"path": {"type": "string"}, "content": {"type": "string"}},
            "required": ["path", "content"],
        },
    },
    {
        "name": "edit_file",
        "description": "Replace exact target text in an existing file under wiki/ or contradictions.md.",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {"type": "string"},
                "target": {"type": "string"},
                "replacement": {"type": "string"},
            },
            "required": ["path", "target", "replacement"],
        },
    },
    {
        "name": "read_file",
        "description": "Read an existing workspace file.",
        "input_schema": {
            "type": "object",
            "properties": {"path": {"type": "string"}},
            "required": ["path"],
        },
    },
    {
        "name": "lookup_cell_ontology",
        "description": "Search the bundled active cl-basic.obo Cell Ontology table for valid CL IDs.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Cell type name, e.g. 'regulatory T cell'"},
                "limit": {"type": "integer", "default": 5},
            },
            "required": ["query"],
        },
    },
    {
        "name": "lint_knowledge_base",
        "description": "Run official CellWiki v3 L0/L1 lint on changed wiki paths.",
        "input_schema": {
            "type": "object",
            "properties": {"paths": {"type": "array", "items": {"type": "string"}}},
            "required": ["paths"],
        },
    },
]


def _exec_stage2_tool(
    workspace: Path,
    name: str,
    args: dict[str, Any],
    touched: set[str],
    allowed_paths: set[str],
) -> str:
    if name == "write_files":
        results = []
        for entry in args.get("files") or []:
            results.append(json.loads(_exec_stage2_tool(workspace, "write_file", dict(entry), touched, allowed_paths)))
        return json.dumps({"results": results}, ensure_ascii=False)
    if name == "write_file":
        rel = str(args["path"]).replace("\\", "/").lstrip("./")
        if rel not in allowed_paths:
            return json.dumps(
                {"error": f"Path {rel!r} is outside assigned manifest: {sorted(allowed_paths)}"}
            )
        p = workspace / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(str(args["content"]), encoding="utf-8")
        touched.add(rel)
        return json.dumps({"ok": True, "path": rel, "chars": len(str(args["content"]))})
    if name == "edit_file":
        rel = str(args["path"]).replace("\\", "/").lstrip("./")
        if rel not in allowed_paths and rel != "contradictions.md":
            return json.dumps({"error": f"Path {rel!r} is outside assigned manifest"})
        p = workspace / rel
        if not p.is_file():
            return json.dumps({"error": f"File not found: {rel}"})
        old_text = p.read_text(encoding="utf-8")
        target = str(args["target"])
        if target not in old_text:
            return json.dumps({"error": "target text not found"})
        p.write_text(old_text.replace(target, str(args["replacement"]), 1), encoding="utf-8")
        touched.add(rel)
        return json.dumps({"ok": True, "path": rel})
    if name == "read_file":
        rel = str(args["path"]).replace("\\", "/").lstrip("./")
        p = workspace / rel
        if not p.is_file():
            return json.dumps({"error": f"File not found: {rel}"})
        return p.read_text(encoding="utf-8")[:30_000]
    if name == "lookup_cell_ontology":
        query = str(args.get("query", "")).strip()
        limit = max(1, min(int(args.get("limit") or 5), 10))
        hits = search_cl_terms(query, limit=limit)
        return json.dumps(
            [{"cl_id": h.cl_id, "name": h.name} for h in hits],
            ensure_ascii=False,
        )
    if name == "lint_knowledge_base":
        raw_paths = [str(x).replace("\\", "/").lstrip("./") for x in args.get("paths", [])]
        paths = [p for p in (raw_paths or sorted(touched)) if p.startswith("wiki/")]
        report = inspect_projection(workspace, changed_paths=paths)
        return json.dumps(
            {
                "status": report["status"],
                "error_count": report["error_count"],
                "warning_count": report["warning_count"],
                "issues": report["issues"][:30],
            },
            ensure_ascii=False,
        )
    return json.dumps({"error": f"Unknown tool: {name}"})


# ---------------------------------------------------------------------------
# End-to-end 3-stage orchestrator
# ---------------------------------------------------------------------------
def ingest_emd_paper(
    workspace: Path,
    paper: PaperSource,
    transport: MessagesTransport,
    *,
    reference_year: int | None = None,
    max_chunk_chars: int = 50_000,
    max_turns_per_batch: int = 12,
    parallel_batches: bool = True,
) -> IngestReport:
    """Run Stage 0 -> Stage 1 (Dossier+Manifest) -> Stage 2 (parallel compile) -> lint + indices."""
    t0_all = time.monotonic()
    layout = ensure_workspace(workspace)
    ws = layout.root
    schema_path = ws / "schema.md"
    if not schema_path.is_file():
        raise FileNotFoundError(f"Workspace is missing schema.md: {schema_path}")
    schema_text = schema_path.read_text(encoding="utf-8")

    apa_line = format_paper_reference(paper, reference_year=reference_year)
    cleaned_text, stage0_stats = clean_emd_file(paper.emd_path)

    # Stage 1: Chunk extraction + Dossier & Entity-Manifest synthesis
    usages: list[dict[str, Any]] = []
    chunks = _split_chunks(cleaned_text, max_chars=max_chunk_chars)
    chunk_notes: list[str] = []
    sys_chunk = (
        "You are a precision single-cell & multi-omics extractor for CellWiki v3. "
        "Extract ONLY factual, paper-grounded biological details: cell types/states with exact "
        "gene/protein/TF/spatial markers (pos/neg/hi/lo), anatomical Tissue and Disease/Substate, "
        "assays & caveats, distinguishing markers, and lineage/niche relationships. "
        "LOSSLESS TABLES: Copy EVERY gene, protein, motif, and spatial marker from tables/results verbatim — NEVER summarize or drop markers. "
        "Mark clearly whether each negative/protein marker was explicitly measured in the paper vs merely background."
    )
    for idx, chunk in enumerate(chunks, 1):
        t0 = time.monotonic()
        resp = transport.send(
            system=sys_chunk,
            messages=[
                {
                    "role": "user",
                    "content": f"Chunk {idx}/{len(chunks)} of {paper.source_id}:\n\n{chunk}",
                }
            ],
            max_tokens=16384,
        )
        usages.append(_record_usage(resp, time.monotonic() - t0, f"{paper.source_id}:stage1_c{idx}"))
        chunk_notes.append(_extract_text(resp))

    source_tables = _extract_markdown_tables(cleaned_text)
    if not source_tables and (paper.emd_path.parent / "tables.md").is_file():
        source_tables = _extract_markdown_tables(
            (paper.emd_path.parent / "tables.md").read_text(encoding="utf-8", errors="ignore")
        )
    catalog = build_existing_kb_catalog(ws)
    combined = "\n\n---\n\n".join(f"### Chunk {i + 1}\n{t}" for i, t in enumerate(chunk_notes))
    sys_synth = (
        "You are the CellWiki v3 Dossier & Entity-Manifest Synthesizer.\n"
        "1. Produce a dense, paper-grounded Markdown Dossier.\n"
        "2. End with ONE fenced ```json entity-manifest``` array of pages to CREATE or UPDATE. "
        "Include ALL major cell_identity clusters/subtypes reported in Results/marker tables (up to 24 cell_identity pages when supported — do NOT drop real clusters to fit a small cap). "
        "Keep supporting pages (assay + feature + context combined) concise (<= 5 pages total).\n"
        "RULES:\n"
        "- Check the Existing KB Catalog first: if an equivalent cell_identity, assay, or feature "
        "exists, set \"action\": \"update\" and reuse its EXACT `id`.\n"
        "- For new pages, use cross-paper biological snake_case slugs (NO paper-local prefixes like s02_/m10_).\n"
        "- `parent` MUST reference a `cell_identity` lineage/cell_type ID or null (NEVER a `context`).\n"
        "- Schema per item: {\"type\": \"cell_identity|context|assay|feature\", \"id\": \"...\", "
        "\"action\": \"create|update\", \"title\": \"...\", \"cl_id\": \"CL:...|null\", "
        "\"parent\": \"...|null\", \"notes\": \"...\"}"
    )
    t0 = time.monotonic()
    resp_synth = transport.send(
        system=sys_synth,
        messages=[
            {
                "role": "user",
                "content": (
                    f"Paper: {paper.source_id}\nExact Reference Line: {apa_line}\n\n"
                    f"## Existing KB Catalog\n{catalog}\n\n## Extracted Notes\n{combined}"
                ),
            }
        ],
        max_tokens=16384,
    )
    usages.append(_record_usage(resp_synth, time.monotonic() - t0, f"{paper.source_id}:stage1_synth"))
    dossier = _extract_text(resp_synth)
    manifest = parse_and_validate_manifest(dossier, ws)

    raw_dir = ws / "raw" / paper.source_id
    raw_dir.mkdir(parents=True, exist_ok=True)
    (raw_dir / "dossier.md").write_text(dossier, encoding="utf-8")
    (raw_dir / "manifest.json").write_text(
        json.dumps([m.__dict__ for m in manifest], indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    # Stage 2: Disjoint parallel batch compilation
    manifest_summary = "\n".join(
        f"- `{m.path}` ({m.page_type}, {m.action.upper()}) — {m.title}"
        + (f" [cl_id={m.cl_id}]" if m.cl_id else (f" [cl_hint={m.cl_hint}]" if m.cl_hint else ""))
        + (f" [parent={m.parent}]" if m.parent else "")
        for m in manifest
    )
    system_stage2 = [
        {
            "type": "text",
            "text": (
                "You are a CellWiki v3 Compiler executing one disjoint batch of wiki pages.\n"
                "Follow schema.md strictly (zero L0 errors).\n"
                "INCREMENTAL MERGE RULES:\n"
                "1. APPEND-ONLY `[rN]`: Never delete/edit/renumber existing `[r1]..[rK]`; append new paper as `[r(K+1)]`.\n"
                "2. CONTEXT HEADING: `### Species · Tissue (Condition)` MUST put anatomical Tissue in slot 2 "
                "and `Disease / Substate` in parentheses (NEVER disease in Tissue).\n"
                "3. PARENT: `parent` MUST be a `cell_identity` ID or `null` (NEVER a `context`).\n"
                "4. CONFLICTS: Preserve both `[r1]` and `[r2]` claims AND log conflicts in `contradictions.md`.\n"
                "5. ROSTER: Context `## Cell Roster` MUST use `[[cell_identity_id]]` wikilinks.\n"
                "6. VERBATIM REFERENCE: Copy the provided Paper Reference Line (including its exact DOI) verbatim as `[rN]`.\n"
                "7. STRICT GROUNDING: Put ONLY markers explicitly measured/reported in this paper inside `core_signature.<modality>`. "
                "NEVER add unmeasured cross-modal priors (e.g., canonical surface proteins for pure scRNA/scATAC studies) or generic textbook lineage exclusions to `rna.neg`; "
                "and NEVER infer `rna.neg`/`protein.neg` from other clusters' positive markers (put cross-cluster contrasts in `## Distinguishing`); if helpful as background, put them only in `## Notes` labeled `unmeasured prior`.\n"
                "8. MULTI-OMICS KEYS (ONLY WHEN ASSAY MEASURED): Put `core_signature.chromatin: { gene_activity: [...], motif: [...] }` ONLY for ATAC/chromatin data (NEVER for scRNA/snRNA!), "
                "and `core_signature.spatial: [concise anatomical niche]` ONLY when spatial location is reported (omit rather than writing `not reported`). Include ALL marker genes/proteins/motifs from Source Marker Tables verbatim.\n"
                "9. ONTOLOGY: For every `cell_identity`, if `cl_id` is absent or uncertain, call `lookup_cell_ontology` to pick an active CL ID (or set `null`). "
                "Invalid or obsolete CL IDs fail L0 lint.\n"
                "10. BATCH EFFICIENCY: Use `write_files` (or parallel `write_file`) to write ALL pages in your assigned batch in one turn "
                "(after any `lookup_cell_ontology` calls), then call `lint_knowledge_base` ONCE to verify zero L0 errors before finishing.\n\n"
                f"=== schema.md ===\n{schema_text}"
            ),
            "cache_control": {"type": "ephemeral"},
        }
    ]

    def _run_batch(batch_name: str, items: list[ManifestItem]) -> tuple[set[str], list[RefPreservationAudit], list[dict[str, Any]]]:
        allowed = {item.path for item in items}
        touched: set[str] = set()
        batch_usages: list[dict[str, Any]] = []
        pre_refs: dict[str, dict[str, str]] = {}
        existing_blocks: list[str] = []
        for item in items:
            p = ws / item.path
            if item.action == "update" and p.is_file():
                content = p.read_text(encoding="utf-8")
                refs = parse_existing_refs(content)
                pre_refs[item.path] = refs
                nref = next_ref_id(refs)
                existing_blocks.append(
                    f"### EXISTING PAGE TO UPDATE: `{item.path}` "
                    f"(preserve {sorted(refs)}; append new paper as `[{nref}]`)\n"
                    f"```markdown\n{content}\n```"
                )
        batch_summary = "\n".join(
            f"- `{m.path}` ({m.page_type}, {m.action.upper()}) — {m.title} | notes: {m.notes}"
            for m in items
        )
        user_msg = (
            f"## Paper Reference Line\n{apa_line}\n\n"
            f"## Full Paper Manifest\n{manifest_summary}\n\n"
            f"## YOUR ASSIGNED BATCH ({batch_name})\n{batch_summary}\n\n"
            + ("## Existing UPDATE Pages\n" + "\n\n".join(existing_blocks) + "\n\n" if existing_blocks else "")
            + (f"## Source Marker Tables (Verbatim)\n{source_tables}\n\n" if source_tables else "")
            + f"## Paper Dossier\n{dossier}"
        )
        messages: list[dict[str, Any]] = [{"role": "user", "content": user_msg}]
        for turn in range(1, max_turns_per_batch + 1):
            tb = time.monotonic()
            resp = transport.send(
                system=system_stage2,
                messages=messages,
                tools=_STAGE2_TOOLS,
                max_tokens=16384,
            )
            batch_usages.append(_record_usage(resp, time.monotonic() - tb, f"{paper.source_id}:{batch_name}:t{turn}"))
            resp_blocks: list[Any] = list(resp.get("content") or [])
            messages.append({"role": "assistant", "content": resp_blocks})
            tool_uses = [b for b in resp_blocks if isinstance(b, dict) and b.get("type") == "tool_use"]
            if not tool_uses:
                break
            results = []
            for tu in tool_uses:
                out = _exec_stage2_tool(ws, str(tu["name"]), dict(tu.get("input") or {}), touched, allowed)
                results.append({"type": "tool_result", "tool_use_id": tu["id"], "content": out})
            messages.append({"role": "user", "content": results})

        audits = [
            audit_reference_preservation(
                rel,
                old_refs,
                (ws / rel).read_text(encoding="utf-8") if (ws / rel).is_file() else "",
            )
            for rel, old_refs in pre_refs.items()
        ]
        return touched, audits, batch_usages

    batches = partition_manifest_batches(manifest)
    all_touched: set[str] = set()
    all_audits: list[RefPreservationAudit] = []
    if parallel_batches and len(batches) > 1:
        with concurrent.futures.ThreadPoolExecutor(max_workers=min(len(batches), 4)) as pool:
            futs = [pool.submit(_run_batch, name, items) for name, items in batches]
            for fut in concurrent.futures.as_completed(futs):
                t_set, audits, b_usages = fut.result()
                all_touched |= t_set
                all_audits.extend(audits)
                usages.extend(b_usages)
    else:
        for name, items in batches:
            t_set, audits, b_usages = _run_batch(name, items)
            all_touched |= t_set
            all_audits.extend(audits)
            usages.extend(b_usages)

    wiki_touched = sorted(p for p in all_touched if p.startswith("wiki/"))
    lint_report = inspect_projection(ws, changed_paths=wiki_touched)
    derived_files = rebuild_derived_indices(ws)

    return IngestReport(
        source_id=paper.source_id,
        apa_line=apa_line,
        stage0_stats=stage0_stats,
        manifest=manifest,
        touched_paths=sorted(all_touched),
        ref_audits=all_audits,
        lint_report=lint_report,
        derived_files=derived_files,
        elapsed_s=round(time.monotonic() - t0_all, 2),
        usages=usages,
    )


def _resolve_anthropic_from_settings_store(
    *,
    workspace: Path | None = None,
    model: str | None = None,
) -> tuple[str | None, str | None]:
    """Read an enabled Anthropic-protocol provider and secret from unified SettingsStore."""
    from cellwiki.domain.model_provider import WIRE_PROTOCOL_ANTHROPIC
    from cellwiki.services.settings_store import SettingsStore

    try:
        store = SettingsStore(workspace_root=workspace)
        view = store.resolve_effective()
    except Exception:  # noqa: BLE001
        return None, None

    providers = view.global_doc.providers
    ordered_ids: list[str] = []
    default_sel = view.effective.default_selection()
    if default_sel is not None and default_sel.provider_id in providers:
        ordered_ids.append(default_sel.provider_id)
    if model:
        for pid, entry in providers.items():
            if pid not in ordered_ids and any(m.id == model and m.enabled for m in entry.models):
                ordered_ids.append(pid)
    for pid in providers:
        if pid not in ordered_ids:
            ordered_ids.append(pid)

    for pid in ordered_ids:
        entry = providers[pid]
        if not entry.enabled or entry.protocol != WIRE_PROTOCOL_ANTHROPIC:
            continue
        secret, _ = store.resolve_provider_secret(pid, entry)
        if not secret:
            continue
        raw_url = (entry.base_url or "https://api.anthropic.com").strip().rstrip("/")
        if raw_url.endswith("/v1"):
            raw_url = raw_url[:-3].rstrip("/")
        return raw_url, secret
    return None, None


def resolve_anthropic_config(
    *,
    base_url: str | None = None,
    api_key: str | None = None,
    api_key_env: str = "ANTHROPIC_AUTH_TOKEN",
    workspace: Path | None = None,
    model: str | None = None,
) -> tuple[str, str]:
    """Resolve Anthropic-compatible base URL and token from flags, env, SettingsStore, or ~/.claude/settings.json."""
    url = base_url or os.environ.get("ANTHROPIC_BASE_URL")
    key = api_key or os.environ.get(api_key_env) or os.environ.get("ANTHROPIC_API_KEY")
    if not url or not key:
        store_url, store_key = _resolve_anthropic_from_settings_store(
            workspace=workspace,
            model=model,
        )
        url = url or store_url
        key = key or store_key
    if not url or not key:
        claude_cfg = Path.home() / ".claude" / "settings.json"
        if claude_cfg.is_file():
            try:
                env_map = json.loads(claude_cfg.read_text(encoding="utf-8")).get("env", {})
                if isinstance(env_map, dict):
                    url = url or env_map.get("ANTHROPIC_BASE_URL")
                    key = key or env_map.get("ANTHROPIC_AUTH_TOKEN") or env_map.get("ANTHROPIC_API_KEY")
            except Exception:  # noqa: BLE001
                pass
    if not url or not key:
        raise ValueError(
            "Missing Anthropic API base URL or token (configure an Anthropic provider in "
            "~/.cellwiki/settings.json, set ANTHROPIC_* env vars, or pass --base-url)."
        )
    return str(url).rstrip("/"), str(key)

