# =============================================================================
# 工作区服务 —— 目录初始化、git init 与 repo-local 身份
# =============================================================================
# 工作区 = 用户选定的知识库目录。系统负责：创建 wiki/、raw/ 与六个根 Markdown
# 文件（缺失时用模板补齐）、确保目录是 git 仓库（缺失时 git init）、写入
# repo-local 身份（user.name="CellWiki Agent" 与固定 email）、校验 toplevel
# 边界。内容归 Agent，派生与门禁归系统，人工负责接受/拒绝 diff。
# =============================================================================

"""Workspace initialization: directories, six root files, and a governed git repo."""

from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass
from pathlib import Path



from cellwiki.templates import default_schema_template

WORKSPACE_DIR_NAMES = ("wiki", "raw")
WORKSPACE_SCHEMA_FILE_NAME = "schema.md"
WORKSPACE_FILE_NAMES = (
    "index.md",
    "contradictions.md",
    "overview.md",
    "statistics.md",
    "log.md",
    "audit_report.md",
)
AGENT_GIT_IDENTITY_NAME = "CellWiki Agent"
AGENT_GIT_IDENTITY_EMAIL = "cellwiki-agent@cellwiki.local"

# 系统拥有的文件：Agent 不可手写（overview/statistics 系统重建，
# log/audit_report 系统 append-only）。
SYSTEM_OWNED_FILES = frozenset(
    {"overview.md", "statistics.md", "log.md", "audit_report.md", "lineage_tree.md", "feature_index.json"}
)

# 运行时产物与工作区版本库的边界。历史永不改写，所以一次
# `git add data/runtime/cellwiki.db` 就会把消息正文、工具输出与检查点永久留在
# 知识库历史里；这些文件本来就可由 SQLite 重建，进历史只有害处。git 的忽略规则
# 对未跟踪文件即刻生效，因此这里只创建文件、不做提交——创建根提交会破坏
# tests/test_agent_runtime.py 钉住的"新工作区无初始 commit -> snapshot 为 None"
# 首轮 pending diff 语义。
WORKSPACE_IGNORE_FILE_NAME = ".gitignore"
WORKSPACE_IGNORE_CONTENT = (
    "# 运行时产物：运行库、检查点、错误转储都由产品自己创建，不进版本库\n"
    "data/runtime/\n"
    "# 工作区本机配置：不进版本库、审批 diff 或 Agent 上下文\n"
    ".cellwiki/\n"
    "# 本地凭据：不要进入版本库、审批 diff 或 Agent 上下文\n"
    ".env\n"
    ".env.*\n"
    "# 原始二进制文献与插图：保留本地预览，仅将审校级文本与元数据纳入版本库\n"
    "raw/**/*.pdf\n"
    "raw/**/*.png\n"
    "raw/**/*.jpg\n"
    "raw/**/*.jpeg\n"
    "raw/**/*.webp\n"
    "raw/**/*.tiff\n"
    "raw/**/images/\n"
)
# Agent 维护的文件：导航正文与矛盾台账。
AGENT_OWNED_FILES = frozenset({"index.md", "contradictions.md"})


class WorkspaceNotInitializedError(RuntimeError):
    """Raised when the selected directory is not a governed git workspace."""


class ToplevelMismatchError(WorkspaceNotInitializedError):
    """Raised when the repository toplevel differs from the selected workspace root."""


@dataclass(frozen=True)
class WorkspaceLayout:
    """The canonical, system-owned view of one knowledge-base workspace."""

    root: Path
    wiki_dir: Path
    raw_dir: Path
    files: dict[str, Path]

    def file_for(self, name: str) -> Path:
        try:
            return self.files[name]
        except KeyError as error:
            raise ValueError(f"unknown workspace file: {name}") from error


def _file_template(name: str) -> str:
    templates = {
        "index.md": (
            "# 知识库导航\n\n"
            "> 本页导航正文与主题目录由 Agent 维护；下方 `cellwiki:stats` 区块由系统在审批后自动刷新，请保留定界注释。\n\n"
            "<!-- cellwiki:stats:start -->\n"
            "- 知识条目总数：0\n"
            "<!-- cellwiki:stats:end -->\n"
        ),
        "contradictions.md": (
            "# CellWiki Contradictions Log\n\n"
            "## 活跃矛盾\n_(暂无活跃矛盾)_\n\n"
            "## 已解决矛盾\n_(暂无记录)_\n\n"
            "## 格式\n\n"
            "- **矛盾点**: 描述具体的不一致之处\n"
            "- **涉及页面**: [[page1]], [[page2]]\n"
            "- **来源**: [paper1], [paper2]\n"
            "- **Evidence**: Tier 1 到 Tier 5\n"
            "- **状态**: active / resolved / partially_resolved\n"
            "- **分类**: technical / biological / unknown\n"
            "- **创建时间**: YYYY-MM-DD\n"
            "- **消解路径**: 细化实体定义 / 触发研究 / 等待新数据\n"
        ),
        "overview.md": "# 知识库概览\n\n(系统重建，Agent 不可手写)\n",
        "statistics.md": "# 统计\n\n(系统重建，Agent 不可手写)\n",
        "log.md": "(系统 append-only，Agent 不可写)\n",
        "audit_report.md": "(系统 append-only，Agent 不可写)\n",
    }
    return templates.get(name, f"# {name}\n")


def _run_git_system(root: Path, *args: str) -> str:
    """Run a system-owned git command with no agent input (init/config only)."""
    completed = subprocess.run(
        ["git", *args],
        cwd=str(root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
    )
    if completed.returncode != 0:
        raise WorkspaceNotInitializedError(
            f"git {' '.join(args)} failed: {completed.stderr.strip()[:500]}"
        )
    return completed.stdout


def ensure_workspace(root: Path) -> WorkspaceLayout:
    """Create the workspace layout and govern the repository, then verify toplevel."""
    root_resolved = Path(root).resolve()
    root_resolved.mkdir(parents=True, exist_ok=True)
    # 仅在首次初始化为 CellWiki 工作区时补齐默认 schema.md：既让全新空目录
    # 开箱即用，又尊重用户在既有工作区里显式删除 schema.md 后的门禁语义。
    is_new_workspace = not (root_resolved / ".git").exists() or not any(
        (root_resolved / name).exists() for name in WORKSPACE_FILE_NAMES
    )
    wiki = root_resolved / "wiki"
    raw = root_resolved / "raw"
    wiki.mkdir(exist_ok=True)
    raw.mkdir(exist_ok=True)

    files: dict[str, Path] = {}
    for name in WORKSPACE_FILE_NAMES:
        path = root_resolved / name
        if not path.exists():
            path.write_text(
                _file_template(name).replace("\r\n", "\n"),
                encoding="utf-8",
                newline="\n",
            )
        files[name] = path

    schema_path = root_resolved / WORKSPACE_SCHEMA_FILE_NAME
    if is_new_workspace and not schema_path.exists():
        schema_path.write_text(
            default_schema_template().replace("\r\n", "\n"),
            encoding="utf-8",
            newline="\n",
        )

    # 已存在的 .gitignore 一律不碰：用户可能另有忽略规则，覆盖会吞掉他的意图。
    if not (root_resolved / WORKSPACE_IGNORE_FILE_NAME).exists():
        (root_resolved / WORKSPACE_IGNORE_FILE_NAME).write_text(
            WORKSPACE_IGNORE_CONTENT.replace("\r\n", "\n"),
            encoding="utf-8",
            newline="\n",
        )

    # git init（仅当目录还不是仓库时）
    if not (root_resolved / ".git").exists():
        _run_git_system(root_resolved, "init")
        _run_git_system(root_resolved, "config", "core.autocrlf", "false")
        # repo-local 身份：不污染全局 git 配置
        _run_git_system(root_resolved, "config", "user.name", AGENT_GIT_IDENTITY_NAME)
        _run_git_system(
            root_resolved,
            "config",
            "user.email",
            AGENT_GIT_IDENTITY_EMAIL,
        )

    # toplevel 校验：仓库根必须等于工作区目录根
    workspace_toplevel(root_resolved)
    return WorkspaceLayout(
        root=root_resolved,
        wiki_dir=wiki,
        raw_dir=raw,
        files=files,
    )


def workspace_toplevel(root: Path) -> Path:
    """Return the git toplevel; raise unless it equals the selected workspace root."""
    root_resolved = Path(root).resolve()
    try:
        output = _run_git_system(root_resolved, "rev-parse", "--show-toplevel")
    except WorkspaceNotInitializedError as error:
        raise WorkspaceNotInitializedError(
            "the selected directory is not a git workspace; run ensure_workspace first"
        ) from error
    toplevel = Path(os.path.normpath(str(output).strip())).resolve()
    if os.path.normcase(str(toplevel)) != os.path.normcase(str(root_resolved)):
        raise ToplevelMismatchError(
            f"repository toplevel {toplevel} differs from workspace root {root_resolved}"
        )
    return toplevel


_SEED_WIKI_DIR = Path(__file__).resolve().parent.parent / "data" / "seed_wiki"


def seed_workspace_knowledge(root: Path, *, overwrite: bool = False) -> list[str]:
    """Copy bundled v3 assays/, features/, and CL-anchored lineage seed pages into `root/wiki/`."""
    from cellwiki.services.workspace_maintenance import rebuild_derived_indices

    layout = ensure_workspace(root)
    written: list[str] = []
    schema_dst = layout.root / WORKSPACE_SCHEMA_FILE_NAME
    if overwrite or not schema_dst.exists():
        schema_dst.write_text(
            default_schema_template().replace("\r\n", "\n"),
            encoding="utf-8",
            newline="\n",
        )
        written.append(WORKSPACE_SCHEMA_FILE_NAME)
    if _SEED_WIKI_DIR.is_dir():
        for src in sorted(_SEED_WIKI_DIR.rglob("*.md")):
            if not src.is_file():
                continue
            rel = src.relative_to(_SEED_WIKI_DIR)
            dst = layout.wiki_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            if overwrite or not dst.exists():
                dst.write_text(
                    src.read_text(encoding="utf-8").replace("\r\n", "\n"),
                    encoding="utf-8",
                    newline="\n",
                )
                written.append(f"wiki/{rel.as_posix()}")
    rebuild_derived_indices(layout.root)
    return written
