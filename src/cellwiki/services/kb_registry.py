"""Named knowledge-base (KB) registry and seamless active-database resolution."""

from __future__ import annotations

import json
import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from cellwiki.services.workspace import WorkspaceNotInitializedError, ensure_workspace

_KB_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
_PAGE_DIRS = ("assays", "cell_identities", "contexts", "features")


class KnowledgeBaseError(ValueError):
    """Raised when a knowledge-base registry operation is invalid."""


class KnowledgeBaseNotFoundError(KnowledgeBaseError):
    """Raised when a requested KB name is not registered."""


@dataclass(frozen=True)
class KnowledgeBaseEntry:
    """One registered CellWiki knowledge-base workspace."""

    name: str
    path: Path
    description: str = ""


def registry_path(*, config_dir: Path | None = None) -> Path:
    """Return the path of the user-level KB registry JSON file.

    Priority: CELLWIKI_KB_REGISTRY > explicit config_dir > CELLWIKI_CONFIG_DIR > ~/.cellwiki.
    """
    override = os.getenv("CELLWIKI_KB_REGISTRY", "").strip()
    if override:
        return Path(override).expanduser().resolve()
    if config_dir is not None:
        return (Path(config_dir).expanduser().resolve() / "databases.json").resolve()
    env_cfg = os.getenv("CELLWIKI_CONFIG_DIR", "").strip()
    if env_cfg:
        return (Path(env_cfg).expanduser().resolve() / "databases.json").resolve()
    return (Path.home() / ".cellwiki" / "databases.json").resolve()


def _sync_last_workspace(resolved: Path, *, config_dir: Path | None = None) -> None:
    """Keep state.json lastWorkspace aligned with the active KB without blocking CLI/API."""
    try:
        from cellwiki.services.settings_store import SettingsStore

        SettingsStore(config_dir=config_dir).set_last_workspace(str(resolved))
    except Exception:
        pass


def suggest_database_name(path: Path, existing_names: set[str] | None = None) -> str:
    """Derive a valid, unique registry slug from a folder path."""
    raw = path.name.strip()
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", raw).strip("-._")
    if not cleaned or not cleaned[0].isalnum():
        cleaned = f"kb-{cleaned}" if cleaned else "kb"
    base = cleaned[:58].rstrip("-._") or "kb"
    taken = existing_names or set()
    if base not in taken:
        return base
    for idx in range(2, 1000):
        candidate = f"{base}-{idx}"
        if candidate not in taken:
            return candidate
    return f"{base[:50]}-{abs(hash(str(path))) % 100000}"


def _validate_name(name: str) -> str:
    cleaned = name.strip()
    if not _KB_NAME_RE.match(cleaned):
        raise KnowledgeBaseError(
            f"Invalid KB name {name!r}: must match ^[A-Za-z0-9][A-Za-z0-9._-]{{0,63}}$."
        )
    return cleaned


def _read_raw(*, config_dir: Path | None = None) -> dict[str, Any]:
    path = registry_path(config_dir=config_dir)
    if not path.is_file():
        return {"active": None, "databases": {}}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"active": None, "databases": {}}
    if not isinstance(data, dict):
        return {"active": None, "databases": {}}
    dbs = data.get("databases")
    if not isinstance(dbs, dict):
        dbs = {}
    active = data.get("active")
    return {"active": active if isinstance(active, str) else None, "databases": dbs}


def _write_raw(data: dict[str, Any], *, config_dir: Path | None = None) -> None:
    path = registry_path(config_dir=config_dir)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def _kb_stats(ws: Path) -> dict[str, Any]:
    exists = ws.is_dir()
    counts: dict[str, int] = {}
    total = 0
    if exists:
        for subdir in _PAGE_DIRS:
            d = ws / "wiki" / subdir
            n = len(list(d.glob("*.md"))) if d.is_dir() else 0
            counts[subdir] = n
            total += n
    git_head: str | None = None
    if exists and (ws / ".git").exists():
        res = subprocess.run(
            ["git", "-C", str(ws), "rev-parse", "--short", "HEAD"],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode == 0 and res.stdout.strip():
            git_head = res.stdout.strip()
    return {
        "exists": exists,
        "git_ready": exists and (ws / ".git").exists(),
        "schema_present": exists and (ws / "schema.md").is_file(),
        "git_head": git_head,
        "page_counts": counts,
        "total_pages": total,
    }


def list_databases(
    *,
    current_workspace: Path | None = None,
    config_dir: Path | None = None,
) -> dict[str, Any]:
    """Return all registered databases with live stats and active marker."""
    raw = _read_raw(config_dir=config_dir)
    active_name = raw.get("active")
    current_resolved = current_workspace.expanduser().resolve() if current_workspace else None
    items: list[dict[str, Any]] = []
    for name in sorted(raw["databases"].keys()):
        entry = raw["databases"][name]
        if not isinstance(entry, dict) or not isinstance(entry.get("path"), str):
            continue
        ws = Path(entry["path"]).expanduser().resolve()
        stats = _kb_stats(ws)
        items.append(
            {
                "name": name,
                "path": str(ws),
                "description": str(entry.get("description") or ""),
                "is_active": name == active_name,
                "is_current": bool(current_resolved and ws == current_resolved),
                **stats,
            }
        )
    return {
        "registry_path": str(registry_path(config_dir=config_dir)),
        "active": active_name,
        "current_workspace": str(current_resolved) if current_resolved else None,
        "databases": items,
    }


def get_database(name: str, *, config_dir: Path | None = None) -> KnowledgeBaseEntry:
    """Look up a registered KB by exact name."""
    raw = _read_raw(config_dir=config_dir)
    entry = raw["databases"].get(name.strip())
    if not isinstance(entry, dict) or not isinstance(entry.get("path"), str):
        raise KnowledgeBaseNotFoundError(f"Knowledge base {name!r} is not registered.")
    return KnowledgeBaseEntry(
        name=name.strip(),
        path=Path(entry["path"]).expanduser().resolve(),
        description=str(entry.get("description") or ""),
    )


def find_database_by_path(
    workspace: Path,
    *,
    config_dir: Path | None = None,
) -> KnowledgeBaseEntry | None:
    """Return the registered entry whose canonical path matches ``workspace``, if any."""
    target = workspace.expanduser().resolve()
    raw = _read_raw(config_dir=config_dir)
    for name, entry in raw["databases"].items():
        if isinstance(entry, dict) and isinstance(entry.get("path"), str):
            if Path(entry["path"]).expanduser().resolve() == target:
                return KnowledgeBaseEntry(
                    name=name,
                    path=target,
                    description=str(entry.get("description") or ""),
                )
    return None


def register_database(
    name: str,
    path: Path | str,
    *,
    description: str = "",
    set_active: bool = False,
    initialize: bool = False,
    config_dir: Path | None = None,
) -> dict[str, Any]:
    """Register (or update) a named CellWiki knowledge-base workspace."""
    cleaned = _validate_name(name)
    resolved = Path(path).expanduser().resolve()
    if initialize:
        try:
            ensure_workspace(resolved)
        except (WorkspaceNotInitializedError, OSError) as exc:
            raise KnowledgeBaseError(f"Cannot initialize workspace {resolved}: {exc}") from None
    elif not resolved.is_dir():
        raise KnowledgeBaseError(f"Knowledge-base directory does not exist: {resolved}")
    elif not ((resolved / "wiki").is_dir() or (resolved / "schema.md").is_file()):
        raise KnowledgeBaseError(
            f"Directory {resolved} does not look like a CellWiki workspace (missing wiki/ and schema.md)."
        )

    raw = _read_raw(config_dir=config_dir)
    raw["databases"][cleaned] = {
        "path": str(resolved),
        "description": description.strip(),
    }
    if set_active or not raw.get("active"):
        raw["active"] = cleaned
    _write_raw(raw, config_dir=config_dir)
    if raw["active"] == cleaned:
        _sync_last_workspace(resolved, config_dir=config_dir)
    return {
        "name": cleaned,
        "path": str(resolved),
        "description": description.strip(),
        "is_active": raw["active"] == cleaned,
        **_kb_stats(resolved),
    }


def unregister_database(name: str, *, config_dir: Path | None = None) -> bool:
    """Remove a KB entry from the registry (never touches files on disk)."""
    raw = _read_raw(config_dir=config_dir)
    cleaned = name.strip()
    if cleaned not in raw["databases"]:
        return False
    del raw["databases"][cleaned]
    if raw.get("active") == cleaned:
        remaining = sorted(raw["databases"].keys())
        raw["active"] = remaining[0] if remaining else None
    _write_raw(raw, config_dir=config_dir)
    return True


def set_active_database(target: str, *, config_dir: Path | None = None) -> dict[str, Any]:
    """Switch the active default KB by registered name (or by existing registered path)."""
    cleaned = target.strip()
    if not cleaned:
        raise KnowledgeBaseError("Target KB name or path is required.")
    raw = _read_raw(config_dir=config_dir)
    if cleaned in raw["databases"]:
        name = cleaned
        entry = raw["databases"][name]
        resolved = Path(entry["path"]).expanduser().resolve()
    else:
        cand = Path(cleaned).expanduser()
        if cand.is_absolute():
            resolved = cand.resolve()
            matched = find_database_by_path(resolved, config_dir=config_dir)
            if matched is None:
                raise KnowledgeBaseNotFoundError(
                    f"Workspace {resolved} is not registered; register it first with `cellwiki kb register`."
                )
            name = matched.name
            entry = raw["databases"][name]
        else:
            raise KnowledgeBaseNotFoundError(f"Knowledge base {cleaned!r} is not registered.")

    if not resolved.is_dir():
        raise KnowledgeBaseError(f"Registered KB directory no longer exists: {resolved}")
    raw["active"] = name
    _write_raw(raw, config_dir=config_dir)
    _sync_last_workspace(resolved, config_dir=config_dir)
    return {
        "name": name,
        "path": str(resolved),
        "description": str(entry.get("description") or ""),
        "is_active": True,
        **_kb_stats(resolved),
    }


def active_database(*, config_dir: Path | None = None) -> KnowledgeBaseEntry | None:
    """Return the active KB entry from the registry, if set and valid."""
    raw = _read_raw(config_dir=config_dir)
    active_name = raw.get("active")
    if not active_name or active_name not in raw["databases"]:
        return None
    entry = raw["databases"][active_name]
    if not isinstance(entry, dict) or not isinstance(entry.get("path"), str):
        return None
    return KnowledgeBaseEntry(
        name=active_name,
        path=Path(entry["path"]).expanduser().resolve(),
        description=str(entry.get("description") or ""),
    )


def resolve_database_workspace(
    *,
    kb: str | None = None,
    workspace: Path | str | None = None,
    fallback_to_active: bool = True,
    fallback_cwd: Path | None = None,
    config_dir: Path | None = None,
) -> Path:
    """Resolve a target KB workspace with deterministic priority.

    Priority:
      1. Explicit ``kb`` (registered KB name, or absolute workspace path).
      2. Explicit ``workspace`` path.
      3. ``CELLWIKI_KB`` environment variable (registered name or path).
      4. Active KB from registry, then ``state.json`` ``lastWorkspace`` (when ``fallback_to_active=True``).
      5. ``fallback_cwd`` or ``Path.cwd()``.
    """
    chosen_kb = (kb or "").strip()
    if chosen_kb:
        raw = _read_raw(config_dir=config_dir)
        if chosen_kb in raw["databases"]:
            return Path(raw["databases"][chosen_kb]["path"]).expanduser().resolve()
        cand = Path(chosen_kb).expanduser()
        if cand.is_dir():
            return cand.resolve()
        raise KnowledgeBaseNotFoundError(f"Knowledge base {chosen_kb!r} is not registered.")

    if workspace is not None:
        return Path(workspace).expanduser().resolve()

    env_kb = (os.getenv("CELLWIKI_KB") or "").strip()
    if env_kb:
        raw = _read_raw(config_dir=config_dir)
        if env_kb in raw["databases"]:
            return Path(raw["databases"][env_kb]["path"]).expanduser().resolve()
        cand = Path(env_kb).expanduser()
        if cand.is_dir():
            return cand.resolve()
        raise KnowledgeBaseNotFoundError(f"CELLWIKI_KB={env_kb!r} is not registered or missing.")

    if fallback_to_active:
        act = active_database(config_dir=config_dir)
        if act is not None and act.path.is_dir():
            return act.path
        try:
            from cellwiki.services.settings_store import SettingsStore

            saved = SettingsStore(config_dir=config_dir).read_state().last_workspace
            if saved:
                saved_path = Path(saved).expanduser().resolve()
                if saved_path.is_dir():
                    return saved_path
        except Exception:
            pass

    return (fallback_cwd or Path.cwd()).expanduser().resolve()
