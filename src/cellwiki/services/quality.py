"""Slim deterministic L0/L1 quality checks for CellWiki v3 pages."""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Iterable
from pathlib import Path
from typing import Any

import yaml

from cellwiki.domain.linting import LintFinding, LintLevel, LintSeverity
from cellwiki.domain.page_schema import PageContract, WorkspacePageSchema
from cellwiki.services.reference_base import is_valid_cl_id
from cellwiki.services.schema_contract import (
    SCHEMA_FILE_NAME,
    SchemaContractError,
    field_rule_error,
    load_workspace_schema,
    matching_page_types,
)


class ProjectionQualityError(RuntimeError):
    """Raised when a deterministic gating error blocks publication."""


class _StrictFrontmatterLoader(yaml.SafeLoader):
    """YAML loader that rejects duplicate mapping keys in frontmatter."""


def _construct_unique_mapping(
    loader: _StrictFrontmatterLoader,
    node: yaml.MappingNode,
    deep: bool = False,
) -> dict[Any, Any]:
    mapping: dict[Any, Any] = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                f"duplicate frontmatter key {key!r}",
                key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


_StrictFrontmatterLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_unique_mapping,
)

_FRONTMATTER_RE = re.compile(r"^---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", re.DOTALL)
_EMPTY_FRONTMATTER_RE = re.compile(r"^---[ \t]*\r?\n---[ \t]*(?:\r?\n|$)")
_WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
_REF_DEF_RE = re.compile(r"^\s*-\s*\[(r\d+)\]\s+(.+?)\s*$")
_REF_META_RE = re.compile(
    r"\|\s*year:\s*(?P<year>\d{4}|na)\s*"
    r"\|\s*if:\s*(?P<if>\d+(?:\.\d+)?|na)\s*"
    r"\|\s*weight:\s*(?P<weight>\d+(?:\.\d+)?)\s*$",
    re.IGNORECASE,
)
_INLINE_REF_GROUP_RE = re.compile(r"\[(r\d+(?:\s*,\s*r\d+)*)\](?!\()")
_H1_RE = re.compile(r"^#\s+(.+?)\s*$")
_H2_RE = re.compile(r"^##\s+(.+?)\s*$")
_FENCE_RE = re.compile(r"^\s*```")


def _norm_key(value: str) -> str:
    return re.sub(r"[\s_-]+", "", value.strip().casefold())


def _split_frontmatter(text: str) -> tuple[dict[str, Any], str, int, str | None]:
    if not text.startswith("---"):
        return {}, text, 1, "Missing YAML frontmatter block."
    match = _FRONTMATTER_RE.match(text)
    if match is None:
        empty_match = _EMPTY_FRONTMATTER_RE.match(text)
        if empty_match is None:
            return {}, text, 1, "Unterminated YAML frontmatter block."
        body = text[empty_match.end() :]
        body_start_line = text[: empty_match.end()].count("\n") + 1
        return {}, body, body_start_line, None
    raw_yaml = match.group(1)
    body = text[match.end() :]
    body_start_line = text[: match.end()].count("\n") + 1
    try:
        parsed = yaml.load(raw_yaml, Loader=_StrictFrontmatterLoader)
    except yaml.YAMLError as error:
        return {}, body, body_start_line, f"Invalid YAML frontmatter: {error}"
    if parsed is None:
        parsed = {}
    if not isinstance(parsed, dict):
        return {}, body, body_start_line, "YAML frontmatter must be a mapping."
    return parsed, body, body_start_line, None


def _strip_fenced_lines(body: str, start_line: int) -> list[tuple[int, str]]:
    result: list[tuple[int, str]] = []
    in_fence = False
    for offset, line in enumerate(body.splitlines()):
        if _FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            result.append((start_line + offset, line))
    return result


def _iter_signature_terms(obj: Any) -> Iterable[str]:
    if isinstance(obj, str):
        cleaned = obj.strip()
        if cleaned:
            yield cleaned
    elif isinstance(obj, list):
        for item in obj:
            yield from _iter_signature_terms(item)
    elif isinstance(obj, dict):
        for value in obj.values():
            yield from _iter_signature_terms(value)


def _term_present(term: str, text: str) -> bool:
    escaped = re.escape(term)
    pattern = rf"(?<![A-Za-z0-9_]){escaped}(?![A-Za-z0-9_])"
    return re.search(pattern, text, re.IGNORECASE) is not None


def _page_changed(relative_path: str, changed: set[str] | None) -> bool:
    return True if changed is None else relative_path in changed


def _index_pages(
    root: Path,
    schema: WorkspacePageSchema,
    all_pages: list[Path],
) -> tuple[dict[str, list[dict[str, Any]]], dict[str, str]]:
    index: dict[str, list[dict[str, Any]]] = defaultdict(list)
    fuzzy_lookup: dict[str, str] = {}
    for path in all_pages:
        relative = path.relative_to(root).as_posix()
        matches = matching_page_types(schema, relative)
        page_type = matches[0][0] if len(matches) == 1 else None
        page_id = matches[0][2] if len(matches) == 1 else path.stem
        index[page_id].append({"path": relative, "page_type": page_type, "file": path})
        fuzzy_lookup.setdefault(_norm_key(page_id), page_id)
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        frontmatter, _, _, err = _split_frontmatter(text)
        if err is None:
            title = frontmatter.get("title")
            if isinstance(title, str) and title.strip():
                fuzzy_lookup.setdefault(_norm_key(title), page_id)
            aliases = frontmatter.get("aliases")
            if isinstance(aliases, list):
                for alias in aliases:
                    if isinstance(alias, str) and alias.strip():
                        fuzzy_lookup.setdefault(_norm_key(alias), page_id)
    return index, fuzzy_lookup


def _inspect_page(
    path: Path,
    relative: str,
    page_type: str,
    contract: PageContract,
    page_id: str,
    root: Path,
    index: dict[str, list[dict[str, Any]]],
    fuzzy_lookup: dict[str, str],
) -> list[dict[str, Any]]:
    issues: list[dict[str, Any]] = []
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        issues.append(
            _issue(
                path,
                "unreadable_page",
                f"Cannot read page: {error}",
                root=root,
                level="L0",
                category="schema",
                severity="error",
                target_id=page_id,
                locator=relative,
            )
        )
        return issues

    frontmatter, body, body_start_line, fm_error = _split_frontmatter(text)
    if fm_error is not None:
        issues.append(
            _issue(
                path,
                "invalid_frontmatter",
                fm_error,
                root=root,
                level="L0",
                category="frontmatter",
                severity="error",
                line=1,
                target_id=page_id,
            )
        )
        return issues

    # --- L0: Frontmatter contract ---
    for field_name, rule in contract.frontmatter.required.items():
        if field_name not in frontmatter:
            issues.append(
                _issue(
                    path,
                    "missing_required_field",
                    f"Missing required frontmatter field {field_name!r}.",
                    root=root,
                    level="L0",
                    category="frontmatter",
                    severity="error",
                    line=1,
                    target_id=page_id,
                )
            )
        else:
            err = field_rule_error(rule, frontmatter[field_name])
            if err is not None:
                issues.append(
                    _issue(
                        path,
                        "invalid_field_value",
                        f"Frontmatter field {field_name!r} {err}.",
                        root=root,
                        level="L0",
                        category="frontmatter",
                        severity="error",
                        line=1,
                        target_id=page_id,
                    )
                )

    for field_name, rule in contract.frontmatter.optional.items():
        if field_name in frontmatter:
            err = field_rule_error(rule, frontmatter[field_name])
            if err is not None:
                issues.append(
                    _issue(
                        path,
                        "invalid_field_value",
                        f"Frontmatter field {field_name!r} {err}.",
                        root=root,
                        level="L0",
                        category="frontmatter",
                        severity="error",
                        line=1,
                        target_id=page_id,
                    )
                )

    declared_id = frontmatter.get(contract.identity)
    if isinstance(declared_id, str) and declared_id != page_id:
        issues.append(
            _issue(
                path,
                "id_mismatch",
                f"Frontmatter {contract.identity!r} ({declared_id!r}) does not match filename id ({page_id!r}).",
                root=root,
                level="L0",
                category="identity",
                severity="error",
                line=1,
                target_id=page_id,
            )
        )

    # --- L0: Non-empty body & H1 title ---
    body_stripped = body.strip()
    if not body_stripped:
        issues.append(
            _issue(
                path,
                "empty_page",
                "Page body is empty.",
                root=root,
                level="L0",
                category="content",
                severity="error",
                line=body_start_line,
                target_id=page_id,
            )
        )
        return issues

    visible_lines = _strip_fenced_lines(body, body_start_line)
    h1_lines = [(ln, _H1_RE.match(line)) for ln, line in visible_lines]
    if not any(m is not None for _, m in h1_lines):
        issues.append(
            _issue(
                path,
                "missing_title",
                "Page body must contain a top-level H1 heading.",
                root=root,
                level="L0",
                category="content",
                severity="error",
                line=body_start_line,
                target_id=page_id,
            )
        )

    # --- Partition sections & inspect [rN] references ---
    current_section: str | None = None
    h2_names: list[str] = []
    defined_refs: dict[str, int] = {}
    cited_refs: dict[str, int] = {}
    non_ref_lines: list[str] = []
    roster_lines: list[str] = []
    wikilink_hits: list[tuple[int, str]] = []

    for line_no, line in visible_lines:
        h2 = _H2_RE.match(line)
        if h2 is not None:
            current_section = h2.group(1).strip()
            h2_names.append(current_section)
            continue

        if current_section == "References":
            ref_match = _REF_DEF_RE.match(line)
            if ref_match is not None:
                ref_id = ref_match.group(1)
                ref_rest = ref_match.group(2)
                if ref_id in defined_refs:
                    issues.append(
                        _issue(
                            path,
                            "duplicate_reference_id",
                            f"Duplicate reference id [{ref_id}] in ## References.",
                            root=root,
                            level="L0",
                            category="citation",
                            severity="error",
                            line=line_no,
                            target_id=page_id,
                        )
                    )
                else:
                    defined_refs[ref_id] = line_no
                if _REF_META_RE.search(ref_rest) is None:
                    issues.append(
                        _issue(
                            path,
                            "invalid_reference_metadata",
                            f"Reference [{ref_id}] must end with '| year: <YYYY|na> | if: <num|na> | weight: <num>'.",
                            root=root,
                            level="L0",
                            category="citation",
                            severity="error",
                            line=line_no,
                            target_id=page_id,
                        )
                    )
        else:
            non_ref_lines.append(line)
            if current_section == "Cell Roster":
                roster_lines.append(line)
            for group_match in _INLINE_REF_GROUP_RE.finditer(line):
                for token in group_match.group(1).split(","):
                    ref_id = token.strip()
                    if ref_id:
                        cited_refs.setdefault(ref_id, line_no)
            for wl_match in _WIKILINK_RE.finditer(line):
                wikilink_hits.append((line_no, wl_match.group(1).strip()))

    for ref_id, line_no in sorted(cited_refs.items()):
        if ref_id not in defined_refs:
            issues.append(
                _issue(
                    path,
                    "undefined_reference",
                    f"Inline citation [{ref_id}] is not defined in ## References.",
                    root=root,
                    level="L0",
                    category="citation",
                    severity="error",
                    line=line_no,
                    target_id=page_id,
                )
            )

    # --- L1: Advisory warnings (never block publication) ---
    for recommended in contract.recommended_sections:
        if recommended not in h2_names:
            issues.append(
                _issue(
                    path,
                    "missing_recommended_section",
                    f"Recommended section '## {recommended}' is absent.",
                    root=root,
                    level="L1",
                    category="structure",
                    severity="warning",
                    target_id=page_id,
                    locator=f"{relative}#section={recommended}",
                )
            )

    for ref_id, line_no in sorted(defined_refs.items()):
        if ref_id not in cited_refs:
            issues.append(
                _issue(
                    path,
                    "unused_reference",
                    f"Reference [{ref_id}] in ## References is not cited in the page body.",
                    root=root,
                    level="L1",
                    category="citation",
                    severity="warning",
                    line=line_no,
                    target_id=page_id,
                )
            )

    seen_broken: set[str] = set()
    for line_no, target in wikilink_hits:
        if not target or target in index or target in seen_broken:
            continue
        seen_broken.add(target)
        suggestion = fuzzy_lookup.get(_norm_key(target))
        hint = (
            f" Did you mean [[{suggestion}]]?"
            if suggestion and suggestion != target
            else ""
        )
        issues.append(
            _issue(
                path,
                "broken_wikilink",
                f"Soft link [[{target}]] does not match an existing wiki page yet.{hint}",
                root=root,
                level="L1",
                category="wikilink",
                severity="warning",
                line=line_no,
                target_id=page_id,
            )
        )

    if page_type == "cell_identity" and isinstance(frontmatter.get("core_signature"), dict):
        non_ref_text = "\n".join(non_ref_lines)
        ungrounded: list[str] = []
        seen_terms: set[str] = set()
        for term in _iter_signature_terms(frontmatter["core_signature"]):
            folded = term.casefold()
            if folded in seen_terms:
                continue
            seen_terms.add(folded)
            if not _term_present(term, non_ref_text):
                ungrounded.append(term)
        if ungrounded:
            issues.append(
                _issue(
                    path,
                    "ungrounded_core_signature",
                    "Frontmatter core_signature terms not grounded in page body: "
                    + ", ".join(ungrounded)
                    + ".",
                    root=root,
                    level="L1",
                    category="grounding",
                    severity="warning",
                    line=1,
                    target_id=page_id,
                )
            )

    if (
        page_type == "context"
        and "Cell Roster" in h2_names
        and not any(_WIKILINK_RE.search(ln) for ln in roster_lines)
    ):
        issues.append(
            _issue(
                path,
                "roster_missing_wikilinks",
                "Context page ## Cell Roster contains no [[cell_identity_id]] wikilinks.",
                root=root,
                level="L1",
                category="wikilink",
                severity="warning",
                target_id=page_id,
                locator=f"{relative}#section=Cell Roster",
            )
        )

    if page_type == "cell_identity":
        raw_parent = frontmatter.get("parent")
        if isinstance(raw_parent, str) and raw_parent.strip():
            parent_entries = index.get(raw_parent.strip(), [])
            if parent_entries and not any(
                str(entry.get("path", "")).startswith("wiki/cell_identities/")
                for entry in parent_entries
            ):
                issues.append(
                    _issue(
                        path,
                        "parent_not_cell_identity",
                        f"Frontmatter parent '{raw_parent}' points to a non-cell_identity page; use a cell_identity lineage id or null.",
                        root=root,
                        level="L1",
                        category="hierarchy",
                        severity="warning",
                        line=1,
                        target_id=page_id,
                    )
                )
        raw_cl = frontmatter.get("cl_id")
        if isinstance(raw_cl, str) and raw_cl.strip() and not is_valid_cl_id(raw_cl):
            issues.append(
                _issue(
                    path,
                    "unknown_cl_id",
                    f"cl_id '{raw_cl}' is missing or obsolete in the bundled cl-basic.obo table (fix to an active CL ID or set null).",
                    root=root,
                    level="L0",
                    category="ontology",
                    severity="error",
                    line=1,
                    target_id=page_id,
                )
            )

    if len(body_stripped) < 80:
        issues.append(
            _issue(
                path,
                "stub_page",
                f"Page body is very short ({len(body_stripped)} chars).",
                root=root,
                level="L1",
                category="content",
                severity="warning",
                line=body_start_line,
                target_id=page_id,
            )
        )

    return issues


def inspect_projection(
    project_root: Path,
    *,
    changed_paths: Iterable[str] | None = None,
) -> dict[str, Any]:
    """Inspect changed Markdown pages against the v3 workspace schema contract."""

    root = Path(project_root).resolve()
    changed = (
        None
        if changed_paths is None
        else {
            str(path).replace("\\", "/").removeprefix("./")
            for path in changed_paths
            if str(path).strip()
        }
    )
    issues: list[dict[str, Any]] = []
    schema: WorkspacePageSchema | None = None
    schema_status = "valid"
    try:
        schema = load_workspace_schema(root)
    except SchemaContractError as error:
        schema_status = "missing" if "is missing" in str(error) else "invalid"
        issues.append(
            _issue(
                root / SCHEMA_FILE_NAME,
                "invalid_schema" if schema_status == "invalid" else "missing_schema",
                str(error),
                root=root,
                level="L0",
                category="schema",
                severity="error",
                target_id=SCHEMA_FILE_NAME,
                locator=SCHEMA_FILE_NAME,
            )
        )

    wiki_root = root / "wiki"
    all_pages = sorted(wiki_root.rglob("*.md")) if wiki_root.is_dir() else []
    page_count = 0
    if schema is not None and changed is not None:
        index, fuzzy_lookup = _index_pages(root, schema, all_pages)
        page_count = len(index)
        for page_id, entries in index.items():
            if len(entries) < 2 or not any(
                _page_changed(entry["path"], changed) for entry in entries
            ):
                continue
            for entry in entries:
                issues.append(
                    _issue(
                        Path(entry["file"]),
                        "duplicate_page_id",
                        f"Page id {page_id!r} is used by multiple pages.",
                        root=root,
                        level="L0",
                        category="identity",
                        severity="error",
                        target_id=page_id,
                        locator=str(entry["path"]),
                    )
                )
        for path in all_pages:
            relative = path.relative_to(root).as_posix()
            if not _page_changed(relative, changed):
                continue
            matches = matching_page_types(schema, relative)
            if len(matches) > 1:
                issues.append(
                    _issue(
                        path,
                        "ambiguous_page_type",
                        "Page matches more than one schema page type.",
                        root=root,
                        level="L0",
                        category="schema",
                        severity="error",
                        target_id=path.stem,
                        locator=relative,
                    )
                )
                continue
            if not matches:
                if len(path.relative_to(wiki_root).parts) >= 2:
                    issues.append(
                        _issue(
                            path,
                            "unmatched_page",
                            f"Page path does not match any schema page type: {relative}.",
                            root=root,
                            level="L0",
                            category="schema",
                            severity="error",
                            target_id=path.stem,
                            locator=relative,
                        )
                    )
                continue
            page_type, contract, page_id = matches[0]
            issues.extend(
                _inspect_page(
                    path,
                    relative,
                    page_type,
                    contract,
                    page_id,
                    root,
                    index,
                    fuzzy_lookup,
                )
            )
    return _report(
        issues,
        page_count=page_count,
        schema=schema,
        schema_status=schema_status,
        changed=changed,
    )


def verify_projection(project_root: Path) -> None:
    """Raise when a deterministic gating error makes a projection unsafe."""

    report = inspect_projection(project_root)
    gating_issues = [issue for issue in report["issues"] if issue["severity"] == "error"]
    if gating_issues:
        first = gating_issues[0]
        raise ProjectionQualityError(
            f"projection lint failed with {len(gating_issues)} gating issue(s): "
            f"{first['page_id']} {first['detail']}"
        )


def _report(
    issues: list[dict[str, Any]],
    *,
    page_count: int,
    schema: WorkspacePageSchema | None,
    schema_status: str,
    changed: set[str] | None,
) -> dict[str, Any]:
    error_count = sum(issue["severity"] == "error" for issue in issues)
    warning_count = sum(issue["severity"] == "warning" for issue in issues)
    status = (
        "failed"
        if error_count
        else "passed_with_warnings"
        if warning_count
        else "passed"
    )
    return {
        "status": status,
        "page_count": page_count,
        "issue_count": len(issues),
        "error_count": error_count,
        "warning_count": warning_count,
        "schema": {
            "path": SCHEMA_FILE_NAME,
            "status": schema_status,
            "version": schema.schema_version if schema is not None else None,
        },
        "scope": {
            "changed_pages_only": changed is not None,
            "changed_path_count": len(changed or ()),
            "legacy_pages_ignored": changed is None,
        },
        "levels": {
            "L0": {
                "status": "failed" if error_count else "passed",
                "issue_count": error_count,
                "description": "Gating frontmatter, path/id, and reference metadata checks",
            },
            "L1": {
                "status": "warning" if warning_count else "passed",
                "issue_count": warning_count,
                "description": "Advisory structure, soft wikilink, and core_signature grounding checks",
            },
            "L2": {
                "status": "not_run",
                "issue_count": 0,
                "description": "Semantic review is opt-in and never auto-fixes formal knowledge",
            },
        },
        "issues": issues,
    }


def _issue(
    path: Path,
    issue_type: str,
    detail: str,
    *,
    root: Path,
    level: str,
    category: str,
    severity: str,
    line: int | None = None,
    target_id: str | None = None,
    locator: str | None = None,
) -> dict[str, Any]:
    target = target_id or path.stem
    try:
        relative = path.relative_to(root).as_posix()
    except ValueError:
        relative = path.as_posix()
    resolved_locator = locator or relative + (f":{line}" if line else "")
    lint_level = LintLevel(level)
    lint_severity = LintSeverity(severity)
    finding = LintFinding(
        finding_id=LintFinding.stable_id(
            level=lint_level,
            category=f"{category}:{issue_type}",
            target_id=target,
            locator=resolved_locator,
        ),
        level=lint_level,
        severity=lint_severity,
        category=category,
        target_id=target,
        locator=resolved_locator,
        message=detail,
        evidence=[],
        blocking=lint_severity == LintSeverity.ERROR,
    )
    payload = finding.model_dump(mode="json")
    payload.update(
        {
            "page_id": path.stem,
            "type": issue_type,
            "detail": detail,
            "page_path": relative,
        }
    )
    return payload


__all__ = ["ProjectionQualityError", "inspect_projection", "verify_projection"]
