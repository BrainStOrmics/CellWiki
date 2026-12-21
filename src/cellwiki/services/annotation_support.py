"""Committed Wiki v3 projection for read-only multi-omics annotation evidence queries."""

from __future__ import annotations

import json
import re
import sqlite3
import subprocess
import threading
from collections import OrderedDict
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal

import yaml

from cellwiki.domain.annotation import (
    AnnotationCandidate,
    AnnotationContext,
    AnnotationEvidence,
    AnnotationRequest,
    AnnotationResponse,
)
from cellwiki.services.reference_base import (
    canonical_feature_symbol,
    feature_synonym_group,
)

_ALLOWED_GRANULARITIES = {"lineage", "cell_type", "cell_state"}
_REF_DEF_RE = re.compile(r"^\s*-\s*\[(r\d+)\]\s+(.+?)\s*$")
_REF_META_RE = re.compile(
    r"^(?P<citation>.+?)\s*\|\s*year:\s*(?P<year>\d{4}|na)\s*"
    r"\|\s*if:\s*(?P<if>\d+(?:\.\d+)?|na)\s*"
    r"\|\s*weight:\s*(?P<weight>\d+(?:\.\d+)?)\s*$",
    re.IGNORECASE,
)
_URL_RE = re.compile(r"https?://[^\s|]+")
_DOI_RE = re.compile(r"\b(10\.\d{4,9}/[^\s,;)<>\]]+)")
_APA_TITLE_RE = re.compile(r"\(\d{4}\)\.\s+([^.]+?)\.")
_MODALITY_LINE_RE = re.compile(
    r"^\s*-\s*\*\*(?P<modality>[A-Za-z0-9_ /-]+)\*\*(?:\s*\([^)]*\))?\s*:\s*(?P<body>.+)$"
)
_INHERITS_RE = re.compile(r"\*inherits\s+([^*]+?)\*", re.IGNORECASE)
_FEATURE_TOKEN_RE = re.compile(
    r"(?:(?P<pol>\+|-|hi:|lo:))?"
    r"(?:(?P<prefix>motif|open|prog|niche|near|tcr|bcr):)?"
    r"(?P<symbol>(?:\[\[[^\]]+\]\]|[A-Za-z0-9][A-Za-z0-9_./\-]*))"
    r"\[(?P<refs>r\d+(?:\s*,\s*r\d+)*)\]"
)
_UNTAGGED_SIGNED_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9_\-])(?P<pol>\+|-|hi:|lo:)"
    r"(?:(?P<prefix>motif|open|prog|niche|near|tcr|bcr):)?"
    r"(?P<symbol>(?:\[\[[^\]]+\]\]|[A-Za-z0-9][A-Za-z0-9_./\-]*))"
    r"(?![A-Za-z0-9_./\-])(?!\s*\[r\d)"
)
_LINE_REFS_RE = re.compile(r"\[(r\d+(?:\s*,\s*r\d+)*)\]")
_PAN_TISSUE_RE = re.compile(
    r"\b(multi[- ]?tissue|pan[- ]?tissue|pan[- ]?cancer|multi[- ]?organ|cross[- ]?tissue)\b",
    re.IGNORECASE,
)


class AnnotationUnavailable(RuntimeError):
    def __init__(self, code: str = "KNOWLEDGE_UNAVAILABLE") -> None:
        self.code = code
        super().__init__(code)


def _key(value: str) -> str:
    return " ".join(value.replace("_", " ").split()).casefold()


@dataclass(frozen=True)
class ReferenceRecord:
    ref_id: str
    citation: str
    year: int | None
    impact_factor: float | None
    weight: float
    title: str | None
    doi: str | None
    url: str | None


@dataclass(frozen=True)
class MarkerEvidence:
    gene: str
    modality: str
    polarity: str
    weight: float
    ref_id: str
    line: int
    species: str
    tissue: str
    condition: str


@dataclass(frozen=True)
class CellPage:
    path: str
    metadata: dict[str, Any]
    markers: list[MarkerEvidence]
    contexts: list[tuple[str, str, str]]
    references: dict[str, ReferenceRecord]
    core_positive: dict[str, set[str]]
    core_negative: dict[str, set[str]]


def _parse_context_heading(heading: str) -> tuple[str, str, str]:
    condition = "normal"
    base = heading.strip()
    cond_match = re.search(r"\(([^)]+)\)\s*$", base)
    if cond_match:
        condition = cond_match.group(1).strip()
        base = base[: cond_match.start()].strip()
    parts = [part.strip() for part in re.split(r"\s*[·|]\s*|\s+-\s+", base) if part.strip()]
    if len(parts) >= 2:
        return parts[0], parts[1], condition
    if len(parts) == 1:
        return parts[0], "", condition
    return "", "", condition


def _extract_core_signature(
    raw: Any,
) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    core_pos: dict[str, set[str]] = {}
    core_neg: dict[str, set[str]] = {}
    if not isinstance(raw, dict):
        return core_pos, core_neg
    for modality, group in raw.items():
        if not isinstance(modality, str) or not isinstance(group, dict):
            continue
        mod = modality.strip().casefold()
        pos_set = core_pos.setdefault(mod, set())
        neg_set = core_neg.setdefault(mod, set())
        for bucket, values in group.items():
            if not isinstance(values, list):
                continue
            target = neg_set if bucket in {"neg", "negative", "lo", "low"} else pos_set
            for item in values:
                if isinstance(item, str) and item.strip():
                    target.add(item.strip().casefold())
    return core_pos, core_neg


def _parse_reference(ref_id: str, rest: str) -> ReferenceRecord:
    meta_match = _REF_META_RE.match(rest)
    if meta_match is None:
        raise AnnotationUnavailable()
    citation = meta_match.group("citation").strip()
    raw_year = meta_match.group("year").casefold()
    raw_if = meta_match.group("if").casefold()
    weight = float(meta_match.group("weight"))
    year = None if raw_year == "na" else int(raw_year)
    impact_factor = None if raw_if == "na" else float(raw_if)

    url_match = _URL_RE.search(citation)
    url = url_match.group(0).rstrip(".,;)") if url_match else None
    doi_match = _DOI_RE.search(citation)
    doi = doi_match.group(1).rstrip(".,;)") if doi_match else None
    title_match = _APA_TITLE_RE.search(citation)
    title = title_match.group(1).strip() if title_match else (citation if not url else None)

    return ReferenceRecord(
        ref_id=ref_id,
        citation=citation,
        year=year,
        impact_factor=impact_factor,
        weight=weight,
        title=title,
        doi=doi,
        url=url,
    )


def _parse_page(path: str, text: str) -> CellPage:
    if not text.startswith("---\n"):
        raise AnnotationUnavailable()
    frontmatter, separator, _ = text[4:].partition("\n---\n")
    metadata = yaml.safe_load(frontmatter)
    if not separator or not isinstance(metadata, dict):
        raise AnnotationUnavailable()

    for field in ("id", "type", "granularity", "title"):
        if not isinstance(metadata.get(field), str) or not metadata[field].strip():
            raise AnnotationUnavailable()
    if metadata["type"] != "cell_identity":
        raise AnnotationUnavailable()
    if metadata["granularity"] not in _ALLOWED_GRANULARITIES:
        raise AnnotationUnavailable()
    if not re.fullmatch(r"[a-z0-9_]+", metadata["id"]):
        raise AnnotationUnavailable()
    for list_field in ("aliases", "confused_with"):
        if list_field in metadata:
            val = metadata[list_field]
            if not isinstance(val, list) or any(not isinstance(v, str) for v in val):
                raise AnnotationUnavailable()

    references: dict[str, ReferenceRecord] = {}
    section = ""
    lines = text.splitlines()
    for line in lines:
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section == "References":
            ref_match = _REF_DEF_RE.match(line)
            if ref_match:
                ref_id = ref_match.group(1)
                if ref_id in references:
                    raise AnnotationUnavailable()
                references[ref_id] = _parse_reference(ref_id, ref_match.group(2))

    # Parse ## Contexts with optional single-hop *inherits <baseline>*
    contexts: list[tuple[str, str, str]] = []
    markers: list[MarkerEvidence] = []
    ctx_markers: dict[tuple[str, str, str], dict[str, list[MarkerEvidence]]] = {}
    pending_inherits: list[tuple[tuple[str, str, str], str, str]] = []

    section = ""
    current_ctx: tuple[str, str, str] | None = None
    for line_number, line in enumerate(lines, 1):
        if line.startswith("## "):
            section = line[3:].strip()
            current_ctx = None
            continue
        if section != "Contexts":
            continue
        if line.startswith("### "):
            current_ctx = _parse_context_heading(line[4:])
            contexts.append(current_ctx)
            ctx_markers.setdefault(current_ctx, {})
            continue
        if current_ctx is None:
            continue
        mod_match = _MODALITY_LINE_RE.match(line)
        if not mod_match:
            continue
        modality = mod_match.group("modality").strip().casefold()
        body = mod_match.group("body")

        inh_match = _INHERITS_RE.search(body)
        if inh_match:
            pending_inherits.append((current_ctx, modality, inh_match.group(1).strip()))

        species, tissue, condition = current_ctx
        seen_on_line: set[tuple[str, str]] = set()
        line_ref_matches = list(_LINE_REFS_RE.finditer(body))

        def _emit(symbol_raw: str, pol_raw: str, ref_ids: list[str]) -> None:
            polarity = "negative" if pol_raw in {"-", "lo:"} else "positive"
            symbol = symbol_raw.removeprefix("[[").removesuffix("]]")
            seen_on_line.add((symbol.casefold(), polarity))
            for ref_id in ref_ids:
                if ref_id not in references:
                    continue
                ev = MarkerEvidence(
                    gene=symbol,
                    modality=modality,
                    polarity=polarity,
                    weight=references[ref_id].weight,
                    ref_id=ref_id,
                    line=line_number,
                    species=species,
                    tissue=tissue,
                    condition=condition,
                )
                markers.append(ev)
                ctx_markers[current_ctx].setdefault(modality, []).append(ev)

        tagged_spans: list[tuple[int, int]] = []
        for tok in _FEATURE_TOKEN_RE.finditer(body):
            tagged_spans.append((tok.start(), tok.end()))
            _emit(
                tok.group("symbol"),
                tok.group("pol") or "+",
                [r.strip() for r in tok.group("refs").split(",") if r.strip()],
            )
        if line_ref_matches:
            for tok in _UNTAGGED_SIGNED_TOKEN_RE.finditer(body):
                if any(s <= tok.start() < e for s, e in tagged_spans):
                    continue
                pol_raw = tok.group("pol") or "+"
                polarity = "negative" if pol_raw in {"-", "lo:"} else "positive"
                sym = tok.group("symbol").removeprefix("[[").removesuffix("]]")
                if (sym.casefold(), polarity) in seen_on_line:
                    continue
                # Associate each untagged signed token only with the nearest following [rN] on the same line.
                next_ref = next((m for m in line_ref_matches if m.start() >= tok.end()), None)
                if next_ref is None:
                    continue
                refs_here = [r.strip() for r in next_ref.group(1).split(",") if r.strip()]
                _emit(sym, pol_raw, refs_here)

    # Resolve single-hop inheritance
    for target_ctx, modality, baseline_label in pending_inherits:
        base_key = _key(baseline_label)
        t_species, t_tissue, t_cond = target_ctx
        for cand_ctx, mod_map in ctx_markers.items():
            if cand_ctx == target_ctx:
                continue
            c_species, c_tissue, c_cond = cand_ctx
            cand_labels = {
                _key(f"{c_tissue} ({c_cond})"),
                _key(f"{c_species} · {c_tissue} ({c_cond})"),
                _key(f"{c_species} {c_tissue} ({c_cond})"),
                _key(c_tissue),
            }
            if base_key in cand_labels and modality in mod_map:
                for base_ev in mod_map[modality]:
                    markers.append(
                        MarkerEvidence(
                            gene=base_ev.gene,
                            modality=base_ev.modality,
                            polarity=base_ev.polarity,
                            weight=base_ev.weight,
                            ref_id=base_ev.ref_id,
                            line=base_ev.line,
                            species=t_species,
                            tissue=t_tissue,
                            condition=t_cond,
                        )
                    )
                break

    core_pos, core_neg = _extract_core_signature(metadata.get("core_signature"))
    return CellPage(
        path=path,
        metadata=metadata,
        markers=markers,
        contexts=contexts,
        references=references,
        core_positive=core_pos,
        core_negative=core_neg,
    )



@dataclass
class _CompiledSnapshot:
    pages: list[CellPage]
    tissue_aliases: dict[str, set[str]]
    marker_df_by_modality: dict[str | None, dict[str, int]]


_CACHE_LOCK = threading.Lock()
_COMPILED_CACHE: OrderedDict[tuple[str, str], _CompiledSnapshot] = OrderedDict()
_COMPILED_CACHE_MAX = 8


def _compile_files(files: dict[str, str]) -> _CompiledSnapshot:
    schema_text = files.get("schema.md", "")
    fence = chr(96) * 3
    block = re.search(
        fence + r"(?:yaml|yml) cellwiki-schema\s*\n(.*?)\n" + fence,
        schema_text,
        re.DOTALL,
    )
    contract = yaml.safe_load(block[1]) if block else None
    if not isinstance(contract, dict) or contract.get("schema_version") != 3:
        raise AnnotationUnavailable()
    page_contract = contract.get("pages", {}).get("cell_identity", {})
    if (
        page_contract.get("path") != "wiki/cell_identities/{id}.md"
        or page_contract.get("identity", "id") != "id"
    ):
        raise AnnotationUnavailable()

    pages = [
        _parse_page(path, text)
        for path, text in sorted(files.items())
        if path.startswith("wiki/cell_identities/") and path.count("/") == 2
    ]
    if not pages or len({page.metadata["id"] for page in pages}) != len(pages):
        raise AnnotationUnavailable()

    tissue_aliases: dict[str, set[str]] = {}
    for path, text in files.items():
        if path.startswith("wiki/contexts/") and text.startswith("---\n"):
            meta = yaml.safe_load(text[4:].partition("\n---\n")[0])
            if isinstance(meta, dict):
                canonical = meta.get("tissue")
                if isinstance(canonical, str) and canonical.strip():
                    canon_key = _key(canonical)
                    alias_candidates = [canonical, meta.get("id"), meta.get("title")]
                    if isinstance(meta.get("aliases"), list):
                        alias_candidates.extend(meta["aliases"])
                    for val in alias_candidates:
                        if isinstance(val, str) and val.strip():
                            tissue_aliases.setdefault(_key(val), set()).add(canon_key)

    return _CompiledSnapshot(pages=pages, tissue_aliases=tissue_aliases, marker_df_by_modality={})


def _get_marker_df(compiled: _CompiledSnapshot, req_modality: str | None) -> dict[str, int]:
    with _CACHE_LOCK:
        cached = compiled.marker_df_by_modality.get(req_modality)
        if cached is not None:
            return cached
    marker_df: dict[str, int] = {}
    for page in compiled.pages:
        page_pos_genes = {
            canonical_feature_symbol(m.gene).casefold()
            for m in page.markers
            if m.polarity == "positive"
            and (req_modality is None or m.modality == req_modality)
        }
        for gene_key in page_pos_genes:
            marker_df[gene_key] = marker_df.get(gene_key, 0) + 1
    with _CACHE_LOCK:
        compiled.marker_df_by_modality[req_modality] = marker_df
    return marker_df


def _cache_get(key: tuple[str, str]) -> _CompiledSnapshot | None:
    with _CACHE_LOCK:
        item = _COMPILED_CACHE.get(key)
        if item is not None:
            _COMPILED_CACHE.move_to_end(key)
        return item


def _cache_put(key: tuple[str, str], compiled: _CompiledSnapshot) -> None:
    with _CACHE_LOCK:
        _COMPILED_CACHE[key] = compiled
        _COMPILED_CACHE.move_to_end(key)
        while len(_COMPILED_CACHE) > _COMPILED_CACHE_MAX:
            _COMPILED_CACHE.popitem(last=False)


class AnnotationSupportService:
    def __init__(self, root: Path, maintenance_guard: Callable | None = None):
        self.root = Path(root).resolve()
        self.maintenance_guard = maintenance_guard

    def _git(self, *arguments: str, input_data: bytes | None = None) -> bytes:
        result = subprocess.run(
            ["git", "-C", str(self.root), *arguments],
            input=input_data,
            capture_output=True,
            timeout=20,
            check=False,
        )
        if result.returncode:
            raise AnnotationUnavailable()
        return result.stdout

    @contextmanager
    def _capture(self) -> Iterator[str]:
        database = self.root / "data/runtime/cellwiki.db"
        connection = None
        try:
            if database.exists():
                connection = sqlite3.connect(
                    database.as_uri() + "?mode=rw", uri=True, timeout=0
                )
                connection.execute("BEGIN IMMEDIATE")
                tables = {
                    row[0]
                    for row in connection.execute(
                        "SELECT name FROM sqlite_master WHERE type='table'"
                    )
                }
                if "agent_runs" in tables:
                    active = connection.execute(
                        "SELECT 1 FROM agent_runs WHERE status NOT IN ('succeeded','rejected','failed','cancelled') LIMIT 1"
                    ).fetchone()
                    if active:
                        raise AnnotationUnavailable("KNOWLEDGE_BUSY")
                if "pending_diffs" in tables:
                    pending = connection.execute(
                        "SELECT 1 FROM pending_diffs WHERE status='pending' LIMIT 1"
                    ).fetchone()
                    if pending:
                        raise AnnotationUnavailable("KNOWLEDGE_BUSY")
                    resolved = connection.execute(
                        "SELECT status, payload FROM pending_diffs"
                    ).fetchall()
                    if any(
                        status in {"accepted", "rejected"}
                        and json.loads(payload)
                        .get("data", {})
                        .get("maintenance", {})
                        .get("status")
                        != "ok"
                        for status, payload in resolved
                    ):
                        raise AnnotationUnavailable("KNOWLEDGE_BUSY")
                if "agent_runs" in tables:
                    self._assert_no_unapproved_run_leftovers(connection, tables)
            toplevel = self._git("rev-parse", "--show-toplevel").decode().strip()
            if Path(toplevel).resolve() != self.root:
                raise AnnotationUnavailable()
            sha = self._git("rev-parse", "--verify", "HEAD^{commit}").decode().strip()
            yield sha
        except sqlite3.OperationalError as error:
            if "locked" in str(error).lower():
                raise AnnotationUnavailable("KNOWLEDGE_BUSY") from None
            raise AnnotationUnavailable() from None
        finally:
            if connection is not None:
                connection.rollback()
                connection.close()

    def _assert_no_unapproved_run_leftovers(
        self, connection: sqlite3.Connection, tables: set[str]
    ) -> None:
        runs = connection.execute(
            "SELECT run_id, payload FROM agent_runs ORDER BY rowid"
        ).fetchall()
        for index, (run_id, payload) in enumerate(runs):
            run = json.loads(payload)
            if run["status"] not in {"failed", "cancelled"}:
                continue
            baseline = run.get("snapshot_commit")
            last_unit = None
            if "pending_diffs" in tables:
                last_unit = connection.execute(
                    "SELECT status, payload FROM pending_diffs WHERE run_id=? "
                    "ORDER BY created_at DESC, rowid DESC LIMIT 1",
                    (run_id,),
                ).fetchone()
            if last_unit:
                unit = json.loads(last_unit[1])
                maintenance = unit.get("data", {}).get("maintenance", {})
                reverts = unit.get("data", {}).get("revert_commits", [])
                baseline = (
                    maintenance.get("commit")
                    or (
                        unit.get("head_commit")
                        if last_unit[0] == "accepted"
                        else reverts[-1]
                        if reverts
                        else unit.get("snapshot_commit")
                    )
                    or baseline
                )
            bound = "HEAD"
            next_snapshot = None
            if index + 1 < len(runs):
                next_snapshot = json.loads(runs[index + 1][1]).get("snapshot_commit")
                bound = next_snapshot or "HEAD"
            if not baseline:
                if index + 1 < len(runs) and not next_snapshot:
                    continue
                head_exists = subprocess.run(
                    ["git", "-C", str(self.root), "rev-parse", "--verify", f"{bound}^{{commit}}"],
                    capture_output=True,
                    timeout=20,
                    check=False,
                ).returncode == 0
                if not head_exists:
                    continue
                if self._git("ls-tree", "-r", "--name-only", bound, "--", "wiki", "raw", "schema.md"):
                    raise AnnotationUnavailable("KNOWLEDGE_BUSY")
                continue
            if baseline != bound and self._git(
                "diff", "--name-only", baseline, bound, "--", "wiki", "raw", "schema.md"
            ):
                raise AnnotationUnavailable("KNOWLEDGE_BUSY")

    def _load_files_for_version(self, version: str) -> dict[str, str]:
        listing = self._git("ls-tree", "-rz", version, "--", "wiki", "schema.md")
        blobs: list[tuple[str, bytes]] = []
        for entry in listing.split(b"\0"):
            if not entry:
                continue
            attributes, filename = entry.split(b"\t", 1)
            mode, kind, object_id = attributes.split()
            path = filename.decode("utf-8")
            if path == "schema.md" or (path.startswith("wiki/") and path.endswith(".md")):
                if mode not in {b"100644", b"100755"} or kind != b"blob":
                    raise AnnotationUnavailable()
                blobs.append((path, object_id))
        if not blobs:
            return {}
        data = self._git(
            "cat-file",
            "--batch",
            input_data=b"\n".join(object_id for _, object_id in blobs) + b"\n",
        )
        if len(data) > 32_000_000:
            raise AnnotationUnavailable()
        files: dict[str, str] = {}
        offset = 0
        for path, _ in blobs:
            end = data.index(b"\n", offset)
            size = int(data[offset:end].split()[-1])
            offset = end + 1
            files[path] = data[offset : offset + size].decode("utf-8").replace("\r\n", "\n")
            offset += size + 1
        return files

    def _capture_version(self) -> str:
        # Always run maintenance_guard + SQLite/git gate checks before consulting the cache.
        if self.maintenance_guard is not None:
            with self.maintenance_guard(), self._capture() as sha:
                return sha
        with self._capture() as sha:
            return sha

    def _snapshot(self) -> tuple[str, dict[str, str]]:
        version = self._capture_version()
        return version, self._load_files_for_version(version)

    def _compiled_snapshot(self) -> tuple[str, _CompiledSnapshot]:
        if type(self)._snapshot is AnnotationSupportService._snapshot:
            version = self._capture_version()
            cache_key = (str(self.root), version)
            cached = _cache_get(cache_key)
            if cached is not None:
                return version, cached
            compiled = _compile_files(self._load_files_for_version(version))
            _cache_put(cache_key, compiled)
            return version, compiled
        # Subclasses overriding _snapshot() (e.g. disk snapshot benchmark wrapper)
        version, files = self._snapshot()
        cache_key = (str(self.root), version)
        cached = _cache_get(cache_key)
        if cached is not None:
            return version, cached
        compiled = _compile_files(files)
        _cache_put(cache_key, compiled)
        return version, compiled

    def query(self, request: AnnotationRequest) -> AnnotationResponse:
        try:
            return self._query(request)
        except AnnotationUnavailable:
            raise
        except (
            ValueError,
            KeyError,
            TypeError,
            OSError,
            yaml.YAMLError,
            subprocess.TimeoutExpired,
        ):
            raise AnnotationUnavailable() from None

    def _query(self, request: AnnotationRequest) -> AnnotationResponse:
        version, compiled = self._compiled_snapshot()
        pages = compiled.pages
        tissue_aliases = compiled.tissue_aliases

        _SPECIES_ALIASES = {
            "human": "human",
            "homo sapiens": "human",
            "h sapiens": "human",
            "mouse": "mouse",
            "mus musculus": "mouse",
            "m musculus": "mouse",
            "rat": "rat",
            "rattus norvegicus": "rat",
            "macaque": "macaque",
            "macaca mulatta": "macaque",
            "macaca fascicularis": "macaque",
        }

        def _species_tokens(text: str) -> set[str]:
            out: set[str] = set()
            for seg in re.split(r"\s*[/,;|+&]\s*", text):
                norm = _key(seg)
                if norm:
                    out.add(_SPECIES_ALIASES.get(norm, norm))
            return out

        def _condition_segments(text: str) -> set[str]:
            parts = {_key(text)}
            for seg in re.split(r"\s*[/,;|]\s*", text):
                norm = _key(seg)
                if norm:
                    parts.add(norm)
            if "healthy" in parts:
                parts.add("normal")
            if "normal" in parts:
                parts.add("healthy")
            return parts

        def match_context_dim(
            value: str | None,
            values: list[str],
            *,
            is_species: bool = False,
            is_condition: bool = False,
            alias_map: dict[str, set[str]] | None = None,
        ) -> Literal["matched", "cross_context", "mismatched", "unknown"]:
            if not value or not values:
                return "unknown"
            names = {_key(item) for item in values if item}
            if not names:
                return "unknown"
            target = _key(value)
            if target in names:
                return "matched"
            if is_species:
                target_sp = _species_tokens(value)
                page_sp = set().union(*(_species_tokens(item) for item in values if item))
                if target_sp & page_sp:
                    return "matched"
            if alias_map and len(alias_map.get(target, set()) & names) == 1:
                return "matched"
            if is_condition:
                target_segs = _condition_segments(value)
                page_segs = set().union(*(_condition_segments(item) for item in values if item))
                if target_segs & page_segs:
                    return "matched"
            return "mismatched" if is_species else "cross_context"

        req_modality = request.modality.strip().casefold() if request.modality else None
        positive_input = {value.casefold(): value for value in request.top_markers}
        absent_input = {
            value.casefold(): value for value in request.low_or_absent_markers
        }

        # Cross-page document frequency cached per (root, HEAD, modality)
        marker_df = _get_marker_df(compiled, req_modality)

        ranked: list[tuple[tuple[Any, ...], AnnotationCandidate, CellPage, list[MarkerEvidence]]] = []
        warnings: list[str] = []

        for page in pages:
            metadata = page.metadata
            page_id = metadata["id"]
            page_markers = [
                m
                for m in page.markers
                if req_modality is None or m.modality == req_modality
            ]
            body_pos = {m.gene.casefold() for m in page_markers if m.polarity == "positive"}
            body_neg = {m.gene.casefold() for m in page_markers if m.polarity == "negative"}

            # Combine core_signature (if declared) with body grounded markers
            if req_modality is not None:
                core_pos = set(page.core_positive.get(req_modality, set()))
                core_neg = set(page.core_negative.get(req_modality, set()))
            else:
                core_pos = set().union(*page.core_positive.values()) if page.core_positive else set()
                core_neg = set().union(*page.core_negative.values()) if page.core_negative else set()

            if core_pos or core_neg:
                grounded_positive = body_pos & core_pos if core_pos else body_pos
                grounded_negative = body_neg & core_neg if core_neg else body_neg
                # Also allow grounded body markers beyond core_signature to match when requested
                grounded_positive = grounded_positive | body_pos
                grounded_negative = grounded_negative | body_neg
            else:
                grounded_positive = body_pos
                grounded_negative = body_neg

            support = sorted(
                k for k in positive_input if feature_synonym_group(k) & grounded_positive
            )
            contradictions = sorted(
                {k for k in positive_input if feature_synonym_group(k) & grounded_negative}
                | {k for k in absent_input if feature_synonym_group(k) & grounded_positive}
            )
            if not support:
                if any(feature_synonym_group(k) & core_pos for k in positive_input):
                    warnings.append(
                        f"{page_id}: no grounded context evidence for core_signature; candidate excluded."
                    )
                continue

            species_values = [sp for sp, _, _ in page.contexts if sp]
            species_match = match_context_dim(
                request.species, species_values, is_species=True
            )
            req_sp_tokens = _species_tokens(request.species)
            matching_species_ctx = [
                ctx for ctx in page.contexts if _species_tokens(ctx[0]) & req_sp_tokens
            ]
            tissue_values = [
                ts for _, ts, _ in (matching_species_ctx or page.contexts) if ts
            ]
            disease_values = [
                cond
                for _, _, cond in (matching_species_ctx or page.contexts)
                if cond and _key(cond) != "normal"
            ]
            matches = AnnotationContext.model_validate(
                {
                    "species": species_match,
                    "tissue": match_context_dim(
                        request.tissue, tissue_values, alias_map=tissue_aliases
                    ),
                    "disease": match_context_dim(
                        request.disease, disease_values, is_condition=True
                    ),
                }
            )

            pos_symbol_pool = set().union(
                *(feature_synonym_group(k) for k in support + contradictions)
            )
            neg_symbol_pool: set[str] = (
                set().union(
                    *(feature_synonym_group(k) for k in (set(absent_input.keys()) | set(contradictions)))
                )
                if (absent_input or contradictions)
                else set()
            )
            relevant_all = [
                m
                for m in page_markers
                if (m.polarity == "positive" and m.gene.casefold() in pos_symbol_pool)
                or (m.polarity == "negative" and m.gene.casefold() in neg_symbol_pool)
            ]
            # Deduplicate evidence by (gene, modality, polarity, ref_id) keeping highest weight/first line
            dedup_map: dict[tuple[str, str, str, str], MarkerEvidence] = {}
            for ev in relevant_all:
                k = (ev.gene.casefold(), ev.modality, ev.polarity, ev.ref_id)
                if k not in dedup_map:
                    dedup_map[k] = ev
            relevant = list(dedup_map.values())

            pos_weights = [ev.weight for ev in relevant if ev.polarity == "positive"]
            max_weight = max(pos_weights) if pos_weights else 0.0
            parent_match = bool(
                request.cluster.parent_cell_type
                and _key(request.cluster.parent_cell_type)
                == _key(metadata.get("parent") or "")
            )
            matched_dims = sum(
                value == "matched" for value in matches.model_dump().values()
            )
            specificity_score = round(
                sum(1.0 / max(1, marker_df.get(canonical_feature_symbol(g).casefold(), 1)) for g in support), 6
            )
            precision_score = round(
                len(support) / max(1, len(grounded_positive)), 6
            )
            is_pan_tissue = any(_PAN_TISSUE_RE.search(tv) for tv in tissue_values)
            if matches.tissue == "matched":
                tissue_rank = 0
            elif is_pan_tissue or matches.tissue == "unknown":
                tissue_rank = 1
            else:
                tissue_rank = 2
            rank = (
                int(species_match == "mismatched"),
                int(len(contradictions) > 0),
                int(len(support) < 2),
                tissue_rank,
                -round(specificity_score, 3),
                -len(support),
                len(contradictions),
                -matched_dims,
                -int(parent_match),
                -max_weight,
                -precision_score,
            )
            weak = bool(
                contradictions
                or any(
                    value in {"cross_context", "mismatched"}
                    for value in matches.model_dump().values()
                )
                or max_weight <= 1.0
            )
            level: Literal["strong", "moderate", "weak"] = (
                "weak"
                if weak
                else "strong"
                if len(support) >= 2
                and species_match == "matched"
                and matches.tissue == "matched"
                else "moderate"
            )
            candidate = AnnotationCandidate(
                candidate_id=page_id,
                standard_name=page_id,
                display_name=metadata["title"],
                aliases=list(metadata.get("aliases") or []),
                parent_type=metadata.get("parent"),
                ontology_id=metadata.get("cl_id"),
                support_level=level,
                supporting_markers=[positive_input[value] for value in support],
                expected_absent_markers=sorted(
                    {
                        ev.gene
                        for ev in page_markers
                        if ev.polarity == "negative"
                        and ev.gene.casefold() in grounded_negative
                    }
                ),
                contradictory_markers=[
                    positive_input[value] if value in positive_input else absent_input[value]
                    for value in contradictions
                ],
                context_match=matches,
                rationale=(
                    f"Wiki v3 supports {len(support)} supplied positive markers "
                    f"(max ref weight {max_weight:g}); {len(contradictions)} marker contradictions. "
                    "Support level is an uncalibrated heuristic."
                ),
                evidence_ids=[],
            )
            ranked.append((rank, candidate, page, relevant))

        # Abstain on single-marker foreign-tissue, species-mismatched, or weak long-list flukes.
        long_query = len(positive_input) >= 10
        kept = []
        for item in ranked:
            if item[0][2] == 1 and (
                item[0][3] == 2
                or item[0][0] == 1
                or (long_query and item[1].support_level == "weak")
            ):
                warnings.append(
                    f"{item[1].candidate_id}: single-marker noise candidate suppressed."
                )
                continue
            kept.append(item)
        ranked = kept
        ranked.sort(key=lambda item: (item[0], item[1].standard_name))
        ambiguous = bool(
            ranked
            and (
                ranked[0][1].support_level == "weak"
                or (len(ranked) > 1 and ranked[0][0] == ranked[1][0])
            )
        )
        selected = ranked[: request.max_candidates]
        evidence: list[AnnotationEvidence] = []
        for _, candidate, page, relevant in selected:
            if ambiguous:
                candidate.support_level = "weak"
            for dimension, value in candidate.context_match.model_dump().items():
                if value in {"cross_context", "mismatched"}:
                    warnings.append(f"{candidate.candidate_id}: {dimension} {value}.")
            for marker in relevant:
                ref = page.references[marker.ref_id]
                evidence_id = f"E{len(evidence) + 1}"
                candidate.evidence_ids.append(evidence_id)
                evidence.append(
                    AnnotationEvidence(
                        evidence_id=evidence_id,
                        evidence_tier=None,
                        weight=ref.weight,
                        modality=marker.modality,
                        claim=(
                            f"{page.metadata['title']}: Wiki reports {marker.gene} "
                            f"({marker.modality}) as a {marker.polarity} marker."
                        ),
                        paper_id=marker.ref_id,
                        title=ref.title,
                        doi=ref.doi,
                        url=ref.url,
                        page_path=page.path,
                        locator=f"{page.path}:L{marker.line}",
                    )
                )

        candidates = [item[1] for item in selected]
        return AnnotationResponse(
            request_id=request.request_id,
            status="no_match" if not ranked else "ambiguous" if ambiguous else "matched",
            recommendation=candidates[0] if candidates and not ambiguous else None,
            alternative_candidates=candidates if ambiguous else candidates[1:],
            evidence=evidence,
            warnings=sorted(set(warnings)),
            knowledge_version=version,
        )
