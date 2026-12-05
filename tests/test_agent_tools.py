# =============================================================================
# 白名单工具测试 —— File/Glob/Grep/Git/PowerShell 工具 + lint
# =============================================================================
# P1/P2 边界由 test_path_guard.py 覆盖；这里验证工具级契约：读写编辑、
# glob/grep 范围、git 直达白名单执行器、run_powershell 只读白名单，
# 以及 lint 报告。
# =============================================================================

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

from cellwiki.agent.executor import build_workspace_tools
from cellwiki.agent.tools import build_lint_tools


def _workspace(root: Path) -> Path:
    wiki = root / "wiki" / "cell_types"
    wiki.mkdir(parents=True, exist_ok=True)
    (wiki / "alpha-cell.md").write_text(
        "# Alpha Cell\n\nFOXP3 marks regulatory T cells.\n",
        encoding="utf-8",
    )
    (root / "README.md").write_text("# Workspace README\n", encoding="utf-8")
    return root


def _tools(root: Path):
    return {tool.name: tool for tool in build_workspace_tools(root)}


def test_read_file_reads_workspace_text(tmp_path: Path):
    root = _workspace(tmp_path)
    tools = _tools(root)
    payload = json.loads(tools["read_file"].invoke({"path": "wiki/cell_types/alpha-cell.md"}))
    assert "FOXP3" in payload["content"]


def test_read_file_rejects_paths_outside_workspace(tmp_path: Path):
    root = _workspace(tmp_path)
    tools = _tools(root)
    for path in ("../../etc/passwd", "C:\\Windows\\win.ini", "$HOME/.bashrc"):
        payload = json.loads(tools["read_file"].invoke({"path": path}))
        assert payload.get("error"), path


def test_write_and_edit_file_roundtrip(tmp_path: Path):
    root = _workspace(tmp_path)
    tools = _tools(root)
    written = json.loads(
        tools["write_file"].invoke({"path": "wiki/new.md", "content": "# New\n"})
    )
    assert written["ok"] is True
    payload = json.loads(tools["read_file"].invoke({"path": "wiki/new.md"}))
    assert payload["content"] == "# New\n"
    edited = json.loads(
        tools["edit_file"].invoke({"path": "wiki/new.md", "old_string": "# New", "new_string": "# Edited"})
    )
    assert edited["ok"] is True
    assert (root / "wiki" / "new.md").read_text(encoding="utf-8") == "# Edited\n"


def test_edit_file_rejects_ambiguous_or_missing_target(tmp_path: Path):
    root = _workspace(tmp_path)
    tools = _tools(root)
    ambiguous = json.loads(
        tools["edit_file"].invoke({"path": "wiki/cell_types/alpha-cell.md", "old_string": "e", "new_string": "X"})
    )
    assert "ambiguous" in ambiguous["error"]
    missing = json.loads(
        tools["edit_file"].invoke({"path": "wiki/cell_types/alpha-cell.md", "old_string": "NOPE", "new_string": "X"})
    )
    assert "not found" in missing["error"]


def test_write_file_returns_frontmatter_warnings(tmp_path: Path):
    root = _workspace(tmp_path)
    tools = _tools(root)
    content = """---
standard_name: alpha_cell
display_name: Alpha Cell
evidence_tier: 4
references:
- paper_id: paper_a
- paper_id: paper_b
source_count: 1
---

# Alpha Cell

| Marker | Type | Evidence | Source |
| --- | --- | --- | --- |
| FOXP3 | positive | Tier 5 | paper_a |
"""
    payload = json.loads(
        tools["write_file"].invoke(
            {"path": "wiki/cell_types/alpha-warning.md", "content": content}
        )
    )

    assert payload["ok"] is True
    assert any("evidence_tier" in warning for warning in payload["warnings"])
    assert any("source_count" in warning for warning in payload["warnings"])


def test_edit_file_returns_warnings_and_nearest_line(tmp_path: Path):
    root = _workspace(tmp_path)
    target = root / "wiki" / "cell_types" / "alpha-cell.md"
    target.write_text(
        """---
standard_name: alpha_cell
display_name: Alpha Cell
evidence_tier: 4
references:
- paper_id: paper_a
source_count: 1
---

# Alpha Cell

## Markers

| Marker | Type | Evidence | Source |
| --- | --- | --- | --- |
| FOXP3 | positive | Tier 5 | paper_a |
""",
        encoding="utf-8",
    )
    tools = _tools(root)
    edited = json.loads(
        tools["edit_file"].invoke(
            {
                "path": "wiki/cell_types/alpha-cell.md",
                "old_string": "display_name: Alpha Cell",
                "new_string": "display_name: Alpha Cells",
            }
        )
    )
    assert edited["ok"] is True
    assert any("evidence_tier" in warning for warning in edited["warnings"])

    missing = json.loads(
        tools["edit_file"].invoke(
            {
                "path": "wiki/cell_types/alpha-cell.md",
                "old_string": "Tier 6 | paper_a",
                "new_string": "Tier 5 | paper_a",
            }
        )
    )
    assert missing["error"] == "old_string not found"
    assert missing["nearest_line"] >= 1
    assert "Tier 5" in missing["nearest_text"]


def test_glob_lists_markdown_files(tmp_path: Path):
    root = _workspace(tmp_path)
    tools = _tools(root)
    payload = json.loads(tools["glob"].invoke({"pattern": "**/*.md"}))
    assert "wiki/cell_types/alpha-cell.md" in payload["results"]


def test_grep_finds_literal_matches(tmp_path: Path):
    root = _workspace(tmp_path)
    tools = _tools(root)
    payload = json.loads(tools["grep"].invoke({"pattern": "FOXP3"}))
    assert payload["results"][0]["file"] == "wiki/cell_types/alpha-cell.md"


def test_grep_supports_regex_alternation_literal_mode_and_error_hint(tmp_path: Path):
    root = _workspace(tmp_path)
    (root / "wiki" / "cell_types" / "beta-cell.md").write_text(
        "marker: VEGFA\naccession: GSE230375\nexpr: a[b(c\n",
        encoding="utf-8",
    )
    tools = _tools(root)
    alt = json.loads(tools["grep"].invoke({"pattern": "FOXP3|GSE230375"}))
    matched_files = {item["file"] for item in alt["results"]}
    assert matched_files == {
        "wiki/cell_types/alpha-cell.md",
        "wiki/cell_types/beta-cell.md",
    }

    lit = json.loads(tools["grep"].invoke({"pattern": "a[b(c", "regex": False}))
    assert len(lit["results"]) == 1
    assert lit["results"][0]["file"] == "wiki/cell_types/beta-cell.md"

    invalid = json.loads(tools["grep"].invoke({"pattern": "a[b(c"}))
    assert "error" in invalid
    assert "regex=False" in invalid["hint"]


def test_git_tool_forwards_to_whitelist_executor(tmp_path: Path):
    root = _workspace(tmp_path)
    from cellwiki.services.workspace import ensure_workspace

    ensure_workspace(root)
    tools = _tools(root)
    payload = json.loads(tools["git"].invoke({"args": ["status", "--short"]}))
    assert "stdout" in payload
    forbidden = json.loads(tools["git"].invoke({"args": ["reset", "--hard"]}))
    assert "error" in forbidden


def test_run_powershell_rejects_mutation_and_non_get_verbs(tmp_path: Path):
    root = _workspace(tmp_path)
    tools = _tools(root)
    for command in ("Remove-Item wiki", "Get-ChildItem; Remove-Item wiki", "iex 'x'"):
        payload = json.loads(tools["run_powershell"].invoke({"command": command}))
        assert "error" in payload, command
    payload = json.loads(
        tools["run_powershell"].invoke({"command": "Set-Content -Path x -Value 1"})
    )
    assert "error" in payload


def test_lint_knowledge_base_returns_json_report(tmp_path: Path):
    _workspace(tmp_path)
    tools = {tool.name: tool for tool in build_lint_tools(tmp_path)}
    payload = json.loads(tools["lint_knowledge_base"].invoke({}))
    assert "issues" in payload or "status" in payload


def test_delete_and_rename_single_files(tmp_path: Path):
    root = _workspace(tmp_path)
    tools = _tools(root)
    created = _workspace(tmp_path) / "wiki" / "tmp.md"
    created.write_text("# Tmp\n", encoding="utf-8")
    deleted = json.loads(tools["delete_file"].invoke({"path": "wiki/tmp.md"}))
    assert deleted["ok"] is True and not created.exists()
    missing = json.loads(tools["delete_file"].invoke({"path": "wiki/cell_types"}))
    assert "error" in missing  # 目录不可删除

    renamed = json.loads(
        tools["rename_file"].invoke(
            {"path": "wiki/cell_types/alpha-cell.md", "new_path": "wiki/cell_types/alpha-renamed.md"}
        )
    )
    assert renamed["ok"] is True
    assert (root / "wiki" / "cell_types" / "alpha-renamed.md").exists()
    traversal = json.loads(
        tools["rename_file"].invoke(
            {"path": "wiki/cell_types/alpha-renamed.md", "new_path": "../escape.md"}
        )
    )
    assert "error" in traversal


def test_ask_user_question_registers_5_plus_one_schema(tmp_path: Path):
    from cellwiki.agent.question_tool import AskUserQuestionInput, build_question_tool

    tool = build_question_tool()[0]
    schema = tool.args_schema
    assert schema is AskUserQuestionInput
    json_schema = AskUserQuestionInput.model_json_schema()
    props = json_schema["properties"]
    assert props["question"]["maxLength"] == 2_000
    assert props["options"]["maxItems"] == 5
    assert props["required"]["default"] is True
    # 选项收对象或裸字符串（弱模型会原样发字符串，严格拒收会把它逼成 options=[]）；
    # 对象里标签必填且是答案回传值，说明与推荐标记可选。
    assert props["options"]["items"]["anyOf"][0]["type"] == "string"
    option = json_schema["$defs"]["AskUserQuestionOption"]["properties"]
    assert option["label"]["maxLength"] == 120
    assert option["description"]["maxLength"] == 240
    assert option["recommended"]["default"] is False
    assert json_schema["$defs"]["AskUserQuestionOption"]["required"] == ["label"]


def test_question_payload_keeps_richer_option_objects():
    """工具函数收到的是 LangChain 校验后的模型实例，不是 dict。

    2026-09-20 真机实测：归一化只认 dict/str 时实例被静默丢光（卡片只剩问题、
    没有选项），因此这里固定"实例也留得住"。
    """
    from cellwiki.agent.question_tool import (
        AskUserQuestionOption,
        _question_payload,
    )

    payload = _question_payload(
        "继续吗？",
        [
            AskUserQuestionOption(label="A 先做，再做 B", description="先修缺陷"),
            AskUserQuestionOption(label="只做 A"),
        ],
        True,
    )
    assert payload["options"] == [
        {"label": "A 先做，再做 B", "description": "先修缺陷", "recommended": False},
        {"label": "只做 A", "description": "", "recommended": False},
    ]


def test_question_payload_accepts_string_and_object_options():
    from cellwiki.agent.question_tool import _question_payload

    payload = _question_payload(
        "继续吗？",
        ["是", {"label": "否", "description": "先停在这里", "recommended": True}],
        True,
    )
    assert payload["options"] == [
        {"label": "是", "description": "", "recommended": False},
        {"label": "否", "description": "先停在这里", "recommended": True},
    ]


def test_question_options_normalize_to_label_description_recommended():
    from cellwiki.domain.questions import normalize_question_options

    options = normalize_question_options(
        [
            {"label": "写入", "description": "走审批单元", "recommended": True},
            {"label": "写入"},              # 标签重复：保留先出现的那条
            "仅回答",                        # 旧载荷/脚本里的字符串选项
            {"label": "  "},                # 空标签丢掉
            {"text": "没有 label"},          # 形状不对：丢掉而不是报错
            "放弃",
            "第五个",
            "第六个",                        # 超过 5 个截断
        ]
    )
    assert [option.model_dump() for option in options] == [
        {"label": "写入", "description": "走审批单元", "recommended": True},
        {"label": "仅回答", "description": "", "recommended": False},
        {"label": "放弃", "description": "", "recommended": False},
        {"label": "第五个", "description": "", "recommended": False},
        {"label": "第六个", "description": "", "recommended": False},
    ]


def test_runtime_tool_schema_is_exactly_the_whitelist(
    monkeypatch, tmp_path: Path
):
    """编译后真正发给模型的工具面必须恰好等于白名单。

    2026-09-21 之前这条用例只断言中间件的常量 _allowed_tools，因此看着通过，
    真实模型请求却少了 ls 与 delete_file（HarnessProfile.excluded_tools 按名
    剥离、不区分来源）。这里改断言"真实编译图传给 bind_tools 的工具名"。
    """
    from cellwiki.domain.agent_tools import AGENT_VISIBLE_TOOL_NAMES
    from tests.tool_surface import model_visible_tool_names
    import cellwiki.config as config_module

    monkeypatch.setattr(config_module.settings, "agent_memory_enabled", False)

    names = model_visible_tool_names(_workspace(tmp_path))

    assert names == set(AGENT_VISIBLE_TOOL_NAMES)
    assert "delete_file" in names
    assert "ls" not in names


def test_unregistered_provider_profile_still_gets_the_whitelist(
    monkeypatch, tmp_path: Path
):
    """provider 不匹配任何已注册 profile 时，模型可见工具面仍恰好等于白名单。

    2026-09-21 七格隔离实验的 N2 格：profile 不匹配时框架自己的工具排除中间件
    根本不安装，上游原始面是 16 个工具（含 ls / task / write_todos）。那一格只有
    _CellWikiToolBoundaryMiddleware 的 allowlist 在兜底——这条回归锁住
    "allowlist 是唯一承重防线"这个结论（上面的用例只覆盖 profile 匹配路径）。"""
    from cellwiki.domain.agent_tools import AGENT_VISIBLE_TOOL_NAMES
    from tests.tool_surface import model_visible_tool_names
    import cellwiki.config as config_module

    monkeypatch.setattr(config_module.settings, "agent_memory_enabled", False)

    names = model_visible_tool_names(
        _workspace(tmp_path), ls_provider="unregistered-provider"
    )

    assert names == set(AGENT_VISIBLE_TOOL_NAMES)
    assert "ls" not in names
    assert "task" not in names
    assert "write_todos" not in names


# ---------------------------------------------------------------------------
# 根级系统维护文件对 Agent 写操作不可达（读不受限）
# ---------------------------------------------------------------------------


def test_system_owned_files_reject_write_edit_delete_rename(tmp_path: Path):
    root = _workspace(tmp_path)
    names = ("overview.md", "statistics.md", "log.md", "audit_report.md")
    for name in names:
        (root / name).write_bytes(b"# heading\n")
    tools = _tools(root)
    for name in names:
        for tool, args in (
            ("write_file", {"path": name, "content": "hijack"}),
            ("edit_file", {"path": name, "old_string": "# heading", "new_string": "# hijack"}),
            ("delete_file", {"path": name}),
            ("rename_file", {"path": name, "new_path": "renamed.md"}),
        ):
            payload = json.loads(tools[tool].invoke(args))
            assert "system-owned file is not writable" in payload.get("error", ""), (tool, name)
        read = json.loads(tools["read_file"].invoke({"path": name}))
        assert read.get("content") == "# heading\n", name
    # 非根级同名文件与 index.md（Agent 维护）不受系统文件约束
    payload = json.loads(tools["write_file"].invoke({"path": "wiki/log.md", "content": "ok"}))
    assert payload["ok"] is True
    payload = json.loads(tools["write_file"].invoke({"path": "index.md", "content": "nav"}))
    assert payload["ok"] is True

def test_agent_cannot_write_schema_contract_directly(tmp_path: Path):
    root = _workspace(tmp_path)
    (root / "schema.md").write_text("user-owned", encoding="utf-8")
    tools = _tools(root)
    write = json.loads(
        tools["write_file"].invoke({"path": "schema.md", "content": "agent-owned"})
    )
    edit = json.loads(
        tools["edit_file"].invoke(
            {"path": "schema.md", "old_string": "user-owned", "new_string": "changed"}
        )
    )
    deleted = json.loads(tools["delete_file"].invoke({"path": "schema.md"}))
    assert write.get("error") == "system-owned file is not writable"
    assert edit.get("error") == "system-owned file is not writable"
    assert deleted.get("error") == "system-owned file is not writable"
    assert (root / "schema.md").read_text(encoding="utf-8") == "user-owned"


def test_edit_file_keeps_lf_across_repeated_edits(tmp_path: Path):
    root = _workspace(tmp_path)
    tools = _tools(root)
    target = root / "wiki" / "lines.md"
    tools["write_file"].invoke(
        {"path": "wiki/lines.md", "content": "line1\nline2\nline3\n"}
    )
    tools["edit_file"].invoke(
        {"path": "wiki/lines.md", "old_string": "line2", "new_string": "line2x"}
    )
    tools["edit_file"].invoke(
        {"path": "wiki/lines.md", "old_string": "line3", "new_string": "line3x"}
    )
    assert target.read_bytes() == b"line1\nline2x\nline3x\n"


def test_edit_file_normalizes_crlf_and_matches_multiline(tmp_path: Path):
    root = _workspace(tmp_path)
    tools = _tools(root)
    target = root / "wiki" / "crlf.md"
    target.write_bytes("alpha\r\nbeta\r\ngamma\r\n".encode("utf-8"))
    edited = json.loads(
        tools["edit_file"].invoke(
            {
                "path": "wiki/crlf.md",
                "old_string": "alpha\nbeta",
                "new_string": "alpha\nBETA",
            }
        )
    )
    assert edited["ok"] is True
    assert target.read_bytes() == b"alpha\nBETA\ngamma\n"
    read = json.loads(tools["read_file"].invoke({"path": "wiki/crlf.md"}))
    assert read["content"] == "alpha\nBETA\ngamma\n"


def test_lint_knowledge_base_scopes_to_run_changed_pages(tmp_path: Path):
    from cellwiki.services.git_executor import GitExecutor
    from cellwiki.services.run_scope import clear_run_scope, set_run_scope
    from cellwiki.services.workspace import ensure_workspace
    from tests.schema_helpers import invalid_cell_type_page, minimal_schema_contract

    root = _workspace(tmp_path)
    ensure_workspace(root)
    (root / "schema.md").write_text(minimal_schema_contract(), encoding="utf-8")
    git = GitExecutor(root)
    git.run("add", ".")
    git.run("commit", "-m", "baseline")
    baseline = git.current_head()

    tools = {tool.name: tool for tool in build_lint_tools(root)}
    outside = json.loads(tools["lint_knowledge_base"].invoke({}))
    assert outside["page_count"] == 0

    set_run_scope("run_lint_scope", baseline)
    try:
        target = root / "wiki" / "cell_types" / "cd8_t_cell.md"
        target.write_text(invalid_cell_type_page(), encoding="utf-8")
        report = json.loads(tools["lint_knowledge_base"].invoke({}))
    finally:
        clear_run_scope()

    assert report["status"] == "failed"
    assert report["scope"]["changed_pages_only"] is True
    assert report["error_count"] >= 1


# ---------------------------------------------------------------------------
# 运行时与工具语义加固（2026-10-20）
# ---------------------------------------------------------------------------


def test_read_file_line_range_is_one_based_and_inclusive(tmp_path: Path):
    root = _workspace(tmp_path)
    (root / "notes.md").write_text("line1\nline2\nline3\nline4\n", encoding="utf-8")
    tools = _tools(root)
    payload = json.loads(
        tools["read_file"].invoke(
            {"path": "notes.md", "start_line": 2, "end_line": 3}
        )
    )
    assert payload["content"] == "line2\nline3\n"
    assert payload["start_line"] == 2
    assert payload["end_line"] == 3
    assert payload["total_lines"] == 4


def test_read_file_line_range_clamps_past_eof(tmp_path: Path):
    root = _workspace(tmp_path)
    (root / "notes.md").write_text("only\n", encoding="utf-8")
    tools = _tools(root)
    payload = json.loads(
        tools["read_file"].invoke({"path": "notes.md", "start_line": 5})
    )
    assert payload["content"] == ""
    assert payload["start_line"] == 5
    assert payload["end_line"] == 4
    assert payload["total_lines"] == 1


def test_glob_trailing_double_star_lists_files(tmp_path: Path):
    root = _workspace(tmp_path)
    paper = root / "raw" / "paper"
    paper.mkdir(parents=True)
    (paper / "x.md").write_text("x", encoding="utf-8")
    payload = json.loads(_tools(root)["glob"].invoke({"pattern": "raw/**"}))
    assert "raw/paper/x.md" in payload["results"]


def test_glob_brace_expansion_returns_union(tmp_path: Path):
    root = _workspace(tmp_path)
    markers = root / "wiki" / "markers"
    markers.mkdir()
    (markers / "m.md").write_text("m", encoding="utf-8")
    payload = json.loads(
        _tools(root)["glob"].invoke(
            {"pattern": "wiki/{cell_types,markers}/*.md"}
        )
    )
    assert "wiki/cell_types/alpha-cell.md" in payload["results"]
    assert "wiki/markers/m.md" in payload["results"]


def test_glob_rejects_parent_traversal(tmp_path: Path):
    root = _workspace(tmp_path)
    payload = json.loads(_tools(root)["glob"].invoke({"pattern": "../*.md"}))
    assert "must stay inside the workspace" in payload["error"]


def test_glob_directory_only_match_returns_hint(tmp_path: Path):
    root = _workspace(tmp_path)
    (root / "raw" / "paper").mkdir(parents=True)
    payload = json.loads(_tools(root)["glob"].invoke({"pattern": "raw/*"}))
    assert payload["results"] == []
    assert payload["directories_matched"] >= 1
    assert "Get-ChildItem" in payload["hint"]


def test_write_file_keeps_old_content_when_atomic_replace_fails(
    tmp_path: Path, monkeypatch
):
    root = _workspace(tmp_path)
    target = root / "wiki" / "atomic.md"
    target.write_text("old", encoding="utf-8")

    def failing_replace(source, destination):  # noqa: ANN001
        raise OSError("replace failed")

    monkeypatch.setattr("cellwiki.agent.executor.os.replace", failing_replace)
    payload = json.loads(
        _tools(root)["write_file"].invoke(
            {"path": "wiki/atomic.md", "content": "new"}
        )
    )
    assert "write failed" in payload["error"]
    assert target.read_text(encoding="utf-8") == "old"
    assert not list((root / "wiki").glob("*.tmp"))


def test_concurrent_edits_to_same_file_keep_all_changes(tmp_path: Path):
    from concurrent.futures import ThreadPoolExecutor

    root = _workspace(tmp_path)
    target = root / "wiki" / "shared.md"
    target.write_text(
        "".join(f"## section {index:02d}\nvalue-{index:02d}\n" for index in range(12)),
        encoding="utf-8",
    )
    tools = _tools(root)

    def edit(index: int) -> dict:
        return json.loads(
            tools["edit_file"].invoke(
                {
                    "path": "wiki/shared.md",
                    "old_string": f"value-{index:02d}",
                    "new_string": f"changed-{index:02d}",
                }
            )
        )

    with ThreadPoolExecutor(max_workers=12) as pool:
        results = list(pool.map(edit, range(12)))

    assert all(result.get("ok") for result in results)
    text = target.read_text(encoding="utf-8")
    for index in range(12):
        assert f"changed-{index:02d}" in text
        assert f"value-{index:02d}" not in text


def test_run_powershell_allows_read_only_pipeline(tmp_path: Path, monkeypatch):
    from subprocess import CompletedProcess

    root = _workspace(tmp_path)
    tools = _tools(root)
    calls: list[list[str]] = []

    def fake_run(args, **kwargs):  # noqa: ANN001
        calls.append(args)
        return CompletedProcess(args, 0, "name\n", "")

    monkeypatch.setattr("cellwiki.agent.executor.subprocess.run", fake_run)
    payload = json.loads(
        tools["run_powershell"].invoke(
            {
                "command": (
                    "Get-ChildItem -Recurse raw -File "
                    "| Select-Object FullName, Length"
                )
            }
        )
    )
    assert "error" not in payload
    assert payload["returncode"] == 0
    assert calls


@pytest.mark.skipif(sys.platform != "win32", reason="requires Windows PowerShell")
def test_run_powershell_executes_a_real_read_only_pipeline(tmp_path: Path):
    root = _workspace(tmp_path)
    payload = json.loads(
        _tools(root)["run_powershell"].invoke(
            {"command": "Get-ChildItem -File | Select-Object Name"}
        )
    )

    assert "error" not in payload
    assert payload["returncode"] == 0
    assert "README.md" in payload["stdout"]


def test_run_powershell_rejects_unsafe_pipeline_segments(tmp_path: Path):
    tools = _tools(_workspace(tmp_path))
    commands = (
        "Get-ChildItem | Remove-Item -Recurse",
        "Get-ChildItem | ForEach-Object { Remove-Item $_ }",
        "Get-ChildItem |",
        "| Select-Object Name",
        "Get-ChildItem | Select-Object @{Name='x';Expression={$_.Name}}",
        "Get-ChildItem | Invoke-Expression",
        "Get-Item x | Select-Object Name || Select-Object Name",
    )
    for command in commands:
        payload = json.loads(tools["run_powershell"].invoke({"command": command}))
        assert "error" in payload, command


def test_run_powershell_rejects_newline_injection_and_outside_paths(tmp_path: Path):
    tools = _tools(_workspace(tmp_path))
    commands = (
        "Get-ChildItem\npython -c \"print(1)\"",
        "Get-ChildItem\r\nWrite-Output hi",
        "Get-Content C:\\Windows\\win.ini",
        "Get-Content /etc/passwd",
        "Get-Content ../outside.txt",
        "Get-ChildItem env:",
        "Get-Content $env:PATH",
    )
    for command in commands:
        payload = json.loads(tools["run_powershell"].invoke({"command": command}))
        assert "error" in payload, command
