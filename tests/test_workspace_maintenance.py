# =============================================================================
# 系统维护单元测试 —— 判定时维护 + 系统维护 commit
# =============================================================================
# 覆盖四个判定路径（lint / accept / reject / unfinished）的写入与 git 行为：
# 派生文件重建、index 统计注入、log/audit 追加、固定 message 的系统 commit、
# 幂等去重、以及"外来暂存不中止、不进入系统提交"语义。
# =============================================================================

from __future__ import annotations

import subprocess
from pathlib import Path

from cellwiki.domain.pending_diff import PendingDiff
from cellwiki.services.git_executor import GitExecutor
from cellwiki.services.workspace_maintenance import (
    MAINTENANCE_COMMIT_PREFIX,
    maintain_after_accept,
    maintain_after_lint,
    maintain_after_reject,
    maintain_after_unfinished,
    take_maintenance_warning,
)


def _init_repo(root: Path) -> Path:
    root.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "-C", str(root), "init"], check=True, capture_output=True)
    subprocess.run(
        ["git", "-C", str(root), "config", "user.email", "tests@cellwiki.local"],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "-C", str(root), "config", "user.name", "CellWiki Tests"],
        check=True,
        capture_output=True,
    )
    (root / "readme.md").write_text("base", encoding="utf-8")
    subprocess.run(["git", "-C", str(root), "add", "--all"], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(root), "commit", "-m", "initial"], check=True, capture_output=True)
    return root


def _accepted_diff(root: Path, run_id: str = "run_x") -> tuple[PendingDiff, GitExecutor]:
    git = GitExecutor(root)
    snapshot = git.current_head()
    wiki = root / "wiki" / "cell_types"
    wiki.mkdir(parents=True, exist_ok=True)
    (wiki / "alpha-cell.md").write_text("# Alpha Cell\n\nbody\n", encoding="utf-8")
    git.run("add", "wiki/cell_types/alpha-cell.md")
    git.run("commit", "-m", "agent change")
    head = git.current_head()
    diff = PendingDiff(
        diff_id=f"diff_{run_id}",
        run_id=run_id,
        thread_id="thread_x",
        snapshot_commit=snapshot,
        head_commit=head,
        commits=[head],
        files=["wiki/cell_types/alpha-cell.md"],
        insertions=1,
        deletions=0,
    )
    return diff, git


def _oneline_subjects(root: Path) -> list[str]:
    return GitExecutor(root).run("log", "--oneline").splitlines()


def test_maintain_after_accept_rebuilds_derived_and_commits(tmp_path: Path):
    root = _init_repo(tmp_path / "repo")
    diff, git = _accepted_diff(root)
    outcome = maintain_after_accept(root, run_id="run_x", diff=diff)

    assert outcome.commit_sha is not None
    overview = (root / "overview.md").read_text(encoding="utf-8")
    assert "知识条目总数：1" in overview
    assert f"内容快照：`{diff.head_commit}`" in overview
    stats = (root / "statistics.md").read_text(encoding="utf-8")
    assert "| cell_types | 1 |" in stats and "| **总计** | 1 |" in stats
    assert f"内容快照：`{diff.head_commit}`" in stats
    log = (root / "log.md").read_text(encoding="utf-8")
    assert "accepted | run run_x" in log
    assert "commits:" in log and "+1/-0" in log and "alpha-cell.md" in log
    index = (root / "index.md").read_text(encoding="utf-8")
    assert "cellwiki:stats:start" in index and "知识条目总数：1" in index

    maintenance = [line for line in _oneline_subjects(root) if MAINTENANCE_COMMIT_PREFIX in line]
    assert len(maintenance) == 1
    assert "after run run_x (accepted)" in maintenance[0]


def test_maintain_after_reject_appends_log_without_touching_derived(tmp_path: Path):
    root = _init_repo(tmp_path / "repo")
    diff, _ = _accepted_diff(root)
    outcome = maintain_after_reject(root, run_id="run_x", diff=diff)

    assert outcome.commit_sha is not None
    log = (root / "log.md").read_text(encoding="utf-8")
    assert "rejected | run run_x" in log
    assert "commits:" in log and "alpha-cell.md" in log
    assert not (root / "statistics.md").exists()
    assert not (root / "overview.md").exists()


def test_maintain_after_unfinished_appends_pause_record(tmp_path: Path):
    root = _init_repo(tmp_path / "repo")
    outcome = maintain_after_unfinished(
        root, run_id="run_x", parent_run_id=None, reason="budget_or_timeout"
    )
    assert outcome.commit_sha is not None
    log = (root / "log.md").read_text(encoding="utf-8")
    assert "unfinished | run run_x" in log
    assert "budget_or_timeout" in log


def test_maintain_after_lint_appends_audit_section_and_is_idempotent(tmp_path: Path):
    root = _init_repo(tmp_path / "repo")
    _, git = _accepted_diff(root)
    report = {
        "status": "passed",
        "page_count": 1,
        "issue_count": 0,
        "error_count": 0,
        "warning_count": 0,
        "levels": {"L0": {"status": "passed"}, "L1": {"status": "passed"}},
    }
    outcome = maintain_after_lint(root, run_id="run_x", report=report)
    assert outcome.commit_sha is not None
    audit = (root / "audit_report.md").read_text(encoding="utf-8")
    assert "Audit snapshot" in audit and "- run: run_x" in audit
    assert "- gating (L0): passed" in audit and "- pages: 1" in audit

    before = git.current_head()
    again = maintain_after_lint(root, run_id="run_x", report=report)
    assert again.skipped is True
    assert git.current_head() == before
    assert (root / "audit_report.md").read_text(encoding="utf-8").count("Audit snapshot") == 1


def test_maintenance_commits_own_files_despite_foreign_staged(tmp_path: Path):
    """外来暂存改动不再中止维护，也绝不进入系统维护 commit。

    旧守卫在 index 有未清理的暂存改动时每次判定都 maintenance_failed（现场：
    批量 ingest 中止留下的 staged 卡住整个工作区的维护重试）。现在维护用
    `commit --only -- <own paths>` 路径限定提交：自己的派生文件照常落 commit，
    stray 保持 staged、原样不动。
    """
    root = _init_repo(tmp_path / "repo")
    diff, git = _accepted_diff(root)
    (root / "stray.md").write_text("stray", encoding="utf-8")
    git.run("add", "stray.md")

    outcome = maintain_after_accept(root, run_id="run_x", diff=diff)
    assert outcome.commit_sha is not None
    # 系统维护 commit 的文件集合严格属于维护文件，不含 stray。
    # （白名单执行器不含 show，这里用裸 subprocess 做只读断言。）
    committed = subprocess.run(
        ["git", "-C", str(root), "show", "--name-only", "--format=", outcome.commit_sha],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    assert committed
    assert "stray.md" not in committed
    assert set(committed) <= {"overview.md", "statistics.md", "index.md", "log.md", "lineage_tree.md", "feature_index.json"}
    # stray 仍留在暂存区（系统不代替用户清 index）。
    status = git.run("status", "--short")
    assert any(
        line.startswith("A ") and line[3:] == "stray.md"
        for line in status.splitlines()
    ), status
    # 维护记录已写入工作树与提交。
    assert "accepted | run run_x" in (root / "log.md").read_text(encoding="utf-8")


def test_maintenance_reports_foreign_staged_warning(tmp_path: Path):
    root = _init_repo(tmp_path / "warn")
    diff, git = _accepted_diff(root)
    (root / "stray2.md").write_text("stray", encoding="utf-8")
    git.run("add", "stray2.md")

    maintain_after_accept(root, run_id="run_y", diff=diff)
    warning = take_maintenance_warning()
    assert "stray2.md" in warning

    # 干净仓库的调用不留残上次告警（告警暂存在每次维护开始时刷新）。
    clean = _init_repo(tmp_path / "clean")
    maintain_after_unfinished(clean, run_id="run_y2")
    assert take_maintenance_warning() == []


def test_multiple_units_in_same_run_both_write_log_and_mm_foreign_staged(tmp_path: Path):
    root = _init_repo(tmp_path / "multi")
    diff1, git = _accepted_diff(root)
    unit1 = diff1.model_copy(update={"diff_id": "diff_multi_1"})
    unit2 = diff1.model_copy(update={"diff_id": "diff_multi_2"})

    # 制造 MM 状态（已暂存且工作区继续修改）的外部文件
    (root / "foreign.md").write_text("v1", encoding="utf-8")
    git.run("add", "foreign.md")
    (root / "foreign.md").write_text("v2", encoding="utf-8")

    maintain_after_accept(root, run_id="run_multi", diff=unit1)
    warning = take_maintenance_warning()
    assert "foreign.md" in warning

    maintain_after_reject(root, run_id="run_multi", diff=unit2)
    log_text = (root / "log.md").read_text(encoding="utf-8")
    assert "diff_multi_1" in log_text
    assert "diff_multi_2" in log_text


def test_maintain_after_accept_records_head_commit_on_unborn_first_run(tmp_path: Path):
    """空仓首轮 diff.snapshot_commit 为 None 时，overview/statistics 仍应记录被接受的 head_commit。"""
    root = tmp_path / "unborn"
    root.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "-C", str(root), "init"], check=True, capture_output=True)
    subprocess.run(
        ["git", "-C", str(root), "config", "user.email", "tests@cellwiki.local"],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "-C", str(root), "config", "user.name", "CellWiki Tests"],
        check=True,
        capture_output=True,
    )
    wiki = root / "wiki" / "cell_types"
    wiki.mkdir(parents=True, exist_ok=True)
    (wiki / "nk.md").write_text("# NK\n", encoding="utf-8")
    git = GitExecutor(root)
    git.run("add", "wiki/cell_types/nk.md")
    git.run("commit", "-m", "first ingest")
    head = git.current_head()
    diff = PendingDiff(
        diff_id="diff_first_1",
        run_id="run_first",
        thread_id="thread_first",
        snapshot_commit=None,
        head_commit=head,
        commits=[head],
        files=["wiki/cell_types/nk.md"],
        insertions=1,
        deletions=0,
    )

    outcome = maintain_after_accept(root, run_id="run_first", diff=diff)
    assert outcome.commit_sha is not None
    assert f"内容快照：`{head}`" in (root / "overview.md").read_text(encoding="utf-8")
    assert f"内容快照：`{head}`" in (root / "statistics.md").read_text(encoding="utf-8")
    assert "`n/a`" not in (root / "overview.md").read_text(encoding="utf-8")


def test_maintain_after_accept_rebuilds_lineage_tree_and_feature_index(tmp_path: Path):
    import json

    root = _init_repo(tmp_path / "repo_v3")
    git = GitExecutor(root)
    snapshot = git.current_head()
    ci_dir = root / "wiki" / "cell_identities"
    ci_dir.mkdir(parents=True, exist_ok=True)
    (ci_dir / "t_cell.md").write_text(
        """---
id: t_cell
title: T cell
type: cell_identity
granularity: lineage
cl_id: CL:0000084
parent: null
core_signature:
  rna:
    pos: [CD3E]
schema_version: 3
---

# T cell

## Contexts
### Human · PBMC (normal)
- **RNA**: +CD3E[r1]

## References
- [r1] Author (2025). Title. Cell. | year: 2025 | if: 45.5 | weight: 45.0
""",
        encoding="utf-8",
    )
    (ci_dir / "cd8_t_cell.md").write_text(
        """---
id: cd8_t_cell
title: CD8+ T cell
type: cell_identity
granularity: cell_type
cl_id: CL:0000625
parent: t_cell
core_signature:
  rna:
    pos: [CD8A, CD3E]
schema_version: 3
---

# CD8+ T cell

## Contexts
### Human · PBMC (normal)
- **RNA**: +CD8A[r1], +CD3E[r1]

## References
- [r1] Author (2025). Title. Cell. | year: 2025 | if: 45.5 | weight: 45.0
""",
        encoding="utf-8",
    )
    git.run("add", "wiki/cell_identities")
    git.run("commit", "-m", "add v3 cells")
    head = git.current_head()
    diff = PendingDiff(
        diff_id="diff_v3",
        run_id="run_v3",
        thread_id="thread_v3",
        snapshot_commit=snapshot,
        head_commit=head,
        commits=[head],
        files=["wiki/cell_identities/t_cell.md", "wiki/cell_identities/cd8_t_cell.md"],
        insertions=20,
        deletions=0,
    )
    outcome = maintain_after_accept(root, run_id="run_v3", diff=diff)
    assert outcome.commit_sha is not None
    tree = (root / "lineage_tree.md").read_text(encoding="utf-8")
    assert "- `t_cell` — T cell [lineage] (CL:0000084)" in tree
    assert "  - `cd8_t_cell` — CD8+ T cell [cell_type] (CL:0000625)" in tree
    fidx = json.loads((root / "feature_index.json").read_text(encoding="utf-8"))
    assert fidx["page_count"] == 2
    assert fidx["features"]["CD8A"][0]["cell_id"] == "cd8_t_cell"
    assert fidx["features"]["CD8A"][0]["max_weight"] == 45.0
